# -*- coding: utf-8 -*-
"""Banco ampliado v1.3 · M15 Organización del Estado, control y protección de derechos (q13-q30)."""
from _h import MQ

QS = [
MQ('M15q13', 'Por ley, se crea un instituto con personería jurídica, autonomía administrativa y patrimonio propio para administrar los programas de vivienda que antes manejaba directamente un ministerio.', 'Esta forma de repartir la función corresponde a la',
  ('descentralización', 'Correcto. Ley 489, art. 7.'),
  [('desconcentración, porque la función sale del ministerio y la asume una dependencia ubicada en otra sede de la ciudad', 'Se creó otra persona jurídica.'),
   ('delegación, porque el ministro transfiere la función al director del instituto', 'No hay acto de delegación de un jefe.'),
   ('privatización, porque el instituto tiene patrimonio propio', 'Es una entidad pública.')],
  'Ley 489 de 1998, art. 7', lib='L489', d=1, b=3, f='contrastado', r='Otra persona jurídica pública: descentralización.'),
MQ('M15q14', 'Un estudiante le pregunta al auxiliar por qué los departamentos y municipios eligen a sus propios gobernadores y alcaldes y administran sus recursos, si Colombia es una república unitaria.', 'La explicación correcta es que Colombia es',
  ('una república unitaria, descentralizada y con autonomía de sus entidades territoriales', 'Correcto. CP, art. 1.'),
  [('una república federal, en la que cada departamento tiene su propia Constitución y sus propias leyes', 'Colombia no es federal.'),
   ('una república unitaria centralizada, en la que los alcaldes son delegados del Presidente', 'Hay descentralización y elección popular.'),
   ('una confederación de departamentos autónomos', 'No es una confederación.')],
  'Constitución Política, arts. 1 y 287', lib='CP', d=1, b=2, f='comprension', r='Unitaria, descentralizada, con autonomía territorial.'),
MQ('M15q15', 'El jefe de la División Financiera le dice por teléfono a un coordinador que, desde hoy, «queda delegado» para firmar las órdenes de pago. No expide ningún documento.', 'Esta delegación',
  ('no es válida, porque el acto de delegación siempre es escrito', 'Correcto. Ley 489, art. 10.'),
  [('es válida, porque la ley permite delegar de manera verbal cuando hay urgencia en los pagos de la entidad', 'Siempre es escrito.'),
   ('es válida si el coordinador acepta por correo electrónico', 'El acto es del delegante.'),
   ('es válida mientras el jefe esté de vacaciones', 'Sigue sin acto escrito.')],
  'Ley 489 de 1998, art. 10', lib='L489', d=1, b=3, f='quepasa', r='Delegación: siempre por escrito.'),
MQ('M15q16', 'Para descongestionar su despacho, el jefe de una división quiere delegar en un auxiliar administrativo del nivel asistencial la firma de las resoluciones que reconocen viáticos.', 'Frente a esta delegación, hay que advertir que',
  ('la ley prevé la delegación en empleados de los niveles directivo y asesor, no en un auxiliar asistencial', 'Correcto. Ley 489, art. 9.'),
  [('es válida, porque cualquier servidor de la dependencia puede recibir funciones por delegación del jefe', 'La ley limita los niveles.'),
   ('es válida si el auxiliar tiene experiencia en viáticos', 'La experiencia no cambia la regla.'),
   ('es válida solo si se hace por un término máximo de un año', 'No es el criterio.')],
  'Ley 489 de 1998, art. 9', lib='L489', d=2, b=3, f='quien', r='Delegación: en empleados de nivel directivo y asesor.'),
MQ('M15q17', 'Un subdirector recibió por delegación del director la función de firmar los contratos de menor cuantía. Ahora quiere delegar esa misma función en un coordinador.', 'Esta nueva delegación',
  ('no procede, porque las funciones recibidas por delegación no se pueden delegar', 'Correcto. Ley 489, art. 11, num. 2.'),
  [('procede, porque el subdirector ya es titular de la función y puede disponer de ella como cualquier otra', 'No es titular: solo la ejerce.'),
   ('procede si el director no se opone por escrito', 'La prohibición es legal.'),
   ('procede si el coordinador es abogado', 'No cambia la regla.')],
  'Ley 489 de 1998, art. 11', lib='L489', d=2, b=3, f='quepasa', r='Lo recibido por delegación no se subdelega.'),
MQ('M15q18', 'El director de una entidad le pide a la jefe de control interno que revise y apruebe con su firma cada contrato antes de que se celebre, «para que no haya errores».', 'La jefe de control interno debe',
  ('explicar que no puede aprobar contratos, porque la OCI evalúa de forma independiente y no coadministra', 'Correcto.'),
  [('aceptar, porque la aprobación previa es la mejor forma de prevenir riesgos en la contratación de la entidad', 'Pierde independencia.'),
   ('aceptar solo para los contratos de mayor cuantía', 'Sigue coadministrando.'),
   ('aceptar si el director lo ordena por resolución', 'La forma no cambia el rol.')],
  'Ley 87 de 1993, art. 9', lib='L87', d=2, b=4, f='quien', r='La OCI no coadministra.'),
MQ('M15q19', 'En la entidad se identificó que los funcionarios de pagos podrían favorecer a ciertos proveedores con pagos anticipados indebidos, y se valoró qué tan probable y grave sería.', 'Esta actividad corresponde al componente del MECI de',
  ('evaluación del riesgo', 'Correcto.'),
  [('ambiente de control, porque se trata de la integridad de los funcionarios encargados de los pagos', 'Identificar y valorar riesgos es evaluación del riesgo.'),
   ('actividades de monitoreo, porque se revisan los pagos', 'No es seguimiento.'),
   ('información y comunicación', 'No es divulgación.')],
  'Decreto 1499 de 2017 (MIPG, 7.ª dimensión, MECI)', lib='D1499', d=2, b=3, f='comprension', r='Identificar y valorar riesgos (incluido el fraude): evaluación del riesgo.'),
MQ('M15q20', 'La Oficina de Control Interno de la PGN programa y realiza auditorías a los procesos, y cada dependencia hace autoevaluaciones periódicas de sus controles.', 'Estas actividades corresponden al componente del MECI de',
  ('actividades de monitoreo', 'Correcto.'),
  [('actividades de control, porque las auditorías son en sí mismas un control que se aplica en todos los procesos', 'Las actividades de control están en los procesos; esto es monitoreo.'),
   ('ambiente de control', 'No es el compromiso de la dirección.'),
   ('evaluación del riesgo', 'No es identificación de riesgos.')],
  'Decreto 1499 de 2017 (MECI)', lib='D1499', d=2, b=3, f='comprension', r='Auditorías y autoevaluaciones: actividades de monitoreo.'),
MQ('M15q21', 'Una entidad diseñó un procedimiento para que los hallazgos de control interno se divulguen a los responsables y a la alta dirección por canales definidos y a tiempo.', 'Este procedimiento fortalece el componente del MECI de',
  ('información y comunicación', 'Correcto.'),
  [('ambiente de control, porque compromete a la alta dirección con los resultados de las auditorías', 'El centro es la divulgación.'),
   ('actividades de control', 'No es un control de proceso.'),
   ('evaluación del riesgo', 'No identifica riesgos.')],
  'Decreto 1499 de 2017 (MECI)', lib='D1499', d=2, b=2, f='comprension', r='Divulgar a tiempo: información y comunicación.'),
MQ('M15q22', 'En una entidad se debe decidir quién aprueba la política de administración de riesgos y supervisa el sistema de control interno en su conjunto.', 'Según el esquema de líneas de defensa, esa responsabilidad es de',
  ('la línea estratégica: alta dirección y comité de coordinación de control interno', 'Correcto.'),
  [('la tercera línea, porque la Oficina de Control Interno conoce mejor que nadie los riesgos de la entidad', 'La OCI evalúa; la política la aprueba la línea estratégica.'),
   ('la primera línea, porque los líderes de proceso son dueños de los riesgos', 'Gestionan, no aprueban la política.'),
   ('la segunda línea, porque planeación consolida los mapas de riesgo', 'Asesora y monitorea.')],
  'Decreto 1499 de 2017 (MIPG, 7.ª dimensión)', lib='D1499', d=2, b=3, f='quien', r='Línea estratégica: aprueba la política y supervisa.'),
MQ('M15q23', 'Un ciudadano quiere presentar una tutela contra un decreto departamental que fija, para todos los habitantes, el horario de funcionamiento de los establecimientos de comercio. Pregunta en la personería si procede.', 'La orientación correcta es que la tutela',
  ('no procede contra actos de carácter general, impersonal y abstracto; el medio es la nulidad', 'Correcto. Decreto 2591, art. 6, num. 5; CPACA, art. 137.'),
  [('procede, porque cualquier norma que afecte la actividad económica vulnera derechos fundamentales de todos', 'No procede contra actos generales.'),
   ('procede si la presentan más de diez personas', 'No hay tal regla.'),
   ('procede solo si el decreto se publicó hace menos de cuatro meses', 'No es el criterio.')],
  'Decreto 2591 de 1991, art. 6, num. 5; Ley 1437 de 2011, art. 137', lib='D2591', d=2, b=3, f='quepasa', r='Tutela no procede contra actos generales.'),
MQ('M15q24', 'Un juez negó la tutela que presentó un ciudadano contra una EPS. El fallo le fue notificado ayer y el ciudadano no está de acuerdo.', 'El ciudadano puede',
  ('impugnar el fallo dentro de los 3 días siguientes a su notificación', 'Correcto. Decreto 2591, art. 31.'),
  [('apelar dentro de los 10 días siguientes, como se hace con los actos administrativos de las entidades públicas', 'En tutela es impugnación en 3 días.'),
   ('presentar una reposición ante el mismo juez dentro de 5 días', 'No es el recurso de tutela.'),
   ('pedir la revocatoria directa del fallo a la EPS', 'No aplica a fallos judiciales.')],
  'Decreto 2591 de 1991, art. 31', lib='D2591', d=2, b=2, f='cuando', r='Impugnación de la tutela: 3 días.'),
MQ('M15q25', 'Un adulto mayor que no sabe escribir le pregunta al auxiliar si necesita contratar un abogado para presentar una tutela por la falta de entrega de sus medicamentos.', 'La orientación correcta es que',
  ('puede presentarla por sí mismo, sin abogado, y también puede pedir apoyo a la personería o la Defensoría', 'Correcto. Decreto 2591, art. 10.'),
  [('necesita un abogado, porque la tutela es un proceso judicial que exige conocimientos técnicos de derecho', 'No se exige abogado.'),
   ('solo puede presentarla un familiar mayor de edad que sepa escribir', 'Puede hacerlo él mismo, incluso verbalmente.'),
   ('debe presentarla la Procuraduría en su nombre, obligatoriamente', 'Es una opción, no una obligación.')],
  'Decreto 2591 de 1991, arts. 10 y 14', lib='D2591', d=1, b=3, f='mejor', r='Tutela: sin abogado; personero y Defensor pueden ayudar.'),
MQ('M15q26', 'Los vecinos de un barrio denuncian ante la Procuraduría Provincial de Cali que unos comerciantes invadieron el andén y el parque, y la alcaldía no actúa. Quieren saber qué acción judicial pueden presentar.', 'El mecanismo adecuado es',
  ('la acción popular, porque protege derechos colectivos como el espacio público', 'Correcto. CP, art. 88; Ley 472 de 1998.'),
  [('la acción de tutela, porque cada vecino tiene un derecho fundamental a circular libremente por el andén', 'El derecho afectado es colectivo.'),
   ('la nulidad y restablecimiento del derecho contra la alcaldía', 'No hay un acto particular.'),
   ('la reparación directa, para que les paguen por el andén', 'No buscan indemnización.')],
  'Constitución Política, art. 88; Ley 472 de 1998', lib='CP', d=1, b=3, f='quien', r='Espacio público, ambiente: acción popular.'),
MQ('M15q27', 'Un ciudadano considera que un decreto municipal de 2015, de carácter general, viola la ley. Le pregunta al auxiliar si ya es tarde para demandarlo.', 'La orientación correcta es que',
  ('la nulidad de un acto general puede pedirse en cualquier tiempo', 'Correcto. CPACA, arts. 137 y 164, num. 1.'),
  [('ya caducó, porque la nulidad de los actos administrativos debe pedirse dentro de los cuatro meses siguientes', 'Los 4 meses son de nulidad y restablecimiento.'),
   ('ya caducó, porque pasaron más de dos años desde su expedición', 'Los 2 años son de reparación directa.'),
   ('solo puede demandarlo el personero municipal', 'Cualquier persona puede.')],
  'Ley 1437 de 2011, arts. 137 y 164', lib='L1437', d=2, b=3, f='cuando', r='Nulidad simple: en cualquier tiempo.'),
MQ('M15q28', 'A una servidora le notificaron hace seis meses una resolución que le negó un ascenso. Agotó la apelación, que se resolvió hace cinco meses. Ahora quiere demandar para que la anulen y le reconozcan el cargo.', 'La orientación correcta es que',
  ('probablemente caducó, porque la nulidad y restablecimiento debe presentarse dentro de los 4 meses', 'Correcto. CPACA, art. 164, num. 2, lit. d.'),
  [('puede demandar en cualquier tiempo, porque se trata de un derecho laboral que no caduca ni prescribe nunca', 'Hay término de caducidad.'),
   ('tiene dos años, porque el daño es la pérdida del ascenso', 'Ese es el término de reparación directa.'),
   ('debe pedir primero la revocatoria directa para que le revivan los términos', 'La revocatoria no revive términos.')],
  'Ley 1437 de 2011, arts. 96, 138 y 164', lib='L1437', d=2, b=4, f='cuando', r='Nulidad y restablecimiento: 4 meses.'),
MQ('M15q29', 'Hace tres años, una motocicleta oficial de una alcaldía atropelló a un peatón, que sufrió lesiones y lo supo de inmediato. Hoy el peatón pregunta si puede demandar la indemnización.', 'La orientación correcta es que',
  ('la reparación directa caduca en 2 años desde el hecho, por lo que el término ya habría vencido', 'Correcto. CPACA, art. 164, num. 2, lit. i.'),
  [('tiene 4 meses desde que decida demandar, como en todos los procesos contra el Estado', 'Ese no es el término.'),
   ('puede demandar en cualquier tiempo, porque los daños a la integridad personal no caducan', 'Hay caducidad.'),
   ('debe presentar una tutela para que le paguen la indemnización', 'La tutela no es para indemnizar.')],
  'Ley 1437 de 2011, arts. 140 y 164', lib='L1437', d=2, b=3, f='cuando', r='Reparación directa: 2 años desde el hecho.'),
MQ('M15q30', 'Un ciudadano llega a la Procuraduría Provincial de Armenia angustiado: su hermano fue capturado hace tres días, nadie le ha dicho por qué y no lo han puesto a disposición de un juez.', 'El mecanismo que protege de inmediato la libertad en este caso es',
  ('el hábeas corpus, que se presenta ante cualquier juez', 'Correcto. CP, art. 30.'),
  [('la acción de tutela, porque la libertad es un derecho fundamental que el juez debe proteger en un plazo de diez días', 'El mecanismo específico es el hábeas corpus.'),
   ('la acción de cumplimiento contra la Policía', 'No es el mecanismo.'),
   ('una queja disciplinaria contra los policías, que libera al capturado', 'No libera al capturado.')],
  'Constitución Política, art. 30', lib='CP', d=2, b=3, f='quien', r='Privación ilegal de la libertad: hábeas corpus.'),
]

