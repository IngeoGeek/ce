# -*- coding: utf-8 -*-
"""Construye dist/: index.html autocontenido + sw.js + manifest + íconos (app de estudio PGN · Procurador Judicial I 3PJ-EG, Convocatoria 95-2026)."""
import json, base64, os, re, sys, shutil, hashlib, math
from collections import Counter
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, 'content'))
import base, m_f1, m_f2a, m_f2b, m_f3, m_f4, ensayos
import m_sus_A, m_sus_B, m_sus_C, m_sus_D, m_sus_E
import ex_sus_A, ex_sus_B, ex_sus_C, ex_sus_D, ex_sus_E
import lib_sus_A, lib_sus_B, lib_sus_C, lib_sus_D, lib_sus_E
import ens_sus_A, ens_sus_B, ens_sus_C, ens_sus_D, ens_sus_E
import proc

# ---- Contenido reutilizado de la app del Sustanciador (yap): solo sus casos de tercer nivel ----
# Se quitan los módulos que no corresponden al Procurador Judicial I (inventarios, control de términos del sustanciador,
# sustanciación de conceptos, notificaciones del despacho, bases de datos y competencias de otros perfiles).
DROP = {'M11', 'M12', 'M14', 'M22', 'M23', 'M25', 'M26'}
packs = [p for p in m_f1.MODS + m_f2a.MODS + m_f2b.MODS + m_f3.MODS + m_f4.MODS if p['mod']['id'] not in DROP]
packs += [p for p in m_sus_A.MODS + m_sus_B.MODS + m_sus_C.MODS + m_sus_D.MODS + m_sus_E.MODS if p['mod']['id'] not in DROP]
REUSED = {p['mod']['id'] for p in packs}
NOTA_R = ' · Casos de tercer nivel tomados del banco común de la PGN; algunos se plantean desde otro cargo del despacho, pero la regla es la misma para el procurador.'
# (número, funciones de la OPEC 95, base, tipo)
REMAP = {
 'M01': ('1', [1, 2], 'Conocimiento esencial común: estructura y funciones de la PGN · Propósito y función 1', 'oficial'),
 'M02': ('2', [1, 19], 'Conocimiento esencial común: estructura y funciones de la PGN', 'oficial'),
 'M03': ('3', [17, 19], 'Conocimiento esencial común: gestión pública, función pública y administrativa y estructura del Estado', 'oficial'),
 'M18': ('4', [2, 3, 4], 'Conocimiento esencial específico: derecho Constitucional', 'oficial'),
 'M15': ('5', [1, 3, 6], 'Conocimientos: derecho Constitucional y Público; estructura del Estado', 'oficial'),
 'M16': ('12', [2, 10, 14], 'Conocimiento esencial específico: procedimientos administrativos de las autoridades (CPACA, primera parte) · Funciones 2, 10 y 14', 'oficial'),
 'M21': ('13', [2, 3], 'Conocimiento esencial específico: derecho Administrativo; procedimientos judiciales (CPACA, segunda parte)', 'oficial'),
 'M19': ('16', [7], 'Conocimiento esencial específico: Estatuto de Conciliación (Ley 2220 de 2022) · Función 7', 'oficial'),
 'M20': ('17', [7, 2], 'Conocimiento esencial específico: Estatuto de Conciliación · Funciones 7 y 2', 'oficial'),
 'M04': ('31', [1, 13], 'Conocimiento esencial específico: derecho Disciplinario · Funciones 1 y 13', 'oficial'),
 'M24': ('32', [1, 13], 'Conocimiento esencial específico: derecho Disciplinario (Ley 1952 de 2019) · Funciones 1 y 13', 'oficial'),
 'M07': ('34', [14, 19], 'Conocimiento esencial común: atención al usuario · Función 14 (derechos de petición)', 'oficial'),
 'M17': ('35', [19], 'Conocimiento esencial común: atención al usuario · Función 19', 'oficial'),
 'M08': ('36', [14, 19], 'Conocimientos comunes: atención al usuario y gestión documental · Funciones 14 y 19', 'oficial'),
 'M05': ('37', [19, 18], 'Conocimiento esencial común: gestión documental · Función 19', 'oficial'),
 'M06': ('38', [19, 18], 'Conocimiento esencial común: gestión documental · Funciones 18 y 19', 'oficial'),
 'M09': ('39', [14, 19], 'Conocimiento esencial común: elaboración de documentos de oficina', 'oficial'),
 'M10': ('40', [18, 19], 'Conocimiento esencial común: herramientas ofimáticas', 'oficial'),
 'M13': ('41', [17, 18], 'Conocimiento esencial común: sistemas de gestión', 'oficial'),
}
assert set(REMAP) == REUSED, REUSED ^ set(REMAP)
for p in packs:
    m = p['mod']
    m['n'], f, m['base'], m['tipo'] = REMAP[m['id']]
    m['base'] += NOTA_R
    m['fun'] = {'95': f}
    m['comp'] = []
