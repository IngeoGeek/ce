# Guía para escribir los módulos nuevos · App «Estudio PGN · Procurador Judicial I» (Convocatoria 95-2026)

## El cargo (leído del formato de convocatoria, Resolución 243 de 2026, versión 4)

- **Empleo:** Procurador Judicial I, código y grado **3PJ-EG**, nivel **profesional**, 77 cargos, planta global de las Procuradurías Judiciales (asuntos ambientales, minero energéticos y agrarios; infancia, adolescencia, familia y mujer; civiles; trabajo y seguridad social; conciliación administrativa; penal). Procesos: preventivo y conciliación. Asignación $12.465.572 (2025).
- **Requisitos:** abogado; 5 años de experiencia profesional (num. 2, art. 66, Ley 2430 de 2024, que modificó el art. 128 de la Ley 270 de 1996), posterior al título; sin equivalencias.
- **Propósito:** intervenir como agente del Ministerio Público en los procesos de su competencia ante autoridades judiciales y administrativas, en defensa del orden jurídico, el patrimonio público y los derechos y garantías fundamentales, y ejercer las funciones preventivas, de control de gestión y disciplinarias asignadas.
- **Funciones (números para el campo `fun`):** 1 preventivas, control de gestión, disciplinarias, DDHH e intervención; 2 intervenir como agente del MP ante jueces y autoridades administrativas; 3 interponer acciones en defensa del orden jurídico, derechos, ambiente y patrimonio público; 4 intervenir en tutela; 5 vigilancia en procesos administrativos de restablecimiento y garantía de derechos; 6 intervenir en acciones constitucionales; 7 conciliación; 8 seguimiento al cumplimiento de sentencias; 9 homologaciones de procesos administrativos; 10 notificarse y revisar procesos administrativos; 11 seguimiento a autoridades que imponen y ejecutan medidas y sanciones; 12 casos de mayor relevancia y términos; 13 dirigir y evaluar al personal a cargo y atribuciones disciplinarias; 14 derechos de petición; 15 programa preventivo de visitas; 16 proyectos de ley, eventos, mesas de trabajo; 17 políticas y proyectos; 18 registrar en sistemas de información; 19 atención a la ciudadanía, gestión documental y funcionamiento; 20 demás.
- **Criterios de desempeño:** (b) análisis detallado del asunto con material probatorio, régimen aplicable, competencia, procedimiento y jurisprudencia; (c) conceptos oportunos y de calidad; (d) intervenciones con identificación precisa del problema jurídico, análisis riguroso de normas y jurisprudencia, valoración probatoria y del trámite procesal, y técnicas de argumentación oral; (e) acuerdos conciliatorios conforme a la norma y en término; (f) acciones oportunas y fundamentadas; (g) informes soportados.
- **Prueba:** conocimientos eliminatoria, mínimo 65/100, **70 %**; comportamentales 20 %; antecedentes 10 %. Lista de elegibles con puntaje final ≥ 70.

## Lo que pide el aspirante

Un banco en el que **la gran mayoría de los casos sean de «tercer nivel»** (dificultad 3): análisis, aplicación y decisión sobre casos complejos, con varias normas, jurisprudencia y valoración probatoria. Nada de memoria pura. Casos desde **la silla del procurador judicial I** («usted, procurador judicial…», «el procurador judicial debe…», «la intervención más ajustada del agente del Ministerio Público es…»).

## Qué entrega cada módulo: un archivo `content/proc/p_Mnn.py`

