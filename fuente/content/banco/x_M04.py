# -*- coding: utf-8 -*-
"""Banco ampliado v1.3 · M04 Deberes del servidor y régimen disciplinario (q09-q28)."""
from _h import MQ

QS = [
MQ('M04q09', 'Un auxiliar de la Delegada Disciplinaria de Instrucción 3 para Vigilancia Administrativa radica una queja contra un alcalde. Esa noche, un primo suyo, que es concejal del mismo municipio, le pregunta por chat si «es cierto que hay algo contra el alcalde» y quién lo denunció.', 'Frente a esta pregunta, el auxiliar debe',
  ('abstenerse de dar cualquier información, porque usaría la información reservada para un fin distinto al del servicio', 'Correcto. Ley 1952, art. 38, num. 5, y art. 115.'),
  [('confirmarle solo que existe la queja, sin decirle quién la presentó, porque eso no es reservado', 'La existencia de la actuación también está cubierta por la reserva.'),
   ('contarle lo que sabe, porque el concejal ejerce control político sobre el alcalde', 'El control político no da acceso a la actuación reservada.'),
   ('pedirle que presente un derecho de petición para entregarle la información de forma oficial', 'Una petición no levanta la reserva.')],
  'Ley 1952 de 2019, art. 38, num. 5, y art. 115', lib='L1952', d=2, b=3, f='mejor', r='La información reservada solo se usa para el servicio.'),
MQ('M04q10', 'Al terminar la atención al público en la Procuraduría Provincial de Armenia, el auxiliar debe salir rápido a una cita médica. Sobre su escritorio, junto a la ventanilla, quedan tres expedientes disciplinarios abiertos, y el aseo lo hace personal externo en la noche.', 'Antes de salir, el auxiliar debe',
  ('guardar los expedientes bajo llave o en el archivo de gestión, porque debe custodiar la documentación e impedir su sustracción', 'Correcto. Ley 1952, art. 38, num. 6.'),
  [('dejarlos sobre el escritorio, porque el personal de aseo no está autorizado para tocarlos', 'Confiar en que nadie los toque no es custodiar.'),
   ('llevárselos a la casa para guardarlos mejor y traerlos al día siguiente', 'Los expedientes no salen de la sede.'),
   ('pedirle al vigilante que los cuide hasta el día siguiente sin dejar ninguna constancia', 'La custodia es del responsable, con los medios de la sede.')],
  'Ley 1952 de 2019, art. 38, num. 6', lib='L1952', d=1, b=3, f='quesigue', r='Custodiar: guardar los expedientes en lugar seguro.'),
MQ('M04q11', 'Un usuario de la Procuraduría Regional de Atlántico insulta al auxiliar porque su queja no ha sido resuelta y lo acusa de «no hacer nada». El auxiliar se molesta y le responde que «si no le gusta, se vaya a quejar a otra parte».', 'Con su respuesta, el auxiliar',
  ('desconoció el deber de tratar con respeto, imparcialidad y rectitud a las personas, aun cuando el usuario fue grosero', 'Correcto. Ley 1952, art. 38, num. 7.'),
  [('actuó correctamente, porque el deber de respeto se pierde cuando el usuario insulta primero', 'El deber se mantiene; se puede pedir respeto sin responder igual.'),
   ('actuó correctamente, porque le indicó al usuario que podía acudir a otra autoridad', 'La forma fue irrespetuosa y no lo orientó.'),
   ('solo desconoció el principio de celeridad, porque la queja del usuario estaba demorada', 'El problema central es el trato.')],
  'Ley 1952 de 2019, art. 38, num. 7', lib='L1952', d=1, b=3, f='quepasa', r='Respeto al usuario siempre, aunque sea grosero.'),
MQ('M04q12', 'Un auxiliar de la División Financiera sale todos los viernes a las 3:00 p. m., dos horas antes del fin de la jornada, para adelantar su viaje a la finca. No ha pedido permiso, pero dice que «el trabajo de la semana ya está hecho».', 'Esta conducta desconoce el deber de',
  ('dedicar la totalidad del tiempo reglamentario de trabajo al desempeño de las funciones encomendadas', 'Correcto. Ley 1952, art. 38, num. 12.'),
  [('resolver los asuntos en el orden de llegada, porque deja asuntos sin atender', 'El deber afectado es el del tiempo de trabajo.'),
   ('vigilar y salvaguardar los bienes, porque deja la oficina sin vigilancia', 'No es el deber central del caso.'),
   ('cumplir los términos, porque los viernes vencen la mayoría de las peticiones', 'No hay término vencido en el caso.')],
  'Ley 1952 de 2019, art. 38, num. 12', lib='L1952', d=1, b=2, f='quepasa', r='Todo el tiempo reglamentario a las funciones.'),
MQ('M04q13', 'En la Procuraduría Provincial de Ibagué hay 30 solicitudes en orden de llegada. Entre las últimas radicadas hay una de una persona con cáncer que pide intervención urgente porque su EPS le suspendió la quimioterapia. Un compañero dice que no se puede alterar el orden.', 'La actuación correcta es',
  ('darle prelación a esa solicitud, porque el deber de respetar el orden de llegada admite excepciones por urgencia o prelación legal', 'Correcto. Ley 1952, art. 38, num. 13; Ley 1755, art. 20.'),
  [('respetar estrictamente el orden de llegada, porque cualquier excepción viola la igualdad', 'La ley prevé la prelación por urgencia.'),
   ('atenderla primero solo si la persona presenta un certificado médico autenticado', 'Requisito inventado.'),
   ('remitirla a la Superintendencia de Salud para que la tramite con prioridad', 'La PGN puede actuar; la urgencia exige atención prioritaria.')],
  'Ley 1952 de 2019, art. 38, num. 13; Ley 1755 de 2015, art. 20', lib='L1952', d=2, b=4, f='contrastado', r='Orden de llegada, salvo prelación legal o urgencia.'),
MQ('M04q14', 'El fin de semana hay un bautizo en la familia del auxiliar de la Procuraduría Regional de Santander. Le pide al encargado del almacén que le preste el videoproyector y el portátil de la sala de juntas, prometiendo devolverlos el lunes temprano.', 'Este préstamo',
  ('no es procedente, porque los bienes de la entidad solo pueden usarse para los fines del servicio', 'Correcto. Ley 1952, art. 38, nums. 5 y 22.'),
  [('es procedente si el encargado del almacén lo autoriza y lo registra en la planilla', 'Nadie puede autorizar el uso privado de bienes públicos.'),
   ('es procedente porque los equipos no se usan los fines de semana y no hay perjuicio', 'Que no se usen no los vuelve privados.'),
   ('es procedente si el auxiliar firma un pagaré por el valor de los equipos', 'La garantía no legaliza el uso privado.')],
  'Ley 1952 de 2019, art. 38, nums. 5 y 22', lib='L1952', d=1, b=3, f='quepasa', r='Bienes públicos: solo para el servicio.'),
MQ('M04q15', 'Mientras movía su escritorio, el auxiliar de la Procuraduría Provincial de Cali dejó caer el escáner de la oficina, que dejó de funcionar. Nadie lo vio. El jefe pregunta al día siguiente quién sabe qué le pasó al equipo.', 'Según sus deberes, el auxiliar debe',
  ('informar lo sucedido y reportar el daño al almacén, porque debe responder por los equipos y rendir cuenta de su uso', 'Correcto. Ley 1952, art. 38, num. 23.'),
  [('guardar silencio, porque el daño fue accidental y no hubo intención de causarlo', 'El deber de rendir cuenta incluye los daños accidentales.'),
   ('mandarlo a reparar con su dinero sin informar, para evitar un proceso disciplinario', 'Ocultar no es rendir cuenta.'),
   ('decir que el equipo ya estaba fallando, porque así no se afecta su hoja de vida', 'Falta a la verdad.')],
  'Ley 1952 de 2019, art. 38, num. 23', lib='L1952', d=1, b=3, f='mejor', r='Responder por los equipos y rendir cuenta de su uso.'),
MQ('M04q16', 'El auxiliar de la Procuraduría Regional de Córdoba lleva el control de las peticiones. Ve que tres vencen mañana y que el abogado responsable está en una diligencia fuera de la ciudad hasta la próxima semana.', 'Cumpliendo su deber relacionado con los términos, el auxiliar debe',
  ('alertar hoy mismo al jefe de la dependencia, para que tome las medidas y no venzan las peticiones', 'Correcto. Ley 1952, art. 38, num. 39; función 7 de la OPEC.'),
  [('esperar a que el abogado regrese, porque las peticiones están asignadas a él y no al auxiliar', 'El control de términos exige alertar a tiempo.'),
   ('responderlas él mismo y firmarlas, para que no venzan los términos', 'Extralimitación.'),
   ('anotar en el tablero que vencieron por ausencia del abogado, para que quede trazabilidad', 'Registrar el vencimiento no lo evita.')],
  'Ley 1952 de 2019, art. 38, num. 39', lib='L1952', d=2, b=3, f='quesigue', r='Control de términos: alertar antes del vencimiento.'),
MQ('M04q17', 'Al organizar un expediente, un auxiliar de la Procuraduría Provincial de Tunja se equivocó en la foliación de una página, lo notó en minutos y lo corrigió con la anotación correspondiente antes de entregar el expediente. No hubo ningún perjuicio. Un compañero le dice que «ya cometió una falta disciplinaria».', 'El auxiliar puede responder que',
  ('no toda irregularidad es falta, porque la conducta debe afectar sustancialmente el deber funcional sin justificación', 'Correcto. Ley 1952, art. 9 (mod. Ley 2094): ilicitud sustancial.'),
  [('cualquier error en la foliación es una falta grave, aunque se corrija de inmediato', 'Exagera: no hubo afectación sustancial.'),
   ('solo es falta si la comete un servidor de carrera y no un provisional', 'El tipo de vinculación no cambia la regla.'),
   ('no puede haber falta porque los auxiliares no son sujetos disciplinables', 'Todos los servidores son disciplinables.')],
  'Ley 1952 de 2019, art. 9 (mod. Ley 2094 de 2021)', lib='L1952', d=3, b=4, f='quepasa', r='Falta: afectación sustancial del deber funcional sin justificación.'),
MQ('M04q18', 'En una capacitación, el instructor pregunta cómo sabe un servidor si una conducta es falta gravísima. Un compañero responde que «depende de lo que diga el jefe de cada dependencia».', 'La respuesta correcta es que las faltas gravísimas',
  ('están enumeradas expresamente en la ley, mientras que las graves y leves se gradúan con criterios legales', 'Correcto. Ley 1952: faltas gravísimas taxativas.'),
  [('las define cada jefe según la gravedad del daño causado a la dependencia', 'No dependen del jefe.'),
   ('son todas las que cometen los servidores del nivel directivo', 'No dependen del nivel.'),
   ('son las que se cometen con dolo, sin importar su contenido', 'El dolo influye en la sanción, pero las gravísimas son taxativas.')],
  'Ley 1952 de 2019 (faltas gravísimas)', lib='L1952', d=2, b=2, f='comprension', r='Gravísimas: taxativas en la ley.'),
MQ('M04q19', 'Un estudiante de práctica de la Procuraduría Regional de Sucre prepara un cuadro con las sanciones disciplinarias de mayor a menor. Le pregunta al auxiliar cuál es la más leve.', 'La sanción disciplinaria más leve es',
  ('la amonestación escrita', 'Correcto. Ley 1952: destitución e inhabilidad general, suspensión e inhabilidad especial, suspensión, multa y amonestación escrita.'),
  [('la multa', 'La multa es más grave que la amonestación escrita.'),
   ('la suspensión en el ejercicio del cargo', 'Es de las más graves.'),
   ('el llamado de atención verbal del jefe', 'No es una sanción disciplinaria.')],
  'Ley 1952 de 2019 (sanciones)', lib='L1952', d=1, b=1, f='comprension', r='De mayor a menor: destitución, suspensión con inhabilidad, suspensión, multa, amonestación.'),
MQ('M04q20', 'Una persona radica en la Procuraduría Provincial de Instrucción de Cúcuta una queja contra un funcionario del hospital departamental. El auxiliar debe explicarle al quejoso, que pregunta cómo sigue el trámite, la etapa que viene.', 'Tras la queja, el trámite sigue con',
  ('la instrucción en la procuraduría de instrucción, que puede terminar en archivo o en pliego de cargos', 'Correcto. Ley 1952 (mod. Ley 2094).'),
  [('el juicio inmediato ante la procuraduría de juzgamiento, porque la queja ya es una acusación', 'Antes hay instrucción.'),
   ('la remisión a la Fiscalía, que decide si el funcionario debe ser investigado', 'La Fiscalía no decide lo disciplinario.'),
   ('una audiencia de conciliación entre el quejoso y el funcionario', 'Las faltas disciplinarias no se concilian.')],
  'Ley 1952 de 2019 (mod. Ley 2094 de 2021)', lib='L1952', d=1, b=2, f='quesigue', r='Queja → instrucción → archivo o cargos → juzgamiento → segunda instancia.'),
MQ('M04q21', 'El jefe de la Procuraduría Regional de Boyacá le ordena al auxiliar que, durante una semana, llegue una hora antes para recibir los documentos de una auditoría externa, porque la oficina de recepción estará cerrada por remodelación. La orden le resulta incómoda al auxiliar.', 'Frente a esta orden, el auxiliar debe',
  ('cumplirla, porque es una orden legítima del superior, relacionada con el servicio y acorde con su cargo', 'Correcto. Ley 1952, art. 38, num. 1.'),
  [('abstenerse de cumplirla, porque le genera incomodidad y no está en su horario habitual', 'La incomodidad no vuelve ilegítima una orden.'),
   ('cumplirla solo si el jefe la da por escrito con firma de la Secretaría General', 'No se exige esa formalidad.'),
   ('pedir que se la asignen a un contratista, porque no es una función del auxiliar', 'Recibir documentos es función del cargo.')],
  'Ley 1952 de 2019, art. 38, num. 1', lib='L1952', d=1, b=3, f='contrastado', r='Orden legítima: se cumple aunque sea incómoda.'),
MQ('M04q22', 'Un compañero de la Procuraduría Provincial de Armenia invita al auxiliar, en horario de trabajo, a repartir publicidad de un candidato a la alcaldía entre los usuarios de la sala de espera.', 'El auxiliar debe rechazar la invitación porque',
  ('los empleados del Estado no pueden tomar parte en las actividades de partidos y movimientos ni en las controversias políticas', 'Correcto. CP, art. 127.'),
  [('solo está prohibido hacer campaña los días de elecciones, no antes', 'La prohibición es general para los empleados.'),
   ('está permitido si lo hace fuera de la sala de espera y en su hora de almuerzo', 'La prohibición no depende del lugar.'),
   ('solo los servidores del nivel directivo tienen prohibida la participación en política', 'Aplica a los empleados del Estado en general.')],
  'Constitución Política, art. 127', lib='CP', d=1, b=3, f='quepasa', r='Empleados del Estado: no participan en política, salvo votar.'),
MQ('M04q23', 'Al auxiliar de la Procuraduría Regional del Cauca le corresponde radicar y repartir una queja contra el rector de un colegio con quien tiene una sociedad en un negocio de transporte escolar.', 'Antes de tramitarla, el auxiliar debe',
  ('informar por escrito el posible conflicto de intereses a su jefe, para que decida si lo aparta del trámite', 'Correcto. Ley 1952 (conflicto de intereses); CPACA, art. 11.'),
  [('tramitarla con normalidad, porque radicar y repartir no implica tomar ninguna decisión', 'Puede influir en el trámite: debe informarlo.'),
   ('devolver la queja al ciudadano para que la presente en otra sede', 'No se traslada la carga al ciudadano.'),
   ('avisarle al rector, para que él decida si el auxiliar puede participar', 'Avisar al investigado viola la reserva.')],
  'Ley 1952 de 2019; Ley 1437 de 2011, art. 11', lib='L1952', d=2, b=3, f='quesigue', r='Conflicto de intereses: informar por escrito al jefe.'),
MQ('M04q24', 'Un usuario agradecido le deja al auxiliar de la Procuraduría Provincial de Tunja una canasta con productos de su finca, porque «le ayudó mucho con su queja». El auxiliar no le pidió nada.', 'Lo correcto es',
  ('agradecer y no recibir el regalo, porque el servidor no puede aceptar dádivas por cumplir sus funciones', 'Correcto. Ley 1952, art. 38, num. 9; prohibiciones.'),
  [('recibirlo, porque no lo pidió y el usuario lo da después de terminar el trámite', 'Aun sin pedirlo, no se reciben dádivas por el servicio.'),
   ('recibirlo y compartirlo con toda la oficina, para que no sea un beneficio personal', 'Repartirlo no cambia su naturaleza.'),
   ('recibirlo si su valor es menor a un salario mínimo diario', 'No hay tal umbral.')],
  'Ley 1952 de 2019, art. 38, num. 9', lib='L1952', d=1, b=3, f='mejor', r='No se reciben dádivas por hacer el trabajo.'),
MQ('M04q25', 'En una investigación se prueba que un auxiliar extravió un expediente porque lo dejó en un bus por descuido, sin intención de perderlo. Su abogado sostiene que, como no hubo intención, no puede haber responsabilidad disciplinaria.', 'Frente al argumento del abogado, es correcto afirmar que',
  ('las faltas disciplinarias pueden cometerse con dolo o con culpa, de modo que el descuido también puede generar responsabilidad', 'Correcto. Ley 1952: culpabilidad dolosa o culposa.'),
  [('solo hay falta disciplinaria cuando el servidor actúa con intención de causar daño', 'También hay faltas culposas.'),
   ('el extravío de expedientes solo genera responsabilidad penal y no disciplinaria', 'Genera responsabilidad disciplinaria.'),
   ('sin intención solo procede un llamado de atención verbal, que no es sanción', 'La culpa puede llevar a sanción.')],
  'Ley 1952 de 2019 (culpabilidad)', lib='L1952', d=2, b=3, f='quepasa', r='Faltas dolosas o culposas.'),
MQ('M04q26', 'Un ciudadano pide en la Procuraduría Regional de Instrucción de Santander que le cobren a su favor «lo que cueste la investigación» contra un funcionario, porque quiere asegurarse de que se adelante rápido. Ofrece pagar los gastos.', 'El auxiliar debe explicarle que',
  ('la actuación disciplinaria es gratuita y no se aceptan pagos para adelantarla; solo las copias tienen costo para los sujetos procesales', 'Correcto. Ley 1952, art. 17.'),
  [('puede pagar los gastos de las diligencias, pero mediante consignación a la cuenta de la entidad', 'La actuación es gratuita.'),
   ('puede pagar si el procurador lo autoriza por escrito, para agilizar las pruebas', 'Nadie puede autorizar pagos por la actuación.'),
   ('el pago es obligatorio para el quejoso cuando las pruebas se practican fuera de la ciudad', 'Requisito inventado.')],
  'Ley 1952 de 2019, art. 17', lib='L1952', d=1, b=2, f='quepasa', r='Gratuidad: solo se pagan las copias.'),
MQ('M04q27', 'El auxiliar de la Procuraduría Provincial de Cali sale a vacaciones por 20 días. Tiene a su cargo el inventario de la dependencia, el libro de radicación y seis solicitudes de copias en trámite.', 'Antes de salir, lo más adecuado es',
  ('entregar por escrito a quien lo reemplace el estado de los asuntos y de los bienes a su cargo', 'Correcto. Ley 1952, art. 38, nums. 22 y 23; función 7 de la OPEC.'),
  [('dejar todo en su escritorio y explicarle al jefe por teléfono cuando regrese', 'Deja los asuntos sin control.'),
   ('llevarse el libro de radicación para que nadie lo modifique durante su ausencia', 'El libro no sale de la sede y debe seguir funcionando.'),
   ('pedir que nadie toque sus asuntos y que los usuarios esperen a su regreso', 'Paraliza el servicio y los términos siguen corriendo.')],
  'Ley 1952 de 2019, art. 38, nums. 22 y 23', lib='L1952', d=1, b=3, f='mejor', r='Ausencias: entregar por escrito asuntos y bienes.'),
MQ('M04q28', 'En la Procuraduría Regional de Atlántico, una compañera le cuenta al auxiliar que vio a un abogado sustanciador cambiar la fecha de un auto para que pareciera expedido dentro del término. Le pide que no diga nada para no meterse en problemas.', 'Frente a esta situación, el auxiliar debe',
  ('poner los hechos en conocimiento de su jefe o de la autoridad competente, porque puede tratarse de una falta y de un delito', 'Correcto. Deber de denunciar las faltas y delitos que conozca (Ley 1952, art. 38).'),
  [('guardar silencio, porque no lo vio directamente y solo tiene el relato de su compañera', 'Debe informar lo que conoce; la investigación verificará.'),
   ('enfrentar al abogado y exigirle que corrija la fecha antes de informar', 'No le corresponde investigar ni negociar.'),
   ('corregir él mismo la fecha del auto en el sistema para dejarla como estaba', 'Alteraría el documento.')],
  'Ley 1952 de 2019, art. 38', lib='L1952', d=2, b=4, f='quesigue', r='Faltas o delitos conocidos: informar a la autoridad competente.'),
]