qs = [q for p in packs for q in p['qs']]
import glob, importlib
BANCO_EX = {}
for f in sorted(glob.glob(os.path.join(ROOT, 'content', 'banco', 'x_M*.py'))):
    if os.path.basename(f)[2:5] in DROP: continue
    mod_ = importlib.import_module('banco.' + os.path.basename(f)[:-3])
    for q in mod_.QS:
        q['m'] = q['id'][:3]
        qs.append(q)
    BANCO_EX.update(mod_.EX)
from balance import B
import ex_f1, ex_f2a, ex_f2b, ex_f3, ex_f4
EX = {**ex_f1.EX, **ex_f2a.EX, **ex_f2b.EX, **ex_f3.EX, **ex_f4.EX, **BANCO_EX, **ex_sus_A.EX, **ex_sus_B.EX, **ex_sus_C.EX, **ex_sus_D.EX, **ex_sus_E.EX}
EX = {k: v for k, v in EX.items() if k[:3] not in DROP}
B = {k: v for k, v in B.items() if k[:3] not in DROP}
for q in qs: q['ex'] = EX.get(q['id'], '').strip()
assert not set(EX) - {q['id'] for q in qs}, set(EX) - {q['id'] for q in qs}
for q in qs:
    for i, t in B.get(q['id'], {}).items(): q['o'][i]['t'] = t
assert not set(B) - {q['id'] for q in qs}, set(B) - {q['id'] for q in qs}
from dif3 import SUBE as _SUBE3
_SUBE3 = {k: v for k, v in _SUBE3.items() if k[:3] not in DROP}
assert not set(_SUBE3) - {q['id'] for q in qs}, set(_SUBE3) - {q['id'] for q in qs}
for q in qs:
    if q['id'] in _SUBE3: q['d'] = 3
N_REUSED_ALL = len(qs)
qs = [q for q in qs if q['d'] == 3 and q.get('est') == 'mm']   # del banco común solo pasan los casos de tercer nivel
N_REUSED = len(qs)
cards = [c for p in packs for c in p['cards']]
# biblioteca: base + normas de los módulos del sustanciador
LIB = list(base.LIB)
_byid = {l['id']: l for l in LIB}
def _merge(l):
    if l['id'] in _byid:
        have = {a['a'] for a in _byid[l['id']]['arts']}
        _byid[l['id']]['arts'] += [a for a in l['arts'] if a['a'] not in have]
        if l.get('url') and l['url'] != _byid[l['id']]['url'] and l['url'] not in _byid[l['id']]['nota']:
            _byid[l['id']]['nota'] = (_byid[l['id']]['nota'] + ' También leída en: ' + l['url']).strip()
        if not l.get('v', True): _byid[l['id']]['v'] = False
    else:
        LIB.append(l); _byid[l['id']] = l
for _m in (lib_sus_A, lib_sus_B, lib_sus_C, lib_sus_D, lib_sus_E):
    for l in _m.LIB: _merge(l)
DROP_ENS = {'E00', 'S22', 'S23', 'S25', 'S26'}   # método del sustanciador (reemplazado por P00) y lecturas de módulos que salen
ENSAYOS = [e for e in ensayos.ENSAYOS + ens_sus_A.ENSAYOS + ens_sus_B.ENSAYOS + ens_sus_C.ENSAYOS + ens_sus_D.ENSAYOS + ens_sus_E.ENSAYOS if e['id'] not in DROP_ENS]
for e in ENSAYOS: e['mods'] = [x for x in e['mods'] if x not in DROP]