```python
# -*- coding: utf-8 -*-
"""Módulo Mnn · <título>. Fuentes leídas el 15 dic. 2026: <lista de URL oficiales efectivamente leídas>.
Casos y textos propios. Fechas calculadas con tools/festivos.py."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

LIB = [  # solo normas o sentencias NUEVAS que use el módulo (ids cortos en mayúscula, únicos; si el id ya existe, se suman los artículos)
 LB("L1098", "Ley 1098 de 2006 (Código de la Infancia y la Adolescencia)", "Protección integral y PARD", "Función Pública · Gestor Normativo",
    "https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=22106",
    [("Art. 99", "resumen fiel, en sus palabras, de lo que leyó"), ...], vig="nota de vigencia si aplica", v=True),
]

PACK = MOD('Mnn', 'nn', 'Título corto del módulo', 'Subtítulo de una línea con lo que cubre',
  '#E3F1E4', 'oficial', [2, 3, 7],   # color pastel; 'oficial' si el tema está literal en la OPEC, 'inferido' si sale de una función; funciones de la OPEC
  'Conocimiento esencial específico: <cómo lo dice la OPEC> · Funciones 2, 3 y 7', 4,   # base y peso (1 a 4)
  [L('Mnnl1', 'Título de la lección', '''
Texto en Markdown (tablas, listas, negritas). 1.500 a 3.500 caracteres. Explica la regla, la excepción, la jurisprudencia y cómo la usa el procurador judicial.
> Para recordarlo: frase corta.
''', rec='Una o dos líneas para recordar.', trampa='La trampa típica del examen.', fuentes=['L1098']),
   ... 4 lecciones ...],
  T('Título del mapa', T('!Rama', 'hoja', 'hoja'), T('!Rama', 'hoja')),   # mapa conceptual: 3 a 5 ramas
  [MQ('Mnnq01', '<caso de 300 a 600 caracteres>', '<enunciado incompleto ≥ 100 caracteres, con el marco normativo, sin «…» al final>',
     ('<opción correcta en minúscula, «x, porque…»>', '<por qué es correcta>'),
     [('<distractor 1>', '<por qué falla>'), ('<distractor 2>', '<por qué falla>'), ('<distractor 3>', '<por qué falla>')],
     'Ley 1098 de 2006, arts. 99 y 100; Corte Constitucional, T-xxx de 20xx', lib='L1098', d=3, b=5, f='mejor', r='Para recordarlo, una línea.'),
   ... 28 casos, ids Mnnq01 … Mnnq28 consecutivos ...],
  [C('Pregunta de la ficha', 'Respuesta breve', 'Norma'), ... 10 a 14 fichas ...])

EX = {
'Mnnq01': '''**La regla.** ...
**Interpretación.** ...
**En este caso.** ...
**Las trampas.** ...''',   # ≥ 400 caracteres; en cálculos de fechas agregue «**Paso a paso.**»
...}

ENSAYOS = [E('Pnn', 'g2', 'Título de la lectura', ['Mnn'], 7, '''
Un caso largo resuelto paso a paso con el método hechos → problema jurídico → norma y jurisprudencia → valoración probatoria → decisión (3.500 a 7.000 caracteres, con ## subtítulos).
''')]
```

- El grupo de la lectura (`'g2'` etc.) lo pone el coordinador; use `'g2'`.
- Campos de `MQ`: `d` dificultad (1, 2 o 3; **nunca otro valor**), `b` nivel de Bloom (3 aplicar, 4 analizar, 5 evaluar, 6 crear), `f` familia: `quien` (¿quién es competente?), `quesigue`, `cuando` (plazos), `quepasa` (¿qué pasa si…?), `mejor` (¿qué es lo mejor?), `contrastado` (mismo caso con un hecho cambiado), `comprension`, `calculo`. `k='comp'` solo para casos de competencias comportamentales. `v=False` cuando un dato de la explicación no se pudo verificar en la fuente oficial (la app lo muestra como «verificar»).
- La opción correcta va **siempre primero** en `MQ`; la app las baraja.
- Ejemplos de estilo ya publicados (léalos antes de escribir, no los copie): `content/m_sus_A.py` (casos y lecciones de conciliación), `content/ex_sus_A.py` (explicaciones), `content/ens_sus_A.py` (lecturas), `content/lib_sus_A.py` (biblioteca), `content/m_sus_E.py` (competencias comportamentales).
- **Ids de biblioteca que ya existen** y puede usar en `lib=` y `fuentes=` sin redefinirlos: CP, CPDER (Constitución, derechos y mecanismos), D262, D262J (Decreto Ley 262, procuradores judiciales), L1952, DPROC (procedimiento disciplinario), L2094, L1437, L1437P2 (CPACA parte segunda), L2080R, L2220 (Estatuto de Conciliación), R035, C071, D1069C (comités de conciliación), L1564 (CGP), L906, L270, L2213, D2591C (tutela), L393 (cumplimiento), L472 (populares y de grupo), L1755, L1712, L1581, DICCSU, R253, R076, L489, L87, L1474. Si su módulo necesita un artículo que no está, defina un `LB` con el **mismo id** y solo los artículos nuevos: el build los suma.

## Reglas de calidad (las revisa el validador)

