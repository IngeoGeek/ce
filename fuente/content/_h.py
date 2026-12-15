# -*- coding: utf-8 -*-
"""Constructores compactos del contenido (app de estudio PGN · Procurador Judicial I 3PJ-EG, Convocatoria 95-2026)."""
T_ = ['T']

def C(f, r, ref=''):
    return {'f': f, 'r': r, 'ref': ref}

def L(id, t, md, rec='', trampa='', fuentes=(), v=True, tipo=''):
    return {'id': id, 't': t, 'md': md.strip(), 'rec': rec, 'trampa': trampa, 'fuentes': list(fuentes), 'v': v, 'tipo': tipo}

def T(t, *c):
    k = t.startswith('!')
    t = t.lstrip('!')
    node = {'t': t}
    if k: node['k'] = 1
    if c: node['c'] = [x if isinstance(x, dict) else T(x) for x in c]
    return node

def MOD(id, n, t, s, color, tipo, fun, base, peso, micro, mapa, qs, cards, comp=(), audio=None):
    for q in qs:
        q['m'] = id
    cs = []
    for i, c in enumerate(cards):
        c = dict(c); c['m'] = id; c['id'] = f'{id}c{i+1:02d}'; cs.append(c)
    return {'mod': {'id': id, 'n': n, 't': t, 's': s, 'color': color, 'tipo': tipo, 'opec': T_, 'fun': {'95': list(fun)},
                    'base': base, 'peso': peso, 'micro': micro, 'mapa': mapa, 'audio': audio, 'comp': list(comp)},
            'qs': qs, 'cards': cs}

def MQ(id, c, p, ok, wrong, n, art='', lib='', d=2, b=3, f='mejor', r='', k='fun', v=True):
    """Pregunta estilo examen: caso + enunciado incompleto + 4 opciones que lo completan.
    ok = (texto, explicación); wrong = [(texto, por qué falla)] x3."""
    assert len(wrong) == 3, id
    assert d in (1, 2, 3), f'{id}: la dificultad va de 1 a 3'
    o = [{'t': ok[0], 'ok': True, 'fb': ok[1]}] + [{'t': t, 'ok': False, 'fb': fb} for t, fb in wrong]
    return {'id': id, 'c': c, 'p': p, 'o': o, 'n': n, 'art': art, 'lib': lib, 'd': d, 'b': b, 'f': f, 'r': r,
            'opec': T_, 'k': k, 'v': v, 'src': 'pgn-2026-12', 'est': 'mm'}