# ---- Módulos nuevos del Procurador Judicial I: content/proc/p_Mnn.py ----
TIPO_OF = {'M35', 'M37', 'M38', 'M39', 'M40', 'M43', 'M46'}   # el tema aparece literal en los conocimientos esenciales específicos
for f in sorted(glob.glob(os.path.join(ROOT, 'content', 'proc', 'p_M*.py'))):
    P = importlib.import_module('proc.' + os.path.basename(f)[:-3])
    pk = P.PACK; m = pk['mod']
    if m['id'] in TIPO_OF: m['tipo'] = 'oficial'
    packs.append(pk)
    for q in pk['qs']:
        q['m'] = m['id']; q['ex'] = P.EX.get(q['id'], '').strip()
        qs.append(q)
    assert not set(P.EX) - {q['id'] for q in pk['qs']}, (m['id'], set(P.EX) - {q['id'] for q in pk['qs']})
    cards += pk['cards']
    for l in getattr(P, 'LIB', []): _merge(l)
    ENSAYOS += getattr(P, 'ENSAYOS', [])
LIBIDS = {l['id'] for l in LIB}
_NUM = {mid: str(i + 1) for i, mid in enumerate(base.ORDEN)}
for p in packs: p['mod']['n'] = _NUM[p['mod']['id']]
mods = sorted([p['mod'] for p in packs], key=lambda m: int(m['n']))
PESO = {'M30': 4, 'M31': 4, 'M33': 4, 'M35': 4, 'M36': 4, 'M45': 4, 'M41': 4, 'M19': 3, 'M20': 3, 'M21': 3, 'M16': 3, 'M18': 3,
        'M05': 2, 'M06': 2, 'M08': 2, 'M09': 2, 'M10': 2, 'M13': 2, 'M17': 2, 'M03': 2, 'M52': 2}
for m in mods: m['peso'] = PESO.get(m['id'], m['peso'])
# grupo de cada lectura: el del bloque de su primer módulo
_G = {mid: g for g, _, ms in ensayos.GRUPOS for mid in ms}
for e in ENSAYOS:
    if e['g'] != 'metodo': e['g'] = _G.get(e['mods'][0], 'b1') if e['mods'] else 'b1'
ENSAYOS.sort(key=lambda e: (e['g'] != 'metodo', [g for g, _, _ in ensayos.GRUPOS].index(e['g']), int(_NUM.get((e['mods'] or ['M01'])[0], 0))))

# audioclase de repaso por módulo (voz del teléfono): «Para recordarlo» y trampas de cada lección
for m in mods:
    parts = [f"Repaso rápido del módulo {m['n']}: {m['t']}."]
    for l in m['micro']:
        parts.append(l['t'] + '.')
        if l['rec']: parts.append('Para recordarlo: ' + l['rec'])
        if l['trampa']: parts.append('Trampa típica: ' + l['trampa'])
    m['audio'] = {'t': f"Repaso rápido · {m['t']}", 'txt': '\n'.join(parts)}

# ---- validación ----
err = []
# La app ya antepone «Correcta.»: se quita un «Correcto.»/«Correcta.» repetido al inicio de la razón.
for q in qs:
    for o in q['o']:
        if o['ok'] and o.get('fb'):
            f = re.sub(r'^\s*Correct[ao][.:,]?\s*', '', o['fb'])
            o['fb'] = (f[:1].upper() + f[1:]) if f.strip() else (q.get('n') or o['fb'])
ids = Counter(q['id'] for q in qs)
err += [f'id duplicado {k}' for k, v in ids.items() if v > 1]
cids = Counter(c['id'] for c in cards)
err += [f'ficha duplicada {k}' for k, v in cids.items() if v > 1]
MIDS = {m['id'] for m in mods}
for q in qs:
    if len(q['o']) != 4: err.append('opciones != 4 en ' + q['id'])
    if sum(o['ok'] for o in q['o']) != 1: err.append('correctas != 1 en ' + q['id'])
    if any(not o['fb'] for o in q['o']): err.append('opción sin explicación en ' + q['id'])
    if len(q.get('ex', '')) < 400: err.append('explicación ampliada corta o ausente en ' + q['id'])
    if q['m'] not in MIDS: err.append('módulo inexistente ' + q['id'])
    if q.get('lib') and q['lib'] not in LIBIDS: err.append('lib inexistente ' + q['id'] + ' ' + q['lib'])
    if q['p'].endswith('…') or q['p'].endswith('...'): err.append('enunciado con puntos suspensivos ' + q['id'])
    for o in q['o']:
        if o['t'][:1].isupper() and not re.match(r'^(CCO|CC|BUSCARV|DIA|SUMA|CONTAR|CONCATENAR|PROMEDIO|MIPG|SIRI|=|División|Oficina|Procuraduría|Secretaría|Sala|Fiscalía|Contraloría|Registraduría|Defensoría|Excel|Word|Outlook|Ctrl|F4|SI\(|BUSCARX|Ley|Decreto|Inicio|Insertar|Archivo|Datos|Vista|Revisar|Referencias|Formato|Para|Windows|Alt|Corte|Consejo|Tribunal|ICBF|ANLA|ANM|ANT|CAR|JEP|Unidad|Comisaría|Ministerio|Agencia|Instituto|Juzgado|Congreso|Estado|Nación|Convención|Protocolo|Pacto|OIT|CPACA|CGP|SPA|SRPA|PARD)', o['t']): err.append(f"opción con mayúscula inicial {q['id']}: {o['t'][:30]}")
