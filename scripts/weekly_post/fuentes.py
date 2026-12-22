"""Lee las fuentes de la semana: la colección de Zotero y el RSS de Substack."""
from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser

AGENTE = 'weekly-post/1.0 (+GitHub Actions)'
# Substack rechaza (403) a los clientes que no parecen un navegador.
AGENTE_NAVEGADOR = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                    '(KHTML, like Gecko) Chrome/131.0 Safari/537.36')
ZOTERO = 'https://api.zotero.org'


# --- utilidades -------------------------------------------------------------

class _Texto(HTMLParser):
    """Convierte HTML en texto plano conservando los párrafos."""
    BLOQUES = {'p', 'div', 'br', 'li', 'h1', 'h2', 'h3', 'h4', 'blockquote', 'tr'}

    def __init__(self):
        super().__init__()
        self.partes: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag in self.BLOQUES:
            self.partes.append('\n')

    def handle_endtag(self, tag):
        if tag in self.BLOQUES:
            self.partes.append('\n')

    def handle_data(self, data):
        self.partes.append(data)


def texto_de_html(html: str) -> str:
    p = _Texto()
    p.feed(html or '')
    texto = ''.join(p.partes)
    texto = re.sub(r'[ \t ]+', ' ', texto)
    return re.sub(r'\n\s*\n+', '\n\n', texto).strip()


def _pedir(url: str, cabeceras: dict | None = None) -> tuple[bytes, dict]:
    req = urllib.request.Request(url, headers={'User-Agent': AGENTE, **(cabeceras or {})})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read(), dict(r.headers)


def _fecha_iso(s: str) -> datetime:
    return datetime.fromisoformat(s.replace('Z', '+00:00'))


# --- Zotero -----------------------------------------------------------------

@dataclass
class Lectura:
    id: str                      # L1, L2… (para que la IA las nombre)
    clave: str                   # clave de Zotero
    titulo: str
    autores: str
    url: str | None
    tipo: str
    publicacion: str
    fecha: str
    resumen_editor: str          # abstract: texto ajeno
    notas: list[str] = field(default_factory=list)        # tus notas: texto propio
    comentarios: list[str] = field(default_factory=list)  # tus comentarios a subrayados: propio
    subrayados: list[str] = field(default_factory=list)   # texto subrayado: ajeno
    anadida: str = ''


class Zotero:
    def __init__(self, usuario: str, clave: str):
        self.base = f'{ZOTERO}/users/{urllib.parse.quote(usuario)}'
        self.cab = {'Zotero-API-Version': '3', 'Zotero-API-Key': clave}

    def _json(self, ruta: str, **params) -> tuple[list, dict]:
        url = f'{self.base}{ruta}?{urllib.parse.urlencode(params)}'
        cuerpo, cab = _pedir(url, self.cab)
        return json.loads(cuerpo), cab

    def _todos(self, ruta: str, **params):
        inicio = 0
        while True:
            datos, cab = self._json(ruta, limit=100, start=inicio, **params)
            yield from datos
            total = int(cab.get('Total-Results', len(datos)))
            inicio += len(datos)
            if not datos or inicio >= total:
                return

    def coleccion(self, nombre: str) -> str:
        for c in self._todos('/collections'):
            if c['data']['name'].casefold() == nombre.casefold():
                return c['key']
        raise SystemExit(f'No encuentro la colección «{nombre}» en Zotero.')

    def hijos(self, clave: str) -> list[dict]:
        return list(self._todos(f'/items/{clave}/children'))

    def lecturas(self, nombre_coleccion: str, desde: datetime) -> list[Lectura]:
        col = self.coleccion(nombre_coleccion)
        lecturas: list[Lectura] = []
        notas_sueltas: list[str] = []
        # Ordenadas de la más reciente a la más antigua: se para al salir de la semana.
        for it in self._todos(f'/collections/{col}/items/top', sort='dateAdded', direction='desc'):
            d = it['data']
            if _fecha_iso(d['dateAdded']) < desde:
                break
            if d['itemType'] == 'note':
                notas_sueltas.append(texto_de_html(d.get('note', '')))
                continue
            lecturas.append(self._lectura(it, len(lecturas) + 1))
        if notas_sueltas:
            # Notas sin lectura: se mandan como contexto propio, junto a la primera lectura.
            if lecturas:
                lecturas[0].notas += [f'(Nota suelta) {n}' for n in notas_sueltas if n]
        return lecturas

    def _lectura(self, it: dict, n: int) -> Lectura:
        d = it['data']
        url = d.get('url') or (f"https://doi.org/{d['DOI']}" if d.get('DOI') else None)
        autores = ', '.join(
            c.get('name') or ' '.join(x for x in (c.get('firstName'), c.get('lastName')) if x)
            for c in d.get('creators', [])
        )
        lec = Lectura(
            id=f'L{n}', clave=it['key'], titulo=d.get('title') or '(sin título)', autores=autores,
            url=url, tipo=d['itemType'], publicacion=d.get('publicationTitle') or d.get('websiteTitle') or '',
            fecha=d.get('date', ''), resumen_editor=d.get('abstractNote', ''), anadida=d['dateAdded'],
        )
        adjuntos = [it] if d['itemType'] == 'attachment' else []
        if d['itemType'] != 'attachment':
            for h in self.hijos(it['key']):
                hd = h['data']
                if hd['itemType'] == 'note':
                    lec.notas.append(texto_de_html(hd.get('note', '')))
                elif hd['itemType'] == 'attachment':
                    adjuntos.append(h)
        for a in adjuntos:
            for h in self.hijos(a['key']):
                hd = h['data']
                if hd['itemType'] != 'annotation':
                    continue
                pagina = f" (p. {hd['annotationPageLabel']})" if hd.get('annotationPageLabel') else ''
                if hd.get('annotationText'):
                    lec.subrayados.append(hd['annotationText'].strip() + pagina)
                if hd.get('annotationComment'):
                    texto = hd['annotationComment'].strip()
                    if hd.get('annotationText'):
                        texto += f" [sobre: «{hd['annotationText'].strip()[:80]}…»]"
                    lec.comentarios.append(texto)
        lec.notas = [x for x in lec.notas if x]
        return lec


