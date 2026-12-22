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
                with urllib.request.urlopen(req, timeout=180) as r:
                    return json.loads(r.read())
            except urllib.error.HTTPError as e:
                detalle = e.read().decode(errors='replace')[:800]
                # Límite de peticiones o fallo temporal: espera y repite.
                if e.code in (429, 500, 502, 503, 504) and intento < 3:
                    time.sleep(20 * (intento + 1))
                    continue
                if e.code == 404:
                    raise SystemExit(f'El modelo «{self.modelo}» no existe en este servicio. '
                                     f'Mira los disponibles con: python scripts/weekly_post/main.py --modelos\n{detalle}')
                raise SystemExit(f'La IA respondió con error {e.code}: {detalle}')
        raise SystemExit('La IA no respondió después de varios intentos.')

    def modelos(self) -> list[str]:
        return sorted(m['id'] for m in self._post('models').get('data', []))

    def json(self, mensajes: list[dict]) -> tuple[dict, str]:
        """Pide una respuesta JSON. Devuelve el objeto y el texto en bruto."""
        r = self._post('chat/completions', {
            'model': self.modelo,
            'messages': mensajes,
            'temperature': self.temperatura,
            'response_format': {'type': 'json_object'},
        })
        texto = r['choices'][0]['message']['content'] or ''
        return _lee_json(texto), texto


def _lee_json(texto: str) -> dict:
    t = texto.strip()
    t = re.sub(r'^```(?:json)?\s*|\s*```$', '', t)
    try:
        return json.loads(t)
    except json.JSONDecodeError:
        m = re.search(r'\{.*\}', t, re.S)
        if m:
            return json.loads(m.group())
        raise SystemExit(f'La IA no devolvió JSON válido:\n{texto[:1000]}')