for m in mods:
    for l in m['micro']:
        for f in l['fuentes']:
            if f not in LIBIDS: err.append('fuente inexistente ' + l['id'] + ' ' + f)
for mid in base.ORDEN:
    if mid not in MIDS: err.append('orden con módulo inexistente ' + mid)
for e in ENSAYOS:
    for mid in e['mods']:
        if mid not in MIDS: err.append('ensayo con módulo inexistente ' + e['id'])
if err:
    print('\n'.join(err)); sys.exit(1)

longest = [q['id'] for q in qs if len(q['o'][0]['t']) == max(len(o['t']) for o in q['o'])]
shortest = [q['id'] for q in qs if len(q['o'][0]['t']) == min(len(o['t']) for o in q['o'])]
print(f'módulos {len(mods)} · lecciones {sum(len(m["micro"]) for m in mods)} · casos {len(qs)} · fichas {len(cards)} · normas {len(LIB)} · lecturas {len(ENSAYOS)}')
print(f'correcta más larga en {len(longest)}/{len(qs)} ({100*len(longest)//len(qs)} %) · más corta en {len(shortest)}')
print('por módulo:', dict(Counter(q['m'] for q in qs)))
print('explicación ampliada: promedio', sum(len(q['ex'].split()) for q in qs)//len(qs), 'palabras · mínima', min(len(q['ex'].split()) for q in qs))
print('banco común: %d casos, pasan %d de tercer nivel' % (N_REUSED_ALL, N_REUSED)); dd = Counter(q['d'] for q in qs); print('dificultad:', dict(sorted(dd.items())), '· tercer nivel %d %%' % (100*dd[3]//len(qs)))
print('comportamentales:', sum(q['k'] == 'comp' for q in qs), '· sin norma verificada (v=False):', sum(not q['v'] for q in qs))
if '--largas' in sys.argv: print('largas:', longest)

PLAN = open(os.path.join(ROOT, 'content', 'plan.md'), encoding='utf-8').read()
_lnorm = {l['id']: l['norma'] for l in LIB}
def _ruta():
    out = []
    for g, gt, ms in ensayos.GRUPOS:
        if not ms: continue
        out.append(f'### {gt}\n')
        for mid in ms:
            m = MMAP_[mid]; mq = [q for q in qs if q['m'] == mid]; n3 = sum(q['d'] == 3 for q in mq)
            nc = sum(c['m'] == mid for c in cards)
            fu = []
            for l in m['micro']:
                for f in l['fuentes']:
                    nm = _lnorm.get(f)
                    if nm and nm not in fu: fu.append(nm)
            out.append(f"**{m['n']}. {m['t']}** · {len(m['micro'])} lecciones · {len(mq)} casos, {n3} de tercer nivel · {nc} fichas")
            out.append(f"- Qué cubre: {m['s'].rstrip('.')}.")
            if fu: out.append('- Normas base: ' + '; '.join(fu[:4]) + '.')
            out.append('')
    return '\n'.join(out)
MMAP_ = {m['id']: m for m in mods}
_d3 = sum(q['d'] == 3 for q in qs)
PEND = open(os.path.join(ROOT, 'content', 'pendientes.md'), encoding='utf-8').read().strip()
for k, v in {'@@NMODS@@': len(mods), '@@NQS@@': len(qs), '@@ND3@@': _d3, '@@PD3@@': 100 * _d3 // len(qs), '@@NCARDS@@': len(cards), '@@NENS@@': len(ENSAYOS), '@@RUTA@@': _ruta(), '@@PENDIENTES@@': PEND}.items():
    PLAN = PLAN.replace(k, str(v))
assert '@@' not in PLAN
open(os.path.join(ROOT, 'PLAN_generado.md'), 'w', encoding='utf-8').write(PLAN)
PLAN_APP = re.sub(r'^# ', '## ', PLAN, count=1)
DATA = {'pyr': [], 'ejes': [], 'notas': [], 'gnotas': [], 'ensayos': ENSAYOS, 'grupos': ensayos.GRUPOS, 'podcasts': [],
        'meta': base.META, 'lib': LIB, 'mods': mods, 'qs': qs, 'cards': cards, 'terminos': base.TERMINOS,
        'orden': {'ambas': base.ORDEN}, 'plan': PLAN_APP}
data_js = json.dumps(DATA, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
data_js = re.sub(r'(\d) (%|SMMLV|horas)', '\\1\u00a0\\2', data_js)

# ---- ensamblar ----
src = os.path.join(ROOT, 'src'); dist = os.path.join(ROOT, 'dist')
shutil.rmtree(dist, ignore_errors=True); os.makedirs(os.path.join(dist, 'icons')); os.makedirs(os.path.join(dist, 'descargas'))
fs = os.path.join(ROOT, 'fonts')
def b64(p): return 'data:font/woff2;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
css = open(os.path.join(src, 'styles.css'), encoding='utf-8').read()
css = css.replace('__FONT_BALOO__', b64(f'{fs}/baloo-2-latin-800-normal.woff2'))
for w in ('400', '700', '800'): css = css.replace(f'__FONT_N{w}__', b64(f'{fs}/nunito-latin-{w}-normal.woff2'))
js = open(os.path.join(src, 'app.js'), encoding='utf-8').read()
html = open(os.path.join(src, 'index.html'), encoding='utf-8').read()
html = html.replace('__CSS__', css).replace('/*@@DATA@@*/null', data_js).replace('__JS__', js)
open(os.path.join(dist, 'index.html'), 'w', encoding='utf-8').write(html)
shutil.copy(os.path.join(dist, 'index.html'), os.path.join(dist, 'descargas', 'estudio-pgn-procurador-judicial-un-solo-archivo.html'))
ver = hashlib.sha1(html.encode()).hexdigest()[:10]
open(os.path.join(dist, 'sw.js'), 'w').write(open(os.path.join(src, 'sw.js')).read().replace('__VERSION__', ver))
manifest = {'name': 'Estudio PGN · Procurador Judicial I', 'short_name': 'Procurador J. I', 'description': 'Preparación del concurso de la Procuraduría General de la Nación, Procurador Judicial I 3PJ-EG, convocatoria 95-2026, con casos de tercer nivel y sin internet.',
            'start_url': './index.html#inicio', 'scope': './', 'display': 'standalone', 'orientation': 'portrait', 'background_color': '#EEF3F8', 'theme_color': '#063853', 'lang': 'es-CO',
            'icons': [{'src': 'icons/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'icons/icon-512.png', 'sizes': '512x512', 'type': 'image/png'},
                      {'src': 'icons/maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}]}
json.dump(manifest, open(os.path.join(dist, 'manifest.webmanifest'), 'w'), ensure_ascii=False, indent=1)

# íconos: carpeta de archivo con visto bueno, en los colores de la entidad
from PIL import Image, ImageDraw
def icon(size, mask=False):
    S = 4 * size; im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if mask: d.rectangle([0, 0, S, S], fill='#3D2B6B')
    else: d.rounded_rectangle([0, 0, S - 1, S - 1], radius=S // 5, fill='#3D2B6B')
    sc = 0.56 if mask else 0.66; w = S * sc; h = w * 0.78; x0 = (S - w) / 2; y0 = (S - h) / 2 + S * 0.02; ink = S // 36
    d.rounded_rectangle([x0, y0, x0 + w * 0.42, y0 + h * 0.22], radius=S // 60, fill='#FFE601')
    d.rounded_rectangle([x0, y0 + h * 0.12, x0 + w, y0 + h], radius=S // 40, fill='#FFE601')
    cx, cy, r = x0 + w * 0.5, y0 + h * 0.58, h * 0.26
    d.line([(cx - r * 0.9, cy), (cx - r * 0.2, cy + r * 0.7), (cx + r * 1.0, cy - r * 0.6)], fill='#3D2B6B', width=ink * 3, joint='curve')
    return im.resize((size, size), Image.LANCZOS)
icon(192).save(os.path.join(dist, 'icons/icon-192.png')); icon(512).save(os.path.join(dist, 'icons/icon-512.png')); icon(512, True).save(os.path.join(dist, 'icons/maskable-512.png'))
open(os.path.join(dist, '.nojekyll'), 'w').write('')
print('dist listo:', round(os.path.getsize(os.path.join(dist, 'index.html')) / 1024), 'KB · versión', ver)
