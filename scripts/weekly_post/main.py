"""Entrada semanal del blog: lee Zotero y Substack, redacta con IA y deja un borrador.

Uso:
  python scripts/weekly_post/main.py               genera la entrada (español e inglés)
  python scripts/weekly_post/main.py --prueba      solo lee las fuentes y enseña lo que se enviaría
  python scripts/weekly_post/main.py --modelos     lista los modelos del servicio de IA
Ver scripts/weekly_post/README.md.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import yaml

sys.path.insert(0, str(Path(__file__).parent))
from copia import Fuente, Informe, comprueba  # noqa: E402
from fuentes import Lectura, Post, Zotero, material, substack  # noqa: E402
from ia import IA  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
CONFIG = RAIZ / 'blog-config'


def salida(**valores: str) -> None:
    """Pasa valores al siguiente paso del workflow."""
    destino = os.environ.get('GITHUB_OUTPUT')
    if destino:
        with open(destino, 'a', encoding='utf8') as f:
            for k, v in valores.items():
                f.write(f'{k}={v}\n')


def termina(motivo: str) -> None:
    print(motivo)
    salida(creada='false')
    sys.exit(0)


def fuentes_para_copia(lecturas: list[Lectura], posts: list[Post]) -> list[Fuente]:
    f: list[Fuente] = []
    for l in lecturas:
        ajeno = '\n'.join([l.resumen_editor, *l.subrayados]).strip()
        if ajeno:
            f.append(Fuente(f'{l.titulo} ({l.autores or "sin autor"})', ajeno, propia=False))
        propio = '\n'.join(l.notas + l.comentarios).strip()
        if propio:
            f.append(Fuente(f'tus notas sobre «{l.titulo}»', propio, propia=True))
    f += [Fuente(f'tu Substack: «{p.titulo}»', p.texto, propia=True) for p in posts]
    return f


def redacta(ia: IA, mensajes: list[dict], fuentes: list[Fuente], cfg: dict, comprobar_longitud: bool,
            claves: tuple[str, ...]) -> tuple[dict, Informe, int]:
    """Pide la entrada, la comprueba y pide correcciones si hace falta."""
    ent = cfg['entrada']
    pmin, pmax = (ent['palabras_min'], ent['palabras_max']) if comprobar_longitud else (0, 0)
    intentos = 0
    while True:
        datos, bruto = ia.json(mensajes)
        faltan = [k for k in claves if not str(datos.get(k, '')).strip()]
        if faltan:
            raise SystemExit(f'A la respuesta de la IA le faltan campos: {", ".join(faltan)}')
        datos['cuerpo'] = re.sub(r'^\s*#\s+[^\n]*\n+', '', datos['cuerpo'].strip()) + '\n'
        inf = comprueba(datos['cuerpo'], fuentes, cfg['copia'], pmin, pmax)
        if not inf.falla or intentos >= cfg['copia']['reintentos']:
            return datos, inf, intentos
        intentos += 1
        print(f'La comprobación falló; pido una versión corregida ({intentos}).')
        mensajes = mensajes + [
            {'role': 'assistant', 'content': bruto},
            {'role': 'user', 'content': 'Corrige estos problemas y devuelve el JSON completo otra vez:\n' + inf.para_corregir()},
        ]


def frontmatter(d: dict) -> str:
    """YAML con las cadenas en formato JSON, que YAML lee sin problemas."""
    s = lambda v: json.dumps(v, ensure_ascii=False)
    lineas = ['---', f'titulo: {s(d["titulo"])}', f'fecha: {d["fecha"]}', f'semana: {d["semana"]}',
              f'series: [{s(d["serie"])}]', f'resumen: {s(d["resumen"])}']
    if d['fuentes']:
        lineas.append('fuentes:')
        for f in d['fuentes']:
            lineas += [f'  - titulo: {s(f["titulo"])}', f'    url: {s(f["url"])}']
    lineas += ['borrador: true', '---', '']
    return '\n'.join(lineas)


def libre(ruta: Path, forzar: bool) -> bool:
    """¿Se puede escribir? Sí si no existe, si es una entrada de ejemplo o si se fuerza."""
    if not ruta.exists() or forzar:
        return True
    return bool(re.search(r'(?m)^ejemplo:\s*true', ruta.read_text(encoding='utf8')))


def informe_md(inf: Informe, idioma: str) -> list[str]:
    t = []
    if inf.coincidencias:
        t.append(f'**Aviso ({idioma}): la comprobación de copia ha saltado.** Fragmentos de 12 palabras seguidas o más iguales a un texto ajeno:')
        t += [f'- {c["palabras"]} palabras de *{c["fuente"]}*: «{c["texto"]}»' for c in inf.coincidencias]
    t += [f'- **Cita ({idioma}):** {e}' for e in inf.errores_citas]
    t += [f'- Cita por confirmar ({idioma}): {a}' for a in inf.avisos_citas]
    t += [f'- Longitud ({idioma}): {e}' for e in inf.errores_longitud]
    if inf.propias:
        t.append(f'- Frases que repiten tus propios textos ({idioma}), por si prefieres variarlas:')
        t += [f'  - {c["palabras"]} palabras de {c["fuente"]}: «{c["texto"][:160]}»' for c in inf.propias]
    return t or [f'- Sin coincidencias ni problemas de citas ({idioma}).']


def cuerpo_pr(es: dict, en: dict, inf_es: Informe, inf_en: Informe, reintentos: int,
              lecturas: list[Lectura], posts: list[Post], citadas: set[str], archivos: list[str],
              serie_dudosa: bool, cfg: dict) -> str:
    t = [f'Borrador automático de la **semana {es["semana"]}** ({es["fecha"]}).',
         '', f'**{es["titulo"]}**: {es["resumen"]}', '',
         f'- Español: {inf_es.palabras} palabras. Inglés: {inf_en.palabras} palabras.',
         f'- Serie propuesta: {es["serie"]}. Modelo: `{cfg["ia"]["modelo"]}`.',
         *[f'- `{a}`' for a in archivos], '',
         '## Fuentes usadas', '', '### Zotero']
    for l in lecturas:
        marca = 'citada' if l.id in citadas else 'no citada'
        enlace = f'[{l.titulo}]({l.url})' if l.url else f'{l.titulo} (sin enlace)'
        autores = l.autores.split(', ')
        autores = ', '.join(autores[:3]) + (' et al.' if len(autores) > 3 else '')
        t.append(f'- {enlace}, {autores or "sin autor"}. {len(l.notas)} notas, {len(l.comentarios)} comentarios, '
                 f'{len(l.subrayados)} subrayados. {marca}.')
    t += ['', '### Substack']
    t += [f'- [{p.titulo}]({p.url}), {p.fecha:%d/%m/%Y}' for p in posts] or ['- Nada publicado esta semana.']
    t += ['', '## Comprobación de copia', '']
    if reintentos:
        t.append(f'La primera versión no pasó la comprobación; la IA la corrigió {reintentos} {"vez" if reintentos == 1 else "veces"}.')
    t += informe_md(inf_es, 'español') + informe_md(inf_en, 'inglés')
    t += ['', '## Qué revisar', '',
          '- [ ] Cada opinión sale de mis notas: no hay nada que yo no haya pensado.',
          '- [ ] Lo que se cuenta de cada lectura es correcto.',
          '- [ ] Las citas literales son exactas, de menos de 15 palabras y como mucho una por fuente.',
          '- [ ] Los enlaces funcionan.']
    sin_notas = [l.titulo for l in lecturas if not l.notas and not l.comentarios]
    if sin_notas:
        t.append('- [ ] Estas lecturas no tienen notas mías, así que el texto solo debería resumirlas: '
                 + '; '.join(f'«{x}»' for x in sin_notas) + '.')
    sin_enlace = [l.titulo for l in lecturas if not l.url]
    if sin_enlace:
        t.append('- [ ] Añadir a mano el enlace de: ' + '; '.join(f'«{x}»' for x in sin_enlace) + '.')
    t.append(f'- [ ] La serie es la adecuada{" (la IA propuso una que no existe y he puesto la primera)" if serie_dudosa else ""}.')
    t += ['- [ ] La traducción al inglés dice lo mismo que el español.',
          '- [ ] Título y resumen, en los dos idiomas.',
          '- [ ] **Para publicar: cambiar `borrador: true` por `borrador: false` en los dos archivos**, '
          'marcar el PR como listo (*Ready for review*) y fusionarlo.', '',
          'Si no quiero publicarla, basta con cerrar el PR.']
    return '\n'.join(t) + '\n'


def main() -> None:
    # La consola de Windows no siempre usa UTF-8.
    for flujo in (sys.stdout, sys.stderr):
        flujo.reconfigure(encoding='utf-8')
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('--prueba', action='store_true', help='solo lee las fuentes; no llama a la IA ni escribe archivos')
    a.add_argument('--modelos', action='store_true', help='lista los modelos disponibles')
    a.add_argument('--programado', action='store_true', help='solo sigue si en Madrid es la hora de config.yaml')
    a.add_argument('--dias', type=int, help='días hacia atrás (por defecto, los de config.yaml)')
    a.add_argument('--forzar', action='store_true', help='sobrescribe una entrada de esa semana')
    a.add_argument('--pr', default=os.path.join(os.environ.get('RUNNER_TEMP', '.'), 'pr-entrada.md'),
                   help='dónde guardar la descripción del pull request')
    args = a.parse_args()

    cfg = yaml.safe_load((CONFIG / 'config.yaml').read_text(encoding='utf8'))
    ent, fue = cfg['entrada'], cfg['fuentes']

    if args.modelos:
        print('\n'.join(IA(cfg['ia']).modelos()))
        return

    ahora = datetime.now(ZoneInfo(ent['zona_horaria']))
    # GitHub programa en hora UTC: el workflow corre a las dos horas posibles y aquí se descarta la que no toca.
    if args.programado and ahora.hour != ent['hora']:
        termina(f'En Madrid son las {ahora:%H:%M}; la entrada se genera a las {ent["hora"]}:00.')

    desde = ahora - timedelta(days=args.dias or fue['dias'])
    usuario, clave = (os.environ.get('ZOTERO_USER_ID') or '').strip(), (os.environ.get('ZOTERO_API_KEY') or '').strip()
    if not usuario or not clave:
        raise SystemExit('Faltan ZOTERO_USER_ID y ZOTERO_API_KEY.')
    lecturas = Zotero(usuario, clave).lecturas(fue['zotero_coleccion'], desde)
    if not lecturas:
        termina(f'No hay lecturas nuevas en la colección «{fue["zotero_coleccion"]}» desde el {desde:%d/%m/%Y}. No se genera nada.')

    try:
        posts = substack(fue['substack_rss'], desde)
    except Exception as e:  # el blog sale igual sin Substack
        print(f'Aviso: no he podido leer Substack ({e}).')
        posts = []

    texto = material(lecturas, posts, fue['max_caracteres'])
    print(f'{len(lecturas)} lecturas y {len(posts)} textos de Substack desde el {desde:%d/%m/%Y}.')
    for l in lecturas:
        print(f'  {l.id} {l.titulo[:70]}: {len(l.notas)} notas, {len(l.comentarios)} comentarios, {len(l.subrayados)} subrayados')
    if args.prueba:
        print(f'\nMaterial para la IA ({len(texto)} caracteres):\n\n{texto}')
        return

    iso = ahora.isocalendar()
    nombre = f'{iso.year}-semana-{iso.week:02d}.md'
    carpeta = RAIZ / ent['carpeta']
    rutas = {'es': carpeta / 'es' / nombre, 'en': carpeta / 'en' / nombre}
    for r in rutas.values():
        if not libre(r, args.forzar):
            raise SystemExit(f'Ya existe {r.relative_to(RAIZ)}. Usa --forzar para sobrescribirla.')

    ia = IA(cfg['ia'])
    c = cfg['copia']
    sistema = (CONFIG / 'instrucciones-entrada.md').read_text(encoding='utf8').format(
        palabras_min=ent['palabras_min'], palabras_max=ent['palabras_max'], palabras_cita=c['palabras_cita'],
        palabras_seguidas=c['palabras_seguidas'], series=', '.join(ent['series']),
        guia=(CONFIG / 'guia-estilo.md').read_text(encoding='utf8'))
    fuentes = fuentes_para_copia(lecturas, posts)

    es, inf_es, reintentos = redacta(ia, [
        {'role': 'system', 'content': sistema},
        {'role': 'user', 'content': f'Semana {iso.week} de {iso.year}, domingo {ahora:%d/%m/%Y}.\n\n{texto}'},
    ], fuentes, cfg, True, ('titulo', 'resumen', 'cuerpo'))

    serie_dudosa = es.get('serie') not in ent['series']
    if serie_dudosa:
        es['serie'] = ent['series'][0]
    ids = {l.id for l in lecturas}
    citadas = {x for x in es.get('lecturas', []) if x in ids} or ids

    en, inf_en, _ = redacta(ia, [
        {'role': 'system', 'content': (CONFIG / 'instrucciones-traduccion.md').read_text(encoding='utf8').format()},
        {'role': 'user', 'content': json.dumps({k: es[k] for k in ('titulo', 'resumen', 'cuerpo')}, ensure_ascii=False)},
    ], fuentes, cfg, False, ('titulo', 'resumen', 'cuerpo'))

    comun = {'fecha': f'{ahora:%Y-%m-%d}', 'semana': iso.week, 'serie': es['serie'],
             'fuentes': [{'titulo': l.titulo, 'url': l.url} for l in lecturas if l.id in citadas and l.url]}
    es.update(comun)
    for idioma, d in (('es', es), ('en', {**en, **comun})):
        rutas[idioma].parent.mkdir(parents=True, exist_ok=True)
        rutas[idioma].write_text(frontmatter(d) + '\n' + d['cuerpo'], encoding='utf8', newline='\n')
        print(f'Escrita {rutas[idioma].relative_to(RAIZ)}')

    archivos = [str(r.relative_to(RAIZ)).replace('\\', '/') for r in rutas.values()]
    Path(args.pr).write_text(cuerpo_pr(es, en, inf_es, inf_en, reintentos, lecturas, posts, citadas, archivos,
                                       serie_dudosa, cfg), encoding='utf8')
    titulo = re.sub(r'\s+', ' ', es['titulo'])
    aviso = ' [revisar copia]' if inf_es.falla or inf_en.coincidencias else ''
    salida(creada='true', rama=f'blog/{iso.year}-semana-{iso.week:02d}',
           titulo=f'Blog, semana {iso.week}: {titulo}{aviso}', pr=args.pr)
    print(f'Descripción del PR en {args.pr}')


if __name__ == '__main__':
    main()
