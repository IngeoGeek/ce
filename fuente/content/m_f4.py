# -*- coding: utf-8 -*-
"""Fase 4 · Refuerzo en derecho administrativo y servicio al ciudadano (v1.2, 8 dic 2026).
M15 organización del Estado, control y protección de derechos · M16 procedimiento administrativo (CPACA)
· M17 servicio al ciudadano, accesibilidad y trámites.
Temas elegidos a partir del diagnóstico de los cuestionarios del aspirante; textos y casos propios,
verificados en las normas oficiales (no se copia material de terceros)."""
from _h import MOD, MQ, L, C, T

# ---------------------------------------------------------------- M15
M15 = MOD('M15', '15', 'Organización del Estado, control y protección de derechos', 'Desconcentrar, delegar y descentralizar; quién controla qué; tutela, cumplimiento, acciones populares y medios de control', '#D7E8F7', 'oficial', [2, 4, 10],
 'Conocimiento esencial común: gestión pública y funcionamiento del Estado', 3,
 [L('M15l1', 'Desconcentrar, delegar y descentralizar', '''
Son tres maneras de **repartir el trabajo del Estado**. El examen las mezcla a propósito, porque se parecen.

| Figura | Qué se mueve | ¿Quién queda como titular? | Norma |
|---|---|---|---|
| **Descentralización** | Competencias que pasan a **otra entidad con personería jurídica**, autonomía y patrimonio propios (un establecimiento público, una empresa del Estado, un departamento) | La nueva entidad | Ley 489 de 1998, art. 7; CP, art. 209 |
| **Desconcentración** | Competencias y funciones que se radican en **dependencias de la misma entidad**, ubicadas **fuera de la sede principal** | La **misma entidad**: el jefe conserva sus potestades de orientación e instrucción | Ley 489, art. 8 |
| **Delegación** | El **ejercicio** de funciones que una autoridad transfiere, por **acto escrito**, a sus **colaboradores** (empleados de nivel directivo y asesor) o a otras autoridades | El delegante, que puede **reasumir** la función y **revocar** la delegación en cualquier tiempo | Ley 489, arts. 9 a 12 |

**Cómo distinguirlas en un caso:**
- ¿Aparece **otra persona jurídica**? → descentralización.
- ¿La misma entidad reparte funciones entre sus **oficinas regionales o provinciales**, sin acto de un jefe que transfiera su firma? → desconcentración. La PGN, con sus procuradurías regionales y provinciales, es un ejemplo de entidad desconcentrada.
- ¿Un jefe firma un **acto** en el que entrega a un subalterno **determinadas funciones suyas**? → delegación.

**Reglas de la delegación (Ley 489):**
- El acto **siempre es escrito** y dice a quién se delega y qué funciones (art. 10).
- **No se delegan** la expedición de reglamentos de carácter general (salvo autorización legal), las funciones que se recibieron por delegación ni las que por su naturaleza o por mandato no son delegables (art. 11). Ejemplo en la PGN: las funciones del art. 278 de la Constitución las ejerce **directamente** el Procurador.
- La delegación **exime de responsabilidad al delegante**: responde el **delegatario** (art. 12). La Corte Constitucional (C-372 de 2002) precisó que el delegante conserva un deber de vigilancia y puede responder si falla en él.

> Para recordarlo: **otra persona jurídica = descentralizar · mismas paredes, otra sede = desconcentrar · un acto escrito que pasa la firma = delegar.**
''', rec='Descentraliza: otra persona jurídica. Desconcentra: dependencias de la misma entidad fuera de la sede. Delega: acto escrito, a directivos y asesores; el delegante reasume cuando quiera.', trampa='Llamar «descentralización» a lo que hace una oficina regional de la misma entidad.', fuentes=['L489', 'CP']),
  L('M15l2', 'Quién controla qué: control interno, disciplinario y líneas de defensa', '''
**La oficina de control interno (OCI) evalúa; no sanciona ni administra.** Es el componente de nivel directivo que **mide y evalúa la eficiencia, eficacia y economía de los demás controles** y asesora a la dirección para que haga los correctivos (Ley 87 de 1993, art. 9).

| Si en una auditoría la OCI encuentra… | Lo que hace | Lo que **no** hace |
|---|---|---|
| Debilidades en un proceso | Las comunica en su informe y recomienda acciones de mejora | Ejecutar ella misma las acciones (sería coadministrar) |
| Hechos que pueden ser falta disciplinaria, delito o daño fiscal | Informa al **representante legal** y **pone los hechos en conocimiento** de la autoridad competente (control disciplinario interno, PGN, Fiscalía, Contraloría) | **Sancionar** o abrir ella misma el proceso disciplinario |

**Las líneas de defensa (MIPG, 7.ª dimensión):**
- **Línea estratégica:** alta dirección y comité institucional de coordinación de control interno.
- **Primera línea:** los **líderes de proceso** y sus equipos. Ejecutan los controles y **reportan sus avances**; el informe de un plan lo hace quien lo ejecuta.
- **Segunda línea:** planeación, riesgos y otras áreas que **asesoran y monitorean** a la primera.
- **Tercera línea:** la **OCI**, con evaluación **independiente**.

**Los cinco componentes del MECI:** ambiente de control (el **compromiso de la alta dirección** con la integridad y el control), evaluación del riesgo, actividades de control, información y comunicación, y actividades de monitoreo.

**Tipos de control (Guía de riesgos de Función Pública, versión 6):**
- **Preventivo:** actúa **antes**, sobre la causa. Baja la **probabilidad**. Es el que más peso recibe al valorar controles.
- **Detectivo:** descubre el problema **mientras ocurre**. También actúa sobre la probabilidad.
- **Correctivo:** actúa **después** de que el riesgo se materializó. Reduce el **impacto**, no evita que pase. Es el de menor peso.

> Para recordarlo: **la OCI mira, mide, informa y recomienda; quien sanciona es otro. La primera línea reporta lo suyo.**
''', rec='OCI: evalúa y recomienda, no sanciona ni coadministra. Primera línea: líder del proceso. Preventivo baja probabilidad; correctivo baja impacto.', trampa='Pensar que la OCI puede sancionar o que debe asumir la ejecución de un plan atrasado.', fuentes=['L87', 'D1499', 'GRIESGO']),
  L('M15l3', 'Cuando se vulnera un derecho: tutela, cumplimiento, acción popular y medios de control', '''
El auxiliar no demanda, pero **orienta** al ciudadano y **tramita** los documentos de estas acciones. Debe saber cuál es cuál.

| Mecanismo | Para qué | Datos que el examen pregunta |
|---|---|---|
| **Tutela** (CP, art. 86; Decreto 2591 de 1991) | Proteger **derechos fundamentales** amenazados o vulnerados | Es **subsidiaria**: no procede si hay otro medio eficaz, salvo como **mecanismo transitorio** para evitar un perjuicio irremediable. En ese caso el afectado debe presentar la acción principal en **4 meses** desde el fallo o cesan sus efectos (art. 8). Entre la solicitud y el fallo no pueden pasar más de **10 días** (CP, art. 86) |
| **Acción de cumplimiento** (CP, art. 87; Ley 393 de 1997; CPACA, art. 146) | Que una autoridad cumpla una **ley o un acto administrativo** | Exige **constituir en renuencia** a la autoridad antes de demandar |
| **Acción popular** (CP, art. 88; Ley 472 de 1998) | Proteger **derechos colectivos**: ambiente sano, espacio público, moralidad administrativa | La puede presentar cualquier persona |
| **Nulidad** (CPACA, art. 137) | Sacar del ordenamiento un acto **general** contrario a la norma superior | Cualquier persona |
| **Nulidad y restablecimiento del derecho** (CPACA, art. 138) | Anular un acto **particular** que lesionó un derecho y que se lo **restablezcan** | Caduca en **4 meses** desde la notificación, comunicación, ejecución o publicación (art. 164, num. 2, lit. d). Antes se deben haber agotado los recursos **obligatorios** (la apelación; la reposición no lo es) |
| **Reparación directa** (CPACA, art. 140) | Que el Estado **indemnice** un daño antijurídico causado por un **hecho, una omisión o una operación** (no por un acto) | Caduca en **2 años** desde el hecho (art. 164, num. 2, lit. i) |

**La pregunta clave:** ¿el daño viene de **un acto administrativo** (una resolución que niega, sanciona o retira)? → nulidad y restablecimiento. ¿Viene de **un hecho** (un accidente, una obra, una omisión)? → reparación directa.

> Para recordarlo: **tutela = fundamental y subsidiaria; cumplimiento = renuencia; popular = colectivo; acto particular = nulidad y restablecimiento (4 meses); hecho = reparación directa (2 años).**
''', rec='Tutela transitoria: acción principal en 4 meses. Acto particular: nulidad y restablecimiento (4 meses). Hecho u omisión: reparación directa (2 años). Cumplimiento: renuencia previa.', trampa='Elegir reparación directa cuando el daño lo causó una resolución.', fuentes=['CP', 'D2591', 'L1437']),
 ],
 T('Organización y control', T('!Repartir funciones', 'Descentralización: otra persona jurídica', 'Desconcentración: dependencias fuera de la sede', 'Delegación: acto escrito, reasumible'),
   T('!Control', 'OCI: evalúa y recomienda', 'No sanciona ni coadministra', 'Líneas de defensa', 'Preventivo > detectivo > correctivo'),
   T('!Proteger derechos', 'Tutela: 10 días; transitoria → 4 meses', 'Cumplimiento: renuencia', 'Popular: colectivos', 'N y R: 4 meses', 'Reparación directa: 2 años')),
 [
 MQ('M15q01', 'La Procuraduría quiere que los trámites de certificados que hoy solo se atienden en Bogotá se resuelvan también en las procuradurías regionales, que son dependencias de la misma entidad ubicadas en los departamentos. El acto de estructura asigna esa función a las regionales y el Procurador conserva la facultad de dar instrucciones sobre cómo se cumple. El secretario de la regional de Córdoba pregunta qué figura es.', 'Esta forma de repartir la función corresponde a la',
   ('desconcentración, porque la función se radica en dependencias de la misma entidad situadas fuera de la sede principal, sin que cambie el titular', 'Correcto. Ley 489 de 1998, art. 8.'),
   [('descentralización, porque la función sale de Bogotá y la asumen las regiones con autonomía propia', 'Las regionales no tienen personería jurídica propia: siguen siendo la PGN.'),
    ('delegación, porque el Procurador entrega a las regionales una función que antes cumplía la sede central', 'La delegación es un acto de una autoridad que transfiere el ejercicio de sus funciones a un colaborador; aquí el reparto viene de la estructura.'),
    ('participación ciudadana, porque el servicio se acerca a los usuarios de cada departamento', 'Acercar el servicio es el fin, no la figura jurídica.')],
   'Ley 489 de 1998, arts. 7, 8 y 9', lib='L489', d=2, b=4, f='quien', r='Misma entidad, otra sede: desconcentración.'),
 MQ('M15q02', 'El jefe de la División Administrativa de la PGN expide una resolución en la que entrega al coordinador del grupo de almacén, empleado del nivel directivo, la firma de las órdenes de salida de bienes. Dos meses después, por un problema con los inventarios, el jefe quiere volver a firmar él mismo esas órdenes. Un auxiliar le pregunta a la abogada del área si eso es posible.', 'La abogada le responde que el jefe',
   ('puede reasumir la función en cualquier momento, porque en la delegación el delegante conserva la competencia y puede revocarla', 'Correcto. Ley 489 de 1998, arts. 9 y 12.'),
   [('no puede hacerlo, porque la delegación transfirió definitivamente la competencia al coordinador', 'La delegación transfiere el ejercicio, no la titularidad.'),
    ('solo puede hacerlo si el coordinador acepta por escrito devolver la función', 'El delegante no necesita la aceptación del delegatario.'),
    ('debe pedir antes autorización a la oficina de control interno, porque se trata de inventarios', 'La OCI evalúa; no autoriza decisiones de gestión.')],
   'Ley 489 de 1998, arts. 9 a 12', lib='L489', d=2, b=3, f='quepasa', r='Delegación: el delegante reasume y revoca cuando quiera.'),
 MQ('M15q03', 'Un ciudadano demanda a la PGN porque una orden de salida de bienes, firmada por el coordinador de almacén en virtud de una delegación escrita del jefe de la División Administrativa, le causó perjuicios. El coordinador alega que la responsabilidad es del jefe, porque la función era originalmente de él. El jefe no intervino en esa decisión concreta.', 'Según la regla general de la Ley 489, la responsabilidad por esa decisión',
   ('corresponde al delegatario, porque la delegación exime de responsabilidad al delegante, sin perjuicio de su deber de vigilancia', 'Correcto. Ley 489 de 1998, art. 12; sentencia C-372 de 2002.'),
   [('corresponde siempre al jefe, porque es el titular original de la función delegada', 'Invierte la regla del art. 12.'),
    ('se reparte por partes iguales entre jefe y coordinador, porque ambos actuaron', 'Regla inventada.'),
    ('corresponde a la oficina de control interno, porque no advirtió el riesgo a tiempo', 'La OCI no responde por las decisiones de gestión.')],
   'Ley 489 de 1998, art. 12', lib='L489', d=3, b=4, f='quepasa', r='Delegación: responde el delegatario; el delegante vigila.'),
 MQ('M15q04', 'Para descongestionar su despacho, un procurador regional proyecta una resolución con la que pretende delegar en su secretario la expedición de un reglamento interno de carácter general que una ley le asignó a él sin autorizar su delegación. El auxiliar que transcribe el borrador tiene dudas.', 'Frente a esa delegación, lo correcto es advertir que',
   ('no es posible, porque la expedición de reglamentos de carácter general no se puede delegar salvo autorización expresa de la ley', 'Correcto. Ley 489 de 1998, art. 11, num. 1.'),
   [('es válida siempre que la resolución sea escrita y diga qué funciones se delegan', 'El acto escrito es requisito, pero no salva una función indelegable.'),
    ('es válida porque el secretario es de su confianza y conoce el tema', 'La confianza no habilita la delegación.'),
    ('solo requiere que el secretario firme como «delegatario» para que tenga efectos', 'Formalidad que no resuelve la prohibición.')],
   'Ley 489 de 1998, arts. 10 y 11', lib='L489', d=2, b=3, f='quien', r='No se delegan reglamentos generales (salvo ley), ni lo recibido por delegación.'),
 MQ('M15q05', 'En una auditoría, la jefe de control interno de una entidad pública descubre que un funcionario de tesorería pagó dos veces la misma cuenta a un contratista conocido suyo. El funcionario sigue en su cargo y el director está de vacaciones; la subdirectora le sugiere a la jefe de control interno que «resuelva el asunto ella misma».', 'De acuerdo con su rol, la jefe de control interno debe',
   ('informar al representante legal y poner los hechos en conocimiento de las autoridades competentes, sin sancionar ella misma', 'Correcto. La OCI evalúa e informa (Ley 87 de 1993, art. 9); la potestad disciplinaria es de otras dependencias.'),
   [('suspender de inmediato al funcionario y abrirle proceso disciplinario desde su oficina', 'Extralimitación: la OCI no tiene potestad disciplinaria.'),
    ('esperar a que el director regrese de vacaciones para decidir si se informa algo', 'Inacción frente a un posible delito o falta.'),
    ('ordenar al contratista que devuelva el dinero y archivar el hallazgo si lo hace', 'Resolver por fuera de los canales legales.')],
   'Ley 87 de 1993, art. 9', lib='L87', d=2, b=4, f='quien', r='La OCI informa y traslada; no sanciona.'),
 MQ('M15q06', 'El director de una entidad le pide a la jefe de control interno que, mientras dura una vacante, ella misma ejecute y reporte el plan de mejoramiento del área de contratación, porque «conoce mejor que nadie los hallazgos». La líder del proceso de contratación está en su cargo.', 'La respuesta más adecuada de la jefe de control interno es',
   ('aclarar que la ejecución y el reporte de avances le corresponden a la líder del proceso, y que la OCI hace el seguimiento independiente', 'Correcto. Primera línea ejecuta y reporta; tercera línea evalúa (MIPG, 7.ª dimensión).'),
   [('aceptar y ejecutar el plan, porque así se cierra más rápido el hallazgo', 'Coadministrar le quita independencia a la OCI.'),
    ('aceptar solo si el director lo ordena por escrito', 'La forma no cambia que sea un rol incompatible.'),
    ('pedir que el plan lo ejecute la oficina de planeación, porque es la segunda línea', 'La segunda línea asesora y monitorea; no reemplaza al dueño del proceso.')],
   'Decreto 1499 de 2017 (MIPG, 7.ª dimensión); Ley 87 de 1993, art. 9', lib='D1499', d=2, b=4, f='quien', r='El plan lo ejecuta y reporta la primera línea (líder del proceso).'),
 MQ('M15q07', 'En la División Financiera se materializó varias veces el riesgo de pagar facturas sin soportes. El líder propone tres controles: una lista de chequeo que impide radicar la cuenta si falta un soporte; una revisión semanal de pagos para detectar los que salieron sin soporte; y un procedimiento para recuperar el dinero cuando se detecte el error. La asesora de riesgos le explica cómo se valoran.', 'Sobre el procedimiento para recuperar el dinero, la asesora le explica que',
   ('es un control correctivo: reduce el impacto después de que el riesgo ocurre, pero no evita que ocurra, y por eso pesa menos', 'Correcto. Guía de riesgos de Función Pública, versión 6.'),
   [('es el más fuerte de los tres, porque recupera los recursos públicos', 'Recuperar no previene: es el de menor peso.'),
    ('es preventivo, porque desanima a los funcionarios a cometer el error', 'Actúa después del hecho: es correctivo.'),
    ('no es un control, porque las acciones de recuperación solo las puede hacer la Contraloría', 'Las entidades sí diseñan controles correctivos.')],
   'Guía para la administración del riesgo y el diseño de controles, Función Pública, v6 (2022)', lib='GRIESGO', d=3, b=4, f='mejor', r='Preventivo baja probabilidad (más peso); correctivo baja impacto (menos peso).'),
 MQ('M15q08', 'En la auditoría de una entidad, el equipo encuentra que los directivos toleran que se omitan los procedimientos, no hay código de integridad adoptado y el comité de control interno no se reúne hace un año. El auditor debe ubicar el hallazgo en uno de los componentes del MECI.', 'El componente afectado de forma directa es el',
   ('ambiente de control, que depende del compromiso de la alta dirección con la integridad y el funcionamiento del sistema', 'Correcto. MECI, MIPG 7.ª dimensión.'),
   [('de actividades de monitoreo, porque el comité no hace seguimiento', 'El monitoreo es evaluación; la falla de fondo es de compromiso de la dirección.'),
    ('de evaluación del riesgo, porque no se identificaron los riesgos de omitir procedimientos', 'El hallazgo no es sobre identificación de riesgos.'),
    ('de información y comunicación, porque el código de integridad no fue divulgado', 'El código ni siquiera fue adoptado.')],
   'Decreto 1499 de 2017 (MIPG, 7.ª dimensión, MECI)', lib='D1499', d=2, b=4, f='comprension', r='Ambiente de control = compromiso de la alta dirección.'),
 MQ('M15q09', 'Una señora llega a la Procuraduría Provincial de Tunja angustiada: la EPS le niega una cirugía urgente y su médico dice que no puede esperar. Ya presentó una queja ante la Superintendencia de Salud, pero no le han respondido. Pregunta qué puede hacer de inmediato.', 'El auxiliar la orienta correctamente si le explica que puede',
   ('presentar una acción de tutela para proteger su derecho a la salud, que el juez debe resolver en un máximo de 10 días', 'Correcto. CP, art. 86: tutela para derechos fundamentales; fallo en 10 días.'),
   [('presentar una acción popular, porque la salud es un derecho de toda la comunidad', 'La acción popular protege derechos colectivos, no su caso individual.'),
    ('esperar la respuesta de la Superintendencia, porque la tutela solo procede después de agotar todos los trámites', 'Ante un perjuicio inminente la tutela procede aunque haya otro trámite en curso.'),
    ('demandar a la EPS en reparación directa para que le paguen la cirugía', 'La reparación directa indemniza daños causados; no ordena la cirugía urgente.')],
   'Constitución Política, art. 86; Decreto 2591 de 1991', lib='D2591', d=1, b=3, f='mejor', r='Derecho fundamental amenazado y urgente: tutela (fallo en 10 días).'),
 MQ('M15q10', 'Un juez concedió una tutela como mecanismo transitorio a un exservidor al que una resolución retiró del servicio, y ordenó su reintegro mientras se decide el asunto. El fallo se notificó el 2 de marzo. El exservidor le pregunta al auxiliar de la procuraduría judicial qué debe hacer ahora.', 'La orientación correcta es que debe',
   ('presentar la demanda de nulidad y restablecimiento del derecho dentro de los 4 meses siguientes al fallo, o cesarán sus efectos', 'Correcto. Decreto 2591 de 1991, art. 8.'),
   [('ratificar ante el mismo juez la tutela cada 4 meses para que el reintegro continúe', 'No existe esa ratificación.'),
    ('esperar a que la entidad revoque su resolución, porque la tutela ya resolvió el fondo', 'La tutela transitoria no resuelve el fondo.'),
    ('presentar una reparación directa dentro de los 2 años siguientes al retiro', 'El daño viene de un acto: el medio es nulidad y restablecimiento.')],
   'Decreto 2591 de 1991, art. 8; Ley 1437 de 2011, art. 138', lib='D2591', d=3, b=4, f='cuando', r='Tutela transitoria: acción principal en 4 meses.'),
 MQ('M15q11', 'A un contratista le liquidaron mal un contrato mediante una resolución que ya está en firme, y quiere que la anulen y le paguen lo que le corresponde. Otro ciudadano sufrió daños en su casa porque una obra de la misma entidad se derrumbó. Ambos preguntan en la ventanilla qué medio de control usar.', 'Al contratista le corresponde la nulidad y restablecimiento del derecho, y al ciudadano de la obra',
   ('la reparación directa, porque su daño proviene de un hecho y no de un acto administrativo', 'Correcto. CPACA, arts. 138 y 140.'),
   [('también la nulidad y restablecimiento, porque la obra la autorizó un acto administrativo', 'El daño lo causó el derrumbe, un hecho.'),
    ('la acción de cumplimiento, porque la entidad no cumplió las normas de construcción', 'El cumplimiento busca que se acate una norma, no indemnizar.'),
    ('la acción de nulidad simple, porque cualquier persona puede demandar', 'La nulidad simple es para actos generales.')],
   'Ley 1437 de 2011, arts. 137, 138 y 140', lib='L1437', d=2, b=4, f='contrastado', r='Acto → nulidad y restablecimiento; hecho u omisión → reparación directa.'),
 MQ('M15q12', 'Un municipio lleva un año sin aplicar un acuerdo del concejo que ordena publicar en la web las actas de las juntas de contratación. Un veedor quiere acudir al juez para que se cumpla esa norma. Antes, pregunta en la personería qué paso previo debe dar.', 'El paso previo es',
   ('pedirle por escrito a la autoridad que cumpla y esperar su respuesta, para constituirla en renuencia', 'Correcto. CPACA, art. 146; Ley 393 de 1997.'),
   [('presentar primero una tutela, porque el derecho a la información es fundamental', 'El caso es de cumplimiento de una norma: el requisito es la renuencia.'),
    ('agotar el recurso de apelación contra el acuerdo del concejo', 'No hay acto particular que apelar.'),
    ('presentar una acción popular, que siempre debe preceder a la de cumplimiento', 'Regla inventada.')],
   'Ley 1437 de 2011, art. 146; Ley 393 de 1997', lib='L1437', d=2, b=3, f='quesigue', r='Acción de cumplimiento: renuencia previa.'),
 ],
 [C('Descentralización.', 'Competencias a otra entidad con personería jurídica, autonomía y patrimonio propios (Ley 489, art. 7).'),
  C('Desconcentración.', 'Funciones radicadas en dependencias de la misma entidad fuera de la sede principal; el titular no cambia (art. 8).'),
  C('Delegación.', 'Acto escrito que transfiere el ejercicio de funciones a colaboradores (directivos y asesores) u otras autoridades; reasumible (arts. 9 y 10).'),
  C('¿Quién responde en la delegación?', 'El delegatario; el delegante conserva el deber de vigilar (art. 12; C-372 de 2002).'),
  C('¿Qué no se delega?', 'Reglamentos generales (salvo ley), lo recibido por delegación y lo indelegable por naturaleza o mandato (art. 11).'),
  C('La OCI encuentra un posible delito.', 'Informa al representante legal y traslada a la autoridad competente; no sanciona (Ley 87, art. 9).'),
  C('¿Quién reporta el avance de un plan de mejoramiento?', 'La primera línea: el líder del proceso.'),
  C('Control preventivo, detectivo, correctivo.', 'Preventivo y detectivo bajan la probabilidad; correctivo baja el impacto y pesa menos.'),
  C('Tutela como mecanismo transitorio.', 'Acción principal en 4 meses desde el fallo o cesan sus efectos (Decreto 2591, art. 8).'),
  C('Acto particular que lesionó un derecho.', 'Nulidad y restablecimiento: 4 meses (CPACA, arts. 138 y 164).'),
  C('Daño causado por un hecho u omisión.', 'Reparación directa: 2 años (CPACA, arts. 140 y 164).'),
  C('Acción de cumplimiento.', 'Para que se cumpla una ley o un acto; exige renuencia previa (CPACA, art. 146).'),
 ])

