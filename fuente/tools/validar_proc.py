# -*- coding: utf-8 -*-
"""Valida un archivo de módulo nuevo: python3 tools/validar_proc.py content/proc/p_M30.py
Revisa formato, calidad mínima y referencias. Sale con código 1 si hay errores."""
import sys, os, re, importlib.util
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'content'))
import base, lib_sus_A, lib_sus_B, lib_sus_C, lib_sus_D, lib_sus_E
path = sys.argv[1]
spec = importlib.util.spec_from_file_location('mod_x', path); M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
P = M.PACK; mod = P['mod']; qs = P['qs']; cards = P['cards']; EX = M.EX; LIB = getattr(M, 'LIB', []); ENS = getattr(M, 'ENSAYOS', [])
mid = mod['id']; err = []; warn = []
LIBIDS = {l['id'] for m in (base, lib_sus_A, lib_sus_B, lib_sus_C, lib_sus_D, lib_sus_E) for l in m.LIB} | {l['id'] for l in LIB}
ids = [q['id'] for q in qs]
for k, v in Counter(ids).items():
    if v > 1: err.append('id duplicado ' + k)
for i, q in enumerate(qs, 1):
    if q['id'] != f'{mid}q{i:02d}': err.append(f"id fuera de secuencia: {q['id']} (se esperaba {mid}q{i:02d})")
    if len(q['c']) < 300: err.append(f"{q['id']}: caso corto ({len(q['c'])} < 300)")
    if len(q['p']) < 100: err.append(f"{q['id']}: enunciado corto ({len(q['p'])} < 100)")
    if q['p'].rstrip().endswith(('…', '...')): err.append(f"{q['id']}: el enunciado no lleva puntos suspensivos")
    L = [len(o['t']) for o in q['o']]
    if max(L) / max(1, min(L)) > 1.35: err.append(f"{q['id']}: opciones desparejas (máx/mín = {max(L)/min(L):.2f} > 1,35)")
    for o in q['o']:
        if o['t'][:1].isupper() and not re.match(r'^(Ley|Decreto|Procuraduría|Fiscalía|Corte|Consejo|Tribunal|ICBF|ANLA|ANM|ANT|CAR|JEP|Unidad|Defensoría|Contraloría|Registraduría|Comisaría|Ministerio|Agencia|Instituto|Sala|Juzgado|Congreso|Estado|Nación|Convención|Protocolo|Pacto|OIT|CPACA|CGP|SPA|SRPA|PARD)', o['t']): err.append(f"{q['id']}: opción con mayúscula inicial: {o['t'][:40]}")
        if not o['fb']: err.append(f"{q['id']}: opción sin explicación")
    ex = EX.get(q['id'], '')
    if len(ex) < 400: err.append(f"{q['id']}: explicación ampliada (EX) ausente o < 400 caracteres")
    for part in ('**La regla.**', '**Interpretación.**', '**En este caso.**', '**Las trampas.**'):
        if part not in ex: err.append(f"{q['id']}: a la explicación le falta {part}")
    if q.get('lib') and q['lib'] not in LIBIDS: err.append(f"{q['id']}: lib inexistente {q['lib']}")
    if not q.get('r'): err.append(f"{q['id']}: falta «Para recordarlo» (r)")
for k in EX:
    if k not in ids: err.append('EX con id sin caso: ' + k)
for l in mod['micro']:
    for f in l['fuentes']:
        if f not in LIBIDS: err.append(f"lección {l['id']}: fuente inexistente {f}")
    if not l['md'] or len(l['md']) < 900: warn.append(f"lección {l['id']} corta ({len(l['md'])})")
d = Counter(q['d'] for q in qs)
longest = sum(1 for q in qs if len(q['o'][0]['t']) == max(len(o['t']) for o in q['o']))
caps = [q['c'][:60] for q in qs]
nv = sum(not q['v'] for q in qs)
if len(qs) < 28: err.append(f'solo {len(qs)} casos (meta 28)')
if d[3] < 0.8 * len(qs): err.append(f'dificultad 3 = {d[3]} de {len(qs)} (meta ≥ 80 %)')
if longest > 0.25 * len(qs): err.append(f'la correcta es la más larga en {longest}/{len(qs)} (meta ≤ 22 %)')
if len(mod['micro']) < 4: err.append('menos de 4 lecciones')
if len(cards) < 10: err.append('menos de 10 fichas')
if not ENS: err.append('falta la lectura (ENSAYOS)')
for e in ENS:
    if len(e['md']) < 3000: warn.append(f"lectura {e['id']} corta ({len(e['md'])})")
print(f"{mid}: {len(qs)} casos · dif {dict(sorted(d.items()))} · correcta más larga {longest} ({100*longest//max(1,len(qs))} %) · v=False {nv} · lecciones {len(mod['micro'])} · fichas {len(cards)} · normas nuevas {len(LIB)} · lecturas {len(ENS)}")
for w in warn: print('aviso:', w)
if err:
    print('\n'.join('ERROR: ' + e for e in err)); sys.exit(1)
print('OK')