EX = {
'M04q09': '''**La regla.** El servidor debe utilizar la información reservada **solo para los fines a que está destinada** (Ley 1952, art. 38, num. 5). Las actuaciones disciplinarias son reservadas hasta que se formulan cargos y se cita a audiencia, o se archiva definitivamente (art. 115).

**Interpretación.** La reserva protege la investigación y el buen nombre de la persona. Confirmar a un tercero que existe una queja ya filtra información: el concejal podría avisarle al alcalde.

**En este caso.** El auxiliar no da ninguna información.

**Las trampas.** «Solo confirmar que existe» también viola la reserva. El control político del concejo no da acceso. Una petición no levanta la reserva legal.''',
'M04q10': '''**La regla.** El servidor debe **custodiar y cuidar** la documentación e información que por razón de su empleo conserve bajo su cuidado, e **impedir su sustracción, destrucción, ocultamiento o utilización indebidos** (Ley 1952, art. 38, num. 6).

**Interpretación.** Un expediente disciplinario abierto sobre un escritorio, junto a la ventanilla y con personal externo en la noche, está expuesto a pérdida y a violación de la reserva.

**En este caso.** Antes de salir, el auxiliar guarda los expedientes en el archivo o mueble con llave.

**Las trampas.** Confiar en que nadie los toque. Llevárselos a la casa (nunca salen de la sede). Dejarlos al vigilante sin control.''',
'M04q11': '''**La regla.** El servidor debe **tratar con respeto, imparcialidad y rectitud** a las personas con que tenga relación por razón del servicio (Ley 1952, art. 38, num. 7).

**Interpretación.** El deber no depende del comportamiento del usuario. Ante un insulto, el servidor puede pedir respeto, mantener la calma y, si la situación es grave, informar al jefe; lo que no puede es responder con agresividad.

**En este caso.** La respuesta del auxiliar fue irrespetuosa y no orientó al usuario.

**Las trampas.** «Él empezó» no extingue el deber. Mandarlo «a otra parte» no es orientarlo. El tema central no es la celeridad.''',
'M04q12': '''**La regla.** Es deber del servidor **dedicar la totalidad del tiempo reglamentario de trabajo** al desempeño de las funciones encomendadas (Ley 1952, art. 38, num. 12). Las salidas anticipadas requieren permiso.

**Interpretación.** El horario no es una meta de tareas cumplidas: es tiempo al servicio de la entidad y de los usuarios, que pueden llegar en cualquier momento de la jornada.

**En este caso.** Salir sin permiso dos horas antes cada viernes desconoce el num. 12.

**Las trampas.** El orden de llegada, la custodia de bienes y los términos son otros deberes, que el caso no muestra afectados.''',
'M04q13': '''**La regla.** El servidor debe **resolver los asuntos en el orden en que hayan ingresado, salvo prelación legal o urgencia** manifiesta (Ley 1952, art. 38, num. 13). La Ley 1755 (art. 20) ordena atención prioritaria cuando se pide el reconocimiento de un derecho fundamental para evitar un perjuicio irremediable.

**Interpretación.** Es el caso contrastado de M04q02: allí no había urgencia y se respetaba el orden; aquí hay riesgo para la vida.

**En este caso.** La solicitud se atiende con prelación y se informa al jefe.

**Las trampas.** El orden no es absoluto. No se exige certificado autenticado. Remitir a la Superintendencia sin actuar desconoce la urgencia.''',
'M04q14': '''**La regla.** El servidor debe usar los bienes y recursos asignados **solo para los fines a que están destinados** (Ley 1952, art. 38, num. 5) y **vigilar y salvaguardar** los bienes encomendados (num. 22).

**Interpretación.** El videoproyector y el portátil son bienes públicos. Usarlos en un evento familiar es uso privado, aunque se devuelvan intactos.

**En este caso.** El préstamo no procede y el encargado del almacén tampoco puede autorizarlo.

**Las trampas.** La autorización o el registro en planilla no cambian el fin. Que no se usen el fin de semana tampoco. Una garantía económica no legaliza el uso privado.''',
'M04q15': '''**La regla.** El servidor debe **responder por la conservación de los útiles, equipos y bienes** confiados a su guarda y **rendir cuenta oportuna** de su utilización (Ley 1952, art. 38, num. 23).

**Interpretación.** Rendir cuenta incluye los daños accidentales. Informar a tiempo permite reparar el equipo, activar las garantías o el seguro y evitar que el servicio se paralice.

**En este caso.** El auxiliar informa lo ocurrido y reporta el daño al almacén.

**Las trampas.** El silencio, la reparación a escondidas o culpar a una falla previa son formas de no rendir cuenta, y la última además falta a la verdad.''',
'M04q16': '''**La regla.** El servidor debe dar un trato imparcial, respetar el orden de las solicitudes y **cumplir los términos** (Ley 1952, art. 38, num. 39). La función 7 de la OPEC le asigna al auxiliar **llevar el control de los asuntos asignados**.

**Interpretación.** El valor del control de términos está en **alertar antes** del vencimiento, para que quien tiene la competencia decida (reasignar, firmar, avisar la ampliación del plazo).

**En este caso.** El auxiliar informa hoy al jefe.

**Las trampas.** Esperar al abogado deja vencer. Firmar él mismo es extralimitación. Anotar el vencimiento no lo evita.''',
'M04q17': '''**La regla.** La conducta es **ilícita** cuando **afecta sustancialmente el deber funcional** sin justificación (Ley 1952, art. 9, mod. Ley 2094: ilicitud sustancial). No basta con una irregularidad formal: debe haber afectación real del deber.

**Interpretación.** Un error de foliación corregido de inmediato, con la anotación correspondiente y sin perjuicio, no afecta sustancialmente el deber de custodia. Distinto sería alterar el expediente o perder folios.

**En este caso.** El auxiliar tiene razón: no toda irregularidad es falta.

**Las trampas.** Exagerar todo error como falta grave. La vinculación (carrera o provisional) no cambia la regla. Todos los servidores son disciplinables.''',
'M04q18': '''**La regla.** En el Código General Disciplinario, las faltas **gravísimas** están **enumeradas expresamente** en la ley (son taxativas). Las demás se califican como **graves o leves** según criterios legales como la culpabilidad, la jerarquía del cargo, la naturaleza del servicio afectado y el perjuicio causado.

**Interpretación.** La taxatividad da seguridad jurídica: el servidor puede saber de antemano qué conductas son las más graves.

**En este caso.** La respuesta del compañero es incorrecta.

**Las trampas.** No las define el jefe. No dependen del nivel jerárquico. El dolo influye, pero no convierte cualquier falta en gravísima.''',
'M04q19': '''**La regla.** Las sanciones disciplinarias, de mayor a menor, son: **destitución e inhabilidad general**; **suspensión en el ejercicio del cargo e inhabilidad especial**; **suspensión**; **multa**; y **amonestación escrita**, que se anota en la hoja de vida (Ley 1952 de 2019).

**Interpretación.** La sanción depende de la clase de falta (gravísima, grave o leve) y de la culpabilidad. La amonestación escrita es la reservada para las faltas leves menos graves.

**En este caso.** La más leve es la amonestación escrita.

**Las trampas.** La multa es más grave. La suspensión es de las más graves. Un llamado de atención verbal no es sanción disciplinaria.''',
'M04q20': '''**La regla.** Con la Ley 2094 de 2021, el proceso disciplinario en la PGN tiene dos grandes etapas a cargo de funcionarios diferentes: **instrucción** (indagación e investigación, que termina en archivo o pliego de cargos) y **juzgamiento** (descargos, pruebas, alegatos y fallo), con **segunda instancia**.

**Interpretación.** La queja no es una acusación formal: es la noticia que pone en marcha la instrucción.

**En este caso.** El auxiliar le explica que sigue la instrucción en la provincial de instrucción de Cúcuta.

**Las trampas.** Saltar al juicio. Creer que decide la Fiscalía. Las faltas disciplinarias no se concilian entre quejoso y servidor.''',
'M04q21': '''**La regla.** El servidor debe **cumplir y hacer cumplir** la Constitución, la ley y las **órdenes superiores legítimas** emitidas por funcionario competente (Ley 1952, art. 38, num. 1).

**Interpretación.** Es el caso contrastado de M04q06: allí la orden era ilegítima y debía abstenerse; aquí la orden es legítima, se relaciona con el servicio y es temporal. La incomodidad personal no la vuelve ilegítima.

**En este caso.** El auxiliar cumple la orden.

**Las trampas.** Confundir incomodidad con ilegitimidad. Exigir formalidades inexistentes. Trasladar a un contratista una función del cargo.''',
'M04q22': '''**La regla.** A los empleados del Estado les está **prohibido tomar parte en las actividades de los partidos y movimientos y en las controversias políticas**, sin perjuicio de ejercer libremente el derecho al sufragio (CP, art. 127).

**Interpretación.** La prohibición protege la imparcialidad del servicio: un usuario de la PGN no puede recibir propaganda de quienes lo atienden.

**En este caso.** El auxiliar rechaza la invitación y, si la conducta persiste, puede informarlo.

**Las trampas.** La prohibición no se limita al día de elecciones, ni a la sala de espera, ni a los directivos.''',
'M04q23': '''**La regla.** Cuando el interés general propio de la función pública entra en conflicto con un **interés particular y directo** del servidor, este debe declararse impedido (Código General Disciplinario; CPACA, art. 11, causales de impedimento). En la práctica del auxiliar: **informar por escrito al jefe** antes de actuar.

**Interpretación.** Aunque radicar y repartir parezcan tareas mecánicas, el auxiliar puede influir en el trámite (prioridad, reparto, información). Tener un negocio con el investigado crea un interés directo.

**En este caso.** Informa por escrito y el jefe decide si lo aparta.

**Las trampas.** «No decido nada» subestima el riesgo. Devolver la queja traslada la carga. Avisar al rector viola la reserva.''',
'M04q24': '''**La regla.** El servidor no puede buscar ni recibir beneficios distintos a su remuneración por el cumplimiento de sus funciones (Ley 1952, art. 38, num. 9, y régimen de prohibiciones). El Código de Integridad, en el valor de la honestidad, insiste en no aceptar regalos por el trabajo.

**Interpretación.** Aunque el regalo sea espontáneo y el trámite ya haya terminado, aceptarlo crea una relación de favor y la percepción de que el servicio se paga.

**En este caso.** Agradece con amabilidad y no lo recibe.

**Las trampas.** No haberlo pedido, repartirlo en la oficina o su bajo valor no cambian la regla.''',
'M04q25': '''**La regla.** En el derecho disciplinario solo se sanciona por conductas cometidas con **culpabilidad**, que puede ser **dolo** o **culpa** (Ley 1952 de 2019). La culpa incluye la negligencia o el descuido en el cumplimiento del deber.

**Interpretación.** Perder un expediente en un bus por descuido es una falta al deber de custodia (num. 6), aunque no haya intención. La forma de culpabilidad influye en la calificación y la sanción.

**En este caso.** El argumento del abogado no es correcto.

**Las trampas.** Exigir intención para toda falta. Decir que solo hay responsabilidad penal. Inventar que sin dolo solo hay llamado verbal.''',
'M04q26': '''**La regla.** La actuación disciplinaria es **gratuita**: ninguna actuación procesal causa erogación a quien intervenga en el proceso, salvo el costo de las **copias** solicitadas por los sujetos procesales (Ley 1952, art. 17).

**Interpretación.** Aceptar pagos para adelantar una investigación comprometería la imparcialidad y crearía una justicia disciplinaria «para quien pague».

**En este caso.** El auxiliar explica la gratuidad y no recibe ningún pago.

**Las trampas.** Consignar a la cuenta de la entidad, la autorización del procurador o la práctica de pruebas fuera de la ciudad no crean costos para el quejoso.''',
'M04q27': '''**La regla.** El servidor debe vigilar y salvaguardar los bienes a su cargo y **rendir cuenta** de su utilización (Ley 1952, art. 38, nums. 22 y 23). El control de asuntos asignados (función 7 de la OPEC) exige que nadie pierda el hilo de los trámites durante una ausencia.

**Interpretación.** Las vacaciones no detienen los términos ni las necesidades de los usuarios. Una entrega escrita permite que el reemplazo continúe y deja constancia del estado de los bienes.

**En este caso.** Entrega por escrito: inventario, libro de radicación y estado de las seis solicitudes.

**Las trampas.** Dejar todo para explicar después. Llevarse el libro. Pedir que los usuarios esperen.''',
'M04q28': '''**La regla.** Los servidores deben **denunciar** los delitos, contravenciones y faltas disciplinarias de los cuales tengan conocimiento (Ley 1952 de 2019, art. 38). Alterar la fecha de un auto puede ser falta disciplinaria y delito de falsedad.

**Interpretación.** No se exige certeza: basta con poner en conocimiento lo que se sabe para que la autoridad competente investigue. Callar por miedo puede convertir al servidor en responsable por omisión.

**En este caso.** El auxiliar informa al jefe o a la autoridad competente.

**Las trampas.** «No lo vi yo» no exime de informar. Enfrentar al abogado no es su función. Corregir la fecha él mismo sería otra alteración.''',
}