# ---------------------------------------------------------------- M16
M16 = MOD('M16', '16', 'El procedimiento administrativo (CPACA) paso a paso', 'Terceros, notificaciones, recursos, firmeza, silencio administrativo y revocatoria directa', '#E6DDF5', 'oficial', [4, 6, 7, 9],
 'Conocimiento esencial común: gestión pública y funcionamiento del Estado · Funciones 4, 6 y 7', 4,
 [L('M16l1', 'De la actuación a la notificación', '''
**El recorrido de una actuación administrativa (Ley 1437 de 2011):**
1. **Inicia** por petición, por un deber legal o de oficio (art. 4).
2. Si la decisión puede **afectar directamente a terceros** que no pidieron nada, se les **comunica** la existencia de la actuación para que puedan intervenir. Si no se les puede localizar, se publica en un medio masivo o se usa otro medio eficaz (art. 37).
3. Se recogen las **pruebas** necesarias (art. 40).
4. Se **decide** con un acto motivado (art. 42).
5. Se **notifica**.

**Notificar no es lo mismo que comunicar.** La notificación da a conocer una **decisión** al interesado y desde ella corren los términos para recurrir. La comunicación informa algo (por ejemplo, a terceros que existe una actuación).

| Forma | Regla | Artículo |
|---|---|---|
| **Personal** | Regla general para la decisión que pone fin a la actuación. Se entrega **copia íntegra, auténtica y gratuita** y se indican los **recursos**, ante quién y en qué plazo | 67 |
| **Citación** | Si no hay un medio más eficaz, se envía citación **dentro de los 5 días** siguientes a la expedición del acto | 68 |
| **Aviso** | Si pasados **5 días** de la citación no se pudo notificar personalmente. Se entiende surtida **al finalizar el día siguiente** al de la entrega del aviso | 69 |
| **Electrónica** | Solo si el interesado **aceptó** ese medio. Queda surtida desde la **fecha y hora en que accede al acto**, que la administración debe **certificar** | 56 (mod. Ley 2080 de 2021, art. 10) |
| **Conducta concluyente** | Si la notificación fue irregular, igual produce efectos cuando el interesado muestra que conoce el acto, lo consiente o lo recurre | 72 |

> Para recordarlo: **5 días para citar, 5 días para esperar, aviso surtido al día siguiente. Lo electrónico cuenta cuando el ciudadano abre, no cuando la entidad envía.**
''', rec='Terceros: comunicar la actuación (art. 37). Personal → citación en 5 días → aviso a los 5 días → surtida al día siguiente de entregado. Electrónica: autorizada; vale desde que accede.', trampa='Tener por notificado electrónicamente al ciudadano desde el envío del correo o desde que «contestó».', fuentes=['L1437', 'L2080']),
  L('M16l2', 'Recursos y firmeza', '''
**Recursos contra los actos definitivos (art. 74):**
| Recurso | Ante quién | Para qué |
|---|---|---|
| **Reposición** | Quien **expidió** el acto | Que lo aclare, modifique, adicione o revoque |
| **Apelación** | El **superior** inmediato administrativo o funcional | Lo mismo, ante el superior |
| **Queja** | El superior | Cuando se **rechaza** la apelación |

**Cuándo y cómo:**
- Por escrito, **en la diligencia de notificación personal o dentro de los 10 días siguientes**, o de los 10 días siguientes a la notificación por aviso o al vencimiento del término de publicación (art. 76).
- La **apelación es obligatoria** para luego demandar; la **reposición no** (arts. 76 y 161, num. 2).
- Los recursos se conceden en **efecto suspensivo**: el acto no se ejecuta mientras se decide (art. 79). Si hay pruebas, el término no pasa de **30 días**.
- Si el recurso no se decide en **2 meses**, se entiende **negado** (silencio negativo en recursos, art. 86). La autoridad sigue obligada a decidir.

**Firmeza (art. 87):** el acto queda en firme cuando contra él **no procede** ningún recurso; cuando los recursos se **decidieron**; cuando **vence el término** sin que se interpongan; o cuando se acepta el **desistimiento**.

> Para recordarlo: **reposición al mismo, apelación al superior, queja si niegan la apelación; 10 días; 2 meses sin respuesta al recurso = negado.**
''', rec='Recursos: 10 días. Apelación obligatoria para demandar. Efecto suspensivo. Recurso sin decidir en 2 meses: negado. Firmeza: art. 87.', trampa='Creer que el silencio sobre un recurso equivale a que se aceptó.', fuentes=['L1437']),
  L('M16l3', 'Silencio administrativo, revocatoria directa y pérdida de fuerza ejecutoria', '''
**Silencio administrativo:**
- **Negativo (regla general):** si pasan **3 meses** desde la petición sin que se notifique decisión, se entiende **negada** (art. 83). Sirve para que el ciudadano pueda acudir al juez; **no** libera a la entidad de responder, ni la exime de responsabilidad.
- **Positivo (excepción):** solo cuando una **ley especial** lo prevé de manera expresa (art. 84). Quien lo invoca protocoliza la petición con declaración jurada (art. 85).
- La demora en responder una petición nunca crea «aprobaciones automáticas» por fuera de esas leyes especiales.

**Revocatoria directa (arts. 93 a 97):** la autoridad que expidió el acto (o su superior) lo retira de oficio o a petición de parte cuando:
1. es **manifiestamente contrario** a la Constitución o la ley;
2. no se ajusta al **interés público o social** o atenta contra él;
3. causa un **agravio injustificado** a una persona.

| Límite | Regla |
|---|---|
| Por la causal 1, **a petición de parte** | No procede si el peticionario **interpuso recursos** contra el acto o si **caducó** el medio de control (art. 94) |
| Oportunidad | Procede aunque se haya demandado, **siempre que no se haya notificado el auto admisorio** de la demanda; la solicitud se resuelve en **2 meses** y contra esa decisión no hay recurso (art. 95). Con más razón, **no procede frente a lo ya decidido por una sentencia en firme**, que hizo tránsito a cosa juzgada |
| Efectos | Ni la solicitud ni su decisión **reviven términos** para demandar (art. 96) |
| Actos particulares | Necesita el **consentimiento previo, expreso y escrito** del titular; si no lo da, la autoridad debe demandar su propio acto (art. 97) |

**Pérdida de ejecutoriedad (art. 91):** el acto sigue vigente pero ya no se puede hacer cumplir si lo **suspende provisionalmente** un juez, si **desaparecen sus fundamentos**, si en **5 años** desde su firmeza la autoridad no lo ejecuta, si se cumple la **condición resolutoria** o si **pierde vigencia**.

> Para recordarlo: **3 meses sin respuesta = negado (salvo ley especial); revocar un acto particular exige el sí escrito del titular; con sentencia en firme ya no se revoca.**
''', rec='Silencio negativo: 3 meses. Positivo: solo por ley especial. Revocatoria: no con auto admisorio notificado ni con sentencia en firme; particular, con consentimiento escrito. Ejecutoriedad se pierde a los 5 años sin ejecutar.', trampa='Tratar el silencio como aprobación automática o creer que la revocatoria solo procede de oficio.', fuentes=['L1437']),
 ],
 T('Procedimiento administrativo', T('!Actuación', 'Terceros: comunicar (art. 37)', 'Pruebas', 'Decisión motivada'),
   T('!Notificación', 'Personal', 'Citación: 5 días', 'Aviso: surtida al día siguiente', 'Electrónica: desde que accede', 'Conducta concluyente'),
   T('!Recursos', 'Reposición · apelación · queja', '10 días', 'Apelación obligatoria', 'Sin decisión en 2 meses: negado', 'Firmeza (art. 87)'),
   T('Silencio y revocatoria', 'Negativo: 3 meses', 'Positivo: ley especial', 'Revocatoria: 3 causales', 'Particular: consentimiento escrito', 'Pérdida de ejecutoriedad: 5 años')),
 [
 MQ('M16q01', 'La Procuraduría Regional de Santander adelanta una actuación administrativa para decidir si devuelve a un proveedor una garantía. Durante el trámite se advierte que la decisión puede afectar directamente a una cooperativa que le prestó dinero al proveedor con esa garantía, aunque la cooperativa no ha pedido nada. El auxiliar arma el expediente.', 'Antes de decidir de fondo, la autoridad debe',
   ('comunicar a la cooperativa la existencia de la actuación, su objeto y el nombre del peticionario, para que pueda hacerse parte', 'Correcto. CPACA, art. 37.'),
   [('notificarle personalmente la decisión final, porque solo así se entera', 'Llegaría tarde: el deber es comunicar antes, para que intervenga.'),
    ('citarla a que se notifique por estrado del inicio de la actuación', 'El inicio se comunica; no hay «estrado» en esta actuación.'),
    ('abstenerse de contactarla, porque no presentó ninguna petición', 'Precisamente el art. 37 protege a quien no pidió nada.')],
   'Ley 1437 de 2011, art. 37', lib='L1437', d=2, b=3, f='quesigue', r='Terceros directamente afectados: se les comunica la actuación.'),
 MQ('M16q02', 'Un ciudadano autorizó por escrito ser notificado por correo electrónico. La División Gestión Humana le envió la resolución el lunes a las 9:00 a. m.; el sistema de la entidad certifica que él abrió el mensaje y el acto el miércoles a las 4:00 p. m.; el jueves respondió el correo diciendo que no estaba de acuerdo.', 'La notificación electrónica quedó surtida',
   ('el miércoles a las 4:00 p. m., cuando accedió al acto, según la certificación de la entidad', 'Correcto. CPACA, art. 56, mod. por la Ley 2080 de 2021, art. 10.'),
   [('el lunes a las 9:00 a. m., porque la notificación se entiende hecha con el envío del correo', 'El envío no basta: cuenta el acceso.'),
    ('el jueves, cuando el ciudadano respondió el correo manifestando su desacuerdo', 'La respuesta del ciudadano no es el momento de la notificación.'),
    ('al día siguiente del envío, como ocurre con la notificación por aviso', 'Confunde la regla del aviso (art. 69).')],
   'Ley 1437 de 2011, art. 56 (mod. Ley 2080 de 2021)', lib='L2080', d=2, b=3, f='cuando', r='Electrónica: surtida cuando accede al acto (certificado por la entidad).'),
 MQ('M16q03', 'La División Financiera expidió una resolución que niega un reembolso. Se envió citación al interesado, quien no se presentó. Pasados 5 días, el auxiliar entregó el aviso con copia del acto en la dirección del interesado el martes 10.', 'La notificación por aviso se considera surtida',
   ('al finalizar el miércoles 11, día siguiente al de la entrega del aviso', 'Correcto. CPACA, art. 69.'),
   [('el martes 10, en el momento en que se entregó el aviso', 'Se entiende surtida al finalizar el día siguiente.'),
    ('cuando el interesado firme la constancia de recibo del aviso', 'El aviso no depende de su firma.'),
    ('pasados 10 días desde la entrega, que es el término para recurrir', 'Confunde notificación con término de recursos.')],
   'Ley 1437 de 2011, arts. 68 y 69', lib='L1437', d=2, b=3, f='cuando', r='Aviso: surtido al finalizar el día siguiente a su entrega.'),
 MQ('M16q04', 'Una resolución que impone una multa a un proveedor se notificó con un error: no se indicaron los recursos procedentes. A los 6 días, el proveedor presentó un recurso de reposición en el que discute el monto de la multa.', 'Sobre la notificación defectuosa, lo correcto es concluir que',
   ('se entiende hecha por conducta concluyente, porque el proveedor demostró conocer el acto al recurrirlo', 'Correcto. CPACA, art. 72.'),
   [('es nula y la actuación debe empezar de nuevo desde la citación', 'El art. 72 permite convalidarla por conducta concluyente.'),
    ('debe repetirse para que corran otra vez los 10 días del recurso', 'El recurso ya se presentó; no hay que repetir.'),
    ('no tiene importancia, porque los errores de forma nunca afectan las notificaciones', 'Sí la afectan; aquí se convalida por la conducta.')],
   'Ley 1437 de 2011, arts. 67 y 72', lib='L1437', d=3, b=4, f='quepasa', r='Notificación irregular + el interesado recurre = conducta concluyente.'),
 MQ('M16q05', 'A una servidora de la Procuraduría Provincial de Ibagué le notificaron personalmente el 3 de junio una resolución que le niega una prima. Ella quiere que la revise el superior de quien la firmó y luego, si sigue en desacuerdo, demandar.', 'Para no perder la posibilidad de demandar, ella debe',
   ('interponer el recurso de apelación por escrito dentro de los 10 días siguientes a la notificación', 'Correcto. CPACA, arts. 74, 76 y 161, num. 2.'),
   [('interponer solo la reposición, porque es el único recurso obligatorio', 'La obligatoria es la apelación.'),
    ('esperar 3 meses para que opere el silencio negativo y luego demandar', 'Ya hubo decisión expresa: el silencio no aplica.'),
    ('presentar el recurso de queja ante el superior dentro de los 5 días', 'La queja procede cuando se rechaza la apelación.')],
   'Ley 1437 de 2011, arts. 74, 76 y 161', lib='L1437', d=2, b=3, f='quesigue', r='Apelación: 10 días; obligatoria para demandar.'),
 MQ('M16q06', 'Un contratista apeló a tiempo una resolución que le liquidó el contrato. Han pasado 2 meses y 10 días desde que presentó el recurso, sin pruebas pendientes, y la entidad no le ha notificado ninguna decisión. Él cree que ganó porque «quien calla otorga».', 'Frente a su interpretación, lo correcto es explicarle que',
   ('el recurso se entiende negado por silencio negativo, lo que le permite demandar, sin que la entidad quede liberada de decidirlo', 'Correcto. CPACA, art. 86.'),
   [('el recurso se entiende concedido, porque la entidad dejó vencer el término', 'El silencio en recursos es negativo.'),
    ('debe esperar a que se cumplan 3 meses, que es el término del silencio para todo trámite', 'Para recursos el término es de 2 meses.'),
    ('el recurso se archiva por abandono y la resolución queda ejecutoriada sin posibilidad de demanda', 'Regla inventada; el silencio le abre el camino judicial.')],
   'Ley 1437 de 2011, art. 86', lib='L1437', d=2, b=4, f='quepasa', r='Recurso sin decisión en 2 meses: negado (puede demandar).'),
 MQ('M16q07', 'Un ciudadano solicitó a una alcaldía el reconocimiento de un auxilio de vivienda. Pasaron más de 3 meses sin respuesta. Ninguna ley especial prevé silencio positivo para ese trámite. Él acude a la personería convencido de que el auxilio quedó reconocido automáticamente.', 'La pretensión de reconocimiento automático es',
   ('improcedente, porque la falta de respuesta en ese plazo configura silencio negativo, salvo que una ley especial diga otra cosa', 'Correcto. CPACA, arts. 83 y 84.'),
   [('procedente, porque la celeridad administrativa obliga a entender aprobado lo que no se responde', 'La celeridad no crea silencio positivo.'),
    ('procedente si el ciudadano protocoliza la petición ante notario', 'La protocolización solo aplica cuando la ley prevé silencio positivo.'),
    ('improcedente, porque la petición se entiende desistida al no haber respuesta', 'El silencio de la entidad no es desistimiento del ciudadano.')],
   'Ley 1437 de 2011, arts. 83 a 85', lib='L1437', d=2, b=4, f='quepasa', r='3 meses sin respuesta = negativo; positivo solo por ley especial.'),
 MQ('M16q08', 'Un ciudadano obtuvo hace un año una resolución que le reconoció un permiso. La entidad advierte ahora que el acto es manifiestamente contrario a la ley y quiere revocarlo de oficio. El titular del permiso se niega por escrito a dar su consentimiento.', 'En esta situación, la entidad',
   ('no puede revocarlo directamente y, si lo considera ilegal, debe demandarlo ante la jurisdicción', 'Correcto. CPACA, art. 97.'),
   [('puede revocarlo de oficio, porque la ilegalidad manifiesta prevalece sobre el consentimiento', 'Para actos particulares el art. 97 exige el consentimiento.'),
    ('puede revocarlo si le otorga al titular un recurso de reposición contra la revocatoria', 'El recurso no reemplaza el consentimiento.'),
    ('debe esperar 5 años a que el acto pierda su fuerza ejecutoria', 'Inacción; la vía es demandar su propio acto.')],
   'Ley 1437 de 2011, arts. 93 y 97', lib='L1437', d=3, b=4, f='quepasa', r='Revocar un acto particular: consentimiento previo, expreso y escrito; si no, demandar.'),
 MQ('M16q09', 'Un ciudadano pide en la Procuraduría Regional del Cauca la revocatoria directa de una resolución de una entidad que le negó una licencia. Al revisar el caso se constata que esa resolución ya fue demandada ante lo contencioso administrativo y que existe una sentencia en firme que la declaró ajustada a derecho.', 'La procedencia de esta solicitud de revocatoria es',
   ('inviable, porque la revocatoria no puede desconocer lo decidido en una sentencia judicial en firme', 'Correcto. CPACA, art. 95 y efectos de cosa juzgada.'),
   [('inviable, porque la revocatoria directa solo puede decretarse de oficio por la autoridad que expidió el acto', 'Falso: también procede a petición de parte (art. 93).'),
    ('viable, porque la revocatoria procede en cualquier tiempo y aun después de la sentencia', 'Procede solo mientras no se haya notificado el auto admisorio.'),
    ('viable, siempre que el ciudadano no hubiera interpuesto recursos contra el acto', 'Ese límite (art. 94) no salva la sentencia en firme.')],
   'Ley 1437 de 2011, arts. 93 a 95', lib='L1437', d=3, b=4, f='quepasa', r='Con auto admisorio notificado o sentencia en firme: no hay revocatoria.'),
 MQ('M16q10', 'Una persona presentó una solicitud de revocatoria directa contra un acto que le impuso una sanción. La entidad la negó a los 50 días. Para entonces, el término para demandar el acto ya había vencido. La persona sostiene que con la decisión de la revocatoria «le volvieron a correr los términos».', 'Su afirmación es',
   ('incorrecta, porque ni la solicitud de revocatoria ni su decisión reviven los términos para demandar', 'Correcto. CPACA, art. 96.'),
   [('correcta, porque cada decisión nueva abre un nuevo término de caducidad', 'El art. 96 dice lo contrario.'),
    ('correcta solo si la entidad resolvió después de 2 meses', 'Resolvió en 50 días y, de todos modos, no se reviven términos.'),
    ('incorrecta, porque la revocatoria directa no se puede pedir contra sanciones', 'Sí se puede pedir; lo que no hace es revivir términos.')],
   'Ley 1437 de 2011, art. 96', lib='L1437', d=2, b=3, f='quepasa', r='La revocatoria no revive términos.'),
 MQ('M16q11', 'Una resolución que ordenaba a un particular demoler un cerramiento quedó en firme en 2019. La autoridad nunca la ejecutó. En 2026, un nuevo funcionario quiere hacerla cumplir y le pide al auxiliar que prepare el oficio.', 'Antes de preparar el oficio, el auxiliar debe advertir que',
   ('el acto perdió su fuerza ejecutoria, porque pasaron más de 5 años desde su firmeza sin que la autoridad lo ejecutara', 'Correcto. CPACA, art. 91, num. 3.'),
   [('el acto fue derogado automáticamente al cambiar el funcionario que lo expidió', 'El cambio de funcionario no afecta la vigencia.'),
    ('el acto puede ejecutarse en cualquier tiempo, porque los actos en firme no caducan', 'Sí pierden ejecutoriedad a los 5 años sin ejecución.'),
    ('el acto debe notificarse otra vez para que vuelvan a correr los términos', 'Notificar de nuevo no revive la ejecutoriedad.')],
   'Ley 1437 de 2011, art. 91', lib='L1437', d=3, b=4, f='cuando', r='5 años en firme sin ejecutar: pierde fuerza ejecutoria.'),
 MQ('M16q12', 'Contra una resolución de la Secretaría General que negó una solicitud, el interesado presentó apelación dentro del término. El funcionario que expidió el acto la rechazó por considerar, sin razón, que se presentó tarde.', 'Para que el superior revise ese rechazo, el interesado puede',
   ('interponer el recurso de queja ante el superior', 'Correcto. CPACA, art. 74, num. 3.'),
   [('volver a presentar la apelación ante el mismo funcionario que la rechazó', 'No procede repetir el recurso rechazado.'),
    ('pedir la revocatoria directa del rechazo dentro de los 10 días siguientes', 'El mecanismo específico es la queja.'),
    ('esperar 2 meses a que opere el silencio negativo del recurso', 'Hubo decisión expresa de rechazo.')],
   'Ley 1437 de 2011, art. 74', lib='L1437', d=2, b=3, f='quesigue', r='Rechazan la apelación → queja ante el superior.'),
 MQ('M16q13', 'Un acto particular se notificó personalmente el 1 de abril. El interesado no presentó recurso alguno y los 10 días hábiles para hacerlo vencieron el 15 de abril. El 20 de abril pregunta si el acto ya está en firme.', 'El acto quedó en firme',
   ('desde el día siguiente al vencimiento del término para interponer los recursos, sin que se hubieran interpuesto', 'Correcto. CPACA, art. 87, num. 3.'),
   [('el mismo día de la notificación personal, porque desde ahí produce efectos', 'Mientras corre el término de recursos, no está en firme.'),
    ('cuando la entidad expida una constancia de ejecutoria, que es requisito de firmeza', 'La firmeza opera por ley; la constancia la certifica.'),
    ('al cumplirse 3 meses desde la notificación, por silencio administrativo', 'Confunde firmeza con silencio.')],
   'Ley 1437 de 2011, art. 87', lib='L1437', d=2, b=3, f='cuando', r='Firmeza: al vencer el término de recursos sin que se interpongan.'),
 MQ('M16q14', 'Un compañero de la Procuraduría Provincial de Cali afirma: «Cuando se interpone reposición contra una resolución, la entidad puede ejecutarla de inmediato, porque el recurso no suspende nada».', 'Usted le responde que su compañero',
   ('no tiene razón, porque los recursos se conceden en efecto suspensivo y el acto no se ejecuta mientras se deciden', 'Correcto. CPACA, art. 79.'),
   [('tiene razón, porque solo la apelación suspende la ejecución del acto', 'Ambos recursos se conceden en efecto suspensivo.'),
    ('tiene razón, porque los actos administrativos se presumen legales', 'La presunción de legalidad no elimina el efecto suspensivo.'),
    ('no tiene razón, porque el recurso deja sin efectos el acto de forma definitiva', 'Suspender no es anular.')],
   'Ley 1437 de 2011, art. 79', lib='L1437', d=2, b=3, f='comprension', r='Recursos: efecto suspensivo.'),
 ],
 [C('Terceros que la decisión puede afectar.', 'Se les comunica la actuación para que intervengan (art. 37).'),
  C('Notificar y comunicar.', 'Notificar da a conocer la decisión y abre términos de recursos; comunicar informa.'),
  C('Citación.', 'Dentro de los 5 días siguientes a la expedición del acto (art. 68).'),
  C('Notificación por aviso.', 'Si en 5 días no comparece; surtida al finalizar el día siguiente a la entrega (art. 69).'),
  C('Notificación electrónica.', 'Requiere aceptación; surtida desde que accede al acto, con certificación de la entidad (art. 56).'),
  C('Conducta concluyente.', 'La notificación irregular vale si el interesado conoce, consiente o recurre (art. 72).'),
  C('Recursos.', 'Reposición (mismo), apelación (superior), queja (si rechazan la apelación); 10 días (arts. 74 y 76).'),
  C('Recurso sin decisión en 2 meses.', 'Se entiende negado (art. 86).'),
  C('Silencio negativo.', '3 meses sin respuesta a la petición (art. 83). Positivo: solo por ley especial (art. 84).'),
  C('Firmeza del acto.', 'Sin recursos, recursos decididos, término vencido o desistimiento (art. 87).'),
  C('Revocar un acto particular.', 'Consentimiento previo, expreso y escrito del titular (art. 97).'),
  C('¿La revocatoria revive términos?', 'No (art. 96). Y no procede con auto admisorio notificado (art. 95).'),
  C('Pérdida de ejecutoriedad.', 'Suspensión provisional, fundamentos desaparecidos, 5 años sin ejecutar, condición resolutoria o pérdida de vigencia (art. 91).'),
 ])