1. **28 casos por módulo**, ids consecutivos `Mnnq01`…`Mnnq28`. **Al menos 24 de dificultad 3** (tercer nivel); el resto de dificultad 2. Ninguno de memoria pura («¿qué artículo dice…?»).
2. **Un caso de dificultad 3** exige al menos dos de: combinar dos normas o una regla con su excepción; aplicar o distinguir jurisprudencia (precedente, subreglas); valorar pruebas (qué está probado, carga de la prueba, prueba ilícita o insuficiente); contar un término o calcular; separar el hecho decisivo de datos de relleno; elegir entre actuaciones válidas la más ajustada a la función del Ministerio Público; distractores de «misma conclusión, razón equivocada» o de «regla general aplicada donde rige la excepción».
3. Formato examen: **caso de 300 a 600 caracteres** (quién, dónde, hechos, fechas, uno o dos datos de relleno) + **enunciado incompleto** (≥ 100 caracteres, con el marco normativo: «De acuerdo con el artículo 56 de la Ley 1098 de 2006, el procurador judicial debe») + **cuatro opciones que completan la frase**, en minúscula, de la forma «x, porque…», de longitud pareja (**la más larga ≤ 1,35 × la más corta**). **La correcta no puede ser la más larga en más del 22 % de los casos.**
4. **Una sola correcta**, defendible con la norma. Ningún distractor puede ser defendible: cada uno falla por una razón legal falsa, una competencia ajena, la regla general donde rige la excepción, una inacción, un término mal contado o la «silla equivocada» (resolver como juez, como apoderado de una parte o como la entidad vigilada, y no como agente del Ministerio Público).
5. Cada opción trae su «por qué» corto. Cada caso trae **`EX` de al menos 400 caracteres** con «**La regla.** / **Interpretación.** / **En este caso.** / **Las trampas.**» y una línea `r` («Para recordarlo»).
6. Variedad: lugares de Colombia distintos, sedes de la convocatoria (Aguachica, Arauca, Armenia, Barrancabermeja, Barranquilla, Bogotá, Buenaventura, Cartagena, Caucasia, Cúcuta, Florencia, Funza, Garzón, Ibagué, Leticia, Magangué, Medellín, Melgar, Mocoa, Montería, Pereira, Popayán, Quibdó, Riohacha, Santa Marta, Santander de Quilichao, Sogamoso, Tunja, Turbo, Valledupar, Yopal, Zipaquirá), nombres inventados, entidades plausibles. Incluya 3 o 4 **casos contrastados** (mismo caso con un hecho cambiado). No repita situaciones.
7. **Fechas:** si un caso depende de una fecha o un término en días hábiles, calcúlelo con `python3 tools/festivos.py habiles AAAA-MM-DD N` (o `python3 tools/festivos.py 2027`) y diga en `EX` «**Paso a paso.**» con los días. Verifique el día de la semana con Python.

## Nada inventado (lo más importante)

- **Cada artículo, plazo, cifra y sentencia** que use (en lección, caso, explicación, ficha o biblioteca) debe leerse en una fuente oficial: Función Pública · Gestor Normativo (`https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=…`), Secretaría del Senado (`http://www.secretariasenado.gov.co/senado/basedoc/…`), Corte Constitucional (`https://www.corteconstitucional.gov.co/relatoria/…`), Consejo de Estado, Normograma de la PGN, Cancillería (normograma), Rama Judicial. Use `WebSearch` para encontrar la página y `WebFetch` para leerla (el shell no tiene salida a esos sitios). Si una página es larga, use `offset` para leer la parte que necesita.
- Prefiera las reglas que pudo leer. Si un dato no se pudo verificar y aun así es útil, márquelo con `v=False` en el caso y dígalo en la lección («verificar»). **Nunca** invente un número de sentencia, un radicado o una cifra. Si no recuerda con certeza el número de una sentencia, no lo cite: explique la subregla y cite la norma.
- Ojo con normas reformadas: verifique la versión vigente (p. ej., Ley 1333 de 2009 modificada por la Ley 2387 de 2024; Ley 1098 modificada por la Ley 1878 de 2018; CPACA reformado por la Ley 2080 de 2021; Ley 2220 de 2022 derogó la Ley 640 de 2001; Ley 1952 reformada por la Ley 2094 de 2021 y la sentencia C-030 de 2023). Si una reforma no se pudo confirmar, dígalo.
- Anote al inicio del archivo (docstring) las URL que efectivamente leyó.

## Cómo comprobar su archivo

Desde `/home/claude/ce/fuente`: `python3 tools/validar_proc.py content/proc/p_Mnn.py` debe terminar en `OK`. Corrija hasta que pase. No modifique otros archivos del proyecto (ni `build.py`, ni `src/`, ni los de otros módulos).
