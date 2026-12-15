# -*- coding: utf-8 -*-
"""Módulo M52 · Competencias comportamentales del Procurador Judicial I (3PJ-EG, Convocatoria 95-2026).
Fuentes leídas el 15 dic. 2026:
- https://www.procuraduria.gov.co/portal/media/docs/DICCIONARIO%20DE%20COMPETENCIAS%20COMPORTAMENTALES%205-JUL-12.pdf
  (Diccionario de Competencias de la PGN, copia almacenada del enlace oficial, leída por WebFetch: definiciones, niveles y
  conductas de Investigación, Pensamiento conceptual, Orientación a resultados, Pensamiento analítico, Impacto e influencia,
  Responsabilidad con la organización y Organización en el trabajo).
- https://apps.procuraduria.gov.co/normograma/compilacion/docs/resolucion_procuraduria_0076_2026.htm (arts. 18, 20 y 21).
- https://cancilleria.gov.co/normograma/compilacion/docs/ley_1755_2015.htm (art. 14).
- https://cancilleria.gov.co/normograma/compilacion/docs/ley_1952_2019.htm (art. 38, nums. 6 y 13).
Las competencias y niveles exigidos al empleo se toman del formato de convocatoria (Resolución 243 de 2026) tal como lo
transcribe la guía del proyecto; no se leyó directamente en esta tarea. Casos y textos propios.
Fechas calculadas con tools/festivos.py."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

DIC = 'Diccionario de Competencias de la PGN'

LIB = [
 LB("DICCPJ", "Diccionario de Competencias de la PGN (competencias del Procurador Judicial I 3PJ-EG)",
    "Definición, niveles y conductas de las siete competencias del cargo",
    "Procuraduría General de la Nación",
    "https://www.procuraduria.gov.co/portal/media/docs/DICCIONARIO%20DE%20COMPETENCIAS%20COMPORTAMENTALES%205-JUL-12.pdf",
   [("Escala", "«Los niveles están en orden decreciente comenzando con la A (mayor nivel) hasta la D (menor nivel)»."),
    ("Investigación", "«Capacidad para buscar información relevante y pertinente para analizarla y evaluarla con dominio técnico y experticia»."),
    ("Investigación · nivel B (el del cargo)", "«Diseña y realiza estudios conjuntamente para facilitar el funcionamiento de la entidad y para proponer planes y programas de mejoramiento institucional». Conductas: «Incorpora elementos en la búsqueda de métodos aplicables a la investigación» y «Realiza alianzas con instituciones educativas reconocidas, para desarrollar nuevos modelos de investigaciones»."),
    ("Investigación · niveles vecinos", "A: «Diseña y ejecuta estrategias para promover la investigación en asuntos de interés para la Procuraduría General de la Nación» (impulsa estudios sobre método de investigación; formula proyectos relacionados con las funciones misionales). C: «Apoya metodológica y conceptualmente investigaciones…» (aporta información confiable y veraz a los programas y proyectos de la dependencia). D: «Prepara las condiciones que posibilitan la recolección y análisis de los datos necesarios para obtener resultados relevantes en los diferentes estudios» (establece planes alternativos de acción)."),
    ("Pensamiento conceptual", "«Es la capacidad de entender una situación o un problema a partir de los elementos que la conforman»."),
    ("Pensamiento conceptual · nivel A (el del cargo)", "«Explica problemas de alta complejidad y formula directrices para atenderlos». Conductas: «Aclara situaciones o problemas que requieren una rigurosidad técnica y conceptual» y «Genera lineamientos claros y precisos que permiten entender situaciones o problemas específicos»."),
    ("Pensamiento conceptual · niveles vecinos", "B: «Conceptuar sobre situaciones o problemas constituidos por elementos heterogéneos» («Realiza análisis técnico a partir de información primaria y secundaria y aclara situaciones o problemas»). C: «Conceptúa sobre problemas o situaciones constituidos por elementos homogéneos». D: «Comprende problemas de baja complejidad necesarios para cumplir con sus funciones»."),
    ("Orientación a resultados", "«Es la capacidad de lograr las metas propuestas alineadas con la estrategia corporativa o con la misión de la entidad»."),
    ("Orientación a resultados · nivel C (el del cargo)", "«Realiza y supera las metas propuestas para cumplir las labores de su grupo de trabajo». Conductas: «Promueve el trabajo en equipo como articulación de objetivos y metas propuestas» y «Hace esfuerzos adicionales para cumplir las metas asignadas»."),
    ("Orientación a resultados · niveles vecinos", "A: «Establece, alcanza y supera los resultados esperados de metas desafiantes en la entidad» («Fija metas que trascienda los propósitos actuales»; «Compromete recursos y tiempos para mejorar las metas establecidas»). B: «Alcanza y supera las metas propuestas para la dependencia» (enfrenta los obstáculos; propone acciones estratégicas que superan las expectativas). D: «Alcanza las metas en desarrollo de sus funciones» (cumple con oportunidad; «Asume la responsabilidad por los resultados de sus actividades»)."),
    ("Pensamiento analítico", "«Es la capacidad para descomponer un todo en sus partes o a establecer nexos o relaciones entre los componentes de un todo. Eventualmente se orienta a la resolución de un problema»."),
    ("Pensamiento analítico · nivel B (el del cargo)", "«Resuelve problemas complicados, desde su desagregación». Conductas: «Propone alternativas de solución a actividades o situaciones complejas» y «Separa los componentes de un problema o una situación complicada y propone soluciones acertadas medibles y cuantificables»."),
    ("Pensamiento analítico · niveles vecinos", "A: «Genera soluciones acertadas y claras a problemas complejos, a partir de las relaciones de causalidad entre sus partes…» («Analiza causas y efectos de los problemas y toma decisiones acertadas para la organización…»). C: «Soluciona problemas de baja complejidad, con la información que tiene» («Organiza la información disponible y propone alternativas de solución»; «Comprende la situación identificando algunas relaciones causa - efecto»). D: «Entiende la dinámica de situaciones o problemas cotidianos y sencillos»."),
    ("Impacto e influencia", "«Capacidad para incidir sobre las actitudes, opiniones o conducta de otros»."),
    ("Impacto e influencia · nivel A (el del cargo)", "«Convence a expertos contradictores en temas complejos». Conductas: «Emite opiniones y conceptos seguidos y adoptados por la alta dirección» y «Comunica sus opiniones fluida y convincentemente sobre temas complicados»."),
    ("Impacto e influencia · niveles vecinos", "B: conductas «Soporta sus informes con explicaciones claras y sencillas» y «Aporta a las discusiones claridad y soluciones viables» (la frase que encabeza el nivel habla de definir y aprobar recursos y no corresponde a esas conductas). C: «En temas sencillos persuade a otros apoyado siempre la misma estrategia» («Convence con su ejemplo a seguir»). D: «Complementa con nuevos datos las posiciones compartidas por otros» («Reparte información para compartir»)."),
    ("Responsabilidad con la organización · niveles", "Definición: «Capacidad para asumir con compromiso los objetivos de la Procuraduría General de la Nación o aquellos que le son asignados». A: «Supera las expectativas de sus usuarios internos y externos» (resultados con calidad excepcional; reconocimientos especiales). B (el del cargo): «Contribuye al desarrollo de los objetivos de la Entidad y propone estrategias de mejoramiento continuo» («Busca permanentemente la mejora de los procesos institucionales»). C: «Se enfoca al cumplimiento de sus actividades y a la solución de problemas o necesidades de la entidad». D: «Cumple con las tareas que le son asignadas» («Cumple con los parámetros de calidad establecidos por la entidad»)."),
    ("Organización en el trabajo · niveles", "Definición: «Capacidad para realizar actividades siguiendo procesos, procedimientos, estándares o criterios establecidos o adoptados». A: «Planea, en escenarios de largo plazo…» («Dicta normas sobre estandarización…»). B (el del cargo): «Programa, en escenarios de mediano plazo, la realización ordenada de eventos o actividades con base en disponibilidad de recursos y tiempo» («Programa las metas estratégicas de su área o de su equipo»; «Proyecta situaciones y escenarios futuros con aciertos»). C: «Coordina y hace seguimiento a las actividades o tareas propias o de otros a la luz de estándares o indicadores». D: «Ejecuta sus actividades laborales según parámetros de eficiencia establecidos por la entidad».")],
    vig="Mismo documento que integra el Manual de funciones adoptado con la Resolución 253 de 2012 (modificada por la 321 de 2015). Se leyó la copia almacenada del enlace oficial; no se halló una versión posterior en el sitio de la PGN.",
    nota="Los niveles exigidos (Investigación B, Pensamiento conceptual A, Orientación a resultados C, Pensamiento analítico B, Impacto e influencia A; Responsabilidad con la organización B y Organización del trabajo B) se toman del formato de convocatoria del empleo 3PJ-EG."),
 LB("R076", "Resolución PGN 076 de 2026", "Reglas del concurso «Mérito Construyendo Excelencia»", "Procuraduría · Normograma",
    "https://apps.procuraduria.gov.co/normograma/compilacion/docs/resolucion_procuraduria_0076_2026.htm",
   [("Art. 18 (nivel profesional)", "Para los niveles profesional, asesor y ejecutivo: conocimientos, eliminatoria, 70 %, mínimo aprobatorio 65 sobre 100; competencias comportamentales, clasificatoria, 20 %; análisis de antecedentes, clasificatoria, 10 %. Las dos pruebas escritas se aplican el mismo día a todos los aspirantes, se califican de 0 a 100, se leen por lectura óptica y se normalizan estadísticamente; su detalle se da a conocer en la «Guía de Orientación al aspirante para la prueba escrita».")]),
]

PACK = MOD('M52', '52', 'Competencias comportamentales del Procurador Judicial I',
 'Las siete competencias de la OPEC 3PJ-EG con su nivel (A, B o C), cómo se distinguen de los niveles vecinos y casos de juicio situacional desde el despacho',
 '#F3E1F7', 'oficial', [12, 13, 14, 18, 19], 'Competencias comportamentales de la OPEC 3PJ-EG · Funciones 12, 13, 14, 18 y 19', 2,
 [L('M52l1', 'La escala del diccionario y las dos competencias transversales (nivel B)', '''
El **Diccionario de Competencias de la PGN**, que forma parte del Manual de funciones adoptado con la Resolución 253 de 2012, gradúa cada competencia en cuatro niveles: «Los niveles están en orden **decreciente** comenzando con la **A (mayor nivel)** hasta la **D (menor nivel)**». La convocatoria del Procurador Judicial I le exige siete competencias:

| Competencia | Nivel | Idea central del nivel |
|---|---|---|
| Responsabilidad con la organización | **B** | Contribuir a los objetivos y **proponer mejoramiento continuo** |
| Organización del trabajo | **B** | **Programar a mediano plazo** con recursos y tiempo |
| Investigación | **B** | **Estudios conjuntos** para proponer mejoras; método; alianzas académicas |
| Pensamiento conceptual | **A** | **Explicar lo muy complejo y formular directrices** |
| Orientación a resultados | **C** | **Metas del grupo de trabajo**: equipo y esfuerzo adicional |
| Pensamiento analítico | **B** | **Desagregar** y proponer soluciones **medibles** |
| Impacto e influencia | **A** | **Convencer a expertos contradictores** |

**Responsabilidad con la organización** («Capacidad para asumir con compromiso los objetivos de la Procuraduría General de la Nación o aquellos que le son asignados»):

| Nivel | Texto del diccionario |
|---|---|
| A | «Supera las expectativas de sus usuarios internos y externos»: calidad excepcional y reconocimientos especiales |
| **B (el suyo)** | «Contribuye al desarrollo de los objetivos de la Entidad y propone estrategias de mejoramiento continuo»; «Busca permanentemente la mejora de los procesos institucionales» |
| C | «Busca solución a los problemas o situaciones que le asignen en cumplimiento de sus funciones» |
| D | «Cumple con las tareas que le son asignadas»; «Cumple con los parámetros de calidad establecidos por la entidad» |

**Organización del trabajo** (en el diccionario, «Organización en el trabajo»):

| Nivel | Texto del diccionario |
|---|---|
| A | «Planea, en escenarios de largo plazo…»; «Dicta normas sobre estandarización…» para la entidad |
| **B (el suyo)** | «Programa, en escenarios de mediano plazo, la realización ordenada de eventos o actividades con base en disponibilidad de recursos y tiempo»; «Proyecta situaciones y escenarios futuros con aciertos» |
| C | «Coordina y hace seguimiento a las actividades o tareas propias o de otros a la luz de estándares o indicadores» |

En el despacho: resolver bien cada audiencia fallida es nivel C; el nivel B **ve el problema que se repite y propone cómo evitarlo**, por el canal formal. Organizar en B es **ver venir** la licencia de un profesional o el pico de audiencias del trimestre y dejarlo programado con la gente que hay; dictar estándares para toda la entidad es nivel A y, además, no es su silla.

> Para recordarlo: **A arriba, D abajo. Responsabilidad B = cumplo y propongo mejoras. Organización B = programo el trimestre y me anticipo con lo que hay.**
''', rec='Escala de A (mayor) a D (menor). Responsabilidad B: objetivos y mejora de procesos. Organización B: programar a mediano plazo y proyectar escenarios.',
   trampa='Elegir la conducta de reconocimientos excepcionales (A de responsabilidad) o la de dictar normas de estandarización (A de organización) por sonar «mejor».', fuentes=['DICCPJ', 'R253']),
  L('M52l2', 'Pensamiento conceptual (A) y pensamiento analítico (B): la pareja que más confunde', '''
Las dos competencias trabajan sobre el mismo material, un problema difícil, pero piden cosas distintas.

**Pensamiento conceptual.** «Es la capacidad de entender una situación o un problema a partir de los elementos que la conforman».

| Nivel | Texto del diccionario |
|---|---|
| **A (el suyo)** | «Explica problemas de alta complejidad y formula directrices para atenderlos». Conductas: «Aclara situaciones o problemas que requieren una rigurosidad técnica y conceptual» y «Genera lineamientos claros y precisos que permiten entender situaciones o problemas específicos» |
| B | «Conceptuar sobre situaciones o problemas constituidos por elementos heterogéneos»; «Realiza análisis técnico a partir de información primaria y secundaria» |
| C | «Conceptúa sobre problemas o situaciones constituidos por elementos homogéneos» |
| D | «Comprende problemas de baja complejidad»; «Ejecuta sus labores aplicando soluciones que ha generado» |

**Pensamiento analítico.** «Es la capacidad para descomponer un todo en sus partes o a establecer nexos o relaciones entre los componentes de un todo. Eventualmente se orienta a la resolución de un problema».

| Nivel | Texto del diccionario |
|---|---|
| A | «Genera soluciones acertadas y claras a problemas complejos, a partir de las relaciones de causalidad…»; «toma decisiones acertadas para la organización» |
| **B (el suyo)** | «Resuelve problemas complicados, desde su desagregación». Conductas: «Propone alternativas de solución a actividades o situaciones complejas» y «Separa los componentes de un problema o una situación complicada y propone soluciones acertadas medibles y cuantificables» |
| C | «Soluciona problemas de baja complejidad, con la información que tiene»; «identificando algunas relaciones causa - efecto» |
| D | «Entiende la dinámica de situaciones o problemas cotidianos y sencillos» |

**Cómo distinguirlas en un caso:**
- Si la conducta **explica** el problema completo con rigor y **fija una directriz o un lineamiento** (para el juez, para el equipo, para la entidad vigilada), es **conceptual A**.
- Si la conducta **parte** el problema en componentes (por entidad, por pretensión, por causa) y propone soluciones **que se pueden medir**, es **analítico B**.
- Quedarse en conceptuar elemento por elemento es conceptual B; organizar lo disponible e identificar «algunas» causas es analítico C.
- Con **información incompleta**, el rigor del nivel A se nota en separar lo acreditado de lo que no lo está y en decir qué falta: no en un concepto categórico sobre la versión más verosímil.

> Para recordarlo: **conceptual A = explico lo muy complejo y dejo una directriz. Analítico B = desarmo el problema y propongo soluciones medibles.**
''', rec='Conceptual A: explicar problemas de alta complejidad y formular directrices o lineamientos claros. Analítico B: desagregar el problema y proponer alternativas medibles y cuantificables.',
   trampa='Elegir el concepto elemento por elemento (conceptual B) cuando piden A, o la decisión «para la organización» (analítico A) cuando piden B.', fuentes=['DICCPJ']),
  L('M52l3', 'Investigación (B), orientación a resultados (C) e impacto e influencia (A)', '''
**Investigación.** «Capacidad para buscar información relevante y pertinente para analizarla y evaluarla con dominio técnico y experticia».

| Nivel | Texto del diccionario |
|---|---|
| A | «Diseña y ejecuta estrategias para promover la investigación en asuntos de interés para la Procuraduría»; formula proyectos misionales |
| **B (el suyo)** | «Diseña y realiza estudios conjuntamente para facilitar el funcionamiento de la entidad y para proponer planes y programas de mejoramiento institucional». Conductas: «Incorpora elementos en la búsqueda de métodos aplicables a la investigación» y «Realiza alianzas con instituciones educativas reconocidas, para desarrollar nuevos modelos de investigaciones» |
| C | «Apoya metodológica y conceptualmente investigaciones…»; aporta información confiable y veraz |
| D | «Prepara las condiciones que posibilitan la recolección y análisis de los datos…» |

Tres palabras del nivel B: **conjuntamente** (con otros despachos o áreas), **método** (variables, muestra, matriz) y **alianzas** formales con instituciones educativas reconocidas, sin olvidar el deber de custodiar la información (Ley 1952 de 2019, art. 38, num. 6).

**Orientación a resultados.** «Es la capacidad de lograr las metas propuestas alineadas con la estrategia corporativa o con la misión de la entidad». Aquí el cargo pide un nivel **más bajo** que en las demás:

| Nivel | Texto del diccionario |
|---|---|
| A | «Establece, alcanza y supera los resultados esperados de metas desafiantes en la entidad» |
| B | «Alcanza y supera las metas propuestas para la dependencia» |
| **C (el suyo)** | «Realiza y supera las metas propuestas para cumplir las labores de su grupo de trabajo». Conductas: «Promueve el trabajo en equipo como articulación de objetivos y metas propuestas» y «Hace esfuerzos adicionales para cumplir las metas asignadas» |
| D | «Alcanza las metas en desarrollo de sus funciones»; «Asume la responsabilidad por los resultados de sus actividades» |

La clave del nivel C es el **grupo**: no basta con que el procurador cierre bien lo suyo (D); tampoco se le pide fijar metas para la dependencia o la entidad (B y A). La meta nunca justifica bajar la calidad.

**Impacto e influencia.** «Capacidad para incidir sobre las actitudes, opiniones o conducta de otros».

| Nivel | Texto del diccionario |
|---|---|
| **A (el suyo)** | «Convence a expertos contradictores en temas complejos». Conductas: «Emite opiniones y conceptos seguidos y adoptados por la alta dirección» y «Comunica sus opiniones fluida y convincentemente sobre temas complicados» |
| B | «Soporta sus informes con explicaciones claras y sencillas»; «Aporta a las discusiones claridad y soluciones viables» |
| C | «En temas sencillos persuade a otros apoyado siempre la misma estrategia»; «Convence con su ejemplo a seguir» |
| D | «Complementa con nuevos datos las posiciones compartidas por otros» |

Influir no es imponer: amenazar con la potestad disciplinaria o apelar a la investidura no es una conducta de esta competencia.

> Para recordarlo: **Investigación B = estudio conjunto, con método y aliados. Resultados C = la meta del grupo, con trabajo en equipo y esfuerzo extra. Influencia A = convenzo a expertos que me contradicen, con argumentos.**
''', rec='Investigación B: estudios conjuntos para proponer mejoras, métodos y alianzas académicas. Resultados C: metas del grupo de trabajo, trabajo en equipo y esfuerzo adicional. Influencia A: convencer a expertos contradictores y lograr que la alta dirección adopte sus conceptos.',
   trampa='En orientación a resultados escoger la meta «desafiante que trasciende» (A): el cargo exige C. En impacto e influencia, escoger la presión o la autoridad en lugar del argumento.', fuentes=['DICCPJ', 'L1952']),
  L('M52l4', 'Cómo viene la prueba comportamental y cómo resolver un caso de juicio', '''
**Lo que dice la Resolución 076 de 2026** (leída en el normograma de la PGN):

| Regla | Artículo |
|---|---|
| Nivel profesional: conocimientos **eliminatoria, 70 %**, mínimo **65**; comportamentales **clasificatoria, 20 %**; antecedentes **clasificatoria, 10 %** | Art. 18 |
| Las pruebas escritas se aplican **el mismo día** a todos, se califican de 0 a 100, se leen por **lectura óptica** y se **normalizan** estadísticamente | Art. 18 |
| El detalle se da a conocer en la **«Guía de Orientación al aspirante para la prueba escrita»** | Art. 18 |
| La comportamental es **escrita y clasificatoria**; sus resultados **solo se publican a quienes superen** el mínimo de conocimientos | Art. 20 |
| Se presenta en la capital de departamento escogida en la inscripción | Art. 21 |

La resolución **no dice qué formato** tendrán las preguntas comportamentales ni cuál instrumento se usará. Como referencia histórica, la guía del concurso de la PGN de 2012-2013 usó **elección forzada por pares**: dos frases y 3 puntos para repartir; en la parte positiva, más puntos a la frase que más lo identifica, y en la negativa, más puntos a la que menos. Es una referencia, no la regla de 2026.

**Si la pregunta viene como caso de cuatro opciones (juicio situacional):**
1. **Ubique la competencia y el nivel** que el enunciado mide. Si dice «nivel A de pensamiento conceptual», busque la conducta que **explica y deja directriz**.
2. **Descarte la inacción** (esperar a que otro complete el expediente, dejar el error porque «no cambia el sentido»).
3. **Descarte la silla ajena**: decidir por el juez, por el comité de conciliación de la entidad o por la delegada; amenazar con lo disciplinario para conseguir un acuerdo.
4. **Descarte el nivel equivocado**: la conducta buena de otro nivel (resolver caso por caso cuando piden mejorar el proceso; fijar metas para toda la entidad cuando piden el grupo de trabajo).
5. **Descarte la otra competencia**: desagregar es analítico; formular lineamientos es conceptual; convencer es influencia.
6. Entre dos buenas, quédese con la que **resuelve, deja registro y respeta la norma**.

**Para cualquier formato:** sea coherente; una misma conducta puede volver con otras palabras.

> Para recordarlo: **comportamental = 20 %, clasificatoria y solo cuenta si pasa conocimientos con 65. En un caso: competencia → nivel → descarto inacción, silla ajena, nivel vecino y competencia vecina.**
''', rec='Res. 076: nivel profesional 70/20/10; comportamental escrita, clasificatoria, publicada solo a quien pasa conocimientos (65). El formato no está fijado; la guía 2012-2013 usó pares de frases con 3 puntos.',
   trampa='Afirmar que la resolución fija preguntas de cuatro opciones o elección forzada: el formato saldrá en la guía de orientación.', fuentes=['R076', 'GUIA12', 'DICCPJ']),
 ],
 T('Competencias del Procurador Judicial I 3PJ-EG',
   T('!Escala', 'A mayor · D menor', 'Dos en A, cuatro en B, una en C'),
   T('!Transversales (B)', 'Responsabilidad: objetivos y mejora de procesos', 'Organización: programar a mediano plazo con recursos y tiempo'),
   T('!Pensar (A y B)', 'Conceptual A: explicar lo muy complejo y formular directrices', 'Analítico B: desagregar y proponer soluciones medibles', 'Investigación B: estudios conjuntos, método y alianzas'),
   T('!Lograr e influir', 'Resultados C: metas del grupo, trabajo en equipo, esfuerzo extra', 'Influencia A: convencer a expertos contradictores; conceptos adoptados por la alta dirección'),
   T('Prueba', '20 % clasificatoria (art. 20)', 'Solo si pasa conocimientos con 65', 'Formato: lo fija la guía de orientación')),
 [
 # ---------------- Responsabilidad con la organización (B)
 MQ('M52q01', 'Usted es procurador judicial I para asuntos administrativos con sede en Montería. En tres meses, once audiencias de conciliación no pudieron surtirse porque la misma E.S.E. departamental llegó sin la decisión de su comité de conciliación. En cada una dejó constancia y fijó nueva fecha. Un profesional de su equipo opina que basta con seguir así porque es lo que manda el procedimiento. La sede cambió de ascensor en enero.',
   'De acuerdo con el nivel B de responsabilidad con la organización que exige el cargo, según el Diccionario de Competencias de la PGN, la conducta que mejor lo evidencia es',
   ('proponer a la coordinación un aviso previo a la entidad sobre ese requisito, porque el nivel B propone estrategias de mejoramiento', 'Nivel B: «propone estrategias de mejoramiento continuo» y «Busca permanentemente la mejora de los procesos institucionales».'),
   [('seguir dejando constancia y fijando nueva fecha en cada audiencia, porque el nivel B se cumple resolviendo bien cada situación que le asignan', 'Solucionar lo asignado es la conducta del nivel C.'),
    ('pedir que la delegada destaque públicamente los resultados del despacho, porque el nivel B exige calidad excepcional y reconocimientos', 'Calidad excepcional y reconocimientos especiales describen el nivel A.'),
    ('dar por terminado el trámite cuando la entidad vuelva a llegar sin decisión, porque así se cumplen los objetivos de descongestión del despacho', 'Atajo que sacrifica el procedimiento para mostrar cifras.')],
   DIC + ': responsabilidad con la organización, niveles B, C y A', lib='DICCPJ', d=3, b=5, f='mejor',
   r='Responsabilidad B: resuelvo lo mío y propongo, por el canal formal, cómo evitar que el problema se repita.', k='comp'),
 MQ('M52q02', 'Usted, procurador judicial I penal en Cúcuta, radicó ante el juzgado un concepto en el que, por error, tomó la fecha de un dictamen de otro expediente. Su asistente lo advierte dos días después, antes de que el juez decida. Con la fecha correcta, el sentido del concepto no cambia. Ese día usted tiene dos audiencias y el edificio estrena el sistema de turnos. El juzgado no ha notado el error.',
   'Según el nivel B de responsabilidad con la organización que el Diccionario de Competencias de la PGN exige a su cargo, frente a su propio error lo más adecuado es',
   ('corregir por escrito ante el juzgado, contarlo al equipo y fijar una verificación previa de datos, porque el nivel B mejora el proceso', 'Asume el error, lo repara y propone el control que lo evita: mejora de procesos.'),
   [('dejar el concepto así, porque su sentido no cambia y el juez decidirá con el expediente completo a la vista, sin que el error afecte el fallo', 'Inacción: un dato falso en un concepto del Ministerio Público no se deja en el expediente.'),
    ('corregir por escrito ante el juzgado sin comentarlo con el equipo, porque reparar el error propio es todo lo que pide el nivel B al procurador', 'Repara, pero no mejora el proceso: se queda en el nivel C.'),
    ('pedir al asistente que asuma el error ante el juzgado, porque él revisó el dictamen y es quien debe responder por la fecha equivocada', 'Traslada la responsabilidad de un concepto que firmó el procurador.')],
   DIC + ': responsabilidad con la organización, nivel B', lib='DICCPJ', d=3, b=5, f='mejor',
   r='Error propio: lo corrijo, lo informo y propongo el control que lo habría evitado.', k='comp'),
 MQ('M52q03', 'La procuraduría delegada pide a los procuradores judiciales un reporte mensual del seguimiento al cumplimiento de sentencias en un formato que solo admite «cumplida» o «incumplida». Usted, en Sogamoso, vigila nueve fallos con cumplimiento parcial: si los marca como cumplidos, el reporte exagera el avance; si los marca como incumplidos, lo subestima. El reporte vence el viernes. El despacho comparte impresora con la personería.',
   'Con base en el nivel B de responsabilidad con la organización que fija el Diccionario de Competencias de la PGN para su cargo, la actuación más ajustada es',
   ('reportar con una nota sobre los cumplimientos parciales y proponer a la delegada un campo nuevo, porque así mejora el proceso', 'Cumple el reporte en término, evita el dato engañoso y propone la mejora a quien es dueño del formato.'),
   [('diseñar un formato propio para su despacho y enviarlo en lugar del oficial, porque refleja mejor la realidad de los fallos que vigila', 'Cambia por su cuenta el instrumento de la entidad: extralimitación.'),
    ('reportar en el formato tal como está, porque cumplir los parámetros de calidad que fija la entidad es lo que pide el nivel B', 'Cumplir los parámetros establecidos es la conducta del nivel D.'),
    ('abstenerse de reportar hasta que la delegada corrija el formato, porque un dato engañoso es peor que la falta de reporte en el plazo', 'Inacción: incumple el reporte y no propone nada.')],
   DIC + ': responsabilidad con la organización, niveles B y D; OPEC 3PJ-EG, funciones 8 y 18', lib='DICCPJ', d=3, b=5, f='mejor',
   r='Formato que distorsiona el dato: reporto a tiempo, aclaro y propongo el ajuste al dueño del formato.', k='comp'),
 # ---------------- Organización del trabajo (B)
 MQ('M52q04', 'En enero, usted, procurador judicial I de familia en Valledupar, revisa la agenda: entre marzo y mayo los juzgados del circuito programaron 46 audiencias en las que debe intervenir, y uno de sus dos profesionales tomará una licencia de tres meses desde abril. Su asistente lleva el control de citaciones. En febrero se cambiarán los computadores del despacho.',
   'Desde el nivel B de organización del trabajo que el Diccionario de Competencias de la PGN exige a su cargo, la conducta que mejor la expresa es',
   ('programar ya el trimestre, repartir cargas según la licencia prevista y pedir apoyo por el canal formal, porque el B proyecta', 'Programa a mediano plazo con los recursos y el tiempo que tendrá, y se anticipa a la licencia.'),
   [('formular un plan a cinco años y estandarizar las agendas de todas las procuradurías de familia, porque el nivel B planea a largo plazo', 'Largo plazo y normas de estandarización para la entidad son nivel A.'),
    ('revisar cada viernes las audiencias asistidas con un indicador de cumplimiento, porque el nivel B consiste en hacer seguimiento a las tareas', 'Coordinar y hacer seguimiento con indicadores es el nivel C.'),
    ('atender las audiencias según lleguen las citaciones y ver la licencia cuando empiece, porque prever lo que pasará en meses es especular', 'Inacción: el nivel B «Proyecta situaciones y escenarios futuros».')],
   DIC + ': organización en el trabajo, niveles A, B y C', lib='DICCPJ', d=3, b=5, f='mejor',
   r='Organización B: veo venir el trimestre y lo dejo programado con la gente que habrá.', k='comp'),
 MQ('M52q05', 'Usted, procurador judicial I agrario en Yopal, debe proponer la meta para revisar 192 expedientes de seguimiento al cumplimiento de sentencias. Sus dos profesionales pueden dedicar a esa tarea dos días por semana cada uno, y cada uno revisa unos seis expedientes por día. La secretaria del despacho, que no tiene formación jurídica, se ofreció a ayudar. El despacho funciona en una casa arrendada desde 2019.',
   'Según el nivel B de organización del trabajo, que programa con base en la disponibilidad de recursos y tiempo, la meta más ajustada que puede proponer es',
   ('ocho semanas, porque los dos profesionales revisan veinticuatro expedientes por semana y así los 192 quedan listos', '2 profesionales × 2 días × 6 = 24 por semana; 192 ÷ 24 = 8 semanas.'),
   [('dieciséis semanas, porque cada profesional revisa doce expedientes por semana y ese es el ritmo con el que debe programarse la meta', 'Cuenta a un solo profesional: suman 24 por semana, no 12.'),
    ('cuatro semanas, porque una meta exigente muestra compromiso y el equipo puede acelerar si se lo propone de verdad', 'Meta sin base en los recursos: no es programar en nivel B.'),
    ('cinco semanas, porque la secretaria también puede revisar expedientes y con tres personas el trabajo se reparte mejor', 'Cuenta un recurso que no sirve para la tarea: es el dato de relleno.')],
   DIC + ': organización en el trabajo, nivel B', lib='DICCPJ', d=3, b=4, f='calculo',
   r='Meta realista = trabajo ÷ (personas aptas × días × rendimiento).', k='comp'),
 MQ('M52q06', 'En octubre, un juzgado de Garzón le informa que desde febrero un juez de descongestión hará audiencias concentradas tres días por semana en un municipio a dos horas de la sede. Usted, procurador judicial I, debe intervenir en ellas. Sus profesionales llevan los conceptos de los demás asuntos y el despacho tiene vehículo compartido con otra dependencia. La cafetería del edificio cerrará en diciembre.',
   'Con fundamento en el nivel B de organización del trabajo que exige el cargo, la conducta que mejor la evidencia es',
   ('proyectar ya el efecto en la agenda, reprogramar con el equipo y prever transporte y viáticos, porque el B anticipa escenarios', 'Programa a mediano plazo según recursos (vehículo, personas) y tiempo.'),
   [('esperar a febrero para ver cuántas audiencias se hacen en realidad, porque programar con base en un anuncio del juzgado es prematuro', 'Inacción frente a un escenario ya conocido.'),
    ('pedir al juzgado que traslade las audiencias a la sede, porque la organización del despacho del procurador prima sobre la agenda judicial', 'Silla ajena: fijar la sede de las audiencias es del juez.'),
    ('medir en febrero, con un indicador semanal, cuántas audiencias logra atender, porque organizar el trabajo es hacer seguimiento a estándares', 'Seguimiento con indicadores es nivel C y llega tarde.')],
   DIC + ': organización en el trabajo, nivel B', lib='DICCPJ', d=3, b=5, f='mejor',
   r='Si el escenario ya se anunció, se programa hoy, con recursos y tiempos.', k='comp'),
 # ---------------- Investigación (B)
 MQ('M52q07', 'Usted es uno de los tres procuradores judiciales I para asuntos administrativos de Ibagué. En el último año, cerca del 70 % de las solicitudes contra el mismo municipio por reajustes salariales terminaron sin acuerdo, y sus dos colegas le comentan que ven lo mismo. Nadie sabe si el problema está en las solicitudes, en las pruebas o en la posición del municipio. El despacho estrenó escritorios.',
   'De acuerdo con el nivel B de investigación que el Diccionario de Competencias de la PGN exige a su cargo, la conducta que mejor lo evidencia es',
   ('proponer a sus dos colegas un estudio conjunto de las actas del año con variables comunes, para sustentar un plan de mejoramiento', 'Nivel B: «Diseña y realiza estudios conjuntamente… para proponer planes y programas de mejoramiento institucional».'),
   [('formular para toda la Procuraduría una estrategia que promueva la investigación sobre la conciliación, porque así lo pide el nivel B', 'Estrategias para promover la investigación en la entidad son nivel A.'),
    ('enviar los datos de su despacho cuando la delegada los pida para su estudio, porque el nivel B consiste en aportar información confiable', 'Aportar información veraz a proyectos ajenos es el nivel C.'),
    ('anotar el porcentaje en el informe mensual sin más análisis, porque la cifra explica por sí sola la falta de acuerdos', 'Un dato sin análisis no es investigación: no explica la causa.')],
   DIC + ': investigación, niveles A, B y C', lib='DICCPJ', d=3, b=5, f='mejor',
   r='Investigación B: estudio conjunto, con variables comunes, que termina en una propuesta de mejora.', k='comp'),
 MQ('M52q08', 'En Mocoa, usted vigila el cumplimiento de decenas de fallos de tutela en salud. El semillero de investigación de una universidad acreditada le ofrece estudiar por qué las entidades incumplen. Los expedientes contienen historias clínicas y datos de menores de edad. El coordinador del semillero pide copia de todo para empezar la próxima semana. Su despacho está en el segundo piso.',
   'Según el nivel B de investigación que exige el cargo y el deber de custodiar la información del artículo 38, numeral 6, de la Ley 1952 de 2019, lo más adecuado es',
   ('tramitar la alianza por el canal institucional con datos anonimizados, porque el B se alía con la academia y cuida la información', 'Alianza con institución educativa reconocida (nivel B) sin exponer información bajo su custodia.'),
   [('entregar al semillero copia de los expedientes completos, porque el estudio será más riguroso si los estudiantes ven toda la información', 'Viola el deber de custodiar la documentación e información a su cargo.'),
    ('declinar la propuesta, porque el despacho debe limitarse a intervenir en los procesos y no a estudiar cómo se cumplen los fallos', 'Inacción: desconoce la conducta de alianzas y el seguimiento a sentencias.'),
    ('dejar que el semillero diseñe y haga solo el estudio y limitarse a responder sus preguntas, porque el nivel B es solo aportar información', 'Aportar información a estudios ajenos es nivel C; el B los diseña y realiza conjuntamente.')],
   DIC + ': investigación, nivel B; Ley 1952 de 2019, art. 38, num. 6', lib='DICCPJ', d=3, b=5, f='mejor',
   r='Alianza académica sí, por el canal formal y con datos anonimizados.', k='comp'),
 MQ('M52q09', 'Usted, procurador judicial I en Pereira, quiere saber por qué las entidades tardan en cumplir los acuerdos conciliatorios aprobados. Tiene 300 actas. Un profesional propone leer veinte al azar y redactar las conclusiones con base en la experiencia del equipo. Otro sugiere organizar primero las carpetas. La delegada no ha pedido el estudio; usted cree que sirve para proponer mejoras al despacho y a la sede.',
   'Desde el nivel B de investigación, que incorpora métodos aplicables a la investigación, la conducta que mejor expresa ese nivel es',
   ('definir antes una matriz de variables y una muestra con criterio, y hacer el estudio con el equipo, porque el B usa método', 'Conducta B: «Incorpora elementos en la búsqueda de métodos aplicables a la investigación».'),
   [('leer las veinte actas propuestas y redactar las conclusiones, porque la experiencia del equipo suple la falta de un método de estudio', 'Sin método no hay dominio técnico: la definición lo exige.'),
    ('organizar las carpetas para que estén listas cuando alguien decida analizarlas, porque el nivel B prepara la recolección de datos', 'Preparar las condiciones de recolección es el nivel D.'),
    ('proponer a la entidad un proyecto nacional sobre métodos de investigación misional, porque el nivel B impulsa estudios sobre método', 'Impulsar estudios sobre método y proyectos misionales es el nivel A.')],
   DIC + ': investigación, niveles A, B y D', lib='DICCPJ', d=3, b=5, f='mejor',
   r='Investigar en B: primero el método (variables y muestra), luego el estudio conjunto.', k='comp'),
 MQ('M52q10', 'En un taller de preparación para el concurso, el facilitador lee cuatro descripciones tomadas del Diccionario de Competencias de la PGN para la competencia investigación y pide a los aspirantes al empleo Procurador Judicial I 3PJ-EG que señalen la que corresponde al nivel exigido por su OPEC. Varios aspirantes se confunden porque todas hablan de estudios y datos.',
   'Si la OPEC del Procurador Judicial I exige investigación en nivel B, la descripción que corresponde a ese nivel es la que',
   ('diseña y realiza estudios conjuntamente para facilitar el funcionamiento de la entidad y proponer planes de mejoramiento', 'Es el texto del nivel B.'),
   [('diseña y ejecuta estrategias para promover la investigación en asuntos de interés para la Procuraduría General de la Nación', 'Es el nivel A.'),
    ('apoya metodológica y conceptualmente investigaciones que contribuyan al cumplimiento de los objetivos y funciones de la entidad', 'Es el nivel C.'),
    ('prepara las condiciones que posibilitan la recolección y el análisis de los datos necesarios para obtener resultados relevantes', 'Es el nivel D.')],
   DIC + ': investigación, niveles A a D', lib='DICCPJ', d=2, b=3, f='comprension',
   r='Investigación: A promueve en la entidad, B estudia conjuntamente y propone mejoras, C apoya, D prepara datos.', k='comp'),
 # ---------------- Pensamiento conceptual (A)
 MQ('M52q11', 'En una acción popular en Barrancabermeja, pescadores denuncian vertimientos a una ciénaga. Intervienen la empresa, la autoridad ambiental y el municipio; hay dos dictámenes técnicos contradictorios y un informe social sobre la pérdida de la pesca. Antes del fallo, usted, procurador judicial I ambiental, debe rendir concepto. La audiencia anterior se aplazó por falta de energía en el juzgado.',
   'Según el nivel A de pensamiento conceptual que exige el cargo, la conducta que mejor la evidencia al rendir el concepto es',
   ('explicar el problema integrando lo técnico, lo jurídico y lo social, y proponer órdenes verificables, porque el A da directrices', 'Nivel A: «Explica problemas de alta complejidad y formula directrices para atenderlos».'),
   [('conceptuar sobre cada elemento por separado con análisis técnico de la información primaria y secundaria, porque eso basta en el A', 'Conceptuar sobre elementos heterogéneos es el nivel B: no integra ni deja directriz.'),
    ('aclarar solo el punto técnico del dictamen sobre la calidad del agua, porque es el elemento homogéneo que decide el asunto', 'Conceptuar sobre elementos homogéneos es el nivel C y deja por fuera el resto.'),
    ('repetir el concepto que el despacho dio en otra acción popular parecida, porque aplicar soluciones ya generadas asegura coherencia', 'Aplicar soluciones ya generadas a problemas sencillos describe el nivel D.')],
   DIC + ': pensamiento conceptual, niveles A a D', lib='DICCPJ', d=3, b=5, f='mejor',
   r='Conceptual A: explico el problema completo y dejo directrices verificables.', k='comp'),
 MQ('M52q12', 'Usted, procurador judicial I para asuntos administrativos en Santa Marta, revisa los proyectos de concepto de sus tres profesionales y descubre que, frente al mismo problema que se repite en las solicitudes de conciliación, dos lo resuelven en un sentido y el tercero en el contrario. Las partes ya lo notaron. Uno de los profesionales lleva diez años en el despacho; otro llegó hace un mes.',
   'De acuerdo con el nivel A de pensamiento conceptual del Diccionario de Competencias de la PGN y la función de dirigir al personal a cargo, la conducta que mejor lo evidencia es',
   ('elaborar un lineamiento interno claro sobre ese problema y explicarlo al equipo, porque el A genera lineamientos precisos', 'Conducta A: «Genera lineamientos claros y precisos que permiten entender situaciones o problemas específicos».'),
   [('revisar él mismo cada proyecto y corregirlo caso a caso sin fijar un criterio, porque así ningún concepto del despacho sale con error', 'Corrige, pero no deja lineamiento: el problema se repite.'),
    ('dejar que cada profesional mantenga su criterio, porque la independencia de criterio enriquece los conceptos que emite el despacho', 'Tolera conceptos contradictorios del mismo agente del Ministerio Público.'),
    ('adoptar el criterio del profesional con más años en el despacho, porque su experiencia garantiza la solución técnicamente correcta', 'Decide por antigüedad y no por rigor técnico y conceptual.')],
   DIC + ': pensamiento conceptual, nivel A; OPEC 3PJ-EG, función 13', lib='DICCPJ', d=3, b=5, f='mejor',
   r='Criterios dispares en el equipo: explico el problema y fijo un lineamiento claro.', k='comp'),
 MQ('M52q13', 'Es la misma acción popular de Barrancabermeja: vertimientos a una ciénaga, empresa, autoridad ambiental y municipio, dos dictámenes contradictorios y un informe social. Pero esta vez el enunciado no mide el concepto final: le pregunta cómo preparar, con su equipo, el análisis previo de lo que cada actor debió hacer y no hizo. El juzgado cambió de secretario la semana pasada.',
   'Según el nivel B de pensamiento analítico que exige el cargo, la conducta que mejor la evidencia en esa preparación es',
   ('separar vertimiento, pesca, permisos y deberes de cada entidad, y proponer soluciones medibles, porque el B desagrega', 'Conducta B: «Separa los componentes… y propone soluciones acertadas medibles y cuantificables».'),
   [('formular lineamientos generales para proteger las ciénagas del departamento, porque el B pide generar directrices a partir del problema', 'Formular directrices es pensamiento conceptual, y para el departamento excede el caso.'),
    ('organizar la información disponible e identificar algunas causas del daño, porque el nivel B se conforma con ese análisis parcial', 'Organizar lo disponible e identificar «algunas» causas es el nivel C.'),
    ('esperar a que el juez decrete un dictamen único, porque con pruebas contradictorias no es posible separar los componentes', 'Inacción: la contradicción es justo lo que hay que desagregar.')],
   DIC + ': pensamiento analítico, niveles B y C; pensamiento conceptual, nivel A', lib='DICCPJ', d=3, b=4, f='contrastado',
   r='Mismo caso, otra competencia: desagregar es analítico; dejar directrices es conceptual.', k='comp'),
 MQ('M52q14', 'Usted, procurador judicial I civil en Leticia, debe conceptuar en un proceso sobre un predio. El contrato que decidiría el asunto no está en el expediente; las partes dan versiones opuestas y solo hay dos testimonios que se contradicen en la fecha de la entrega. El juez fijó audiencia para dentro de diez días. El apoderado del demandante es un abogado conocido en la ciudad.',
   'Según el nivel A de pensamiento conceptual, que aclara situaciones que exigen rigurosidad técnica y conceptual, la conducta que mejor lo expresa es',
   ('precisar qué está acreditado y qué no, y explicar qué prueba falta y por qué decide el asunto, porque el A aclara con rigor', 'Rigor técnico y conceptual: separa lo probado de lo no probado y explica qué falta.'),
   [('emitir un concepto categórico con base en la versión más verosímil de las partes, porque el A resuelve problemas complejos sin esperar', 'Concluye sobre lo no probado: falta de rigor.'),
    ('abstenerse de conceptuar hasta que el expediente esté completo, porque sin el contrato no hay elementos para entender el problema', 'Inacción: con información incompleta también se conceptúa, con rigor.'),
    ('limitar el concepto a resumir los hechos y las pruebas que obran, porque el nivel A solo exige comprender la situación planteada', 'Resumir sin explicar ni orientar no alcanza el nivel A.')],
   DIC + ': pensamiento conceptual, nivel A', lib='DICCPJ', d=3, b=5, f='mejor',
   r='Información incompleta: digo qué está probado, qué no y qué falta; no adivino.', k='comp'),
 MQ('M52q15', 'Un grupo de estudio de aspirantes al empleo Procurador Judicial I 3PJ-EG arma fichas con el Diccionario de Competencias de la PGN. Para pensamiento conceptual escriben cuatro frases, una por nivel, pero una compañera las mezcló y ahora no saben cuál corresponde al nivel A, que es el que exige la OPEC del cargo.',
   'Si la OPEC del Procurador Judicial I exige pensamiento conceptual en nivel A, la frase que corresponde a ese nivel es la que',
   ('explica problemas de alta complejidad y formula directrices para atenderlos, con lineamientos claros', 'Es el texto del nivel A.'),
   [('conceptúa sobre situaciones o problemas constituidos por elementos heterogéneos, con análisis técnico', 'Es el nivel B.'),
    ('conceptúa sobre problemas o situaciones constituidos por elementos homogéneos y aclara su análisis técnico', 'Es el nivel C.'),
    ('comprende problemas de baja complejidad necesarios para cumplir con sus funciones y aplica soluciones', 'Es el nivel D.')],
   DIC + ': pensamiento conceptual, niveles A a D', lib='DICCPJ', d=2, b=3, f='comprension',
   r='Conceptual: A alta complejidad y directrices; B heterogéneos; C homogéneos; D baja complejidad.', k='comp'),
 # ---------------- Orientación a resultados (C)
 MQ('M52q16', 'En Quibdó, su equipo (usted, dos profesionales y un asistente) acordó cerrar en el semestre 30 seguimientos al cumplimiento de sentencias. Al cuarto mes van 12: un profesional está atrasado porque le tocaron los expedientes más complejos y el otro va adelantado. Usted tiene al día sus propios asuntos. El despacho recibió una donación de sillas.',
   'De acuerdo con el nivel C de orientación a resultados que exige el cargo, según el Diccionario de Competencias de la PGN, la conducta que mejor lo evidencia es',
   ('reunir al equipo, redistribuir los expedientes y asumir algunos complejos, porque el C articula metas y hace esfuerzos extra', 'Nivel C: «Promueve el trabajo en equipo como articulación de objetivos» y «Hace esfuerzos adicionales».'),
   [('cerrar los seguimientos con actas genéricas para llegar a treinta, porque en el nivel C lo que cuenta es alcanzar la cifra de la meta', 'Sacrifica la calidad del seguimiento: contrario al deber.'),
    ('concentrarse en que sus propios asuntos sigan al día, porque cada integrante del equipo responde por los resultados de sus actividades', 'Responder solo por lo propio es el nivel D.'),
    ('fijar para el semestre una meta nueva de cincuenta seguimientos, porque superar las metas actuales demuestra el compromiso exigido', 'Fijar metas que trascienden los propósitos actuales es el nivel A.')],
   DIC + ': orientación a resultados, niveles A, C y D', lib='DICCPJ', d=3, b=5, f='mejor',
   r='Resultados C: la meta es del grupo; reparto, ayudo y pongo esfuerzo extra.', k='comp'),
 MQ('M52q17', 'En la inducción de un despacho de procuraduría judicial, la coordinadora explica que las competencias del cargo no se exigen todas en el mismo nivel y lee cuatro descripciones de la competencia orientación a resultados. Pide a los asistentes que identifiquen la del nivel C, que es el exigido para el Procurador Judicial I 3PJ-EG.',
   'Si la OPEC exige orientación a resultados en nivel C, la descripción que corresponde a ese nivel es la que',
   ('realiza y supera las metas propuestas para las labores de su grupo de trabajo, con trabajo en equipo', 'Es el texto del nivel C.'),
   [('establece, alcanza y supera los resultados esperados de metas desafiantes en la entidad, con metas que trascienden', 'Es el nivel A.'),
    ('alcanza y supera las metas propuestas para la dependencia, enfrentando los obstáculos que se presentan', 'Es el nivel B.'),
    ('alcanza las metas en desarrollo de sus funciones y asume la responsabilidad por los resultados de sus actividades', 'Es el nivel D.')],
   DIC + ': orientación a resultados, niveles A a D', lib='DICCPJ', d=2, b=3, f='comprension',
   r='Resultados: A entidad, B dependencia, C grupo de trabajo, D sus propias funciones.', k='comp'),
 MQ('M52q18', 'El lunes 1 de marzo de 2027 se radicaron en su despacho de Pereira veinticinco peticiones de copias de actas, presentadas por trabajadores de una misma empresa. El jueves 11 de marzo solo hay seis respondidas; el sistema de gestión estuvo caído dos días. Su equipo acordó como meta no dejar vencer ninguna petición. Uno de los peticionarios llamó dos veces.',
   'Teniendo en cuenta el nivel C de orientación a resultados y el término de diez días del artículo 14, numeral 1, de la Ley 1755 de 2015, la actuación más ajustada es',
   ('repartir las diecinueve pendientes, proyectar usted varias y responder a más tardar el lunes 15, porque el C hace esfuerzo extra', 'Diez días hábiles desde el 2 de marzo vencen el lunes 15; reparte y se esfuerza por la meta del grupo.'),
   [('responder a más tardar el martes 23 de marzo, porque son peticiones de interés general y les corresponde el término de quince días', 'Aplica la regla general donde rige el término especial de los documentos.'),
    ('avisar el martes 16 de marzo que se responderá en veinte días más, porque el parágrafo del artículo 14 permite ampliar el plazo', 'El aviso debe darse antes del vencimiento, no después.'),
    ('dejar que cada profesional responda las suyas a medida que el sistema lo permita, porque cada uno responde por sus propios resultados', 'Renuncia a articular la meta del grupo: conducta del nivel D.')],
   'Ley 1755 de 2015, art. 14, num. 1 y parágrafo; ' + DIC + ': orientación a resultados, nivel C', lib='L1755', d=3, b=4, f='calculo',
   r='Petición de documentos: diez días hábiles desde el día siguiente; si no alcanza, aviso antes de vencer.', k='comp'),
 MQ('M52q19', 'Es el mismo equipo de Quibdó con la meta de cerrar 30 seguimientos al cumplimiento de sentencias en el semestre. Pero ahora, al cuarto mes, ya van 30 cerrados con buena calidad. Quedan 14 expedientes abiertos en el despacho y uno de los profesionales tiene los más complejos. La delegada no ha fijado metas nuevas. El aire acondicionado se dañó otra vez.',
   'Según el nivel C de orientación a resultados, que realiza y supera las metas del grupo de trabajo, la conducta que mejor lo evidencia ahora es',
   ('seguir con los expedientes abiertos y apoyar al profesional que tiene los complejos, porque el C supera la meta del grupo', 'El nivel C «Realiza y supera» las metas del grupo y promueve el trabajo en equipo.'),
   [('suspender los seguimientos restantes hasta el próximo semestre, porque la meta del grupo ya se cumplió y el nivel C no exige más', 'El nivel C no solo cumple: supera la meta.'),
    ('fijar por su cuenta las metas de toda la procuraduría regional, porque superar la meta del grupo obliga a fijar las de la dependencia', 'Silla ajena y nivel B: metas de la dependencia.'),
    ('pedir que se asignen al despacho recursos de otras procuradurías para metas mayores, porque el C compromete recursos para mejorarlas', 'Comprometer recursos para mejorar metas es el nivel A.')],
   DIC + ': orientación a resultados, niveles A, B y C', lib='DICCPJ', d=3, b=5, f='contrastado',
   r='Meta cumplida antes de tiempo: el nivel C la supera, con el equipo.', k='comp'),
 # ---------------- Pensamiento analítico (B)
 MQ('M52q20', 'En Popayán, usted vigila el cumplimiento de 85 fallos de tutela; en 40 las entidades obligadas están atrasadas. Las órdenes son de distinto tipo (citas, medicamentos, pagos, respuestas de fondo) y las entidades son nueve. Su equipo propone pedir más personal a la delegada. Un practicante redactó un resumen de prensa sobre el tema que no aporta datos de los expedientes.',
   'De acuerdo con el nivel B de pensamiento analítico que exige el cargo, la conducta que mejor lo evidencia es',
   ('separar los casos por entidad, tipo de orden y causa del atraso, y proponer acciones con metas medibles, porque el B resuelve desagregando', 'Conducta B: separa los componentes y propone soluciones «medibles y cuantificables».'),
   [('organizar la lista de los cuarenta casos e identificar algunas causas evidentes, porque el nivel B no exige un análisis más profundo', 'Organizar lo disponible e identificar algunas causas es el nivel C.'),
    ('decidir cambios en la estructura de la procuraduría con base en las causas que encuentre, porque el nivel B toma decisiones para la entidad', 'Decidir para la organización es nivel A y, además, no es su silla.'),
    ('pedir más personal a la delegada sin examinar los casos, porque el atraso se explica por el volumen de fallos que vigila el despacho', 'Concluye la causa sin análisis: no desagrega.')],
   DIC + ': pensamiento analítico, niveles A, B y C', lib='DICCPJ', d=3, b=4, f='mejor',
   r='Analítico B: parto el atraso por entidad, orden y causa, y propongo metas medibles.', k='comp'),
 MQ('M52q21', 'Le reparten en Riohacha una solicitud de conciliación con cuatro pretensiones (salarios, prestaciones, una sanción y los intereses) y cuarenta documentos anexos sin índice. La audiencia es en ocho días. La entidad convocada anunció que su comité estudiará el caso. El apoderado convocante escribe correos largos que repiten lo dicho en la solicitud.',
   'Según el nivel B de pensamiento analítico, que separa los componentes de una situación complicada y propone soluciones medibles, lo más adecuado antes de la audiencia es',
   ('separar cada pretensión, cruzarla con su prueba y cuantificar lo acreditado, porque el B desagrega y cuantifica', 'Desagrega por pretensión, la cruza con la prueba y cuantifica.'),
   [('valorar la solicitud en bloque según la impresión general de los documentos, porque la audiencia permitirá aclarar los detalles', 'Sin desagregación no hay análisis de nivel B.'),
    ('ordenar los documentos según llegaron y anotar los faltantes, porque el nivel B se cumple con organizar la información disponible', 'Organizar lo disponible es el nivel C.'),
    ('fijar de antemano la cifra que la entidad debería ofrecer, porque el análisis del procurador reemplaza la decisión de su comité', 'Silla ajena: la posición de la entidad la decide ella.')],
   DIC + ': pensamiento analítico, niveles B y C', lib='DICCPJ', d=3, b=4, f='mejor',
   r='Varias pretensiones: una por una, con su prueba y su cifra.', k='comp'),
 MQ('M52q22', 'Usted, procurador judicial I en Florencia, nota que los conceptos de uno de sus profesionales se demoran el doble que los del resto desde hace tres meses. No sabe si es por el tipo de asuntos que le reparten, por el tiempo que gasta en audiencias virtuales con mala conexión o por otra causa. El profesional nunca ha tenido llamados de atención. El despacho cambió de piso en agosto.',
   'Con base en el nivel B de pensamiento analítico y la función de dirigir y evaluar al personal a cargo, la conducta que mejor la expresa es',
   ('desagregar la carga por tipo de asunto, tiempos y causas, hablar con él y proponer ajustes medibles, porque el B desagrega', 'Separa los componentes del problema antes de concluir y propone soluciones medibles.'),
   [('iniciar de inmediato una actuación disciplinaria por la demora, porque la cifra de tiempos prueba por sí sola el incumplimiento del deber', 'Una cifra sin análisis no prueba la falta: concluye sin desagregar.'),
    ('identificar la causa más evidente, la conexión, y cambiarlo a audiencias presenciales, porque el B soluciona con la información que tiene', 'Solucionar con la información que tiene e identificar una causa es nivel C.'),
    ('esperar la evaluación del desempeño del semestre para ver si se repite, porque antes de esa fecha no es posible establecer la causa', 'Inacción: los datos ya permiten analizar el problema.')],
   DIC + ': pensamiento analítico, niveles B y C; OPEC 3PJ-EG, función 13', lib='DICCPJ', d=3, b=5, f='mejor',
   r='Bajo rendimiento: primero desagrego las causas; después propongo ajustes medibles.', k='comp'),
 MQ('M52q23', 'Vuelve el despacho de Popayán que vigila 85 fallos de tutela con 40 atrasados. Su análisis ya mostró que el atraso se concentra en las órdenes de «respuesta de fondo», porque cada profesional entiende distinto cuándo una respuesta de la entidad es de fondo y cuándo no. Las demás órdenes van al día. El practicante sigue sin aportar datos.',
   'Con ese hallazgo y según el nivel A de pensamiento conceptual que exige el cargo, la conducta que mejor lo evidencia ahora es',
   ('explicar al equipo el problema y fijar un lineamiento claro para valorar si una respuesta es de fondo, porque el A da directrices', 'Explica un problema complejo y deja un lineamiento preciso para atenderlo.'),
   [('volver a separar los cuarenta casos por entidad y por tipo de orden, porque el nivel A se cumple con desagregar mejor el problema', 'Desagregar es pensamiento analítico y ya se hizo.'),
    ('dejar que cada profesional aplique su propio entendimiento, porque los criterios distintos se compensan en el resultado del despacho', 'Mantiene el origen del atraso.'),
    ('conceptuar caso por caso sobre las respuestas de las entidades sin fijar un criterio común, porque así se analiza técnicamente cada uno', 'Conceptuar elemento por elemento es nivel B y no deja directriz.')],
   DIC + ': pensamiento conceptual, niveles A y B; pensamiento analítico, nivel B', lib='DICCPJ', d=3, b=5, f='contrastado',
   r='Cuando el análisis halla un criterio confuso, el conceptual A fija el lineamiento.', k='comp'),
 # ---------------- Impacto e influencia (A)
 MQ('M52q24', 'En una audiencia en un juzgado administrativo de Tunja, el perito de la entidad demandada y su apoderado, especialista en la materia, sostienen que un daño en una vía no se debió a la falta de mantenimiento. Usted, procurador judicial I, considera que la prueba muestra lo contrario. El juez le concede la palabra. En la sala hay estudiantes de un consultorio jurídico.',
   'Según el nivel A de impacto e influencia que exige el cargo, la conducta que mejor la evidencia en esa intervención es',
   ('rebatir con orden cada argumento técnico con la prueba que lo sustenta, porque el A convence a expertos contradictores', 'Nivel A: «Convence a expertos contradictores en temas complejos» y comunica fluida y convincentemente.'),
   [('anunciar que enviará luego un escrito con explicaciones claras y sencillas, porque el nivel A se cumple con soportar bien los informes', 'Soportar informes con explicaciones claras es conducta del nivel B, y llega tarde.'),
    ('repetir el argumento que le funcionó en otros procesos similares, porque el nivel A persuade apoyado siempre en la misma estrategia', 'Persuadir siempre con la misma estrategia es el nivel C.'),
    ('cuestionar la idoneidad del perito sin rebatir su dictamen, porque el nivel A gana la discusión desacreditando al contradictor', 'Ataca a la persona y no al argumento: no convence.')],
   DIC + ': impacto e influencia, niveles A, B y C', lib='DICCPJ', d=3, b=5, f='mejor',
   r='Influencia A: frente a expertos que me contradicen, argumento a argumento y con la prueba.', k='comp'),
 MQ('M52q25', 'En una audiencia de conciliación en Medellín, la entidad convocada informa que su comité de conciliación decidió no conciliar. Usted conoce cinco fallos recientes en los que esa misma entidad fue condenada por hechos iguales, con intereses y costas. La apoderada, experta en el tema, defiende la decisión. El convocante es un exfuncionario que viajó desde Turbo.',
   'Según el nivel A de impacto e influencia que exige el cargo, la conducta que mejor la evidencia frente a la apoderada es',
   ('exponer con sustento los fallos y el riesgo patrimonial e invitar a que el comité reconsidere, porque el A convence expertos', 'Argumenta con datos verificables ante una experta que lo contradice, sin decidir por la entidad.'),
   [('advertir que abrirá investigación disciplinaria al comité si no concilia, porque la influencia del procurador se apoya en sus atribuciones', 'Coacción, no influencia: la decisión de conciliar es de la entidad.'),
    ('entregar a la apoderada la lista de los fallos y dejar que saque sus conclusiones, porque el nivel A aporta datos a las posiciones de otros', 'Complementar con datos las posiciones de otros es el nivel D.'),
    ('convencer al convocante de aceptar la negativa contándole su propia experiencia, porque el nivel A convence con el ejemplo a seguir', 'Convencer con el ejemplo es el nivel C, y se dirige a quien no es el contradictor.')],
   DIC + ': impacto e influencia, niveles A, C y D', lib='DICCPJ', d=3, b=5, f='mejor',
   r='Influir no es amenazar: datos, riesgo y argumento ante el experto que se opone.', k='comp'),
 MQ('M52q26', 'Usted, procurador judicial I en Cartagena, detecta que los procuradores de la sede aplican criterios distintos para revisar acuerdos conciliatorios con un mismo tipo de entidad. Propone a la coordinación de la procuraduría delegada un criterio único. Dos coordinadores, con larga experiencia, se oponen porque creen que restaría autonomía. La reunión es en una semana y será virtual.',
   'De acuerdo con el nivel A de impacto e influencia, que emite conceptos seguidos y adoptados por la alta dirección, la conducta que mejor lo evidencia es',
   ('preparar un concepto que responda la objeción de autonomía y exponerlo de forma convincente para que la dirección lo adopte', 'Conducta A: conceptos «seguidos y adoptados por la alta dirección»; responde al contradictor experto.'),
   [('aplicar el criterio solo en su despacho sin presentarlo, porque convencer a coordinadores expertos no es tarea del procurador judicial', 'Renuncia a influir, que es lo que exige el nivel A.'),
    ('enviar a los coordinadores los datos que tiene y dejar que decidan sin exponer su posición, porque el A comparte información con otros', 'Repartir información para compartir es el nivel D.'),
    ('pedir a los demás procuradores de la sede que firmen su propuesta, porque el número de apoyos reemplaza la necesidad de argumentar', 'Sustituye el argumento por la presión del número.')],
   DIC + ': impacto e influencia, niveles A y D', lib='DICCPJ', d=3, b=5, f='mejor',
   r='Influencia A hacia arriba: concepto sustentado que responde la objeción y que la dirección adopta.', k='comp'),
 MQ('M52q27', 'Es la misma audiencia de Tunja sobre el daño en la vía, pero el hecho cambia: el juez pide al Ministerio Público explicar su posición a los representantes de la comunidad afectada, que no son expertos, desconfían del proceso y creen que la Procuraduría defiende a la entidad. El perito y el apoderado ya no intervienen. Los estudiantes del consultorio siguen en la sala.',
   'Según el nivel A de impacto e influencia, que comunica fluida y convincentemente sobre temas complicados, la conducta que mejor la evidencia es',
   ('traducir el problema técnico a un lenguaje claro sin perder rigor y responder sus dudas, porque el A comunica con fluidez', 'Comunica con fluidez lo complejo y responde a quien desconfía.'),
   [('repetir ante la comunidad la misma exposición técnica que hizo frente al perito, porque el nivel A persuade siempre con la misma estrategia', 'Usar siempre la misma estrategia describe el nivel C.'),
    ('entregar a la comunidad copia del dictamen pericial para que lo lea, porque el nivel A comparte información y deja que cada quien concluya', 'Repartir información es nivel D; no explica nada.'),
    ('pedir a la comunidad que confíe en la Procuraduría sin entrar en detalles, porque la investidura del agente basta para convencer', 'Apelar a la investidura no es influencia por argumentos.')],
   DIC + ': impacto e influencia, niveles A, C y D', lib='DICCPJ', d=3, b=5, f='contrastado',
   r='Mismo tema, otro público: el nivel A adapta el lenguaje sin perder rigor.', k='comp'),
 MQ('M52q28', 'Usted, procurador judicial I en Bucaramanga, quiere que su equipo adopte una plantilla de concepto con un apartado obligatorio de problema jurídico y valoración probatoria. Sus dos profesionales, con quince años de experiencia, se oponen: dicen que les quitará tiempo y que sus conceptos siempre han sido bien recibidos. Usted tiene datos de dos conceptos devueltos por imprecisión. El despacho renovó su archivo.',
   'Según el nivel A de impacto e influencia que exige el cargo y la función de dirigir al personal a cargo, la conducta que mejor lo evidencia es',
   ('mostrarles con los datos por qué el cambio mejora los conceptos, escuchar sus objeciones y responderlas hasta lograr que lo adopten', 'Convence a expertos contradictores con argumentos y datos, y atiende sus objeciones.'),
   [('imponer la plantilla por orden escrita sin explicaciones, porque como jefe del despacho no necesita convencer a su equipo de trabajo', 'Ordena sin influir: no es la conducta de esta competencia.'),
    ('aplicar él solo la plantilla para que lo imiten con el tiempo, porque el nivel A convence mostrando su ejemplo a seguir al equipo', 'Convencer con el ejemplo es el nivel C.'),
    ('circular la plantilla para que cada profesional decida si la usa, porque el nivel A reparte información y respeta el criterio ajeno', 'Repartir información es el nivel D.')],
   DIC + ': impacto e influencia, niveles A, C y D; OPEC 3PJ-EG, función 13', lib='DICCPJ', d=3, b=5, f='mejor',
   r='Equipo experto que se resiste: datos, escucha y respuesta a cada objeción.', k='comp'),
 ],
 [C('¿En qué orden van los niveles del diccionario?', 'De A (mayor) a D (menor).', DIC),
  C('¿Qué nivel de responsabilidad con la organización exige el cargo y qué añade?', 'B: contribuir a los objetivos y proponer estrategias de mejoramiento continuo.', DIC),
  C('¿Qué nivel de organización del trabajo exige y qué significa?', 'B: programar a mediano plazo según recursos y tiempo, y proyectar escenarios.', DIC),
  C('Investigación nivel B', 'Estudios conjuntos para proponer mejoramiento institucional; incorpora métodos; alianzas con instituciones educativas reconocidas.', DIC),
  C('Pensamiento conceptual nivel A', 'Explica problemas de alta complejidad y formula directrices; genera lineamientos claros y precisos.', DIC),
  C('Pensamiento conceptual: ¿qué diferencia B de C?', 'B conceptúa sobre elementos heterogéneos; C, sobre elementos homogéneos.', DIC),
  C('Pensamiento analítico nivel B', 'Resuelve problemas complicados desde su desagregación; propone soluciones medibles y cuantificables.', DIC),
  C('Orientación a resultados nivel C', 'Realiza y supera las metas de su grupo de trabajo; trabajo en equipo y esfuerzos adicionales.', DIC),
  C('Orientación a resultados: A, B y D', 'A: metas desafiantes en la entidad. B: metas de la dependencia. D: metas de sus propias funciones.', DIC),
  C('Impacto e influencia nivel A', 'Convence a expertos contradictores en temas complejos; sus conceptos los adopta la alta dirección.', DIC),
  C('Impacto e influencia: ¿qué es nivel C?', 'Persuadir en temas sencillos con la misma estrategia y convencer con el ejemplo.', DIC),
  C('¿Cuánto pesa la prueba comportamental para el nivel profesional?', '20 %, clasificatoria (conocimientos 70 % y antecedentes 10 %).', 'Res. 076 de 2026, arts. 18 y 20'),
  C('¿A quién se publica el resultado comportamental?', 'Solo a quienes superen el mínimo de 65 en conocimientos.', 'Res. 076 de 2026, art. 20'),
 ])

EX = {
'M52q01': '''**La regla.** La responsabilidad con la organización en nivel B: «Contribuye al desarrollo de los objetivos de la Entidad y propone estrategias de mejoramiento continuo», con la conducta «Busca permanentemente la mejora de los procesos institucionales» (Diccionario de Competencias de la PGN).

**Interpretación.** El nivel C resuelve lo que le asignan; el nivel A muestra resultados excepcionales y obtiene reconocimientos. El nivel B está en medio: cumple y, además, mira el problema que se repite y propone una mejora a quien puede adoptarla.

**En este caso.** Once audiencias perdidas por la misma causa son un patrón. Seguir dejando constancia es correcto, pero no corrige nada. Lo que expresa el nivel B es diseñar con el equipo un aviso previo a la entidad y proponerlo como mejora por el canal formal. El ascensor es relleno.

**Las trampas.** Seguir como hasta ahora es nivel C. Buscar reconocimientos es nivel A. Terminar el trámite cuando la entidad llegue sin decisión es un atajo para mostrar descongestión.''',
'M52q02': '''**La regla.** En nivel B, la responsabilidad con la organización propone mejoramiento continuo y «Busca permanentemente la mejora de los procesos institucionales». El nivel C se queda en buscar solución a los problemas que se le asignan.

**Interpretación.** Frente a un error propio, el nivel B lo asume, lo repara y aprende: introduce el control que evita que se repita. Quien firma el concepto es el procurador, no su asistente.

**En este caso.** El dato equivocado está en un concepto del Ministerio Público que el juez va a leer. Aunque el sentido no cambie, el error se corrige por escrito ante el juzgado. Contarlo al equipo y fijar una verificación cruzada de datos antes de radicar es la mejora del proceso. Las audiencias del día y el sistema de turnos son relleno.

**Las trampas.** «No cambia el sentido» es la misma conclusión con la razón equivocada: el expediente no puede conservar un dato falso. Corregir en silencio se queda en C. Pasar la culpa al asistente desconoce que el concepto es del procurador.''',
'M52q03': '''**La regla.** Responsabilidad con la organización, nivel B: contribuir a los objetivos y proponer mejoramiento continuo. El nivel D: «Cumple con los parámetros de calidad establecidos por la entidad». Cambiar instrumentos de la entidad por cuenta propia no es una conducta de este nivel.

**Interpretación.** Cuando un formato oficial produce un dato engañoso, el nivel B cumple el reporte en término, advierte la distorsión y propone el ajuste al dueño del formato. No lo reemplaza ni deja de reportar.

**En este caso.** Nueve fallos con cumplimiento parcial no caben en «cumplida» o «incumplida». Reportar con una nota explicativa evita la distorsión; proponer el campo nuevo a la delegada mejora el proceso para todos los despachos. La impresora compartida es relleno.

**Las trampas.** El formato propio es una extralimitación. Reportar sin más cumple los parámetros, que es el nivel D. Abstenerse de reportar es inacción y además incumple el plazo.''',
'M52q04': '''**La regla.** Organización en el trabajo, nivel B: «Programa, en escenarios de mediano plazo, la realización ordenada de eventos o actividades con base en disponibilidad de recursos y tiempo» y «Proyecta situaciones y escenarios futuros con aciertos». El nivel A planea a largo plazo y dicta normas de estandarización; el C coordina y hace seguimiento con indicadores.

**Interpretación.** Mediano plazo es, en un despacho, el trimestre o el semestre. Programar en B significa cruzar lo que viene (la agenda judicial) con lo que habrá (personas, tiempo).

**En este caso.** El procurador ya sabe en enero que tendrá 46 audiencias entre marzo y mayo y un profesional menos desde abril. Lo propio del nivel B es programar desde ya, repartir según esa ausencia y pedir apoyo por el canal formal antes de que llegue el pico. El cambio de computadores es relleno.

**Las trampas.** El plan a cinco años con estandarización para todas las procuradurías es nivel A y otra silla. El seguimiento semanal con indicador es nivel C. Atender sobre la marcha es inacción.''',
'M52q05': '''**La regla.** Organización en el trabajo, nivel B: programar «con base en disponibilidad de recursos y tiempo», incluidas las metas de su equipo.

**Interpretación.** Una meta programada se calcula con los recursos aptos para la tarea. Una meta «exigente» sin cálculo no es programación, y sumar a quien no puede hacer la tarea infla el resultado.

**Paso a paso.** Profesional 1: 2 días × 6 = 12 expedientes por semana. Profesional 2: 12 por semana. Total: 24 por semana. 192 ÷ 24 = 8 semanas.

**En este caso.** La meta realista es de ocho semanas. La secretaria sin formación jurídica no puede revisar el seguimiento de sentencias: es el dato de relleno. La casa arrendada tampoco influye.

**Las trampas.** Dieciséis semanas cuenta a un solo profesional. Cuatro semanas es una meta sin base en los recursos. Cinco semanas suma a la secretaria como si pudiera revisar expedientes.''',
'M52q06': '''**La regla.** El nivel B de organización del trabajo programa a mediano plazo con base en recursos y tiempo y «Proyecta situaciones y escenarios futuros con aciertos». El nivel C coordina y hace seguimiento con indicadores.

**Interpretación.** Cuando el escenario ya está anunciado, el nivel B no espera a vivirlo: lo traduce desde ya en agenda, personas, transporte y viáticos.

**En este caso.** Desde octubre se sabe que desde febrero habrá audiencias concentradas tres días por semana a dos horas de la sede. Proyectar el efecto, reprogramar las tareas de febrero con el equipo y prever el vehículo compartido y los viáticos es la conducta del nivel B. La cafetería es relleno.

**Las trampas.** Esperar a febrero es inacción. Pedir al juzgado que traslade las audiencias pone al procurador en la silla del juez, que es quien fija dónde se realizan. Medir con un indicador en febrero es nivel C y llega tarde.''',
'M52q07': '''**La regla.** Investigación, nivel B: «Diseña y realiza estudios conjuntamente para facilitar el funcionamiento de la entidad y para proponer planes y programas de mejoramiento institucional». El nivel A diseña estrategias para promover la investigación en la entidad; el C aporta información confiable a proyectos de la dependencia.

**Interpretación.** Tres rasgos del nivel B: estudio propio y no ajeno, hecho con otros (conjuntamente) y orientado a una propuesta de mejora.

**En este caso.** Los tres procuradores ven el mismo patrón y nadie sabe la causa. Proponer a los colegas un estudio conjunto de las actas, con variables comunes, para sustentar un plan de mejoramiento es exactamente la conducta del nivel B. Los escritorios nuevos son relleno.

**Las trampas.** La estrategia para toda la Procuraduría es nivel A. Enviar datos cuando los pidan es nivel C. Anotar el porcentaje sin análisis no busca ni evalúa información con dominio técnico, que es lo que define la competencia.''',
'M52q08': '''**La regla.** Investigación, nivel B: «Realiza alianzas con instituciones educativas reconocidas, para desarrollar nuevos modelos de investigaciones». La Ley 1952 de 2019, art. 38, num. 6, impone «Custodiar y cuidar la documentación e información que por razón de su empleo, cargo o función conserve bajo su cuidado» e impedir su utilización indebida.

**Interpretación.** La competencia y el deber se combinan: la alianza académica es deseable, pero se hace por el canal institucional y sin exponer información de terceros.

**En este caso.** Los expedientes tienen historias clínicas y datos de menores. Lo ajustado es tramitar la alianza formalmente y entregar solo datos anonimizados, y hacer el estudio con el semillero. El piso del despacho es relleno.

**Las trampas.** Entregar los expedientes completos viola el deber de custodia. Declinar desconoce la conducta de alianzas y el valor del seguimiento a sentencias. Limitarse a responder preguntas es aportar información a un estudio ajeno, nivel C.''',
'M52q09': '''**La regla.** Investigación se define como la «Capacidad para buscar información relevante y pertinente para analizarla y evaluarla con dominio técnico y experticia». Su nivel B «Incorpora elementos en la búsqueda de métodos aplicables a la investigación». El nivel D prepara las condiciones para recolectar datos; el A impulsa estudios sobre método en la entidad.

**Interpretación.** Sin método, el estudio se reduce a impresiones. En nivel B, el procurador define qué variables mirará y cómo escogerá las actas antes de leerlas.

**En este caso.** Trescientas actas no se resumen leyendo veinte al azar. Una matriz de variables (tipo de obligación, entidad, tiempo, causa) y una muestra con criterio permiten concluir con dominio técnico. Que la delegada no lo haya pedido no impide un estudio para proponer mejoras.

**Las trampas.** Confiar en la experiencia sin método falla la definición. Organizar carpetas es nivel D. El proyecto nacional sobre métodos es nivel A y excede el despacho.''',
'M52q10': '''**La regla.** El Diccionario de Competencias de la PGN describe investigación así: A «Diseña y ejecuta estrategias para promover la investigación en asuntos de interés para la Procuraduría»; B «Diseña y realiza estudios conjuntamente para facilitar el funcionamiento de la entidad y para proponer planes y programas de mejoramiento institucional»; C «Apoya metodológica y conceptualmente investigaciones…»; D «Prepara las condiciones que posibilitan la recolección y análisis de los datos…».

**Interpretación.** El verbo marca el nivel: promover en la entidad (A), estudiar conjuntamente y proponer (B), apoyar (C), preparar datos (D).

**En este caso.** La OPEC exige B: la descripción correcta es la de estudios conjuntos que terminan en planes de mejoramiento institucional.

**Las trampas.** Las cuatro hablan de investigar; la diferencia está en el alcance. Promover estrategias para toda la entidad suena «mejor», pero es el nivel A.''',
'M52q11': '''**La regla.** Pensamiento conceptual: «Es la capacidad de entender una situación o un problema a partir de los elementos que la conforman». Nivel A: «Explica problemas de alta complejidad y formula directrices para atenderlos». Nivel B: conceptúa sobre elementos heterogéneos con análisis técnico. Nivel C: elementos homogéneos. Nivel D: baja complejidad, aplicando soluciones ya generadas.

**Interpretación.** El nivel A tiene dos partes: explicar el todo con sus elementos y dejar una directriz para atenderlo. En un concepto ante el juez, esa directriz toma la forma de órdenes concretas y verificables que el Ministerio Público propone.

**En este caso.** Hay elementos técnicos (dos dictámenes), jurídicos (deberes de cada entidad) y sociales (la pesca). Integrarlos y proponer órdenes verificables es el nivel A. El aplazamiento por falta de energía es relleno.

**Las trampas.** Conceptuar elemento por elemento es nivel B. Quedarse en la calidad del agua es nivel C. Repetir un concepto anterior es nivel D y desconoce las particularidades del caso.''',
'M52q12': '''**La regla.** Pensamiento conceptual, nivel A: «Genera lineamientos claros y precisos que permiten entender situaciones o problemas específicos» y «Aclara situaciones o problemas que requieren una rigurosidad técnica y conceptual». La función 13 de la OPEC le asigna dirigir y evaluar al personal a cargo.

**Interpretación.** Cuando el mismo problema se resuelve de dos formas en el mismo despacho, el nivel A no corrige caso por caso: explica el problema y fija un lineamiento.

**En este caso.** Los conceptos contradictorios del mismo agente del Ministerio Público ya los notaron las partes. Un lineamiento interno, con fundamento técnico y explicado al equipo, resuelve el origen. La antigüedad de los profesionales es un dato de relleno que tienta a decidir por experiencia.

**Las trampas.** Corregir caso a caso deja el problema vivo. Tolerar criterios opuestos no es independencia, es inconsistencia. Adoptar el criterio del más antiguo sustituye el rigor por la antigüedad.''',
'M52q13': '''**La regla.** Pensamiento analítico: «Es la capacidad para descomponer un todo en sus partes o a establecer nexos o relaciones entre los componentes de un todo». Nivel B: «Separa los componentes de un problema o una situación complicada y propone soluciones acertadas medibles y cuantificables». Nivel C: organiza la información disponible e identifica algunas relaciones causa-efecto.

**Interpretación.** Este caso es el contraste del M52q11: los hechos son los mismos, pero el enunciado mide otra competencia. Ya no se pide la directriz (conceptual A) sino la desagregación (analítico B).

**En este caso.** Preparar el análisis de lo que cada actor debió hacer exige separar el vertimiento, la afectación de la pesca, los permisos y los deberes de cada entidad, y proponer soluciones que se puedan medir. El cambio de secretario es relleno.

**Las trampas.** Formular lineamientos departamentales es otra competencia y excede el caso. Identificar «algunas» causas es nivel C. Esperar un dictamen único es inacción: la contradicción entre dictámenes es justo lo que se desagrega.''',
'M52q14': '''**La regla.** Pensamiento conceptual, nivel A: «Aclara situaciones o problemas que requieren una rigurosidad técnica y conceptual» y «Explica problemas de alta complejidad y formula directrices para atenderlos».

**Interpretación.** Con información incompleta, el rigor se demuestra separando lo acreditado de lo que no lo está, explicando por qué la prueba que falta decide el asunto y diciendo qué la supliría. Un concepto categórico sobre lo no probado no es riguroso.

**En este caso.** Falta el contrato y los testimonios se contradicen en la fecha de entrega. El concepto de nivel A precisa qué está probado, qué no y qué prueba falta. El prestigio del apoderado es relleno.

**Las trampas.** El concepto sobre la versión «más verosímil» decide sin prueba. Abstenerse es inacción: también se conceptúa con información incompleta. Resumir hechos y pruebas sin explicar ni orientar no alcanza el nivel A.''',
'M52q15': '''**La regla.** Pensamiento conceptual en el Diccionario de Competencias de la PGN: A «Explica problemas de alta complejidad y formula directrices para atenderlos»; B «Conceptuar sobre situaciones o problemas constituidos por elementos heterogéneos»; C «Conceptúa sobre problemas o situaciones constituidos por elementos homogéneos»; D «Comprende problemas de baja complejidad necesarios para cumplir con sus funciones».

**Interpretación.** La escala avanza por complejidad: baja (D), homogénea (C), heterogénea (B) y alta complejidad con directrices (A).

**En este caso.** La OPEC exige A: la frase correcta es la que explica problemas de alta complejidad y formula directrices, con lineamientos claros y precisos.

**Las trampas.** Heterogéneos y homogéneos se confunden con facilidad: el B trabaja elementos distintos entre sí, el C elementos de la misma naturaleza. Ninguno de los dos formula directrices.''',
'M52q16': '''**La regla.** Orientación a resultados, nivel C: «Realiza y supera las metas propuestas para cumplir las labores de su grupo de trabajo», con «Promueve el trabajo en equipo como articulación de objetivos y metas propuestas» y «Hace esfuerzos adicionales para cumplir las metas asignadas». El nivel A fija metas que trascienden; el D asume la responsabilidad por los resultados de sus propias actividades.

**Interpretación.** La unidad del nivel C es el grupo. Tener lo propio al día no basta si la meta común se atrasa, y la meta no justifica rebajar la calidad.

**En este caso.** Van 12 de 30 al cuarto mes, con una carga desigual. Reunir al equipo, redistribuir y asumir algunos expedientes complejos es la conducta del nivel C. La donación de sillas es relleno.

**Las trampas.** Las actas genéricas sacrifican la calidad para mostrar la cifra. Ocuparse solo de lo propio es nivel D. Fijar una meta mayor cuando la actual va atrasada es nivel A y no resuelve el atraso.''',
'M52q17': '''**La regla.** Orientación a resultados: A «Establece, alcanza y supera los resultados esperados de metas desafiantes en la entidad»; B «Alcanza y supera las metas propuestas para la dependencia»; C «Realiza y supera las metas propuestas para cumplir las labores de su grupo de trabajo»; D «Alcanza las metas en desarrollo de sus funciones».

**Interpretación.** La escala va por el alcance de la meta: entidad (A), dependencia (B), grupo de trabajo (C) y funciones propias (D).

**En este caso.** El Procurador Judicial I tiene exigido el nivel C: la descripción correcta habla del grupo de trabajo y del trabajo en equipo.

**Las trampas.** En esta competencia el cargo pide un nivel más bajo que en otras. Escoger la meta desafiante en la entidad o la de la dependencia por «sonar mejor» es confundir el nivel exigido.''',
'M52q18': '''**La regla.** Ley 1755 de 2015, art. 14, num. 1: «Las peticiones de documentos y de información deberán resolverse dentro de los diez (10) días siguientes a su recepción». Parágrafo: si no es posible, la autoridad debe informarlo «antes del vencimiento del término», con los motivos y un plazo que no exceda el doble del inicial. Orientación a resultados C: trabajo en equipo y esfuerzos adicionales para la meta del grupo.

**Interpretación.** La meta del equipo (que no venza ninguna petición) coincide con el deber legal; el nivel C se ve en repartir y en asumir carga adicional.

**Paso a paso.** Radicación: lunes 1 de marzo de 2027. Días 1 a 4: martes 2 a viernes 5. Días 5 a 9: lunes 8 a viernes 12. Día 10: lunes 15 de marzo. No hay festivos en ese tramo (el siguiente es el lunes 22 de marzo).

**En este caso.** El jueves 11 quedan diecinueve peticiones y dos días hábiles. Repartirlas y proyectar varias usted mismo permite responder a más tardar el lunes 15. Las llamadas del peticionario son relleno.

**Las trampas.** El martes 23 aplica los quince días de la regla general. Avisar el 16 es tarde: el aviso va antes del vencimiento. Dejar que cada uno responda lo suyo es nivel D.''',
'M52q19': '''**La regla.** Orientación a resultados, nivel C: «Realiza y **supera** las metas propuestas para cumplir las labores de su grupo de trabajo» y «Promueve el trabajo en equipo». El nivel B se refiere a las metas de la dependencia y el A compromete recursos para metas desafiantes en la entidad.

**Interpretación.** Este caso contrasta con el M52q16: el hecho que cambia es que la meta ya se alcanzó. El nivel C no se detiene al cumplir: la supera, con el mismo grupo y sin salirse de su silla.

**En este caso.** Quedan 14 expedientes abiertos y un profesional con los más complejos. Seguir con ellos y apoyarlo es superar la meta del grupo. El aire acondicionado es relleno.

**Las trampas.** Suspender los seguimientos confunde cumplir con superar. Fijar metas para toda la regional es nivel B y silla ajena. Pedir recursos de otras procuradurías para metas mayores es el nivel A.''',
'M52q20': '''**La regla.** Pensamiento analítico, nivel B: «Resuelve problemas complicados, desde su desagregación», con «Separa los componentes de un problema o una situación complicada y propone soluciones acertadas medibles y cuantificables». Nivel C: organiza la información e identifica algunas relaciones causa-efecto. Nivel A: decide para la organización a partir de causas y efectos.

**Interpretación.** Un atraso masivo no se explica por una sola causa supuesta. El nivel B lo parte en componentes y solo entonces propone acciones con metas que se puedan medir.

**En este caso.** Cuarenta fallos atrasados, nueve entidades y cuatro tipos de órdenes: la desagregación por entidad, tipo de orden y causa muestra dónde actuar. El resumen de prensa del practicante es relleno.

**Las trampas.** Identificar algunas causas evidentes es nivel C. Decidir cambios en la estructura de la Procuraduría es nivel A y no le corresponde. Pedir más personal sin examinar los casos concluye la causa sin análisis.''',
'M52q21': '''**La regla.** Pensamiento analítico, nivel B: separa los componentes de una situación complicada y propone soluciones «medibles y cuantificables»; propone alternativas de solución a situaciones complejas. Nivel C: organiza la información disponible.

**Interpretación.** Una solicitud con varias pretensiones es un todo que se desarma: cada pretensión con la prueba que la soporta y con su cifra. Eso le permite al procurador llegar a la audiencia sabiendo qué está acreditado y cuánto representa.

**En este caso.** Cuatro pretensiones y cuarenta documentos sin índice: el análisis de nivel B las separa, cruza cada una con su prueba y cuantifica. Los correos repetitivos del apoderado son relleno.

**Las trampas.** Valorar en bloque es renunciar a desagregar. Ordenar documentos y anotar faltantes es nivel C. Fijar la cifra que la entidad «debería» ofrecer pone al procurador en la silla de la entidad, que decide su posición por medio de su comité.''',
'M52q22': '''**La regla.** Pensamiento analítico, nivel B: resolver problemas complicados desde su desagregación y proponer soluciones medibles. La función 13 de la OPEC asigna dirigir y evaluar al personal a cargo. El nivel C soluciona con la información que tiene e identifica algunas relaciones causa-efecto.

**Interpretación.** Una cifra de rendimiento no explica por sí sola su causa. Antes de cualquier medida, el nivel B separa los factores posibles y los verifica, incluida la conversación con el servidor.

**En este caso.** Las causas posibles son varias (tipo de asuntos, audiencias virtuales con mala conexión, otras). Desagregarlas, hablar con el profesional y proponer ajustes medibles es lo que pide el nivel B. El cambio de piso es relleno.

**Las trampas.** Abrir una actuación disciplinaria con solo la cifra concluye sin análisis. Elegir la causa más evidente y actuar sobre ella es nivel C. Esperar la evaluación del semestre es inacción cuando los datos ya están.''',
'M52q23': '''**La regla.** Pensamiento conceptual, nivel A: «Explica problemas de alta complejidad y formula directrices para atenderlos» y «Genera lineamientos claros y precisos». Pensamiento analítico, nivel B: desagregar el problema y proponer soluciones medibles.

**Interpretación.** Este caso contrasta con el M52q20. Ya se hizo el análisis y apareció un hallazgo nuevo: el atraso viene de un criterio que cada profesional entiende distinto. Lo que falta ahora no es desagregar más, sino explicar el problema y fijar el lineamiento.

**En este caso.** El nivel A explica con rigor cuándo una respuesta es de fondo y deja un lineamiento claro para el equipo. El practicante sin datos es relleno.

**Las trampas.** Volver a separar los casos es pensamiento analítico y ya se hizo. Dejar criterios dispares mantiene la causa del atraso. Conceptuar caso por caso sin criterio común es el nivel B de pensamiento conceptual.''',
'M52q24': '''**La regla.** Impacto e influencia: «Capacidad para incidir sobre las actitudes, opiniones o conducta de otros». Nivel A: «Convence a expertos contradictores en temas complejos» y «Comunica sus opiniones fluida y convincentemente sobre temas complicados». Nivel B (conductas): soporta sus informes con explicaciones claras y sencillas. Nivel C: persuade en temas sencillos apoyado siempre en la misma estrategia.

**Interpretación.** El nivel A se mide frente a quien sabe y lo contradice. Convencer es rebatir los argumentos con la prueba, no atacar a la persona.

**En este caso.** El perito y un apoderado especialista sostienen lo contrario. La intervención de nivel A rebate cada argumento técnico, con orden y con la prueba. Los estudiantes en la sala son relleno.

**Las trampas.** El escrito posterior es conducta de nivel B y no responde en la audiencia. Repetir el argumento de otros procesos es nivel C. Cuestionar al perito sin rebatir su dictamen no convence a nadie.''',
'M52q25': '''**La regla.** Impacto e influencia, nivel A: «Convence a expertos contradictores en temas complejos». Nivel C: «Convence con su ejemplo a seguir». Nivel D: «Complementa con nuevos datos las posiciones compartidas por otros».

**Interpretación.** Influir es incidir en la opinión del otro con argumentos. Usar la potestad disciplinaria para forzar un acuerdo no es influencia: es coacción, y además la decisión de conciliar es de la entidad.

**En este caso.** La apoderada, experta, defiende no conciliar. Exponer los cinco fallos y el riesgo patrimonial, e invitar a que el comité reconsidere, es la conducta de nivel A. El viaje del convocante desde Turbo es relleno emotivo.

**Las trampas.** Amenazar con investigación disciplinaria es contrario al deber. Entregar la lista y callar es nivel D. Convencer al convocante con el ejemplo es nivel C y se dirige a quien no es el contradictor.''',
'M52q26': '''**La regla.** Impacto e influencia, nivel A: «Emite opiniones y conceptos seguidos y adoptados por la alta dirección» y «Convence a expertos contradictores en temas complejos». Nivel D: «Reparte información para compartir».

**Interpretación.** El nivel A también se ejerce hacia arriba: lograr que la dirección adopte un criterio exige un concepto sustentado que se anticipe a la objeción del contradictor experto.

**En este caso.** Los coordinadores se oponen por la autonomía. Un concepto que responda esa objeción y una exposición convincente buscan que la dirección lo adopte. Que la reunión sea virtual es relleno.

**Las trampas.** Aplicarlo solo en su despacho renuncia a influir. Enviar datos sin posición es nivel D. Reunir firmas sustituye el argumento por la presión del número.''',
'M52q27': '''**La regla.** Impacto e influencia, nivel A: «Comunica sus opiniones fluida y convincentemente sobre temas complicados». Nivel C: «En temas sencillos persuade a otros apoyado siempre la misma estrategia». Nivel D: reparte información para compartir.

**Interpretación.** Este caso contrasta con el M52q24: el tema sigue siendo complejo, pero el público cambió. Ya no son expertos sino una comunidad que desconfía. El nivel A no repite la misma exposición: adapta el lenguaje sin perder rigor y responde las dudas.

**En este caso.** Traducir lo técnico a un lenguaje claro y responder a quien cree que la Procuraduría defiende a la entidad es la conducta del nivel A. Los estudiantes siguen siendo relleno.

**Las trampas.** Repetir la exposición técnica es, literalmente, la «misma estrategia» del nivel C. Entregar el dictamen es nivel D. Pedir confianza por la investidura no es convencer.''',
'M52q28': '''**La regla.** Impacto e influencia, nivel A: «Convence a expertos contradictores en temas complejos». Nivel C: «Convence con su ejemplo a seguir». Nivel D: «Reparte información para compartir». La función 13 de la OPEC asigna dirigir al personal a cargo.

**Interpretación.** Dirigir no excluye convencer. Con un equipo experto que se opone, el nivel A muestra datos, escucha las objeciones y las responde hasta lograr la adhesión, en vez de imponer.

**En este caso.** Los profesionales tienen quince años de experiencia y se resisten. Los dos conceptos devueltos por imprecisión son el dato que sostiene el argumento. El archivo renovado es relleno.

**Las trampas.** La orden sin explicación ejerce autoridad, pero no influencia. Aplicarla solo para que lo imiten es el ejemplo del nivel C. Circularla para que cada uno decida es nivel D.''',
}

ENSAYOS = [
E('P52', 'g2', 'Una semana en el despacho resuelta con las siete competencias del cargo', ['M52'], 8, '''
La prueba comportamental no pregunta qué dice el diccionario: pregunta qué haría usted. Esta lectura sigue una semana de un despacho de procuraduría judicial y resuelve cada problema en tres pasos: **hechos → competencia y nivel → conducta**. Las citas son del Diccionario de Competencias de la PGN.

## Los hechos

Usted es procurador judicial I para asuntos administrativos. Tiene dos profesionales y un asistente. El lunes encuentra cinco asuntos:

1. Una acción popular con dictámenes técnicos contradictorios en la que debe rendir concepto el viernes.
2. Sus dos profesionales resuelven en sentidos opuestos el mismo problema en las solicitudes de conciliación.
3. La meta del equipo para el semestre, cerrar 30 seguimientos de sentencias, va en 12 al cuarto mes.
4. En tres meses, una misma entidad ha llegado sin la decisión de su comité a varias audiencias.
5. El juzgado anuncia que desde el próximo trimestre hará audiencias concentradas fuera de la sede.

## Paso 1: ordenar la semana (organización del trabajo, B)

El nivel B «Programa, en escenarios de mediano plazo, la realización ordenada de eventos o actividades con base en disponibilidad de recursos y tiempo» y «Proyecta situaciones y escenarios futuros con aciertos».

**Decisión:** el concepto del viernes va primero en la agenda de la semana; el criterio dispar se atiende el martes, porque contamina los conceptos que siguen; la meta del semestre se revisa con el equipo el miércoles; y el anuncio del juzgado se traduce desde ya en un borrador de agenda del trimestre, con transporte y cargas. Planear cinco años o dictar estándares para todas las procuradurías sería nivel A y otra silla; revisar cada viernes un indicador sería nivel C.

## Paso 2: el concepto de la acción popular (pensamiento conceptual, A, y analítico, B)

Primero, el análisis. El nivel B de pensamiento analítico «Separa los componentes de un problema o una situación complicada y propone soluciones acertadas medibles y cuantificables». Usted pide a un profesional una matriz: qué dice cada dictamen, qué hizo y qué debió hacer cada entidad, qué está probado y qué no.

Después, el concepto. El nivel A de pensamiento conceptual «Explica problemas de alta complejidad y formula directrices para atenderlos». El concepto integra lo técnico, lo jurídico y lo social, y propone al juez órdenes concretas y verificables. Si falta una prueba, lo dice con precisión, en vez de concluir sobre la versión más verosímil: la conducta A «Aclara situaciones o problemas que requieren una rigurosidad técnica y conceptual».

**La diferencia que se pregunta:** desarmar el problema es analítico; explicarlo entero y dejar una directriz es conceptual.

## Paso 3: los criterios opuestos del equipo (pensamiento conceptual, A, e impacto e influencia, A)

Corregir cada proyecto no resuelve el origen. La conducta A «Genera lineamientos claros y precisos que permiten entender situaciones o problemas específicos». Usted redacta un lineamiento interno con su fundamento.

Uno de los profesionales, con muchos años de experiencia, no está de acuerdo. Aquí entra el nivel A de impacto e influencia: «Convence a expertos contradictores en temas complejos». No se impone por orden ni se convence «con el ejemplo» (eso es nivel C): se muestran los datos, se escuchan las objeciones y se responden.

## Paso 4: la meta del semestre (orientación a resultados, C)

El cargo exige el nivel C: «Realiza y supera las metas propuestas para cumplir las labores de su grupo de trabajo», con trabajo en equipo y «esfuerzos adicionales». Usted reúne al equipo, redistribuye los expedientes complejos y asume algunos.

No sirve cerrar seguimientos con actas genéricas para llegar a la cifra, ni ocuparse solo de lo propio (nivel D), ni fijar una meta nueva y más alta para toda la entidad (nivel A). Si la meta se cumple antes, el nivel C la supera con el mismo grupo.

## Paso 5: la entidad que llega sin decisión (responsabilidad, B, e investigación, B)

Dejar constancia en cada audiencia es nivel C. El nivel B de responsabilidad «propone estrategias de mejoramiento continuo»: usted diseña un aviso previo a la entidad y lo propone por el canal formal.

Si el patrón se repite en los despachos vecinos, el nivel B de investigación «Diseña y realiza estudios conjuntamente… para proponer planes y programas de mejoramiento institucional»: un estudio con sus colegas, con variables comunes y una muestra con criterio. Si una universidad ofrece apoyo, la alianza se hace por el canal institucional y con datos anonimizados, porque la Ley 1952 de 2019, art. 38, num. 6, obliga a custodiar la información.

## Las trampas que se repiten

- **El nivel vecino:** la conducta buena pero de otro nivel (conceptuar elemento por elemento cuando piden A; fijar metas de la entidad cuando piden C).
- **La competencia vecina:** desagregar cuando piden directriz, o al revés.
- **La silla ajena:** decidir por el juez, por el comité de la entidad o por la delegada.
- **La inacción** disfrazada de prudencia: esperar el dictamen único, la evaluación del semestre o que el expediente se complete solo.
- **La presión en lugar del argumento:** amenazar con lo disciplinario, apelar a la investidura, reunir firmas.

> Para recordarlo: **organizo (B), desarmo (analítico B), explico y dejo directriz (conceptual A), convenzo al experto (influencia A), empujo la meta del grupo (resultados C), propongo mejoras (responsabilidad B) y estudio con otros (investigación B).**
'''),
E('P00', 'metodo', 'Cómo resolver un caso de tercer nivel en el examen del Procurador Judicial I', ['M52', 'M31'], 8, '''
Un caso de tercer nivel no se responde con memoria. Trae varios hechos, algunos de relleno; mezcla una regla con su excepción; y ofrece cuatro opciones que suenan razonables. Tres fallan por una razón concreta. Este método sirve para encontrarla.

## El método en ocho pasos

1. **Lea primero el enunciado (la frase incompleta).** Le dice qué le piden: una actuación, un término, una competencia, una conducta de cierto nivel. Leer el caso después, sabiendo qué busca, ahorra tiempo.
2. **Identifique la silla.** Usted es el **agente del Ministerio Público**: no es el juez que decide, ni el apoderado de una parte, ni la entidad vigilada. Pregúntese qué puede hacer un procurador judicial en ese momento del trámite.
3. **Formule el problema jurídico** en una pregunta corta: «¿vence el término el día 15 o el 23?», «¿esta conducta es del nivel A o del B?».
4. **Ubique la regla y su excepción.** Casi todos los casos difíciles giran sobre una regla general desplazada por una especial, o sobre un supuesto que activa una excepción.
5. **Separe el hecho decisivo de los de relleno.** El municipio, la profesión, el piso del edificio o la llamada insistente de una parte casi nunca deciden. Lo que decide es la fecha, la clase de petición, el tipo de prueba, quién es competente.
6. **Valore la prueba.** ¿Qué está acreditado y qué no? ¿Quién tenía la carga? ¿La prueba que falta es la que decide?
7. **Descarte por tipo de distractor:**
   - **Competencia ajena:** la actuación existe, pero le toca a otro (el juez, la entidad, la delegada).
   - **Regla general donde rige la excepción:** aplica el término o la consecuencia de la regla general a un supuesto especial.
   - **Misma conclusión, razón equivocada:** llega al resultado correcto por un fundamento falso; en el examen vale lo mismo que una respuesta incorrecta.
   - **Inacción:** esperar, abstenerse, dejarlo para después, cuando la norma o la competencia exige actuar ya.
   - **Silla equivocada:** resolver como juez, como apoderado o como la entidad vigilada.
8. **Elija la actuación más ajustada.** Entre dos opciones válidas, la mejor es la que cumple la función del Ministerio Público, a tiempo y con fundamento.

## Caso resuelto 1: un término con regla y excepción

*El lunes 1 de marzo de 2027 un ciudadano pide a su despacho copia de un acta de conciliación. El jueves 11 de marzo un profesional le dice que no alcanzarán a tenerla lista porque el expediente está en el archivo de otra sede, y propone responder «cuando llegue», dentro de los quince días de toda petición. El peticionario es concejal de un municipio vecino.*

**Enunciado:** «De acuerdo con el artículo 14 de la Ley 1755 de 2015, lo que corresponde es…»

- **Silla:** usted es la autoridad que debe responder la petición.
- **Problema jurídico:** ¿qué término rige y qué hacer si no se alcanza?
- **Regla y excepción:** la regla general es de quince días; la petición de documentos tiene un término especial de diez días (num. 1). El parágrafo permite informar la demora, pero **antes del vencimiento**, con los motivos y un plazo que no exceda el doble del inicial.
- **Hecho decisivo:** es una petición de documentos. Que el peticionario sea concejal es relleno.
- **Cálculo:** diez días hábiles contados desde el martes 2 de marzo vencen el **lunes 15 de marzo** (no hay festivos en ese tramo).
- **Descarte:**
  - «Responder dentro de quince días»: regla general donde rige la especial.
  - «Avisar el 16 que se responderá luego»: el aviso llega después del vencimiento.
  - «Esperar a que llegue el expediente»: inacción.
- **Respuesta:** pedir de inmediato el expediente y, si no se alcanza a responder, informar al peticionario antes del lunes 15, con los motivos y un nuevo plazo que no supere el doble del inicial.

## Caso resuelto 2: una conducta de competencia comportamental

*En una acción popular con dos dictámenes contradictorios, usted debe rendir concepto. El enunciado dice: «Según el nivel A de pensamiento conceptual que exige el cargo, la conducta que mejor lo evidencia es…».*

- **Silla:** agente del Ministerio Público que conceptúa; el juez decide.
- **Problema:** ¿qué conducta corresponde al nivel A de esa competencia?
- **Regla:** el Diccionario de Competencias de la PGN describe el nivel A como «Explica problemas de alta complejidad y formula directrices para atenderlos»; el B conceptúa sobre elementos heterogéneos; el C, sobre homogéneos.
- **Hecho decisivo:** el problema mezcla lo técnico, lo jurídico y lo social. Que la audiencia anterior se haya aplazado es relleno.
- **Descarte:**
  - Conceptuar elemento por elemento: nivel vecino (B).
  - Separar el problema en partes y proponer soluciones medibles: competencia vecina (pensamiento analítico).
  - Repetir el concepto de otro proceso: nivel D.
  - Proponer la sentencia como si fuera el juez: silla equivocada.
- **Respuesta:** explicar el problema integrando sus elementos y proponer al juez órdenes concretas y verificables.

## Cinco hábitos para el día del examen

- Si dos opciones dicen lo mismo, mire el **«porque»**: la razón suele ser lo que distingue la correcta.
- Desconfíe de la opción que **promete demasiado** (decidir por otros, fijar reglas para toda la entidad).
- Desconfíe también de la opción **prudente que no hace nada**.
- Cuente los términos **desde el día siguiente** y en días hábiles, con los festivos.
- No se quede en una pregunta: márquela, siga y vuelva al final.

> Para recordarlo: **enunciado → silla → problema → regla y excepción → hecho decisivo → prueba → descarte → la actuación más ajustada.**
'''),
]