# ---------------------------------------------------------------- M17
M17 = MOD('M17', '17', 'Servicio al ciudadano, accesibilidad y trámites', 'Política de servicio al ciudadano, PQRSD, enfoque diferencial, barreras y ajustes razonables, antitrámites y rendición de cuentas', '#CDEFE3', 'oficial', [4, 9],
 'Conocimiento esencial específico: atención al usuario · Competencia: orientación al usuario', 3,
 [L('M17l1', 'La política de servicio al ciudadano y las PQRSD', '''
**Dónde está en MIPG:** en la **3.ª dimensión, Gestión con valores para resultados**, dentro de la relación **Estado-ciudadano**, junto con las políticas de racionalización de trámites, participación ciudadana y transparencia. Busca un servicio **oportuno, de calidad, con enfoque diferencial y en lenguaje claro**.

**Canales de atención:** presencial (ventanilla), telefónico, virtual (web, correo, chat) y escrito. La información que se da por cualquier canal debe ser **la misma** y quedar **registrada**.

**Las PQRSD (tipos de solicitud que más se usan en las entidades):**
| Tipo | Qué es | Ejemplo en la PGN |
|---|---|---|
| **Petición** | Solicitud respetuosa por motivos de interés general o particular | Pedir copia de un documento |
| **Queja** | Inconformidad con la **conducta** de un servidor | «El funcionario de la ventanilla me trató mal» |
| **Reclamo** | Inconformidad con la **prestación** de un servicio | «Llevo un mes sin respuesta a mi solicitud» |
| **Sugerencia** | Propuesta para **mejorar** el servicio | «Pongan turnos por internet» |
| **Denuncia** | Puesta en conocimiento de una conducta posiblemente **irregular** para que se investigue | «El alcalde contrató a su sobrino» |

Toda entidad debe tener una dependencia que reciba, tramite y resuelva quejas, sugerencias y reclamos, y un espacio en su página web para recibirlos (Ley 1474 de 2011, art. 76). Todas se tramitan **con los términos del derecho de petición** (M07).

**Trato digno:** carta de trato digno, atención preferente y turnos (CPACA, arts. 5 y 7). **Lenguaje claro:** frases cortas, palabras comunes, el dato importante primero y lo que el ciudadano debe hacer.

> Para recordarlo: **queja = conducta de una persona; reclamo = falla del servicio; denuncia = posible irregularidad para investigar.**
''', rec='Servicio al ciudadano: 3.ª dimensión MIPG. Queja (conducta), reclamo (servicio), sugerencia (mejora), denuncia (irregularidad). Todo con términos de petición.', trampa='Llamar «queja» a la inconformidad por la demora del servicio (eso es un reclamo).', fuentes=['D1499', 'L1474', 'L1437']),
  L('M17l2', 'Accesibilidad, barreras y ajustes razonables', '''
**Ley 1618 de 2013 (derechos de las personas con discapacidad):**
- **Barreras** (art. 2, num. 5): obstáculos que impiden el ejercicio efectivo de los derechos. Pueden ser:
  - **Actitudinales:** conductas, palabras, prejuicios o estigmas («él no va a entender», «mejor que venga con un acompañante»).
  - **Comunicativas:** obstáculos para expresarse o recibir información (no hay intérprete de lengua de señas, el formulario solo está en letra pequeña).
  - **Físicas:** obstáculos materiales (escaleras sin rampa, ventanilla muy alta).
- **Ajustes razonables:** modificaciones y adaptaciones **necesarias y adecuadas** en un caso particular, que **no imponen una carga desproporcionada**, para que la persona ejerza sus derechos en igualdad de condiciones (definición de la Ley 1346 de 2009, adoptada por el art. 2 de la Ley 1618).

**Ley 1712 de 2014, art. 8 (criterio diferencial de accesibilidad):** la información pública se divulga en formatos y medios que permitan a los grupos étnicos y a las personas con discapacidad **acceder a ella**, incluso en otros idiomas o lenguas y en formatos alternativos comprensibles.

**En la ventanilla:**
- Se habla **directamente con la persona**, no con su acompañante.
- Se ofrecen **formatos alternativos** (letra grande, lectura en voz alta, apoyo del Centro de Relevo para personas sordas).
- Se da **atención preferente** (CPACA, art. 5, num. 6), sin exigir certificados.

> Para recordarlo: **actitudinal = prejuicio; comunicativa = no le llega o no puede expresar; física = no puede entrar o moverse. El ajuste razonable es la adaptación concreta que la resuelve.**
''', rec='Barreras: actitudinales (prejuicio), comunicativas (información), físicas (espacio). Ajuste razonable: adaptación necesaria sin carga desproporcionada. Accesibilidad de la información: Ley 1712, art. 8.', trampa='Llamar «comunicativa» a una barrera que nace del prejuicio de los funcionarios.', fuentes=['L1618', 'L1712', 'L1437']),
  L('M17l3', 'Menos trámites, más transparencia y rendición de cuentas', '''
**Antitrámites (Decreto Ley 019 de 2012):**
- **Prohibido exigir documentos que ya reposan en la entidad** ante la que se adelanta el trámite (art. 9). Tampoco se puede pedir información que repose en los archivos de otra entidad pública, cuando se pueda obtener por medios de intercambio de información.
- **Prohibido exigir declaraciones extrajuicio** para sustituir requisitos, salvo que la ley lo ordene (art. 7).
- Las autoridades deben **estandarizar** los trámites y **no** pedir más documentos ni copias que los estrictamente necesarios (art. 6).
- Los trámites de las entidades se inscriben en el **SUIT** (Sistema Único de Información de Trámites), que administra Función Pública.

**Rendición de cuentas (Ley 1757 de 2015, art. 48):** es el proceso por el cual las entidades **informan, explican y dan a conocer** los resultados de su gestión a la ciudadanía y la someten a **diálogo** y evaluación. Tiene tres elementos: **información**, **diálogo** y **responsabilidad** (incentivos y acciones de mejora). No es un evento de un día: es permanente.

**Transparencia activa y pasiva (Ley 1712):** la entidad **publica** por iniciativa propia lo mínimo obligatorio en su web (activa) y **responde** las solicitudes de información (pasiva, con los términos de la Ley 1755).

> Para recordarlo: **lo que ya tengo no se lo pido; lo que hago lo publico, lo explico y lo dialogo.**
''', rec='No pedir documentos que ya tiene la entidad (D. 019, art. 9). Nada de extrajuicios (art. 7). Rendición de cuentas: información, diálogo y responsabilidad (Ley 1757, art. 48).', trampa='Pedirle al ciudadano un certificado que la misma entidad expidió.', fuentes=['D019', 'L1757', 'L1712']),
 ],
 T('Servicio al ciudadano', T('!MIPG', '3.ª dimensión', 'Relación Estado-ciudadano', 'Canales', 'Lenguaje claro'),
   T('!PQRSD', 'Queja: conducta', 'Reclamo: servicio', 'Sugerencia: mejora', 'Denuncia: irregularidad'),
   T('!Accesibilidad', 'Barreras actitudinales, comunicativas y físicas', 'Ajustes razonables', 'Ley 1712, art. 8'),
   T('Trámites y cuentas', 'No pedir lo que ya se tiene', 'Sin extrajuicios', 'SUIT', 'Rendición de cuentas: información, diálogo, responsabilidad')),
 [
 MQ('M17q01', 'En la Procuraduría Regional de Chocó, una ciudadana escribe por la web: «Hace 25 días hábiles radiqué una solicitud de copias y nadie me ha respondido; el servicio de esta oficina es muy lento». No menciona a ningún funcionario en particular.', 'El auxiliar debe clasificar este escrito como',
   ('un reclamo, porque expresa inconformidad con la prestación del servicio', 'Correcto. Reclamo: falla en el servicio.'),
   [('una queja, porque la ciudadana está molesta con la Procuraduría', 'La queja se refiere a la conducta de un servidor.'),
    ('una denuncia, porque señala una posible falta de los funcionarios', 'No pone en conocimiento una conducta irregular concreta.'),
    ('una sugerencia, porque pide implícitamente que el servicio sea más rápido', 'No propone una mejora: reclama una falla.')],
   'Ley 1474 de 2011, art. 76; política de servicio al ciudadano (MIPG)', lib='L1474', d=1, b=3, f='comprension', r='Reclamo = falla del servicio; queja = conducta de un servidor.'),
 MQ('M17q02', 'Un señor con discapacidad auditiva llega a la ventanilla de la Procuraduría Provincial de Armenia acompañado de su hija. El auxiliar, sin mirarlo, le dice a la hija: «Dígale a su papá que mejor mande la solicitud por escrito, porque así es más fácil». El señor se va sin radicar.', 'El obstáculo que enfrentó el ciudadano es, ante todo, una barrera',
   ('actitudinal, porque nace del prejuicio del servidor y le impidió ejercer su derecho en igualdad de condiciones', 'Correcto. Ley 1618 de 2013, art. 2, num. 5.'),
   [('física, porque la ventanilla no estaba adaptada para personas sordas', 'El caso no habla del espacio físico.'),
    ('comunicativa, porque no había intérprete de lengua de señas disponible', 'Puede faltar el intérprete, pero lo que lo excluyó fue la actitud del servidor.'),
    ('tecnológica, porque no se le ofreció el canal virtual', 'No es una categoría de la Ley 1618 y no es lo que pasó.')],
   'Ley 1618 de 2013, art. 2', lib='L1618', d=2, b=4, f='comprension', r='Barrera actitudinal: prejuicio o estigma del servidor.'),
 MQ('M17q03', 'Una ciudadana ciega pide en la Procuraduría Regional de Sucre información sobre el estado de su queja. El formulario de consulta solo existe en papel con letra pequeña. El auxiliar tiene tiempo y puede leerle el formulario en voz alta y diligenciarlo con ella.', 'Lo más adecuado es',
   ('leerle el formulario, diligenciarlo con ella según lo que indique y darle la información en un formato que pueda usar', 'Correcto. Ajuste razonable y criterio diferencial de accesibilidad (Ley 1618; Ley 1712, art. 8).'),
   [('pedirle que regrese con un familiar que pueda leer y llenar el formulario', 'Traslada la carga y es una barrera.'),
    ('decirle que consulte la página web, porque allí está la información de las quejas', 'No resuelve su situación concreta.'),
    ('remitir su solicitud a la oficina de atención a personas con discapacidad de la alcaldía', 'La entidad competente es la PGN.')],
   'Ley 1618 de 2013; Ley 1712 de 2014, art. 8', lib='L1618', d=1, b=3, f='mejor', r='Ajuste razonable: adaptar el trámite a la persona.'),
 MQ('M17q04', 'Para tramitar una certificación laboral, la División Gestión Humana de la PGN le pide a un exservidor una declaración extrajuicio en la que conste que trabajó en la entidad, además de copia de su acta de posesión, que reposa en la historia laboral.', 'Estas exigencias',
   ('son improcedentes: no se pueden pedir declaraciones extrajuicio ni documentos que ya reposan en la entidad', 'Correcto. Decreto Ley 019 de 2012, arts. 7 y 9.'),
   [('son válidas, porque la certificación laboral es un documento oficial que requiere soportes', 'Los soportes están en la propia entidad.'),
    ('son válidas solo si el exservidor se retiró hace más de cinco años', 'Regla inventada.'),
    ('son improcedentes solo en cuanto a la extrajuicio; el acta de posesión sí la debe aportar', 'Tampoco se puede pedir el acta que ya está en la historia laboral.')],
   'Decreto Ley 019 de 2012, arts. 7 y 9', lib='D019', d=2, b=3, f='quepasa', r='No se piden extrajuicios ni documentos que ya tiene la entidad.'),
 MQ('M17q05', 'La Oficina de Prensa organiza la rendición de cuentas de una procuraduría regional. El jefe propone publicar un informe en la web y dar por cumplida la obligación, sin abrir espacios para que la ciudadanía pregunte o evalúe.', 'Frente a esta propuesta, lo correcto es advertir que la rendición de cuentas',
   ('exige, además de informar, espacios de diálogo con la ciudadanía y acciones de responsabilidad sobre los resultados', 'Correcto. Ley 1757 de 2015, art. 48.'),
   [('se cumple con la publicación del informe, porque así se garantiza la transparencia activa', 'La transparencia activa es solo el componente de información.'),
    ('solo es obligatoria para las entidades del orden territorial', 'Aplica a las entidades públicas en general.'),
    ('debe hacerse mediante una audiencia pública una vez cada cuatro años', 'Es un proceso permanente.')],
   'Ley 1757 de 2015, art. 48', lib='L1757', d=2, b=4, f='mejor', r='Rendición de cuentas: información + diálogo + responsabilidad.'),
 MQ('M17q06', 'Un ciudadano escribe a la Procuraduría Regional de Guainía: «El secretario de obras del municipio está entregando contratos a sus familiares; les pido que lo investiguen». Adjunta copia de dos contratos.', 'El escrito debe tramitarse como',
   ('una denuncia, porque pone en conocimiento una conducta posiblemente irregular para que se investigue', 'Correcto. Denuncia: puesta en conocimiento de una irregularidad.'),
   [('una queja, porque el ciudadano está inconforme con un servidor', 'La queja es la inconformidad de quien recibe un servicio.'),
    ('un reclamo, porque el municipio presta mal el servicio de obras', 'No reclama un servicio propio.'),
    ('una petición de información, porque adjunta copias de contratos', 'Los anexos no cambian el objeto del escrito.')],
   'Política de servicio al ciudadano (MIPG); Ley 1474 de 2011, art. 76', lib='L1474', d=1, b=3, f='contrastado', r='Denuncia = poner en conocimiento una posible irregularidad.'),
 MQ('M17q07', 'Una comunidad indígena del Vaupés pide a la procuraduría regional información sobre un programa de vigilancia preventiva. La mayoría de sus miembros habla su lengua propia y poco español. La información solo está publicada en español y en un documento técnico de 80 páginas.', 'Para cumplir el criterio diferencial de accesibilidad, la entidad debe',
   ('procurar que la información llegue en formatos y medios comprensibles para la comunidad, incluso en su lengua o con apoyo de traducción', 'Correcto. Ley 1712 de 2014, art. 8.'),
   [('remitir el documento técnico completo, porque así cumple el deber de entregar la información', 'Entregar sin que se pueda entender no garantiza el acceso.'),
    ('pedirle a la comunidad que contrate un traductor para leer el documento', 'Traslada la carga a la comunidad.'),
    ('negar la solicitud, porque la PGN solo está obligada a publicar en español', 'Contraría el art. 8 de la Ley 1712.')],
   'Ley 1712 de 2014, art. 8', lib='L1712', d=2, b=4, f='mejor', r='Accesibilidad diferencial: formatos y lenguas comprensibles.'),
 MQ('M17q08', 'Un usuario se queja en la ventanilla de la Procuraduría Provincial de Tunja porque en el teléfono le dijeron que necesitaba copia de la cédula y en la web dice que basta con el número de radicado. El auxiliar revisa y confirma que la web tiene la información correcta.', 'Además de atender al usuario con el dato correcto, el auxiliar debe',
   ('reportar la inconsistencia entre canales al responsable, para que la información sea la misma en todos', 'Correcto. Política de servicio al ciudadano: información unificada en todos los canales.'),
   [('decirle que la información telefónica prevalece porque la dio un funcionario', 'La información debe ser la misma; la correcta es la de la web.'),
    ('exigirle la copia de la cédula para evitar que el usuario reclame después', 'Exigiría un requisito que no existe.'),
    ('dejar pasar el error, porque ya le dio la información correcta al usuario', 'El error seguirá afectando a otros usuarios.')],
   'Decreto 1499 de 2017 (MIPG, política de servicio al ciudadano)', lib='D1499', d=1, b=3, f='mejor', r='Misma información en todos los canales.'),
 MQ('M17q09', 'Un compañero afirma: «Lenguaje claro significa escribir las respuestas con todos los artículos de la ley transcritos, para que el ciudadano no pueda decir que no se le explicó».', 'Usted le responde que su compañero',
   ('no tiene razón, porque el lenguaje claro busca que el ciudadano entienda: frases cortas, palabras comunes y lo que debe hacer, citando la norma sin transcribirla toda', 'Correcto. Política de servicio al ciudadano; lenguaje claro.'),
   [('tiene razón, porque la transcripción literal evita errores de interpretación', 'Más texto no es más claro.'),
    ('tiene razón, porque así lo exige la Ley 1755 para toda respuesta de fondo', 'La Ley 1755 exige respuesta de fondo, clara y congruente, no transcripciones.'),
    ('no tiene razón, porque las respuestas al ciudadano no deben mencionar ninguna norma', 'Se puede citar la norma; lo que se evita es transcribirla.')],
   'Decreto 1499 de 2017 (MIPG); Ley 1755 de 2015, art. 13', lib='L1755', d=2, b=3, f='comprension', r='Lenguaje claro: que el ciudadano entienda y sepa qué hacer.'),
 MQ('M17q10', 'La Secretaría General quiere implementar un nuevo trámite para que los ciudadanos soliciten constancias. El jefe propone empezar a exigir de inmediato un formulario nuevo, una fotocopia autenticada de la cédula y dos referencias personales.', 'Lo más ajustado a la política de racionalización de trámites es',
   ('pedir solo los requisitos estrictamente necesarios, sin autenticaciones innecesarias, y registrar el trámite en el SUIT antes de exigirlo', 'Correcto. Decreto Ley 019 de 2012 (simplicidad y SUIT).'),
   [('exigir todos los requisitos propuestos, porque más soportes dan más seguridad jurídica', 'Contraría el principio de simplicidad.'),
    ('exigir los requisitos y registrar el trámite en el SUIT solo si los ciudadanos se quejan', 'El registro es previo.'),
    ('eliminar el formulario y pedir que cada ciudadano redacte un derecho de petición', 'No es racionalizar: traslada la carga al ciudadano.')],
   'Decreto Ley 019 de 2012, arts. 6 y 9', lib='D019', d=2, b=4, f='mejor', r='Solo lo necesario, sin autenticaciones inútiles; trámite inscrito en el SUIT.'),
 ],
 [C('¿En qué dimensión de MIPG está el servicio al ciudadano?', '3.ª, Gestión con valores para resultados (relación Estado-ciudadano).'),
  C('Queja.', 'Inconformidad con la conducta de un servidor.'),
  C('Reclamo.', 'Inconformidad con la prestación de un servicio.'),
  C('Denuncia.', 'Puesta en conocimiento de una conducta posiblemente irregular para que se investigue.'),
  C('Barrera actitudinal.', 'Prejuicios, estigmas o conductas que impiden el ejercicio de un derecho (Ley 1618, art. 2).'),
  C('Ajuste razonable.', 'Adaptación necesaria y adecuada en un caso concreto, sin carga desproporcionada.'),
  C('Criterio diferencial de accesibilidad.', 'Información en formatos, idiomas y medios comprensibles (Ley 1712, art. 8).'),
  C('¿Se pueden pedir documentos que ya tiene la entidad?', 'No (Decreto Ley 019 de 2012, art. 9).'),
  C('Declaraciones extrajuicio.', 'Prohibido exigirlas, salvo que la ley lo ordene (art. 7).'),
  C('Rendición de cuentas.', 'Información, diálogo y responsabilidad; proceso permanente (Ley 1757, art. 48).'),
 ])

MODS = [M15, M16, M17]
