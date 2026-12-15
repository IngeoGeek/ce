# -*- coding: utf-8 -*-
"""Paquete E · M26 Competencias comportamentales del Sustanciador 4SU-11 (Convocatoria 234-2026).
Definiciones, niveles y conductas copiados del Diccionario de Competencias de la PGN (PDF del enlace oficial, leído por
WebFetch el 15 dic. 2026; el sitio no se pudo descargar directamente). Formato de la prueba: Resolución 076 de 2026,
arts. 18 a 20 (normograma de la PGN) y guía de pruebas del concurso 2012-2013. Casos propios; no se copian bancos ajenos.
Fechas calculadas con Python, con los festivos de 2027."""
from _h import MOD, MQ, L, C, T

DIC = 'Diccionario de Competencias de la PGN'

M26 = MOD('M26', '24', 'Competencias comportamentales del Sustanciador',
 'Las cinco competencias de la OPEC 4SU-11 con su nivel (cuatro en B y una en C), cómo puede venir la prueba y casos de juicio en la procuraduría judicial',
 '#F3E1F7', 'oficial', [1, 3, 7, 9, 13, 15], 'Competencias comportamentales de la OPEC', 2,
 [L('M26l1', 'Las dos competencias comunes: responsabilidad y organización (nivel B)', '''
El **Diccionario de Competencias de la PGN** forma parte del Manual de funciones adoptado con la Resolución 253 de 2012. Gradúa cada competencia en cuatro niveles y lo dice así: «Los niveles están en orden **decreciente** comenzando con la **A (mayor nivel)** hasta la **D (menor nivel)**».

| Competencia de su OPEC | Nivel | Lo que significa en una frase |
|---|---|---|
| Responsabilidad con la organización | **B** | Cumplir y además **mejorar los procesos** |
| Organización del trabajo | **B** | **Programar a mediano plazo** con los recursos y el tiempo que hay |
| Gestión de la información | **B** | **Procesar, consolidar y valorar** la información, con prudencia |
| Cumplimiento de parámetros de trabajo | **C** | **Acatar** las normas de la dependencia y las pautas del jefe inmediato |
| Objetividad | **B** | **Aportar criterios técnicos** y decidir con datos |

**Responsabilidad con la organización.** «Capacidad para asumir con compromiso los objetivos de la Procuraduría General de la Nación o aquellos que le son asignados».

| Nivel | Texto del diccionario |
|---|---|
| **B (el suyo)** | «Contribuye al desarrollo de los objetivos de la Entidad y propone estrategias de mejoramiento continuo». Conductas: «Enfoca su actividad hacia el cumplimiento de los objetivos de la institución» y «Busca permanentemente la mejora de los procesos institucionales» |
| C (debajo) | «Dirige su trabajo a la obtención de resultados» y «Busca solución a los problemas o situaciones que le asignen» |

En la procuraduría judicial: resolver el expediente que le tocó es nivel C; el nivel B añade **ver el problema que se repite y proponer cómo evitarlo** (una lista de chequeo, un control, un ajuste del formato), por el canal formal y sin decidir lo que no le toca.

**Organización del trabajo** (en el diccionario, «Organización en el trabajo»). «Capacidad para realizar actividades siguiendo procesos, procedimientos, estándares o criterios establecidos o adoptados».

| Nivel | Texto del diccionario |
|---|---|
| **B (el suyo)** | «Programa, en escenarios de mediano plazo, la realización ordenada de eventos o actividades con base en disponibilidad de recursos y tiempo». Conductas: «Programa las metas estratégicas de su área o de su equipo» y «Proyecta situaciones y escenarios futuros con aciertos» |
| C (debajo) | «Coordina y hace seguimiento a las actividades o tareas propias o de otros a la luz de estándares o indicadores» |
| A (encima) | «Planea, en escenarios de largo plazo…» y «Dicta normas sobre estandarización…» para la entidad |

En la práctica: ver venir las vacaciones del procurador, el pico de solicitudes o la audiencia virtual con un convocado sin buena señal, y **dejar programado** lo que hay que hacer, con fechas realistas según la gente y el tiempo disponibles.

> Para recordarlo: **B en responsabilidad = cumplo y propongo mejoras. B en organización = programo a mediano plazo y me anticipo, con lo que hay.**
''', rec='Escala de A (mayor) a D (menor). Responsabilidad B: objetivos de la entidad y mejora de procesos. Organización B: programar a mediano plazo según recursos y tiempo, y proyectar escenarios.',
   trampa='Creer que el nivel B pide resultados excepcionales o dictar normas para toda la entidad: eso es nivel A.', fuentes=['DICCSU', 'R253']),
  L('M26l2', 'Gestión de la información y objetividad (nivel B)', '''
**Gestión de la información.** «Capacidad para acceder, evaluar y utilizar información relevante y pertinente. La relación con la información esta determinada por la **mesura y la prudencia** y por los **lineamientos que determine la entidad**».

| Nivel | Texto del diccionario |
|---|---|
| **B (el suyo)** | «Procesa y evalúa información para el desarrollo de las actividades o procesos laborales». Conductas: «**Diseña y organiza bases de datos** disponibles para un grupo determinado con información que recibe de diferentes medios» y «**Consolida y valora** la información necesaria para el óptimo desarrollo de sus funciones» |
| C (debajo) | «Solicita los datos necesarios para el desarrollo de sus tareas» |

Dos caras de la misma competencia:
- **Orden:** unificar en una base lo que llega por correo, por ventanilla y por el sistema, sin reemplazar el registro oficial (funciones 3 y 13 de su OPEC).
- **Prudencia:** mostrar el expediente solo a quien legalmente puede examinarlo (función 9), no enviar datos de más (la información clasificada, como la de salud de una persona, la protege la Ley 1712 de 2014, art. 18) y avisar de inmediato un error de envío. La Ley 1952 de 2019 (art. 38, num. 6) exige custodiar la información e impedir su uso indebido.

**Objetividad.** «Capacidad para adoptar posiciones basadas en **criterios cuantitativos**».

| Nivel | Texto del diccionario |
|---|---|
| **B (el suyo)** | «Aporta criterios técnicos para la ejecución de actividades laborales». Conductas: «**Evalúa y pondera la información** que lo lleva a tomar decisiones» y «**Propone soluciones técnicas para anticiparse** a los problemas» |
| C (debajo) | «Considera todas las ventajas y desventajas antes de proponer nuevos criterios y soluciones» |
| D | «Realiza su actividad laboral con base en hechos y datos» |

En un caso, la respuesta objetiva **verifica la fuente** (radicado, constancia, acta) antes de concluir, **no se deja mover por la insistencia** de una parte y, cuando ve un patrón en las cifras, **propone una medida técnica** que lo prevenga.

> Para recordarlo: **información = ordenar, consolidar y cuidar. Objetividad = pesar los datos, no las voces, y anticiparse con una propuesta técnica.**
''', rec='Gestión de la información B: diseñar bases de datos para el grupo y consolidar y valorar información, con mesura y prudencia. Objetividad B: evaluar y ponderar la información y proponer soluciones técnicas para anticiparse.',
   trampa='Confundir objetividad con frialdad: no se trata de negarse a atender, sino de decidir con datos verificados.', fuentes=['DICCSU', 'L1952', 'L1712']),
  L('M26l3', 'Cumplimiento de parámetros de trabajo: la única en nivel C', '''
**Definición.** «Capacidad para aplicar en sus labores la normatividad interna o externa».

| Nivel | Lo que dice el diccionario | ¿Se lo piden? |
|---|---|---|
| A | «Modifica los procedimientos de trabajo para alinearlos con las políticas y principios de la entidad» | No |
| B | «Define objetivos para su equipo de trabajo alineados con procedimientos definidos» | No |
| **C** | «Aplica directrices para conseguir objetivos de su dependencia». Conductas: «**Acata las normas y reglamentación** que rigen el quehacer para su dependencia» y «**Sigue pautas definidas por sus jefes inmediatos** para el cumplimiento de objetivos de su dependencia» | **Sí** |
| D | «Sigue las normas y procedimientos establecidos para el desarrollo de tareas operativas» | Es el piso |

**Tres reglas para los casos:**
1. **Acatar no es discutir primero.** Si el procedimiento nuevo le parece mejorable, lo aplica y propone el cambio al procurador (eso ya es responsabilidad B).
2. **Las pautas que se siguen son las legítimas.** La Ley 1952 de 2019 (art. 38, num. 1) manda cumplir «las órdenes superiores legítimas». Si una pauta del despacho choca con la ley (por ejemplo, negarse a recibir una petición, que prohíben la Ley 1437, art. 9, y la Ley 1755, art. 15), aplica la ley y lo informa al jefe.
3. **No es su silla cambiar el procedimiento** ni fijar los objetivos del equipo: eso es nivel A o B de esta competencia, y en la procuraduría judicial le corresponde al procurador.

| Situación | Conducta de nivel C |
|---|---|
| Circular nueva sobre plantillas de citación | La usa desde el día en que rige |
| El procurador fija el orden de las audiencias | Lo respeta aunque una parte presione |
| Pauta interna contraria a la ley | Aplica la ley, atiende y avisa al procurador |

> Para recordarlo: **C = acato las normas de mi dependencia y sigo las pautas legítimas de mi jefe inmediato; no las cambio por mi cuenta.**
''', rec='Cumplimiento C: acatar las normas de la dependencia y seguir las pautas del jefe inmediato. Solo las legítimas; mejorar se propone, no se impone.',
   trampa='Escoger la opción que «define objetivos del equipo» o «modifica el procedimiento»: suena mejor, pero es otro nivel y otra silla.', fuentes=['DICCSU', 'L1952', 'L1437', 'L1755']),
  L('M26l4', 'Cómo puede venir la prueba comportamental', '''
**Lo que dice la Resolución 076 de 2026:**

| Regla | Artículo |
|---|---|
| Las pruebas comportamentales son escritas y se aplican **el mismo día a todos los aspirantes** | Art. 18 |
| La de conocimientos es **eliminatoria**: se aprueba con **65** o más; pesa **60 %** en el nivel técnico | Art. 19 |
| La comportamental es escrita y **clasificatoria**, pesa **20 %**, y sus resultados **solo se publican a quienes superen** el mínimo de conocimientos | Art. 20 |
| El detalle de la calificación se da a conocer en la **guía de orientación** al aspirante | Art. 18 |

La resolución **no fija el formato** de las preguntas. Mientras sale la guía de 2026, sirve como referencia la del concurso anterior de la PGN (2012-2013).

**El formato de 2012-2013: elección forzada por pares.**
- Cada ítem trae **dos frases** y usted reparte **3 puntos** entre ellas: 3-0 (A), 0-3 (B), 2-1 (C) o 1-2 (D).
- **Parte positiva:** ambas frases son buenas; el puntaje más alto va a la conducta que usted **más valora** o con la que más se identifica.
- **Parte negativa:** ambas frases son indeseables; el puntaje más alto va a la frase con la que se identifica **menos**.
- Los ítems se construyen con las competencias del manual de cada empleo. En esa guía, una parte de la prueba medía competencias comunes (entre ellas responsabilidad con la organización y organización del trabajo) y el resto, las propias del cargo.

**Si viene como juicio situacional (caso con cuatro opciones):**
1. Ubique la competencia y el nivel que la pregunta mide.
2. Descarte la **inacción**, el **atajo** que se salta el procedimiento, la **silla ajena** (decidir lo que es del procurador o de otra autoridad) y el **nivel equivocado** (quedarse en D o subir a A).
3. Entre dos buenas, prefiera la que **resuelve, deja registro y propone mejora** por el canal formal.

**Para cualquier formato:** responda de forma coherente y realista; una misma conducta puede aparecer en varios ítems con otras palabras.

> Para recordarlo: **comportamental = 20 %, clasificatoria, solo cuenta si pasa conocimientos con 65. Elección forzada: 3 puntos por par; en la parte negativa, más puntos a lo que menos lo describe.**
''', rec='Res. 076: comportamental escrita, clasificatoria, 20 %, publicada solo a quien pasa conocimientos (65). Guía 2012-2013: pares de frases con 3 puntos; en la parte negativa, más puntos a la frase que menos lo identifica.',
   trampa='En la parte negativa, dar más puntos a la frase que más se le parece: se invierte la regla.', fuentes=['R076', 'GUIA12', 'DICCSU']),
 ],
 T('Competencias del Sustanciador 4SU-11',
   T('!Escala del diccionario', 'A mayor · D menor', 'Cuatro en B, una en C'),
   T('!Comunes (B)', 'Responsabilidad: objetivos y mejora de procesos', 'Organización: programar a mediano plazo con recursos y tiempo'),
   T('!Información y datos (B)', 'Gestión de la información: bases de datos, consolidar, prudencia', 'Objetividad: ponderar datos y proponer soluciones técnicas'),
   T('!Parámetros (C)', 'Acatar normas de la dependencia', 'Seguir pautas legítimas del jefe inmediato', 'No cambiar el procedimiento por su cuenta'),
   T('Prueba', '20 % clasificatoria', 'Solo si pasa conocimientos (65)', 'Posible elección forzada: 3 puntos por par')),
 [
 # ---------------- Responsabilidad con la organización (B)
 MQ('M26q01', 'La sustanciadora de la Procuraduría 158 Judicial II para Asuntos Administrativos de Bucaramanga revisa las 18 solicitudes de conciliación que le repartieron en el mes. Nota que 9 llegaron sin el poder o sin los anexos del formato, y que en cada una el despacho tuvo que requerir al convocante, lo que retrasó las audiencias. Ella ya proyectó los requerimientos de todas. El despacho queda en el tercer piso del edificio y comparte sala con otra procuraduría.',
   'Desde la responsabilidad con la organización en el nivel B que exige su OPEC, la conducta que mejor la refleja, además de los requerimientos ya hechos, es',
   ('proponer al procurador una lista de chequeo para el usuario al radicar, porque el nivel B busca mejorar los procesos y no solo lo asignado', 'Nivel B: «Busca permanentemente la mejora de los procesos institucionales» y propone mejoramiento continuo.'),
   [('seguir requiriendo uno a uno los anexos faltantes como hasta ahora, porque el nivel B se cumple al resolver bien cada asunto', 'Resolver lo asignado es nivel C; el B añade la mejora del proceso.'),
    ('dar trámite a las solicitudes incompletas sin requerir los anexos, porque así se evitan los retrasos y se cumplen las metas de la dependencia', 'Atajo: se salta el procedimiento para mostrar rapidez.'),
    ('publicar en la cartelera una lista propia de requisitos que el despacho exigirá desde mañana, porque mejorar el proceso es su responsabilidad', 'Mejora impuesta sin el procurador: extralimitación.')],
   DIC + ': responsabilidad con la organización, nivel B', lib='DICCSU', d=2, b=5, f='mejor',
   r='Responsabilidad B: resuelvo lo mío y propongo, por el canal formal, cómo evitar que el problema se repita.', k='comp'),
 MQ('M26q02', 'El sustanciador de la Procuraduría 23 Judicial I para Asuntos Civiles de Tunja registró en el sistema de información que una audiencia se haría el miércoles 14 de abril de 2027, pero el auto del procurador la fijó para el jueves 15. Lo descubre el martes 6 de abril al preparar la agenda semanal. Las citaciones ya salieron con la fecha correcta. Ese día también llegaron dos memoriales de otro proceso.',
   'Desde la responsabilidad con la organización que su OPEC exige en nivel B, frente a su propio error en el registro lo más adecuado es',
   ('corregir el registro según el procedimiento, informar al procurador y proponer verificar el registro contra el auto antes de cerrarlo', 'Asume el error con transparencia y propone una mejora del proceso.'),
   [('corregir el registro sin comentarlo con nadie, porque las citaciones salieron bien y el error no alcanzó a afectar a ninguna de las partes citadas', 'Corrige, pero oculta el error y no aprende del proceso.'),
    ('dejar el registro como está hasta que pase la audiencia, porque para las partes vale la fecha del auto y de la citación', 'Inacción: el sistema debe reflejar el estado real (función 13).'),
    ('pedir a la oficina de tecnología que cambie el dato y revise el sistema, porque un registro que permite ese error es una falla técnica del aplicativo', 'Traslada a otra área un error propio que él puede corregir.')],
   DIC + ': responsabilidad con la organización, nivel B', lib='DICCSU', d=1, b=4, f='mejor',
   r='Error propio: lo corrijo, lo informo y propongo el control que lo habría evitado.', k='comp'),
 MQ('M26q03', 'La Procuraduría adoptó un procedimiento nuevo para cargar las actuaciones al expediente electrónico. En la Procuraduría 72 Judicial I Penal de Cali, el sustanciador lo aplica desde hace un mes y comprueba que un paso obliga a cargar dos veces el mismo documento, lo que le toma unos veinte minutos por expediente. Dos compañeros volvieron al método anterior. El procurador está de comisión en Popayán dos días.',
   'Desde la responsabilidad con la organización en el nivel B, la actuación del sustanciador que mejor responde a lo que exige su OPEC es',
   ('seguir el procedimiento nuevo y reportar la duplicidad por el canal formal, con ejemplos y una propuesta de ajuste, para que el área dueña lo revise', 'Cumple y busca la mejora del proceso por el canal adecuado.'),
   [('volver al método anterior como sus compañeros mientras alguien corrige el paso duplicado, porque así se recupera el tiempo perdido', 'Abandona el procedimiento adoptado: atajo.'),
    ('suprimir el paso duplicado en los expedientes del despacho y explicarlo al procurador a su regreso, porque el cambio mejora un proceso institucional', 'Modificar el procedimiento por su cuenta no es su silla.'),
    ('seguir el procedimiento nuevo sin comentar la duplicidad, porque el nivel B exige cumplir con disciplina los procedimientos adoptados por la entidad', 'Cumplir sin proponer la mejora se queda por debajo del nivel B.')],
   DIC + ': responsabilidad con la organización, nivel B', lib='DICCSU', d=2, b=5, f='mejor',
   r='Procedimiento con fallas: lo aplico, lo documento y propongo el ajuste a quien lo puede cambiar.', k='comp'),
 MQ('M26q04', 'El lunes 1 de febrero de 2027 se radicó en la Procuraduría 30 Judicial II para Asuntos Administrativos de Neiva una petición de copias de un acta de conciliación. El procurador está de comisión hasta el miércoles 17 de febrero. El jueves 11 de febrero, la sustanciadora advierte que la respuesta no se ha proyectado. Ese mismo día debe asistir a una capacitación de dos horas sobre el expediente electrónico.',
   'De acuerdo con el término de diez días hábiles que fija el artículo 14 de la Ley 1755 de 2015 para las peticiones de documentos, lo que corresponde es',
   ('proyectar hoy la respuesta y avisar al procurador que vence el lunes 15 de febrero, para que se firme o se decida quién la firma antes de esa fecha', 'Diez días hábiles desde el 2 de febrero: vence el 15. Se anticipa al vencimiento.'),
   [('proyectar la respuesta y dejarla lista para el miércoles 17, porque el término de la petición se suspende mientras el procurador está en comisión', 'La comisión del procurador no suspende el término legal.'),
    ('proyectar la respuesta para firmar a más tardar el viernes 12 de febrero, porque el término de diez días se cuenta desde el día de la radicación', 'El término se cuenta desde el día siguiente: el 12 sería el día noveno.'),
    ('proyectar la respuesta con calma hasta el lunes 22 de febrero, porque toda petición tiene quince días hábiles para resolverse de fondo', 'Quince días es la regla general; las de documentos tienen diez.')],
   'Ley 1755 de 2015, art. 14, num. 1; ' + DIC + ': responsabilidad con la organización, nivel B', lib='L1755', d=3, b=4, f='calculo',
   r='Petición de documentos: diez días hábiles desde el día siguiente; la ausencia del jefe no suspende el término.', k='comp'),
 MQ('M26q05', 'En la Procuraduría 12 Judicial I para Asuntos de Familia de Villavicencio quedó vacante el cargo de sustanciador. El procurador pide al sustanciador de la Procuraduría 13 Judicial I, que comparte sede y tiene sus asuntos al día, que apoye durante tres semanas el control de las audiencias de la 12, sin descuidar las suyas. El servidor preferiría no hacerlo porque teme quedarse sin tiempo. La sede cambió de horario de ingreso en enero.',
   'Teniendo en cuenta la responsabilidad con la organización en nivel B y la función de su OPEC sobre las demás asignadas acordes con el nivel, lo más adecuado es',
   ('aceptar el apoyo y acordar con el procurador cómo programar ambas cargas, para que no venza ningún término de su despacho mientras ayuda', 'Se enfoca en los objetivos de la institución y organiza la carga con el jefe.'),
   [('negarse al apoyo, porque las funciones del sustanciador se limitan a los procesos del despacho para el que fue nombrado', 'La función 16 permite asignar otras acordes con el nivel y propósito.'),
    ('aceptar el apoyo y dedicar las tres semanas a la Procuraduría 12, porque la vacante es más urgente que los asuntos que ya tenía al día en la 13', 'Descuida sus propios términos: no programa con el jefe.'),
    ('aceptar el apoyo solo si le reconocen horas extra o un permiso compensatorio, porque asumir trabajo de otro cargo exige una retribución adicional', 'Condiciona el compromiso con los objetivos de la entidad.')],
   DIC + ': responsabilidad con la organización, nivel B; OPEC 4SU-11, función 16', lib='DICCSU', d=2, b=5, f='mejor',
   r='Me piden apoyar otra dependencia: acepto y programo con el jefe para que nada mío venza.', k='comp'),
 MQ('M26q06', 'Al proyectar una constancia de no acuerdo en la Procuraduría 54 Judicial II para Asuntos Administrativos de Pasto, la sustanciadora nota que el formato que usan varias procuradurías cita como fundamento la Ley 640 de 2001, derogada por la Ley 2220 de 2022. El formato está publicado en el sistema de gestión de la entidad. Su despacho tiene ese día tres audiencias y una visita de la oficina de control interno.',
   'Desde la responsabilidad con la organización en el nivel B que exige su OPEC, la actuación más ajustada es',
   ('advertir la cita al procurador para la constancia de hoy y reportar el error al área dueña del formato, con la norma vigente y una propuesta', 'Resuelve lo inmediato con el jefe y propone la mejora a quien es dueño del formato.'),
   [('seguir usando el formato tal como está publicado, porque es el documento oficial del sistema de gestión y no le corresponde a ella revisarlo', 'Cumplir sin advertir un error conocido no es nivel B.'),
    ('corregir la cita en el formato publicado y avisar a las demás procuradurías, porque el nivel B le pide mejorar los procesos institucionales', 'Cambiar un formato de la entidad no es su silla: eso es del área dueña.'),
    ('corregir la cita solo en las constancias que ella proyecte, porque así su trabajo sale bien sin entrar a discutir un formato que es de otra área', 'Arregla lo suyo, pero no informa a nadie: se queda en nivel C.')],
   DIC + ': responsabilidad con la organización, nivel B; Ley 2220 de 2022, arts. 145 y 146', lib='DICCSU', d=3, b=5, f='mejor',
   r='Formato con un error: lo advierto a mi jefe y lo reporto, con propuesta, al dueño del formato.', k='comp'),
 # ---------------- Organización del trabajo (B)
 MQ('M26q07', 'Un martes a las 8:00 a. m., el sustanciador de la Procuraduría 91 Judicial I Penal de Barranquilla tiene tres pendientes: el borrador del concepto que el procurador debe radicar en el juzgado el miércoles, el registro en el sistema de veinte actuaciones atrasadas dos días y una propuesta para reorganizar el archivo de gestión que el procurador le pidió «para cuando pueda». Hoy cuenta con siete horas de trabajo y la impresora del piso está dañada.',
   'Desde la organización del trabajo en nivel B, que pide programar las actividades según los recursos y el tiempo disponibles, lo más adecuado es',
   ('terminar primero el borrador del concepto, ponerse luego al día con los registros y acordar con el procurador una fecha para la propuesta', 'Programa por vencimiento y con fecha acordada para lo que no tiene término.'),
   [('ponerse primero al día con los veinte registros atrasados, porque el sistema de información debe reflejar siempre el estado real de los procesos', 'Los registros importan, pero el concepto vence mañana en el juzgado.'),
    ('dedicar el día a la propuesta del archivo, porque se la pidió el procurador y lo que pide el jefe pasa adelante de todo', 'La propuesta no tiene término; el concepto sí.'),
    ('repartir las siete horas por igual entre los tres pendientes, porque una programación ordenada da a cada actividad el mismo tiempo disponible', 'Programar no es repartir por igual: se ordena por vencimiento y recursos.')],
   DIC + ': organización en el trabajo, nivel B', lib='DICCSU', d=3, b=5, f='mejor',
   r='Varias tareas: primero lo que vence, luego lo atrasado, y lo que no tiene término con fecha acordada.', k='comp'),
 MQ('M26q08', 'En febrero, la sustanciadora de la Procuraduría 41 Judicial II para Asuntos Administrativos de Ibagué sabe que el procurador saldrá a vacaciones del 1 al 19 de marzo de 2027. En el sistema figuran doce audiencias de conciliación programadas en esas fechas y no se ha dicho quién atenderá el despacho. Ella lleva la agenda de audiencias. La sede está en obras y una de las salas no podrá usarse en marzo.',
   'Desde la organización del trabajo en el nivel B, que incluye proyectar situaciones y escenarios futuros, lo más adecuado es',
   ('presentar ya al procurador la lista de las doce audiencias y de las salas disponibles, con una propuesta de programación para que él decida', 'Proyecta el escenario con anticipación y deja la decisión a quien le corresponde.'),
   [('esperar a la última semana de febrero para revisar la agenda, porque solo entonces se sabrá con certeza qué audiencias siguen programadas en marzo', 'Inacción: el nivel B se anticipa.'),
    ('reprogramar ella misma las doce audiencias para abril y enviar las citaciones, porque las fechas de marzo ya no se podrán cumplir sin el procurador', 'Decidir la reprogramación es del procurador: extralimitación.'),
    ('pedir a la Procuraduría General que designe un reemplazo durante las vacaciones, porque el despacho no puede quedar sin procurador', 'Salta al jefe inmediato y pide algo que no le corresponde tramitar.')],
   DIC + ': organización en el trabajo, nivel B', lib='DICCSU', d=2, b=5, f='mejor',
   r='Veo venir un hueco en la agenda: lo proyecto, propongo cómo cubrirlo y el jefe decide.', k='comp'),
 MQ('M26q09', 'El procurador de la Procuraduría 6 Judicial I Agraria de Montería pide al sustanciador que proponga la meta para organizar 240 expedientes atrasados del archivo de gestión. Dos personas pueden dedicar a esa tarea un día por semana cada una, y cada persona organiza unos ocho expedientes por día. El despacho tiene además un pico de audiencias en el primer trimestre. El sustanciador lleva cuatro años en la entidad.',
   'Desde la organización del trabajo en nivel B, que programa metas con base en la disponibilidad de recursos y tiempo, la propuesta más ajustada es',
   ('una meta de quince semanas, porque entre las dos organizan dieciséis expedientes por semana y así los 240 quedan listos sin descuidar lo demás', '2 personas × 1 día × 8 = 16 por semana; 240 ÷ 16 = 15 semanas.'),
   [('una meta de cuatro semanas, porque una meta exigente muestra compromiso y el equipo puede trabajar más rápido si se lo propone', 'Meta sin base en los recursos: no es programar.'),
    ('una meta de treinta semanas, porque cada persona organiza ocho expedientes por semana y a ese ritmo los 240 quedan listos en ese plazo', 'Error de cálculo: suman 16 por semana, no 8.'),
    ('ninguna meta por ahora, porque con el pico de audiencias del trimestre no se puede prever cuántos días dedicará el equipo al archivo', 'Renuncia a programar: el nivel B proyecta con los recursos que hay.')],
   DIC + ': organización en el trabajo, nivel B', lib='DICCSU', d=3, b=4, f='calculo',
   r='Meta realista = trabajo ÷ (personas × días × rendimiento).', k='comp'),
 MQ('M26q10', 'La Procuraduría 3 Judicial II Ambiental y Agraria de Florencia tiene una audiencia virtual de conciliación el jueves con un campesino convocado que vive en una vereda donde la señal de internet se cae con frecuencia. La sustanciadora elabora las citaciones y prepara el enlace. El apoderado de la entidad convocante confirmó asistencia. El despacho cambió de proveedor de correo hace un mes.',
   'Desde la organización del trabajo en el nivel B, que incluye proyectar con acierto situaciones futuras, lo más adecuado antes de la audiencia es',
   ('proponer al procurador un plan alterno, como la conexión por teléfono, y acordarlo con el convocado antes del jueves para no perderla', 'Proyecta el escenario probable y deja preparada la alternativa con el jefe.'),
   [('enviar la citación con el enlace y esperar al jueves, porque la conexión es responsabilidad del convocado y no del despacho', 'No se anticipa al problema previsible.'),
    ('reprogramar la audiencia como presencial en la sede y avisar a las partes, porque así se evita por completo el riesgo de que falle la conexión', 'Cambiar la modalidad es decisión del procurador.'),
    ('pedir al convocado que consiga un abogado que se conecte por él, porque así se garantiza una conexión estable desde una oficina de la ciudad', 'Le impone una carga que no corresponde y no resuelve la conexión.')],
   DIC + ': organización en el trabajo, nivel B', lib='DICCSU', d=2, b=5, f='mejor',
   r='Si preveo que algo va a fallar, preparo el plan B antes y lo acuerdo con el jefe.', k='comp'),
 MQ('M26q11', 'En un taller de preparación para el concurso, el facilitador lee cuatro descripciones de conducta sobre la competencia organización del trabajo y pide a los aspirantes al empleo Sustanciador 4SU-11 que identifiquen la que corresponde al nivel exigido en su OPEC. Uno de los asistentes trabaja en una notaría y otro en un juzgado de Sogamoso.',
   'De acuerdo con el Diccionario de Competencias de la PGN, la conducta que corresponde al nivel B de la organización del trabajo es la de quien',
   ('programa en escenarios de mediano plazo la realización ordenada de actividades, según la disponibilidad de recursos y de tiempo', 'Es el texto del nivel B.'),
   [('coordina y hace seguimiento a las actividades o tareas propias o de otros, a la luz de los estándares o de los indicadores fijados', 'Es el nivel C.'),
    ('planea en escenarios de largo plazo la realización de programas o eventos con base en los objetivos y las metas de la entidad', 'Es el nivel A.'),
    ('ejecuta sus actividades laborales según los parámetros de eficiencia que la entidad establece para cada una de sus tareas', 'Es el nivel D.')],
   DIC + ': organización en el trabajo, niveles A a D', lib='DICCSU', d=1, b=2, f='comprension',
   r='Organización: A largo plazo, B mediano plazo con recursos y tiempo, C seguimiento, D ejecución eficiente.', k='comp'),
 MQ('M26q12', 'El sustanciador de la Procuraduría 17 Judicial I para Asuntos Civiles de Pereira programó dos audiencias para la misma sala virtual, el lunes a las 9:00 a. m., porque no consultó el calendario compartido antes de enviar la segunda citación. Lo advierte el jueves anterior. Ambas citaciones ya fueron recibidas por las partes. El despacho tiene otra licencia de sala virtual que nadie usa los lunes.',
   'Desde la organización del trabajo en nivel B, frente a este error propio de programación lo más adecuado es',
   ('informar al procurador, proponer asignar la otra sala a una de las audiencias y, con su visto bueno, comunicar el nuevo enlace a esas partes', 'Corrige con los recursos disponibles, con autorización y aviso oportuno.'),
   [('esperar al lunes y atender las dos audiencias en la misma sala una tras otra, porque las partes ya recibieron sus citaciones', 'Deja el problema al día de la audiencia: no se anticipa.'),
    ('cancelar la segunda audiencia y citarla de nuevo para otra semana, porque fue la última que se programó y el error se produjo al enviar esa citación', 'Cancela sin autorización y sin usar el recurso disponible.'),
    ('enviar a las partes de la segunda audiencia un enlace de su cuenta personal de videollamadas, porque así resuelve el cruce sin molestar al jefe', 'Usa un medio no institucional y oculta el error al jefe.')],
   DIC + ': organización en el trabajo, nivel B', lib='DICCSU', d=2, b=4, f='mejor',
   r='Cruce de agenda: lo aviso, propongo la solución con los recursos que hay y comunico a tiempo.', k='comp'),
 # ---------------- Gestión de la información (B)
 MQ('M26q13', 'En la Procuraduría 64 Judicial II para Asuntos Administrativos de Medellín, las audiencias se controlan en tres partes: una agenda de papel del procurador, los correos de la secretaria y el sistema de información de la entidad. Dos veces en el mes se cruzaron fechas. El procurador pide al sustanciador una solución. El despacho recibe en promedio cuarenta solicitudes por mes, según su propio registro.',
   'Desde la gestión de la información en el nivel B, que incluye diseñar y organizar bases de datos para un grupo, la solución más ajustada es',
   ('diseñar una base única para el equipo que consolide lo que llega por los tres medios y se cruce con el sistema, que sigue siendo el oficial', 'Diseña la base para el grupo sin reemplazar el registro institucional.'),
   [('reemplazar el sistema de información por una hoja de cálculo compartida, porque es más ágil y la entidad deja que cada despacho lleve sus datos', 'El sistema es el registro oficial (funciones 3 y 13).'),
    ('pedir a la oficina de tecnología que construya un aplicativo para el despacho, porque diseñar bases de datos solo le corresponde a esa dependencia', 'El nivel B le pide diseñar una base para el grupo; no es tarea ajena.'),
    ('mantener los tres controles y revisarlos cada semana, porque cada persona conoce mejor la información que recibe por su medio', 'Mantiene la dispersión que causó los cruces.')],
   DIC + ': gestión de la información, nivel B; OPEC 4SU-11, funciones 3 y 13', lib='DICCSU', d=2, b=5, f='mejor',
   r='Información dispersa: una base del equipo que consolide, sin reemplazar el sistema oficial.', k='comp'),
 MQ('M26q14', 'En la Procuraduría 8 Judicial I para Asuntos Civiles de Manizales, el abogado reconocido como apoderado del convocante en una conciliación pide examinar el expediente para preparar la audiencia. La sustanciadora tiene el expediente en el archivo de gestión del despacho. Es miércoles a las 10:00 a. m., dentro del horario de atención. El apoderado llegó en bicicleta y pide guardarla en el despacho.',
   'De acuerdo con la función de dar a conocer los expedientes a quien legalmente pueda examinarlos y con el deber de custodia del artículo 38 de la Ley 1952 de 2019, lo que corresponde es',
   ('permitirle examinar el expediente en el despacho, bajo su vigilancia, y dejar constancia de la consulta para que no se extravíen documentos', 'Puede examinarlo; ella vigila y registra (función 9 y art. 38, num. 6).'),
   [('negarle el examen del expediente, porque las actuaciones de conciliación son reservadas para cualquiera distinto del procurador', 'Las partes y sus apoderados pueden examinarlo.'),
    ('entregarle el expediente para que lo revise en su oficina y lo devuelva mañana, porque es apoderado reconocido y responde por él', 'Sacar el expediente sin control expone su custodia.'),
    ('pedirle que radique un derecho de petición para examinarlo, porque toda consulta de expedientes se resuelve en diez días', 'Exige un trámite que no aplica a quien ya está legitimado.')],
   'OPEC 4SU-11, función 9; Ley 1952 de 2019, art. 38, num. 6; ' + DIC + ': gestión de la información, nivel B', lib='L1952', d=2, b=3, f='contrastado',
   r='Apoderado reconocido: examina el expediente en el despacho, bajo vigilancia y con constancia.', k='comp'),
 MQ('M26q15', 'En la misma Procuraduría 8 Judicial I para Asuntos Civiles de Manizales, un hombre que se presenta como «asesor» del convocado pide ver el expediente de la conciliación para «adelantar la estrategia». No tiene poder ni figura en el expediente, y el convocado no está con él. Es miércoles a las 11:00 a. m. y la sustanciadora tiene el expediente en su escritorio. El hombre asegura que conoce al procurador.',
   'De acuerdo con la función de dar a conocer los expedientes a quien legalmente pueda examinarlos y con la prudencia que exige la gestión de la información, lo que corresponde es',
   ('no mostrarle el expediente y explicarle que solo puede examinarlo quien acredite su calidad, por ejemplo con poder, o que venga con el convocado', 'No acredita legitimación; se le orienta sin ceder a la presión.'),
   [('mostrarle el expediente sin entregarle copias, porque basta con vigilar que no se extravíen documentos para cumplir con el deber de custodia', 'Vigilar no basta: primero debe estar legitimado para examinarlo.'),
    ('consultar al procurador si conoce al asesor y mostrarle el expediente si responde que sí, porque la confianza del procurador suple el poder faltante', 'La amistad con el procurador no da legitimación.'),
    ('mostrarle el expediente completo, porque la Ley 1712 de 2014 hace pública toda la información de la entidad y cualquiera puede conocerla', 'Razón legal falsa: la ley tiene excepciones y aquí falta la calidad.')],
   'OPEC 4SU-11, función 9; Ley 1952 de 2019, art. 38, num. 6; ' + DIC + ': gestión de la información, nivel B', lib='L1952', d=3, b=4, f='contrastado',
   r='Sin poder ni calidad acreditada, no se muestra el expediente, aunque diga que conoce al procurador.', k='comp'),
 MQ('M26q16', 'El procurador de la Procuraduría 27 Judicial II para Asuntos Administrativos de Cartagena tiene mañana una reunión con la gobernación y pide al sustanciador saber en cuántas audiencias del semestre faltó la entidad convocada. El sistema muestra 31 audiencias fallidas, pero el sustanciador sabe que en mayo hubo una semana sin registros por una falla del aplicativo. Las actas físicas están en el archivo de gestión.',
   'Desde la gestión de la información en nivel B, que consolida y valora la información necesaria para sus funciones, lo más adecuado es',
   ('cruzar el sistema con las actas del archivo para completar la semana sin registro, y entregar la cifra con su fuente y la advertencia del vacío', 'Consolida, valora y dice de dónde sale el dato.'),
   [('entregar la cifra de 31 que muestra el sistema, porque es el registro oficial de la entidad y lo que figure allí es lo único que se puede reportar', 'Reporta un dato que sabe incompleto sin advertirlo.'),
    ('calcular un estimado a partir del promedio de los otros meses, porque para una reunión basta con un dato aproximado que muestre la tendencia', 'Estima cuando puede consolidar con soportes.'),
    ('pedir a la gobernación que informe cuántas veces faltó a las audiencias, porque es la entidad convocada y conoce mejor sus propias inasistencias', 'Traslada a un tercero la información que el despacho tiene.')],
   DIC + ': gestión de la información, nivel B', lib='DICCSU', d=2, b=5, f='mejor',
   r='Dato con vacíos: cruzo las fuentes, completo con soportes y digo de dónde sale.', k='comp'),
 MQ('M26q17', 'La sustanciadora de la Procuraduría 19 Judicial I para Asuntos de Familia de Armenia debe enviar al convocante copia del acta de una audiencia. Al revisar el archivo que va a adjuntar, ve que incluye por error un anexo con la historia clínica de la convocada, que no hace parte del acta. El correo debe salir hoy, como pidió el procurador. El convocante escribió dos veces preguntando por el acta.',
   'Teniendo en cuenta la prudencia que exige la gestión de la información y la protección de la información clasificada del artículo 18 de la Ley 1712 de 2014, lo más adecuado es',
   ('retirar el anexo y enviar solo el acta, y avisar al procurador para que verifique si ese anexo quedó mal archivado en el expediente', 'Envía solo lo pertinente y protege datos de salud de la convocada.'),
   [('enviar el archivo completo como está, porque el convocante es parte de la conciliación y tiene derecho a conocer todo lo que hay en el expediente', 'La historia clínica es información clasificada y no hace parte del acta.'),
    ('aplazar el envío hasta que el procurador revise el expediente, porque ante cualquier duda es mejor no enviar nada', 'Incumple el envío pedido para hoy cuando puede separar el anexo.'),
    ('enviar el acta con el anexo y pedirle al convocante que borre la historia clínica, porque así se cumple el plazo y la información no se divulga', 'La pide borrar después de haberla divulgado: no protege nada.')],
   'Ley 1712 de 2014, art. 18; Ley 1952 de 2019, art. 38, num. 6; ' + DIC + ': gestión de la información, nivel B', lib='L1712', d=3, b=5, f='mejor',
   r='Antes de enviar, reviso: solo lo pertinente; los datos de salud de un tercero no salen.', k='comp'),
 MQ('M26q18', 'El sustanciador de la Procuraduría 35 Judicial I Penal de Bogotá envió por error el enlace de una carpeta del expediente electrónico a un abogado que no es parte del proceso, porque su nombre es parecido al del apoderado correcto. Lo nota diez minutos después. El enlace permite ver los documentos. La sede tiene hoy simulacro de evacuación a las 3:00 p. m.',
   'Desde la gestión de la información con la mesura, la prudencia y los lineamientos que fija la entidad, lo primero que corresponde es',
   ('retirar de inmediato el acceso al enlace, informar al procurador y reportar el incidente por el canal de seguridad de la información', 'Contiene el daño y sigue los lineamientos de la entidad.'),
   [('escribir al abogado para pedirle que no abra el enlace y borre el correo, y no comentarlo en el despacho, porque así el error queda resuelto', 'No retira el acceso ni reporta el incidente.'),
    ('borrar la carpeta del expediente electrónico para que el enlace quede sin contenido, porque así nadie más podrá ver los documentos enviados', 'Destruye documentos del expediente.'),
    ('esperar a ver si el abogado abre el enlace antes de hacer algo, porque si no llega a abrirlo no hubo divulgación y no hace falta reportar', 'Inacción mientras el acceso sigue abierto.')],
   'Ley 1952 de 2019, art. 38, num. 6; ' + DIC + ': gestión de la información, nivel B', lib='L1952', d=1, b=4, f='quesigue',
   r='Envío equivocado: cierro el acceso, aviso al jefe y reporto el incidente.', k='comp'),
 # ---------------- Cumplimiento de parámetros de trabajo (C)
 MQ('M26q19', 'El procurador de la Procuraduría 46 Judicial II para Asuntos Administrativos de Santa Marta fijó una pauta: toda actuación se registra en el sistema el mismo día en que ocurre. El sustanciador acostumbraba registrar los viernes todo lo de la semana, porque le rinde más. Un compañero le dice que nadie revisa la hora del registro. La pauta se comunicó por correo el lunes.',
   'Desde el cumplimiento de parámetros de trabajo en el nivel C, que pide seguir las pautas de los jefes inmediatos, lo que corresponde es',
   ('registrar cada actuación el mismo día desde que se comunicó la pauta, y proponer ajustes al procurador si la carga del día no lo permite', 'Nivel C: sigue la pauta del jefe inmediato y propone por el canal regular.'),
   [('seguir registrando los viernes, porque lo que importa es que las actuaciones queden en el sistema antes de terminar la semana', 'Incumple la pauta legítima del jefe.'),
    ('registrar el mismo día solo las actuaciones de los procesos más urgentes y dejar el resto para el viernes, porque así se equilibra la carga semanal', 'Aplicación selectiva de la pauta.'),
    ('pedir que la pauta se apruebe primero por el comité de gestión de la entidad, porque una regla de registro solo obliga si la adopta el nivel central', 'Razón falsa: la pauta del jefe inmediato rige en su dependencia.')],
   DIC + ': cumplimiento de parámetros de trabajo, nivel C', lib='DICCSU', d=1, b=3, f='mejor',
   r='Pauta legítima del jefe: la aplico desde que la conozco; si algo no funciona, lo propongo.', k='comp'),
 MQ('M26q20', 'El procurador de la Procuraduría 9 Judicial I para Asuntos Civiles de Valledupar dio la pauta de no recibir memoriales ni peticiones después de las 3:00 p. m. para cerrar el día. A las 3:40 p. m., dentro del horario de atención al público, llega una señora con una petición escrita dirigida al despacho. El sustanciador está terminando el registro del día. La señora viene de un corregimiento a dos horas.',
   'De acuerdo con la prohibición de negarse a recibir peticiones del artículo 9 de la Ley 1437 de 2011 y con el cumplimiento de parámetros de trabajo en nivel C, lo que corresponde es',
   ('recibir y radicar la petición y luego advertir al procurador que la pauta choca con la ley, pues solo obligan las órdenes legítimas', 'La ley prevalece sobre la pauta; el nivel C acata las pautas legítimas.'),
   [('no recibir la petición y pedirle que vuelva mañana temprano, porque el nivel C exige seguir sin excepciones las pautas del jefe inmediato', 'Aplica una pauta contraria a la ley.'),
    ('recibir la petición sin radicarla y dejarla para el día siguiente, porque así se respeta el cierre del día y la señora no pierde el viaje', 'La petición recibida se radica; dejarla sin registro no tiene control.'),
    ('recibir la petición por ser una persona que viene de lejos, porque la atención preferente del CPACA permite exceptuarla de la pauta del despacho', 'Misma conclusión, razón equivocada: se recibe por la ley, no por la distancia.')],
   'Ley 1437 de 2011, art. 9; Ley 1755 de 2015, art. 15; Ley 1952 de 2019, art. 38, num. 1; ' + DIC + ': cumplimiento de parámetros, nivel C', lib='L1437', d=3, b=4, f='contrastado',
   r='Pauta del jefe contra la ley: aplico la ley, atiendo y aviso al jefe.', k='comp'),
 MQ('M26q21', 'En la misma Procuraduría 9 Judicial I para Asuntos Civiles de Valledupar, el procurador fijó que la consulta de expedientes en el despacho se hace de 8:00 a. m. a 3:00 p. m., para no interrumpir el cierre diario. A las 3:40 p. m. llega un apoderado reconocido que quiere revisar un expediente cuya audiencia es en dos semanas; dice que pasaba por ahí. El sustanciador está terminando el registro del día.',
   'Desde el cumplimiento de parámetros de trabajo en nivel C y frente a una pauta interna que no impide ejercer un derecho, lo más adecuado es',
   ('explicarle el horario de consulta fijado por el despacho y ofrecerle examinarlo mañana desde las 8:00 a. m., porque la audiencia no es inminente', 'Pauta legítima, sin urgencia ni afectación: se aplica y se orienta.'),
   [('permitirle la consulta de inmediato, porque ningún horario interno puede impedir que un apoderado reconocido examine el expediente del proceso', 'La pauta organiza la consulta y no le niega el acceso.'),
    ('negarle la consulta y pedirle que la solicite por escrito con anticipación, porque fuera del horario toda consulta exige un trámite formal', 'Agrega un trámite que la pauta no exige.'),
    ('permitirle la consulta sin dejar constancia, porque está fuera del horario y registrarla mostraría que se desconoció la pauta del procurador', 'Oculta la consulta y descuida la custodia del expediente.')],
   DIC + ': cumplimiento de parámetros, nivel C; OPEC 4SU-11, función 9', lib='DICCSU', d=3, b=4, f='contrastado',
   r='Pauta legítima que solo organiza el servicio: se aplica y se ofrece la alternativa.', k='comp'),
 MQ('M26q22', 'La sustanciadora de la Procuraduría 33 Judicial II para Asuntos Administrativos de Popayán cree que la plantilla de acta de audiencia que el procurador ordenó usar tiene campos repetidos. Ella diseñó una versión más corta que considera mejor. Llega una sustanciadora nueva al despacho y le pregunta cuál plantilla usar. El despacho atiende también asuntos de dos municipios del sur del Cauca.',
   'Desde el cumplimiento de parámetros de trabajo en el nivel C que exige su OPEC, frente a la pregunta de la compañera lo más adecuado es',
   ('indicarle la plantilla que ordenó el procurador y presentarle a él la versión corta como propuesta, para que decida si se adopta en el despacho', 'Acata la pauta y propone la mejora a quien decide.'),
   [('indicarle la versión corta y empezar a usarla en el despacho, porque una plantilla más clara mejora el procedimiento y facilita el trabajo de ambas', 'Cambia la pauta del jefe por su cuenta.'),
    ('indicarle la plantilla oficial, pero usar ella la versión corta en sus propios asuntos, porque así no afecta el trabajo de la compañera nueva', 'Aplicación selectiva de la pauta.'),
    ('fijar con la compañera nueva los objetivos de uso de cada plantilla, porque orientar al equipo hacia procedimientos definidos es propio de su nivel', 'Definir objetivos del equipo es el nivel B, no el C exigido.')],
   DIC + ': cumplimiento de parámetros de trabajo, niveles B y C', lib='DICCSU', d=2, b=4, f='mejor',
   r='Tengo una mejor plantilla: uso la ordenada y propongo la mía al jefe.', k='comp'),
 MQ('M26q23', 'El apoderado de una empresa convocante llama dos veces a la sustanciadora de la Procuraduría 57 Judicial I para Asuntos Civiles de Cúcuta para que programe su audiencia antes que otras solicitudes radicadas primero. Le dice que «sabrá agradecerle». La agenda la fija el procurador según el orden de radicación. La sustanciadora tiene la agenda en el sistema y la empresa ha conciliado varias veces en el despacho.',
   'De acuerdo con el deber de resolver los asuntos en el orden en que ingresan del artículo 38 de la Ley 1952 de 2019 y con el cumplimiento de parámetros en nivel C, lo que corresponde es',
   ('responder que la programación sigue el orden de radicación que fija el procurador, rechazar el ofrecimiento e informar la presión al procurador', 'Sigue la pauta del jefe y la ley; rechaza e informa la presión.'),
   [('programar la audiencia en el primer espacio libre, porque la empresa es usuaria frecuente y adelantar su caso no perjudica a ninguna otra parte', 'Rompe el orden de radicación.'),
    ('pasarle la llamada al procurador para que él decida si adelanta la audiencia, porque la sustanciadora no puede negarse a una petición de una parte', 'Traslada la presión sin rechazar el ofrecimiento.'),
    ('colgar la llamada y no volver a contestar ese número, porque cualquier contacto con un apoderado que presiona compromete la imparcialidad', 'Desatiende al usuario y no informa al jefe.')],
   'Ley 1952 de 2019, art. 38, nums. 13 y 39; ' + DIC + ': cumplimiento de parámetros, nivel C', lib='L1952', d=2, b=4, f='mejor',
   r='Presión para adelantar un turno: orden de llegada, rechazo el ofrecimiento y aviso al jefe.', k='comp'),
 # ---------------- Objetividad (B)
 MQ('M26q24', 'En la Procuraduría 22 Judicial II para Asuntos Administrativos de Tunja, el apoderado de un convocante afirma con insistencia que el despacho «perdió» un memorial que envió por correo y exige que se suspenda la audiencia de mañana. El sustanciador revisa: la ventanilla no tiene radicado con ese asunto y el correo institucional no muestra mensajes del apoderado esa semana. El apoderado levanta la voz en la recepción.',
   'Desde la objetividad en el nivel B, que evalúa y pondera la información antes de decidir, lo más adecuado es',
   ('pedirle la constancia de envío, cruzarla con la ventanilla y el correo, y llevar al procurador el resultado verificado para que decida', 'Pondera las fuentes verificables y deja la decisión a quien corresponde.'),
   [('dar por cierto que el memorial se perdió y suspender la audiencia, porque el apoderado insiste y conviene evitar el conflicto', 'Decide por la insistencia, no por los datos, y sin competencia.'),
    ('responderle que el despacho nunca pierde documentos y que la audiencia sigue, porque la ventanilla y el correo no registran ningún memorial suyo', 'Concluye sin pedir el soporte de la parte.'),
    ('anotar la queja y no hacer nada más hasta la audiencia, porque solo el procurador puede pronunciarse sobre el memorial que la parte dice haber enviado', 'Inacción: puede verificar los datos para que el jefe decida.')],
   DIC + ': objetividad, nivel B', lib='DICCSU', d=2, b=5, f='mejor',
   r='Una parte insiste: verifico las fuentes y le llevo al jefe el dato, no la presión.', k='comp'),
 MQ('M26q25', 'Al preparar el informe mensual de la Procuraduría 11 Judicial I Agraria de Sincelejo, la sustanciadora ve en sus propios registros que de 20 audiencias programadas en el mes, 8 se reprogramaron porque la entidad convocada recibió la citación con menos de tres días de anticipación. Es el tercer mes con la misma causa. El procurador revisa el informe el viernes.',
   'Desde la objetividad en el nivel B, que propone soluciones técnicas para anticiparse a los problemas, lo más adecuado es',
   ('presentar con el informe la cifra y su causa, y proponer al procurador enviar las citaciones con más antelación y confirmar su recibo', 'Usa sus datos para proponer una medida que prevenga el problema.'),
   [('reportar solo el número de audiencias realizadas, porque el informe mensual mide la actividad del despacho y no las causas de las reprogramaciones', 'Omite la información que permite anticiparse.'),
    ('proponer que se pida más personal al nivel central, porque ocho reprogramaciones en un mes muestran que el despacho no da abasto con la carga actual', 'La solución no responde a la causa que muestran los datos.'),
    ('anotar en el informe que la entidad convocada es poco diligente, porque es la que falta a las audiencias y el despacho no puede hacer nada distinto', 'Culpa a otro sin mirar la causa que el despacho controla.')],
   DIC + ': objetividad, nivel B', lib='DICCSU', d=2, b=5, f='mejor',
   r='Si los datos muestran una causa repetida, propongo la medida técnica que la evita.', k='comp'),
 MQ('M26q26', 'El sustanciador de la Procuraduría 5 Judicial I Penal de Neiva envió el lunes al procurador el reporte del mes con 52 audiencias atendidas. El miércoles, al cruzarlo con las actas, encuentra que contó dos veces cinco audiencias que se suspendieron y se reanudaron otro día; la cifra real es 47. El procurador ya reenvió el reporte a la regional. El sustanciador está con mucha carga esa semana.',
   'Desde la objetividad en nivel B, que evalúa y pondera la información en que se basan las decisiones, lo más adecuado es',
   ('informar al procurador la diferencia con el soporte de las actas y entregarle el reporte corregido para que decida cómo avisar', 'Corrige con datos verificables y el jefe decide la comunicación.'),
   [('dejar el reporte como está, porque la diferencia es pequeña y las audiencias suspendidas y reanudadas también exigieron trabajo del despacho', 'Mantiene un dato que sabe inexacto.'),
    ('corregir la cifra en el reporte del mes siguiente sumando cinco audiencias menos, porque así el total del año queda bien sin hacer más ruido', 'Compensa en silencio: distorsiona dos reportes.'),
    ('enviar él mismo a la regional el reporte corregido, porque el error es suyo y debe corregirlo ante quien recibió la información equivocada', 'El reporte salió por el procurador: a él le corresponde.')],
   DIC + ': objetividad, nivel B', lib='DICCSU', d=1, b=4, f='mejor',
   r='Cifra errada: la corrijo con soporte y aviso al jefe; no la compenso después.', k='comp'),
 MQ('M26q27', 'Para el control de términos de la Procuraduría 39 Judicial II para Asuntos Administrativos de Cali, el sustanciador debe establecer cuándo se notificó al despacho una providencia. El sistema de información registra el 3 de marzo, pero la constancia del juzgado que está en el expediente, firmada y con sello de recibo, dice 4 de marzo. Un compañero sugiere usar la fecha del sistema porque es la que «ve todo el mundo».',
   'Desde la objetividad en el nivel B, que pondera la información antes de decidir, y teniendo en cuenta la función de verificar el vencimiento de los términos, lo más adecuado es',
   ('tomar la fecha de la constancia que obra en el expediente, informar la diferencia al procurador y corregir el registro según el procedimiento', 'Pondera: el soporte del expediente prevalece; el registro se corrige.'),
   [('tomar la fecha del sistema, porque es el registro oficial de la entidad y lo que figura allí prevalece sobre los documentos del expediente', 'El registro refleja el expediente, no lo reemplaza.'),
    ('tomar la fecha más temprana, porque contar desde el 3 de marzo protege al despacho de un vencimiento si alguien discute la notificación', 'Elige por prudencia, no por la fuente verificable.'),
    ('tomar la fecha del sistema y no tocar el registro, porque modificar datos del sistema siempre exige autorización del nivel central', 'Razón falsa y deja un dato inexacto en el sistema.')],
   DIC + ': objetividad, nivel B; OPEC 4SU-11, funciones 3 y 7', lib='DICCSU', d=3, b=5, f='mejor',
   r='Dos fuentes chocan: pesa el soporte firmado del expediente; el registro se corrige.', k='comp'),
 # ---------------- La prueba
 MQ('M26q28', 'Un aspirante practica con la guía de pruebas del concurso 2012-2013 de la PGN. En la parte de frases positivas le aparece un par: a la izquierda, «Reviso las fechas de vencimiento antes de empezar el día»; a la derecha, «Propongo mejoras cuando veo que un trámite se repite». Se identifica con ambas, pero bastante más con la de la izquierda. Estudia de noche, después del trabajo.',
   'Según las instrucciones de la parte positiva de esa guía, en la que cada par reparte tres puntos, lo que debe marcar es',
   ('la opción C, que da 2 puntos a la izquierda y 1 a la derecha, porque el par suma 3 y el mayor puntaje va a la que más lo identifica', 'Se identifica con ambas, más con la izquierda: 2-1 (C).'),
   [('la opción A, que da 3 puntos a la izquierda y 0 a la derecha, porque en la elección forzada solo se puede escoger una de las dos frases del par', 'Puede repartir 2-1; el 3-0 es para cuando rechaza una de las dos.'),
    ('la opción D, que da 1 punto a la izquierda y 2 a la derecha, porque en la parte positiva el mayor puntaje va a la frase que menos lo describe', 'Esa inversión aplica a la parte negativa, no a la positiva.'),
    ('3 puntos a la izquierda y 2 a la derecha, porque cada frase se califica por separado de cero a tres según qué tanto refleja su comportamiento', 'El par siempre suma 3; no se califican por separado.')],
   'Guía de pruebas PGN 2012-2013, prueba de competencias comportamentales', lib='GUIA12', d=2, b=3, f='comprension',
   r='Parte positiva: 3 puntos por par, más puntos a la frase que más lo describe.', k='comp'),
 MQ('M26q29', 'Siguiendo con la misma guía, el aspirante llega a la parte de frases negativas. Un par dice: a la izquierda, «Dejo para el final los registros del sistema aunque se acumulen»; a la derecha, «Cuando una parte me presiona, cedo para evitar el conflicto». Reconoce que a veces le pasa lo de la izquierda y que lo de la derecha casi nunca le ocurre. Tiene una hora para la sesión de estudio.',
   'Según las instrucciones de la parte negativa de esa guía, la forma correcta de repartir los tres puntos es',
   ('dar más puntos a la frase de la derecha, porque en la parte negativa el puntaje más alto va a la conducta con la que se identifica menos', 'Se identifica menos con la derecha: más puntos a la derecha.'),
   [('dar más puntos a la frase de la izquierda, porque en toda la prueba el puntaje más alto va a la frase que mejor describe su comportamiento', 'Aplica la regla de la parte positiva a la negativa.'),
    ('dar 0 puntos a las dos frases, porque ninguna conducta negativa debe aceptarse y dejar el par en cero muestra que ninguna lo describe', 'El par siempre reparte 3 puntos.'),
    ('dar los tres puntos a la frase de la izquierda, porque es la que reconoce como propia y la prueba premia la sinceridad sobre las conductas', 'Invierte la regla: más puntos a la que menos lo identifica.')],
   'Guía de pruebas PGN 2012-2013, prueba de competencias comportamentales', lib='GUIA12', d=2, b=3, f='comprension',
   r='Parte negativa: más puntos a la frase que menos lo describe.', k='comp'),
 MQ('M26q30', 'Una aspirante al empleo Sustanciador 4SU-11 presentó las pruebas escritas el mismo día. Obtuvo 61 puntos en la prueba de conocimientos y cree que le fue muy bien en la comportamental. También tiene una maestría y seis años de experiencia que espera hacer valer en antecedentes. Vive en Duitama y presentó las pruebas en Tunja, la capital que escogió al inscribirse.',
   'De acuerdo con los artículos 19 y 20 de la Resolución 076 de 2026 sobre el carácter de cada prueba, lo que ocurre con la aspirante es que',
   ('no continúa, porque no alcanzó los 65 puntos de la prueba eliminatoria y el resultado comportamental solo se publica a quien la supera', 'Art. 19: eliminatoria con 65; art. 20: comportamental solo para quien la supera.'),
   [('continúa en el concurso, porque el 20 % de la comportamental y el 20 % de antecedentes pueden compensar los puntos que le faltaron en conocimientos', 'La de conocimientos es eliminatoria: no se compensa.'),
    ('continúa, porque 61 puntos superan la mitad de la escala y el mínimo se exige solo en la suma total de las tres pruebas', 'Razón falsa: el mínimo de 65 es de la prueba de conocimientos.'),
    ('no continúa en el concurso, porque la prueba comportamental es eliminatoria y no se puede presentar sin haber aprobado primero la de conocimientos', 'Misma conclusión, razón equivocada: la comportamental es clasificatoria.')],
   'Resolución 076 de 2026, arts. 19 y 20', lib='R076', d=1, b=3, f='quepasa',
   r='Conocimientos elimina con menos de 65; la comportamental (20 %) solo cuenta para quien la pasa.', k='comp'),
 ],
 [C('Escala de niveles del Diccionario de Competencias de la PGN.', 'Orden decreciente: de A (mayor nivel) a D (menor nivel).', 'DICCSU'),
  C('Niveles de su OPEC (4SU-11).', 'B en responsabilidad, organización del trabajo, gestión de la información y objetividad; C en cumplimiento de parámetros de trabajo.'),
  C('Responsabilidad con la organización: definición.', '«Capacidad para asumir con compromiso los objetivos de la Procuraduría General de la Nación o aquellos que le son asignados».', 'DICCSU'),
  C('Responsabilidad, nivel B.', 'Contribuye a los objetivos de la entidad y propone mejoramiento continuo: enfoca su actividad en los objetivos y busca la mejora de los procesos.', 'DICCSU'),
  C('Organización del trabajo, nivel B.', 'Programa a mediano plazo, con base en recursos y tiempo; programa las metas de su área o equipo y proyecta escenarios futuros.', 'DICCSU'),
  C('Gestión de la información: ¿qué la determina?', '«La mesura y la prudencia» y «los lineamientos que determine la entidad».', 'DICCSU'),
  C('Gestión de la información, nivel B.', 'Diseña y organiza bases de datos para un grupo y consolida y valora la información necesaria para sus funciones.', 'DICCSU'),
  C('Cumplimiento de parámetros de trabajo, nivel C.', 'Acata las normas de su dependencia y sigue las pautas de sus jefes inmediatos (las legítimas: Ley 1952, art. 38, num. 1).', 'DICCSU'),
  C('Objetividad: definición y nivel B.', 'Adoptar posiciones con criterios cuantitativos. B: aporta criterios técnicos, evalúa y pondera la información y propone soluciones técnicas para anticiparse.', 'DICCSU'),
  C('Prueba comportamental en la Resolución 076 de 2026.', 'Escrita, clasificatoria, 20 %; resultados solo para quien supera el mínimo de 65 en conocimientos (arts. 19 y 20).', 'R076'),
  C('Elección forzada (guía 2012-2013).', 'Pares de frases con 3 puntos: 3-0 (A), 0-3 (B), 2-1 (C), 1-2 (D).', 'GUIA12'),
  C('Parte negativa de la elección forzada.', 'El puntaje más alto va a la frase con la que se identifica menos.', 'GUIA12'),
 ])

MODS = [M26]
