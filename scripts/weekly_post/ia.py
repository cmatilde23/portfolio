"""Cliente mínimo para una API compatible con OpenAI (Gemini, Groq, OpenRouter…)."""
from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.request


class IA:
    def __init__(self, cfg: dict):
        self.url = cfg['url'].rstrip('/') + '/'
        self.modelo = cfg['modelo']
        # Si el modelo principal está saturado, se prueban estos en orden.
        self.alternativos = list(cfg.get('modelos_alternativos') or [])
        self.temperatura = cfg.get('temperatura', 0.6)
        self.clave = os.environ.get(cfg['clave'], '').strip()
        if not self.clave:
            raise SystemExit(f'Falta la clave de la IA: define el secret o la variable {cfg["clave"]}.')

    def _post(self, ruta: str, datos: dict | None = None) -> dict:
        req = urllib.request.Request(
            self.url + ruta,
            data=json.dumps(datos).encode() if datos is not None else None,
            headers={'Authorization': f'Bearer {self.clave}', 'Content-Type': 'application/json'},
        )
        for intento in range(4):
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    return json.loads(r.read())
            except urllib.error.HTTPError as e:
                detalle = e.read().decode(errors='replace')[:800]
                # Límite de peticiones o fallo temporal: espera y repite.
                if e.code in (429, 500, 502, 503, 504):
                    if intento < 3:
                        time.sleep(20 * (intento + 1))
                        continue
                    raise _Saturado(f'La IA respondió con error {e.code}: {detalle}')
                if e.code == 404:
                    raise _NoDisponible(f'El modelo «{(datos or {}).get("model", self.modelo)}» no existe en este servicio. '
                                     f'Mira los disponibles con: python scripts/weekly_post/main.py --modelos\n{detalle}')
                raise SystemExit(f'La IA respondió con error {e.code}: {detalle}')
            except (TimeoutError, urllib.error.URLError, ConnectionError) as e:
                # El servicio no contesta a tiempo (suele ser saturación):
                # un reintento y, si sigue igual, se pasa al siguiente modelo.
                if intento < 1:
                    time.sleep(15)
                    continue
                raise _Saturado(f'La IA no contestó a tiempo ({e}).')
        raise _Saturado(f'La IA no respondió después de varios intentos ({self.modelo}).')

    def modelos(self) -> list[str]:
        return sorted(m['id'] for m in self._post('models').get('data', []))

    def json(self, mensajes: list[dict], _reintento: bool = False) -> tuple[dict, str]:
        """Pide una respuesta JSON. Devuelve el objeto y el texto en bruto."""
        ultimo = None
        for modelo in [self.modelo, *self.alternativos]:
            try:
                r = self._post('chat/completions', {
                    'model': modelo,
                    'messages': mensajes,
                    'temperature': self.temperatura,
                    'response_format': {'type': 'json_object'},
                })
                break
            except _Saturado as e:
                ultimo = e
                print(f'Aviso: {modelo} está saturado; pruebo con el siguiente modelo.')
            except _NoDisponible as e:
                ultimo = e
                print(f'Aviso: {modelo} no está disponible; pruebo con el siguiente modelo.')
        else:
            raise SystemExit(str(ultimo))
        texto = r['choices'][0]['message']['content'] or ''
        try:
            return _lee_json(texto), texto
        except _JsonMalo:
            if _reintento:
                raise
            print('Aviso: la respuesta no era JSON válido; lo pido otra vez.')
            return self.json(mensajes, _reintento=True)


class _JsonMalo(SystemExit):
    """La respuesta no se pudo leer como JSON."""


class _NoDisponible(SystemExit):
    """El servicio no ofrece ese modelo."""


class _Saturado(SystemExit):
    """El servicio sigue saturado tras los reintentos."""


def _lee_json(texto: str) -> dict:
    t = texto.strip()
    t = re.sub(r'^```(?:json)?\s*|\s*```$', '', t)
    # strict=False admite saltos de línea sin escapar dentro de los textos,
    # que algunos modelos (p. ej. Flash Lite) devuelven a veces.
    try:
        return json.loads(t, strict=False)
    except json.JSONDecodeError:
        pass
    m = re.search(r'\{.*\}', t, re.S)
    if m:
        try:
            return json.loads(m.group(), strict=False)
        except json.JSONDecodeError:
            pass
    raise _JsonMalo(f'La IA no devolvió JSON válido:\n{texto[:1000]}')
