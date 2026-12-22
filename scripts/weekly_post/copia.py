"""Comprobación de copia: coincidencias largas con los textos fuente y citas literales."""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field

PALABRA = re.compile(r"[\w'’]+", re.UNICODE)
# Citas entre « », “ ” o " ".
CITA = re.compile(r'«([^»]+)»|“([^”]+)”|"([^"\n]+)"')


def normaliza(palabra: str) -> str:
    p = unicodedata.normalize('NFKD', palabra.casefold())
    return ''.join(c for c in p if not unicodedata.combining(c)).replace('’', "'")


def palabras(texto: str) -> list[tuple[str, int, int]]:
    """Palabras normalizadas con su posición en el texto original."""
    return [(normaliza(m.group()), m.start(), m.end()) for m in PALABRA.finditer(texto)]


def sin_markdown(md: str) -> str:
    """Quita la sintaxis de Markdown que no cuenta como texto (enlaces, marcas)."""
    t = re.sub(r'!\[[^\]]*\]\([^)]*\)', ' ', md)
    t = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', t)
    t = re.sub(r'https?://\S+', ' ', t)
    return re.sub(r'[#*_>`]', ' ', t)


def cuenta_palabras(md: str) -> int:
    return len(PALABRA.findall(sin_markdown(md)))


@dataclass
class Fuente:
    nombre: str
    texto: str
    propia: bool  # True: tus notas, comentarios o Substack. False: texto de otra persona.


@dataclass
class Informe:
    coincidencias: list[dict] = field(default_factory=list)  # ajenas, fuera de una cita válida
    propias: list[dict] = field(default_factory=list)        # frases recicladas de tus textos (aviso suave)
    citas: list[dict] = field(default_factory=list)
    errores_citas: list[str] = field(default_factory=list)
    avisos_citas: list[str] = field(default_factory=list)
    palabras: int = 0
    errores_longitud: list[str] = field(default_factory=list)

    @property
    def falla(self) -> bool:
        return bool(self.coincidencias or self.errores_citas or self.errores_longitud)

    def para_corregir(self) -> str:
        """Instrucciones para que la IA corrija su versión."""
        t = []
        for c in self.coincidencias:
            t.append(f'- Reescribe con tus palabras (copia {c["palabras"]} palabras de «{c["fuente"]}»): «{c["texto"]}»')
        t += [f'- {e}' for e in self.errores_citas + self.errores_longitud]
        return '\n'.join(t)


def _ngramas(tokens: list[str], n: int) -> set[tuple[str, ...]]:
    return {tuple(tokens[i:i + n]) for i in range(len(tokens) - n + 1)}


def _tramos(texto: str, fuente: Fuente, n: int) -> list[tuple[int, int, int]]:
    """Tramos (inicio, fin, palabras) del texto que repiten n palabras seguidas o más de la fuente."""
    pt = palabras(texto)
    tokens = [p[0] for p in pt]
    grams = _ngramas([p[0] for p in palabras(fuente.texto)], n)
    marcadas = [False] * len(tokens)
    for i in range(len(tokens) - n + 1):
        if tuple(tokens[i:i + n]) in grams:
            for k in range(i, i + n):
                marcadas[k] = True
    tramos, i = [], 0
    while i < len(tokens):
        if marcadas[i]:
            j = i
            while j + 1 < len(tokens) and marcadas[j + 1]:
                j += 1
            tramos.append((i, j))
            i = j + 1
        else:
            i += 1
    return [(pt[a][1], pt[b][2], b - a + 1) for a, b in tramos]


def _contiene(fuente: str, cita: list[str]) -> bool:
    f = [p[0] for p in palabras(fuente)]
    n = len(cita)
    return n > 0 and any(f[i:i + n] == cita for i in range(len(f) - n + 1))


def comprueba(md: str, fuentes: list[Fuente], cfg: dict, palabras_min: int, palabras_max: int) -> Informe:
    n, max_cita, por_fuente = cfg['palabras_seguidas'], cfg['palabras_cita'], cfg['citas_por_fuente']
    texto = sin_markdown(md)
    inf = Informe(palabras=cuenta_palabras(md))

    # 1. Citas literales
    citas_validas: list[tuple[int, int]] = []
    usos: dict[str, int] = {}
    for m in CITA.finditer(texto):
        cuerpo = next(g for g in m.groups() if g)
        tokens = [p[0] for p in palabras(cuerpo)]
        if len(tokens) < 3:  # «comillas» para un término suelto, no es una cita
            continue
        origen = next((f for f in fuentes if not f.propia and _contiene(f.texto, tokens)), None)
        origen_propio = next((f for f in fuentes if f.propia and _contiene(f.texto, tokens)), None)
        cita = {'texto': cuerpo.strip(), 'palabras': len(tokens), 'fuente': origen.nombre if origen else None}
        inf.citas.append(cita)
        if origen:
            usos[origen.nombre] = usos.get(origen.nombre, 0) + 1
            if len(tokens) >= max_cita:
                inf.errores_citas.append(f'La cita «{cuerpo.strip()}» tiene {len(tokens)} palabras: debe tener menos de {max_cita}.')
            elif usos[origen.nombre] > por_fuente:
                inf.errores_citas.append(f'Hay más de {por_fuente} cita literal de «{origen.nombre}»: deja solo una.')
            else:
                citas_validas.append((m.start(), m.end()))
        elif not origen_propio:
            inf.avisos_citas.append(f'La cita «{cuerpo.strip()}» no aparece tal cual en ninguna fuente: comprueba que no sea inventada o mal copiada.')

    # 2. Coincidencias de n palabras seguidas
    for f in fuentes:
        for ini, fin, largo in _tramos(texto, f, n):
            dentro = any(a <= ini and fin <= b for a, b in citas_validas)
            dato = {'fuente': f.nombre, 'palabras': largo, 'texto': texto[ini:fin]}
            if f.propia:
                inf.propias.append(dato)
            elif not dentro:
                inf.coincidencias.append(dato)

    # 3. Longitud
    if palabras_min and inf.palabras < palabras_min:
        inf.errores_longitud.append(f'La entrada tiene {inf.palabras} palabras: alarga hasta al menos {palabras_min} usando solo lo que dicen mis notas.')
    if palabras_max and inf.palabras > palabras_max:
        inf.errores_longitud.append(f'La entrada tiene {inf.palabras} palabras: recorta hasta {palabras_max} como mucho.')
    return inf