# --- Substack ---------------------------------------------------------------

@dataclass
class Post:
    titulo: str
    url: str
    fecha: datetime
    texto: str


def substack(rss: str, desde: datetime) -> list[Post]:
    cuerpo, _ = _pedir(rss, {'User-Agent': AGENTE_NAVEGADOR,
                             'Accept': 'application/rss+xml, application/xml;q=0.9, */*;q=0.8'})
    raiz = ET.fromstring(cuerpo)
    ns = {'content': 'http://purl.org/rss/1.0/modules/content/'}
    posts = []
    for item in raiz.iter('item'):
        fecha_txt = item.findtext('pubDate')
        if not fecha_txt:
            continue
        fecha = parsedate_to_datetime(fecha_txt)
        if fecha.tzinfo is None:
            fecha = fecha.replace(tzinfo=timezone.utc)
        if fecha < desde:
            continue
        html = item.findtext('content:encoded', namespaces=ns) or item.findtext('description') or ''
        posts.append(Post(item.findtext('title') or '', item.findtext('link') or '', fecha, texto_de_html(html)))
    return posts


# --- material para la IA ----------------------------------------------------

def material(lecturas: list[Lectura], posts: list[Post], tope: int) -> str:
    """Texto que se envía a la IA. Si pasa del tope, recorta primero lo ajeno."""
    def bloque(l: Lectura, ajeno: int) -> str:
        partes = [f'### {l.id}: {l.titulo}',
                  f'Autor: {l.autores or "desconocido"}. Publicación: {l.publicacion or "-"}. Fecha: {l.fecha or "-"}.',
                  f'Enlace: {l.url or "sin enlace"}']
        if l.notas:
            partes.append('MIS NOTAS (mi opinión, úsalas):\n' + '\n\n'.join(l.notas))
        else:
            partes.append('MIS NOTAS: ninguna. No me atribuyas opiniones sobre esta lectura.')
        if l.comentarios:
            partes.append('MIS COMENTARIOS A SUBRAYADOS (mi opinión):\n' + '\n'.join(f'- {c}' for c in l.comentarios))
        ajenos = []
        if l.resumen_editor:
            ajenos.append('RESUMEN DEL EDITOR (texto ajeno, no copiar):\n' + l.resumen_editor)
        if l.subrayados:
            ajenos.append('FRAGMENTOS SUBRAYADOS (texto del autor, no copiar):\n' + '\n'.join(f'- {s}' for s in l.subrayados))
        texto_ajeno = '\n'.join(ajenos)
        if len(texto_ajeno) > ajeno:
            texto_ajeno = texto_ajeno[:ajeno] + ' […]'
        if texto_ajeno:
            partes.append(texto_ajeno)
        return '\n'.join(partes)

    def todo(ajeno: int) -> str:
        t = ['## LECTURAS DE LA SEMANA (Zotero)'] + [bloque(l, ajeno) for l in lecturas]
        if posts:
            t.append('## MIS TEXTOS EN SUBSTACK ESTA SEMANA (contexto y muestra de mi voz)')
            t += [f'### {p.titulo}\n{p.url}\n{p.texto[:6000]}' for p in posts]
        return '\n\n'.join(t)

    ajeno = 8000
    texto = todo(ajeno)
    while len(texto) > tope and ajeno > 200:
        ajeno //= 2
        texto = todo(ajeno)
    return texto[:tope]
