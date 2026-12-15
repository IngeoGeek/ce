# -*- coding: utf-8 -*-
"""Valida un paquete de módulos nuevos: python3 tools/validar_sus.py <letra>  (lee content/m_sus_<letra>.py, ex_sus_<letra>.py, lib_sus_<letra>.py)."""
import sys, os, re, importlib
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'content'))
x = sys.argv[1]
import base
m = importlib.import_module('m_sus_' + x)
ex = importlib.import_module('ex_sus_' + x).EX
try: lib = importlib.import_module('lib_sus_' + x).LIB
except ModuleNotFoundError: lib = []
LIBIDS = {l['id'] for l in base.LIB} | {l['id'] for l in lib}
OKUP = r'^(CCO|CC|BUSCARV|BUSCARX|SI\(|SUMA|CONTAR|PROMEDIO|MIPG|SIRI|SIM|SQL|=|División|Oficina|Procuraduría|Procurador|Secretaría|Sala|Fiscalía|Contraloría|Registraduría|Defensoría|Consejo|Corte|Tribunal|Congreso|Senado|Presidente|Gobierno|Excel|Word|Access|Outlook|Ctrl|Alt|F4|Ley|Decreto|Constitución|Inicio|Insertar|Archivo|Datos|Vista|Revisar|Referencias|Formato|Windows|Estado|Comité|Agencia|Nación|ANDJE|CPACA|CGP|Código|Ministerio|Juzgado)'
err, warn = [], []
qs = [q for p in m.MODS for q in p['qs']]; mods = [p['mod'] for p in m.MODS]; cards = [c for p in m.MODS for c in p['cards']]
for k, v in Counter(q['id'] for q in qs).items():
    if v > 1: err.append('id duplicado ' + k)
for q in qs:
    i = q['id']
    if not i.startswith(q['m']): err.append(f'{i}: el id no empieza por su módulo {q["m"]}')
    if len(q['o']) != 4 or sum(o['ok'] for o in q['o']) != 1: err.append(f'{i}: 4 opciones y una correcta')
    if any(not o['fb'] for o in q['o']): err.append(f'{i}: opción sin explicación')
    e = ex.get(i, '')
    if len(e) < 400: err.append(f'{i}: ex corta ({len(e)})')
    for parte in ('**La regla.**', '**Interpretación.**', '**En este caso.**', '**Las trampas.**'):
        if parte not in e: err.append(f'{i}: ex sin {parte}')
    if len(q['c']) < 300: err.append(f'{i}: caso corto ({len(q["c"])} < 300)')
    if len(q['p']) < 60: err.append(f'{i}: enunciado corto ({len(q["p"])})')
    elif len(q['p']) < 100: warn.append(f'{i}: enunciado de {len(q["p"])} caracteres (meta ≥ 100)')
    if q['p'].rstrip().endswith(('…', '...', '.', '?', ':')): err.append(f'{i}: el enunciado debe quedar abierto, sin «…» ni punto final')
    L = [len(o['t']) for o in q['o']]
    if max(L) / min(L) > 1.35: err.append(f'{i}: razón de longitudes {max(L)/min(L):.2f} > 1,35 ({L})')
    for o in q['o']:
        if o['t'][:1].isupper() and not re.match(OKUP, o['t']): err.append(f'{i}: opción con mayúscula «{o["t"][:25]}»')
        if o['t'].rstrip().endswith('.'): err.append(f'{i}: opción con punto final')
    if q.get('lib') and q['lib'] not in LIBIDS: err.append(f'{i}: lib inexistente {q["lib"]}')
    if not q.get('n'): err.append(f'{i}: sin norma (n)')
for i in set(ex) - {q['id'] for q in qs}: err.append(f'EX sin pregunta: {i}')
for md in mods:
    for l in md['micro']:
        for f in l['fuentes']:
            if f not in LIBIDS: err.append(f'{l["id"]}: fuente inexistente {f}')
        if not l['rec']: err.append(f'{l["id"]}: sin «Para recordarlo» (rec)')
    if any(not 1 <= n <= 16 for n in md['fun']['234']): err.append(f'{md["id"]}: funciones fuera de 1..16')
longest = sum(len(q['o'][0]['t']) == max(len(o['t']) for o in q['o']) for q in qs)
print('\n'.join('ERROR ' + e for e in err) or 'sin errores')
print('\n'.join('aviso ' + w for w in warn[:15]))
for md in mods:
    mq = [q for q in qs if q['m'] == md['id']]
    print(f"{md['id']} · {md['t']}: {len(md['micro'])} lecciones, {len(mq)} casos (d3 {sum(q['d']==3 for q in mq)}, d1 {sum(q['d']==1 for q in mq)}), {sum(c['m']==md['id'] for c in cards)} fichas, v=False {sum(not q['v'] for q in mq)}")
print(f'correcta más larga: {longest}/{len(qs)} ({100*longest//max(1,len(qs))} %) · meta < 25 %')
sys.exit(1 if err else 0)