EX = {
'M15q13': '''**La regla.** La **descentralización** traslada competencias a entidades con **personería jurídica**, autonomía administrativa y patrimonio propio (Ley 489, art. 7): establecimientos públicos, empresas del Estado, superintendencias con personería, entre otras.

**Interpretación.** Es el caso contrastado de M15q01: allí la PGN repartía funciones entre sus propias regionales (desconcentración); aquí nace una entidad nueva.

**En este caso.** El instituto es descentralizado.

**Las trampas.** No es desconcentración (hay otra persona jurídica). No hay acto de delegación de un jefe. No es privatización: el instituto es público.''',
'M15q14': '''**La regla.** «Colombia es un Estado social de derecho, organizado en forma de **República unitaria, descentralizada, con autonomía de sus entidades territoriales**» (CP, art. 1). Las entidades territoriales gozan de autonomía para gobernarse por autoridades propias y administrar sus recursos (art. 287).

**Interpretación.** Unitaria significa una sola Constitución y un solo legislador nacional; descentralizada, que departamentos y municipios tienen autoridades y recursos propios.

**En este caso.** La respuesta es la del art. 1.

**Las trampas.** No es federal ni confederación. Los alcaldes no son delegados del Presidente: son elegidos popularmente.''',
'M15q15': '''**La regla.** «En el acto de la delegación, que **siempre será escrito**, se determinará la autoridad delegataria y las funciones o asuntos específicos cuya atención y decisión se transfieren» (Ley 489, art. 10).

**Interpretación.** El acto escrito da certeza a terceros sobre quién puede firmar y qué puede decidir. Sin él, las órdenes de pago firmadas por el coordinador serían expedidas por un funcionario incompetente.

**En este caso.** La «delegación» telefónica no es válida.

**Las trampas.** No hay delegación verbal por urgencia. La aceptación del delegatario no suple el acto. La temporalidad no cambia el requisito.''',
'M15q16': '''**La regla.** Las autoridades pueden delegar el ejercicio de funciones en sus colaboradores **«empleados públicos de los niveles directivo y asesor»** vinculados al organismo, o en otras autoridades (Ley 489, art. 9).

**Interpretación.** La delegación supone capacidad de decisión y responsabilidad (el delegatario responde, art. 12). Por eso la ley la limita a los niveles que tienen funciones de dirección o asesoría.

**En este caso.** El auxiliar puede proyectar las resoluciones, pero la firma debe quedar en un empleado de nivel directivo o asesor.

**Las trampas.** No cualquier servidor. La experiencia o un término no cambian la regla.''',
'M15q17': '''**La regla.** No pueden transferirse mediante delegación **las funciones, atribuciones o potestades recibidas en virtud de delegación** (Ley 489, art. 11, num. 2).

**Interpretación.** El subdirector no es titular de la función: la ejerce por encargo del director. Si pudiera subdelegarla, se perdería el control sobre quién decide y quién responde.

**En este caso.** La nueva delegación no procede; si se necesita, el director puede delegar directamente en el coordinador (si es de un nivel permitido).

**Las trampas.** Creer que el delegatario se vuelve titular. La no oposición del director no habilita. La profesión del coordinador no importa.''',
'M15q18': '''**La regla.** La oficina de control interno **mide y evalúa** la eficiencia, eficacia y economía de los demás controles y **asesora** a la dirección (Ley 87, art. 9). No participa en los procedimientos administrativos de la entidad: **no coadministra**.

**Interpretación.** Si la OCI aprueba los contratos, ya no podrá evaluarlos con independencia, porque estaría evaluando su propia decisión.

**En este caso.** La jefe de control interno explica su rol y puede ofrecer asesoría sobre los controles del proceso de contratación.

**Las trampas.** La aprobación previa por la OCI no es un buen control: destruye su independencia, sin importar la cuantía o la forma de la orden.''',
'M15q19': '''**La regla.** El componente de **evaluación del riesgo** del MECI identifica y valora los eventos que pueden afectar el logro de los objetivos, **incluido el riesgo de fraude o corrupción** (MIPG, 7.ª dimensión).

**Interpretación.** Identificar el riesgo (pagos indebidos) y valorar su probabilidad e impacto es el punto de partida para diseñar controles.

**En este caso.** Es evaluación del riesgo.

**Las trampas.** La integridad de los funcionarios se relaciona con el ambiente de control, pero la actividad descrita es identificar y valorar el riesgo. No es monitoreo ni comunicación.''',
'M15q20': '''**La regla.** El componente de **actividades de monitoreo** del MECI incluye las **evaluaciones continuas** (autoevaluaciones de las dependencias) y las **evaluaciones independientes** (auditorías de la OCI).

**Interpretación.** El monitoreo verifica si los demás componentes funcionan. Las actividades de control, en cambio, son los controles que se ejecutan dentro de cada proceso (planillas, firmas, revisiones).

**En este caso.** Auditorías y autoevaluaciones son monitoreo.

**Las trampas.** Confundir la auditoría con un control de proceso. No es ambiente de control ni evaluación del riesgo.''',
'M15q21': '''**La regla.** El componente de **información y comunicación** del MECI asegura que la información relevante (incluidos los hallazgos de control) llegue a quien la necesita, por canales adecuados y a tiempo.

**Interpretación.** Un hallazgo que nadie conoce no se corrige. Definir a quién, cómo y cuándo se comunican los resultados es parte del sistema de control.

**En este caso.** El procedimiento fortalece información y comunicación.

**Las trampas.** El compromiso de la dirección es ambiente de control. No es un control de proceso ni identificación de riesgos.''',
'M15q22': '''**La regla.** La **línea estratégica** (alta dirección y **comité institucional de coordinación de control interno**) define el marco general: **aprueba la política de administración del riesgo** y supervisa el sistema de control interno (MIPG, 7.ª dimensión).

**Interpretación.** Cada línea tiene un papel: la estratégica decide, la primera gestiona sus riesgos, la segunda asesora y monitorea, la tercera evalúa de forma independiente.

**En este caso.** Es la línea estratégica.

**Las trampas.** La OCI no aprueba la política. Los líderes de proceso gestionan sus riesgos. Planeación consolida y monitorea.''',
'M15q23': '''**La regla.** La tutela **no procede** «cuando se trate de actos de carácter general, impersonal y abstracto» (Decreto 2591, art. 6, num. 5). Contra esos actos procede la **nulidad** (CPACA, art. 137).

**Interpretación.** El decreto aplica a todos por igual. Para discutir su legalidad está el medio de control de nulidad, que puede presentar cualquier persona.

**En este caso.** La orientación es la nulidad (o, si hay un daño concreto e irremediable a un derecho fundamental, analizar con abogado otras vías).

**Las trampas.** Afectar una actividad económica no convierte la tutela en procedente. No hay mínimo de personas ni término de cuatro meses para la tutela.''',
'M15q24': '''**La regla.** El fallo de tutela puede ser **impugnado** dentro de los **3 días** siguientes a su notificación (Decreto 2591, art. 31). La impugnación la decide el superior del juez.

**Interpretación.** La tutela es un proceso rápido, y sus recursos también: no aplican los 10 días de los recursos administrativos.

**En este caso.** El ciudadano tiene 3 días desde ayer para impugnar.

**Las trampas.** Confundir con los 10 días de la apelación administrativa (CPACA, art. 76). No hay reposición en tutela. La revocatoria directa es para actos administrativos.''',
'M15q25': '''**La regla.** La tutela puede presentarla cualquier persona, **por sí misma** o por medio de representante (Decreto 2591, art. 10). También pueden ejercerla el **Defensor del Pueblo** y los **personeros**. Puede presentarse incluso de forma verbal cuando hay urgencia o la persona no sabe escribir (art. 14).

**Interpretación.** La tutela es un mecanismo informal para que cualquiera pueda proteger sus derechos sin intermediarios.

**En este caso.** El adulto mayor puede presentarla él mismo o con ayuda de la personería.

**Las trampas.** Exigir abogado, exigir un familiar o hacer obligatoria la intervención de la PGN.''',
'M15q26': '''**La regla.** Las **acciones populares** protegen los **derechos e intereses colectivos**, como el **espacio público**, el ambiente, la seguridad y la moralidad administrativa (CP, art. 88; Ley 472 de 1998). Las puede presentar cualquier persona.

**Interpretación.** El andén y el parque son de todos: el derecho afectado es colectivo, no individual. La PGN también puede ejercer acciones en defensa de los intereses colectivos.

**En este caso.** La acción popular es el mecanismo.

**Las trampas.** La tutela protege derechos fundamentales individuales. No hay un acto particular que anular. No buscan indemnización.''',
'M15q27': '''**La regla.** La **nulidad** (CPACA, art. 137) se pide contra **actos generales** y, por regla, puede presentarse **en cualquier tiempo** (art. 164, num. 1).

**Interpretación.** La nulidad simple protege la legalidad en abstracto: mientras el acto general siga vigente y sea contrario a la norma superior, cualquiera puede pedir que se anule.

**En este caso.** No es tarde.

**Las trampas.** Los 4 meses son de la nulidad y restablecimiento (actos particulares) y los 2 años, de la reparación directa. No está limitada al personero.''',
'M15q28': '''**La regla.** La **nulidad y restablecimiento del derecho** debe presentarse dentro de los **4 meses** siguientes a la comunicación, notificación, ejecución o publicación del acto (CPACA, art. 164, num. 2, lit. d). La solicitud de revocatoria directa **no revive** los términos (art. 96).

**Interpretación.** Desde la decisión de la apelación (que dejó el acto en firme) han pasado cinco meses: el término probablemente venció. (La conciliación prejudicial puede suspender el término, pero el caso no la menciona.)

**En este caso.** La orientación es que probablemente caducó; debe consultar con un abogado.

**Las trampas.** Creer que no caduca, aplicar los 2 años de reparación directa o usar la revocatoria para revivir términos.''',
'M15q29': '''**La regla.** La **reparación directa** (CPACA, art. 140) caduca en **2 años**, contados desde el día siguiente a la ocurrencia del hecho o la omisión, o desde cuando el demandante tuvo o debió tener conocimiento del daño si fue posterior y prueba que no pudo conocerlo antes (art. 164, num. 2, lit. i).

**Interpretación.** El peatón supo del daño el mismo día: el término empezó a correr entonces y venció al año segundo.

**En este caso.** La orientación es que probablemente caducó.

**Las trampas.** Los 4 meses son de nulidad y restablecimiento. Los daños a la integridad sí tienen caducidad en esta vía. La tutela no indemniza.''',
'M15q30': '''**La regla.** El **hábeas corpus** protege a quien está privado de la libertad con violación de las garantías constitucionales o legales, o cuando la privación se prolonga ilegalmente. Se invoca ante **cualquier autoridad judicial**, en todo tiempo, y debe resolverse en un término muy corto (CP, art. 30; Ley 1095 de 2006).

**Interpretación.** Una captura sin ponerse a disposición de un juez en el término legal es el caso típico de hábeas corpus.

**En este caso.** El hermano puede presentar el hábeas corpus ante cualquier juez; la PGN también puede intervenir para vigilar las garantías.

**Las trampas.** La tutela es más lenta y no es el mecanismo específico. El cumplimiento no aplica. La queja disciplinaria no libera.''',
}
