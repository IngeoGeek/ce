# -*- coding: utf-8 -*-
"""Banco ampliado v1.3 · M08 Expedir copias y proteger la información (q09-q28)."""
from _h import MQ

QS = [
MQ('M08q09', 'Un estudiante universitario pide en la Procuraduría Regional de Boyacá copia del informe de gestión del año anterior, que es público. El auxiliar le pregunta para qué lo quiere y el estudiante se niega a explicarlo.', 'Ante la negativa del estudiante, el auxiliar',
  ('debe tramitar la solicitud, porque para acceder a información pública no hay que explicar los motivos', 'Correcto. Ley 1712 de 2014: acceso sin justificar la solicitud.'),
  [('puede negar la copia, porque la entidad necesita conocer el uso que se dará a la información pública', 'No se exige motivar.'),
   ('debe pedirle una carta de la universidad que certifique que la información es para fines académicos', 'Requisito inventado.'),
   ('puede tramitarla solo si el estudiante firma un compromiso de no publicar el informe en redes sociales', 'Requisito inventado.')],
  'Ley 1712 de 2014, arts. 2 y 4', lib='L1712', d=1, b=3, f='quepasa', r='Información pública: no se exige explicar para qué.'),
MQ('M08q10', 'Un abogado particular pide a la División Gestión Humana copia de la historia clínica ocupacional de un auxiliar de la entidad, porque «está preparando una demanda contra él». No aporta autorización del titular ni orden judicial.', 'Esta información',
  ('es clasificada, porque su divulgación afectaría el derecho a la intimidad y la salud del servidor, y no debe entregarse', 'Correcto. Ley 1712, art. 18; Ley 1581 de 2012.'),
  [('es pública, porque el auxiliar es servidor y todo lo relacionado con su cargo debe ser conocido', 'Los datos de salud no son públicos.'),
   ('es reservada, porque su divulgación afectaría la defensa nacional y la seguridad pública', 'No es interés público: es dato personal.'),
   ('es pública si el abogado demuestra que va a presentar la demanda en los próximos 30 días', 'No cambia la clasificación.')],
  'Ley 1712 de 2014, art. 18; Ley 1581 de 2012', lib='L1712', d=2, b=3, f='quepasa', r='Salud e intimidad de personas: clasificada.'),
MQ('M08q11', 'Un periodista pide a la Delegada Disciplinaria de Instrucción 2 para Vigilancia Administrativa copia del expediente de una investigación contra un ministro, que todavía está en indagación, sin pliego de cargos.', 'Esta información es',
  ('reservada, porque la actuación disciplinaria es reservada hasta que se formulen cargos o se archive definitivamente', 'Correcto. Ley 1952, art. 115; Ley 1712, art. 19.'),
  [('clasificada, porque protege la intimidad del ministro investigado y solo él puede autorizar su entrega', 'La reserva es legal y por interés público.'),
   ('pública, porque se trata de un alto funcionario cuya conducta interesa a toda la ciudadanía', 'El interés no levanta la reserva legal.'),
   ('pública en su totalidad, porque los periodistas tienen trámite preferencial en sus peticiones', 'La preferencia es en el trámite, no en el contenido.')],
  'Ley 1952 de 2019, art. 115; Ley 1712 de 2014, art. 19', lib='L1952', d=2, b=3, f='quepasa', r='Expediente disciplinario antes de cargos: reservado.'),
MQ('M08q12', 'Una ciudadana pide copia del acta de una visita preventiva de la Procuraduría Provincial de Ibagué a un hospital. El acta es pública, pero incluye los números de celular personales de tres enfermeras que dieron información.', 'Lo correcto es',
  ('entregar una versión pública del acta, tachando o anonimizando solo los números de celular', 'Correcto. Ley 1712, arts. 18 y 21 (divisibilidad).'),
  [('negar toda el acta, porque contiene datos personales de terceros que no autorizaron su entrega', 'Solo se protege la parte indispensable.'),
   ('entregar el acta completa, porque la información de las visitas preventivas es pública', 'Los celulares personales son clasificados.'),
   ('pedirles a las enfermeras autorización por escrito antes de entregar cualquier parte del acta', 'La parte pública no requiere autorización.')],
  'Ley 1712 de 2014, art. 21', lib='L1712', d=2, b=3, f='mejor', r='Versión pública: se reserva solo lo indispensable.'),
MQ('M08q13', 'La Procuraduría Regional del Cauca negó, de forma motivada, la copia de un expediente reservado. El solicitante presenta un escrito en el que insiste en que le entreguen la información.', 'Ante la insistencia, la autoridad debe',
  ('enviar la documentación al juez o tribunal administrativo competente, para que decida si se entrega o no', 'Correcto. Ley 1755, art. 26 (recurso de insistencia).'),
  [('resolver la insistencia ella misma como un recurso de reposición dentro de los 10 días siguientes', 'La insistencia la decide un juez.'),
   ('remitirla al superior jerárquico para que resuelva como en un recurso de apelación', 'No es apelación administrativa.'),
   ('archivar el escrito, porque la negativa motivada ya agotó el derecho del solicitante', 'La ley prevé la insistencia.')],
  'Ley 1755 de 2015, art. 26', lib='L1755', d=2, b=3, f='quesigue', r='Insistencia: decide el juez o tribunal administrativo.'),
MQ('M08q14', 'La Procuraduría Provincial de Armenia niega una copia diciendo solo que «la información es confidencial», sin indicar qué norma la protege ni por qué. El solicitante pide que demuestren la reserva.', 'Frente a esta solicitud, debe tenerse en cuenta que',
  ('la carga de probar que la información está protegida es de la entidad, que debe indicar la norma y las razones', 'Correcto. Ley 1712, art. 28; Ley 1755, art. 25.'),
  [('el solicitante debe demostrar que la información es pública antes de que se la entreguen', 'La carga es de la entidad.'),
   ('basta con que el jefe de la dependencia afirme que la información es confidencial', 'No basta: hay que motivar con la norma.'),
   ('la entidad no tiene que dar explicaciones, porque la reserva se presume en todos los documentos', 'Se presume la publicidad.')],
  'Ley 1712 de 2014, art. 28; Ley 1755 de 2015, art. 25', lib='L1712', d=2, b=4, f='quien', r='La entidad prueba la reserva y cita la norma.'),
MQ('M08q15', 'La Contraloría General pide a la Procuraduría Regional de Santander copia de un expediente disciplinario en etapa reservada, porque lo necesita para un proceso de responsabilidad fiscal sobre los mismos hechos.', 'Frente a esta solicitud, la regional debe',
  ('entregar la copia, porque la reserva no es oponible a otra autoridad que la pide para sus funciones, la cual asume la reserva', 'Correcto. Ley 1755, art. 27.'),
  [('negar la copia, porque la reserva disciplinaria se aplica a cualquier persona o entidad', 'No es oponible a autoridades.'),
   ('entregar solo un resumen del expediente sin las pruebas, para proteger la reserva', 'Puede entregarse completo, con la reserva.'),
   ('pedirle a la Contraloría una orden judicial antes de entregar cualquier documento', 'No se requiere.')],
  'Ley 1755 de 2015, art. 27', lib='L1755', d=2, b=3, f='quepasa', r='Reserva no oponible a autoridades; ellas la asumen.'),
MQ('M08q16', 'Un ciudadano pide a la Secretaría General copia de un manual de procedimientos de 80 páginas y solicita que se lo envíen al correo electrónico. El documento ya está en formato digital.', 'Respecto del costo, lo correcto es',
  ('enviarlo por correo sin costo, porque no hay gastos de reproducción y el acceso a la información pública es gratuito', 'Correcto. Ley 1712, arts. 3 y 26.'),
  [('cobrar el valor de 80 fotocopias, porque es lo que costaría si se entregara en papel', 'No hay reproducción en papel.'),
   ('cobrar una tarifa fija por cada documento digital enviado desde la cuenta institucional', 'No hay tarifa por el acceso.'),
   ('exigir que se acerque a la sede a reclamarlo en papel, para poder cobrar las copias', 'Se entrega por el medio solicitado si es posible.')],
  'Ley 1712 de 2014, arts. 3 y 26', lib='L1712', d=1, b=3, f='mejor', r='Gratuidad: solo se cobra la reproducción.'),
MQ('M08q17', 'La Procuraduría Regional de Córdoba cobra 1.500 pesos por cada fotocopia, aunque el costo real de reproducción es de 100 pesos, porque «hay que cubrir el tiempo del funcionario que las saca».', 'Este cobro',
  ('es improcedente, porque el valor de las copias no puede exceder el costo de la reproducción', 'Correcto. Ley 1712, art. 26; Ley 1755, art. 29.'),
  [('es procedente, porque el tiempo de los servidores es un costo que debe recuperarse', 'Solo se cobra la reproducción.'),
   ('es procedente si el valor se publica en la cartelera y en la página de la entidad', 'Publicarlo no lo legaliza.'),
   ('es improcedente solo cuando las copias las pide una persona de escasos recursos económicos', 'Es improcedente siempre.')],
  'Ley 1712 de 2014, art. 26; Ley 1755 de 2015, art. 29', lib='L1712', d=1, b=2, f='quepasa', r='Copias: máximo el costo de reproducción.'),
MQ('M08q18', 'El jueves 8 de octubre de 2026 se radica en la Procuraduría Provincial de Tunja una solicitud de copias. El lunes 12 de octubre es festivo. No hay más festivos en ese mes.', 'El término de 10 días hábiles para resolverla vence el',
  ('viernes 23 de octubre', 'Correcto. Días: 9, 13, 14, 15, 16, 19, 20, 21, 22 y 23.'),
  [('jueves 22 de octubre, porque los festivos que caen en lunes no se descuentan del término', 'Todos los festivos se descuentan.'),
   ('domingo 18 de octubre, porque se cuentan 10 días calendario desde la radicación', 'Son días hábiles.'),
   ('lunes 26 de octubre, porque el término comienza el primer lunes después de la radicación', 'Empieza al día siguiente.')],
  'Ley 1755 de 2015, art. 14, num. 1', lib='L1755', d=3, b=3, f='calculo', r='10 días hábiles: sin fines de semana ni festivos.'),
MQ('M08q19', 'La coordinadora de bienestar de la Procuraduría Regional de Atlántico quiere publicar en la cartelera la lista de servidores con discapacidad y su diagnóstico, para «visibilizar la inclusión».', 'Esta publicación',
  ('no procede sin autorización de los titulares, porque los datos de salud son datos sensibles con protección especial', 'Correcto. Ley 1581 de 2012, arts. 5 y 6.'),
  [('procede, porque la finalidad de inclusión justifica la publicación de los datos', 'La buena finalidad no reemplaza la autorización.'),
   ('procede si se publica solo en la cartelera interna y no en la página web', 'Sigue siendo divulgación de datos sensibles.'),
   ('procede, porque los datos de los servidores públicos son información pública', 'Los datos de salud no lo son.')],
  'Ley 1581 de 2012, arts. 5 y 6', lib='L1712', d=2, b=3, f='quepasa', r='Datos sensibles (salud): no se divulgan sin autorización.'),
MQ('M08q20', 'En la Procuraduría Provincial de Cali se tiene una base de datos con los correos de las personas que presentaron quejas. Un compañero propone usarla para invitar a esas personas a un evento de un candidato a la alcaldía.', 'Esta propuesta',
  ('viola el principio de finalidad, porque los datos se recolectaron para tramitar quejas y no para otro fin', 'Correcto. Ley 1581 de 2012, art. 4.'),
  [('es válida, porque los correos ya están en poder de la entidad y no son datos sensibles', 'No pueden usarse para otro fin.'),
   ('es válida si el evento se hace fuera del horario laboral y sin recursos de la entidad', 'Sigue usando datos para otro fin.'),
   ('solo viola la prohibición de participación en política, pero no la protección de datos', 'Viola ambas.')],
  'Ley 1581 de 2012, art. 4', lib='L1712', d=2, b=3, f='quepasa', r='Datos: solo para la finalidad con que se recogieron.'),
MQ('M08q21', 'Una exservidora pide a la División Gestión Humana copia de los datos personales que la entidad tiene registrados sobre ella, porque cree que su dirección y su estado civil están desactualizados.', 'La solicitud',
  ('debe atenderse, porque el titular tiene derecho a conocer, actualizar y rectificar sus datos personales', 'Correcto. Ley 1581 de 2012, art. 8 (hábeas data).'),
  [('debe negarse, porque los datos de exservidores son reservados por la entidad', 'Son datos de la propia titular.'),
   ('solo puede atenderse con orden judicial, porque se trata de una base de datos institucional', 'No se requiere.'),
   ('debe remitirse a la Superintendencia de Industria y Comercio, que administra esos datos', 'Los administra la entidad.')],
  'Ley 1581 de 2012, art. 8', lib='L1712', d=1, b=2, f='quepasa', r='Hábeas data: conocer, actualizar y rectificar.'),
MQ('M08q22', 'Un ciudadano pide a la Procuraduría Regional de Sucre el cargo, la dependencia y la escala salarial del auxiliar que lo atendió, y también su dirección de residencia.', 'Lo correcto es',
  ('entregar el cargo, la dependencia y la escala salarial, que son públicos, y negar la dirección, que es clasificada', 'Correcto. Ley 1712, arts. 9 y 18.'),
  [('negar toda la información, porque se refiere a un servidor identificado con nombre propio', 'Parte de la información es pública.'),
   ('entregar toda la información, porque los servidores públicos no tienen derecho a la intimidad', 'Tienen derecho a la intimidad.'),
   ('entregar solo el cargo y negar la escala salarial, porque el salario es un dato personal', 'La escala salarial es pública.')],
  'Ley 1712 de 2014, arts. 9 y 18', lib='L1712', d=2, b=4, f='contrastado', r='Cargo y escala salarial: públicos. Dirección: clasificada.'),
MQ('M08q23', 'Una ciudadana llama a la Procuraduría Provincial de Armenia y pide que le envíen el directorio de los servidores con sus cargos, correos institucionales y teléfonos de oficina.', 'El auxiliar la orienta mejor si le indica que',
  ('esa información está publicada en la sección de transparencia de la página web, y le explica cómo encontrarla', 'Correcto. Ley 1712, art. 9 (transparencia activa).'),
  [('debe presentar un derecho de petición y esperar 15 días para recibir el directorio', 'Es información publicada.'),
   ('esa información es reservada por razones de seguridad de los servidores', 'El directorio institucional es público.'),
   ('solo se entrega a abogados con tarjeta profesional vigente', 'Requisito inventado.')],
  'Ley 1712 de 2014, art. 9', lib='L1712', d=1, b=2, f='mejor', r='Transparencia activa: directorio publicado en la web.'),
MQ('M08q24', 'Un investigador pide en 2026 un documento de la PGN que en 2008 fue declarado reservado por razones de seguridad nacional. La reserva no ha sido renovada por ninguna norma especial.', 'Frente a la reserva, debe considerarse que',
  ('la reserva de la información del art. 19 no puede extenderse por más de 15 años', 'Correcto. Ley 1712, art. 22.'),
  [('la reserva de seguridad nacional es permanente y nunca se levanta', 'Tiene límite temporal.'),
   ('la reserva dura mientras el funcionario que la declaró siga en la entidad', 'No depende del funcionario.'),
   ('la reserva se levanta a los 30 años, como ocurre con los archivos históricos', 'El límite es de 15 años.')],
  'Ley 1712 de 2014, art. 22', lib='L1712', d=3, b=3, f='cuando', r='Reserva: máximo 15 años.'),
MQ('M08q25', 'Un ciudadano pide copia del informe de una visita a un hogar de bienestar familiar. El informe incluye nombres completos, fotografías y diagnósticos de los niños atendidos.', 'Antes de entregar la copia, la dependencia debe',
  ('suprimir o anonimizar los datos que identifican a los niños, porque gozan de especial protección', 'Correcto. Ley 1581, art. 7; Ley 1712, arts. 18 y 21.'),
  [('pedir autorización a cada niño, porque son los titulares de los datos', 'Los menores no autorizan solos; además la regla es protegerlos.'),
   ('entregar el informe completo, porque el ciudadano lo necesita para una veeduría', 'La finalidad no levanta la protección.'),
   ('negar todo el informe, porque cualquier documento con datos de menores es reservado', 'Se entrega la versión pública.')],
  'Ley 1581 de 2012, art. 7; Ley 1712 de 2014, art. 21', lib='L1712', d=2, b=3, f='mejor', r='Datos de niños: especial protección; versión pública.'),
MQ('M08q26', 'La División Administrativa quiere compartir la base de datos de usuarios que han pedido certificados con una empresa privada de capacitación, para que les ofrezca cursos «que les pueden servir».', 'Esta entrega',
  ('no procede, porque los datos solo pueden circular con autorización del titular y para la finalidad informada', 'Correcto. Ley 1581 de 2012, arts. 4 y 9.'),
  [('procede, porque los cursos benefician a los usuarios y no se cobra por la base de datos', 'La gratuidad no legaliza la entrega.'),
   ('procede si la empresa firma un acuerdo de confidencialidad con la Procuraduría', 'Sin autorización de los titulares no procede.'),
   ('procede, porque son datos públicos que cualquier persona puede consultar', 'No son públicos.')],
  'Ley 1581 de 2012, arts. 4 y 9', lib='L1712', d=1, b=3, f='quepasa', r='Sin autorización del titular, los datos no se comparten.'),
MQ('M08q27', 'Un ciudadano pide copia de un expediente que ya fue transferido al archivo central. El auxiliar dice que como el expediente «ya no está en la oficina», el término para responder no empieza a correr hasta que llegue.', 'Esta interpretación es',
  ('errada, porque el término corre desde la radicación y la dependencia debe pedir el préstamo al archivo central a tiempo', 'Correcto. Ley 1755, art. 14.'),
  [('correcta, porque el término solo corre cuando el documento está físicamente disponible', 'El término corre desde la radicación.'),
   ('correcta, si se le informa al ciudadano que el expediente está en el archivo central', 'Informar no suspende el término.'),
   ('errada, porque la petición debe remitirse al Archivo General de la Nación', 'El archivo central es de la PGN.')],
  'Ley 1755 de 2015, art. 14', lib='L1755', d=2, b=3, f='cuando', r='El término corre desde la radicación, aunque el expediente esté en el central.'),
MQ('M08q28', 'Un compañero afirma: «Si una petición de copias incluye información clasificada, se debe negar todo, porque no se puede entregar a medias».', 'Usted le responde que su compañero',
  ('no tiene razón, porque si solo una parte está protegida se entrega el resto en una versión pública', 'Correcto. Ley 1712, art. 21.'),
  [('tiene razón, porque entregar parcialmente un documento lo vuelve incompleto e inexacto', 'La ley ordena la divisibilidad.'),
   ('tiene razón, pero solo cuando la información clasificada es de una persona menor de edad', 'Incluso así se entrega la versión pública.'),
   ('no tiene razón, porque la información clasificada se entrega completa si la pide un periodista', 'La preferencia no levanta la clasificación.')],
  'Ley 1712 de 2014, art. 21', lib='L1712', d=1, b=2, f='comprension', r='Divisibilidad: se entrega lo no protegido.'),
]

EX = {
'M08q09': '''**La regla.** La Ley 1712 de 2014 establece el **derecho de acceso a la información pública**: toda persona puede conocer la información en posesión de los sujetos obligados, sin necesidad de justificar su solicitud ni de acreditar un interés particular (principio de máxima publicidad, arts. 2 y 4).

**Interpretación.** Preguntar «para qué» es una forma de filtrar quién accede. La ley lo impide para que la información pública sea realmente de todos.

**En este caso.** El auxiliar tramita la solicitud en el término de documentos (10 días).

**Las trampas.** Exigir motivos, cartas de la universidad o compromisos de no publicar son requisitos que la ley no prevé.''',
'M08q10': '''**La regla.** Es **información clasificada** la que, de divulgarse, causa daño a derechos de personas naturales o jurídicas, como el derecho a la **intimidad** y la **salud** (Ley 1712, art. 18). Los datos de salud son **datos sensibles** (Ley 1581 de 2012).

**Interpretación.** El auxiliar es servidor, pero su historia clínica no tiene que ver con el ejercicio público de su cargo. Solo podría entregarse con autorización del titular o por orden de autoridad competente.

**En este caso.** No se entrega; se responde de forma motivada.

**Las trampas.** «Todo lo del servidor es público» es falso. No es reserva por interés público (art. 19). La demanda futura no cambia la clasificación.''',
'M08q11': '''**La regla.** La actuación disciplinaria es **reservada** hasta que se cite a audiencia y se formule pliego de cargos, o se ordene el archivo definitivo (Ley 1952, art. 115). La reserva por **debido proceso** e investigación es una excepción por interés público (Ley 1712, art. 19).

**Interpretación.** Que el investigado sea un alto funcionario aumenta el interés periodístico, pero no levanta una reserva legal. La reserva protege la investigación y la presunción de inocencia.

**En este caso.** Se niega de forma motivada, citando el art. 115.

**Las trampas.** No es clasificada (no depende del ministro). La preferencia del periodista es de trámite, no de contenido.''',
'M08q12': '''**La regla.** Si un documento tiene partes públicas y partes protegidas, se entrega una **versión pública** en la que se reserva **solo lo indispensable** (Ley 1712, art. 21, principio de divisibilidad). Los números de celular personales son datos clasificados (art. 18).

**Interpretación.** Negar todo el acta sacrificaría el derecho de la ciudadana; entregarla completa expondría a las enfermeras que dieron información.

**En este caso.** Se tachan los tres números y se entrega el resto.

**Las trampas.** Negar todo, entregar todo o pedir autorizaciones para la parte que es pública.''',
'M08q13': '''**La regla.** Si la persona **insiste** en su solicitud de información o documentos negada por reserva, corresponde al **Tribunal Administrativo** con jurisdicción en el lugar (o al juez administrativo, si es una autoridad municipal o distrital) decidir en única instancia si se niega o se acepta. La autoridad le envía la documentación y el juez decide en **10 días** (Ley 1755, art. 26: recurso de insistencia).

**Interpretación.** La entidad que negó no puede revisar su propia decisión sobre la reserva: lo hace un juez.

**En este caso.** La regional envía el expediente al juez competente.

**Las trampas.** No es reposición ni apelación. Archivar la insistencia desconoce la ley.''',
'M08q14': '''**La regla.** La negativa a entregar información debe ser **motivada** e indicar las **disposiciones legales** que la sustentan (Ley 1755, art. 25). La **carga de la prueba** de que la información está protegida corresponde a la **entidad** (Ley 1712, art. 28).

**Interpretación.** El punto de partida es que la información es pública. Quien quiera restringirla debe demostrar por qué.

**En este caso.** La respuesta «es confidencial» no basta: la entidad debe citar la norma y explicar el daño.

**Las trampas.** Invertir la carga al ciudadano. Bastar la palabra del jefe. Presumir la reserva.''',
'M08q15': '''**La regla.** El carácter reservado de una información o documento **no es oponible a las autoridades** que lo soliciten para el debido ejercicio de sus funciones. Esas autoridades **asumen la reserva** (Ley 1755, art. 27).

**Interpretación.** Las autoridades necesitan compartir información para cumplir sus funciones (aquí, la Contraloría en un proceso fiscal). La reserva viaja con el documento.

**En este caso.** Se entrega la copia advirtiendo el carácter reservado.

**Las trampas.** Extender la reserva a las autoridades. Entregar solo un resumen. Exigir orden judicial.''',
'M08q16': '''**La regla.** El acceso a la información pública es **gratuito**; solo puede cobrarse el **costo de reproducción** (Ley 1712, arts. 3 y 26). Cuando la información se entrega por medio electrónico, no hay gastos de reproducción.

**Interpretación.** La gratuidad facilita el acceso. Si el documento ya es digital y el ciudadano pide el correo, enviarlo es la forma más eficiente y económica.

**En este caso.** Se envía por correo sin costo.

**Las trampas.** Cobrar fotocopias que no se sacan. Inventar tarifas. Obligar a recoger en papel.''',
'M08q17': '''**La regla.** El valor de las copias **no puede exceder el costo de la reproducción** y corre por cuenta del interesado (Ley 1755, art. 29; Ley 1712, art. 26). No se cobra el tiempo de los servidores, que ya reciben su salario.

**Interpretación.** Cobrar quince veces el costo real convierte las copias en un obstáculo económico para acceder a la información.

**En este caso.** El cobro es improcedente.

**Las trampas.** «Recuperar el tiempo» no es costo de reproducción. Publicar la tarifa no la legaliza. No es un problema solo de personas de escasos recursos.''',
'M08q18': '''**La regla.** Las peticiones de documentos se resuelven en **10 días hábiles** (Ley 1755, art. 14, num. 1), contados desde el día siguiente a la radicación, sin fines de semana ni festivos.

**Paso a paso.**
1. Radicación: jueves 8 de octubre.
2. Viernes 9 → día 1.
3. Lunes 12 es festivo: no cuenta.
4. Martes 13 a viernes 16 → días 2 a 5.
5. Lunes 19 a viernes 23 → días 6 a 10.

**En Excel:** `=DIA.LAB("8/10/2026";10;"12/10/2026")` devuelve 23/10/2026.

**Las trampas.** No descontar el festivo, contar días calendario o empezar el lunes siguiente.''',
'M08q19': '''**La regla.** Los **datos sensibles** (los que afectan la intimidad o cuyo uso indebido puede generar discriminación, como los relativos a la **salud**) tienen protección especial y su tratamiento requiere, como regla, la **autorización explícita del titular** (Ley 1581 de 2012, arts. 5 y 6).

**Interpretación.** Una buena intención (visibilizar la inclusión) no reemplaza el consentimiento. Publicar diagnósticos puede exponer a discriminación.

**En este caso.** No se publica sin autorización. Si se quiere visibilizar la inclusión, se hace sin identificar personas o con su consentimiento.

**Las trampas.** La finalidad no basta. La cartelera interna también es divulgación. Los datos de salud de servidores no son públicos.''',
'M08q20': '''**La regla.** Por el principio de **finalidad**, el tratamiento de datos debe obedecer a una finalidad legítima informada al titular, y los datos no pueden usarse para fines distintos (Ley 1581 de 2012, art. 4).

**Interpretación.** Los correos se recogieron para tramitar quejas. Usarlos para invitar a un evento político es otro fin, y además viola la prohibición de participación en política de los empleados (CP, art. 127).

**En este caso.** La propuesta se rechaza.

**Las trampas.** Tener los datos no autoriza a usarlos para cualquier cosa. Hacerlo fuera del horario no cambia nada. Viola dos reglas, no una.''',
'M08q21': '''**La regla.** Los titulares de datos personales tienen derecho a **conocer, actualizar y rectificar** sus datos frente a los responsables del tratamiento (Ley 1581 de 2012, art. 8; CP, art. 15, hábeas data).

**Interpretación.** La entidad es responsable de la base de datos de su personal. La exservidora es la titular de esos datos y puede pedir conocerlos y corregirlos.

**En este caso.** Se atiende la solicitud: se le informan sus datos y se actualizan los que corresponda.

**Las trampas.** Los datos no son reservados frente a su titular. No se exige orden judicial. La SIC vigila, pero no administra la base.''',
'M08q22': '''**La regla.** La Ley 1712 (art. 9) obliga a publicar el **directorio** de servidores con su cargo, dependencia, correo y teléfono institucional y la **escala salarial** según las categorías. En cambio, la **dirección de residencia** es un dato personal **clasificado** (art. 18).

**Interpretación.** Lo que se relaciona con el ejercicio del cargo público es público; lo que pertenece a la vida privada del servidor está protegido.

**En este caso.** Se entrega cargo, dependencia y escala salarial, y se niega la dirección con motivación.

**Las trampas.** Negar todo, entregar todo o considerar privado el salario del cargo público.''',
'M08q23': '''**La regla.** La **transparencia activa** obliga a las entidades a publicar, sin que nadie lo pida, información mínima en su página web, como el **directorio** de servidores con cargo, correo y teléfono institucional (Ley 1712, art. 9).

**Interpretación.** Si la información ya está publicada, la mejor orientación es mostrarle al ciudadano dónde encontrarla: es inmediato y le enseña a usar el canal.

**En este caso.** El auxiliar le indica la ruta en la sección de transparencia de la página.

**Las trampas.** Mandarla a un derecho de petición de 15 días para algo publicado. Decir que es reservado. Inventar requisitos.''',
'M08q24': '''**La regla.** La reserva de las informaciones amparadas por el art. 19 de la Ley 1712 (defensa, seguridad, relaciones internacionales, investigaciones, debido proceso, entre otras) **no debe extenderse por un período mayor a 15 años** (art. 22).

**Interpretación.** La reserva es una excepción temporal: pasado el tiempo, la información vuelve a ser pública, salvo que una norma especial disponga otra cosa.

**En este caso.** Han pasado 18 años: la reserva por ese motivo ya no puede invocarse.

**Las trampas.** La reserva no es permanente ni depende del funcionario. El límite no es de 30 años.''',
'M08q25': '''**La regla.** En el tratamiento de datos se asegura el respeto a los **derechos prevalentes de los niños, niñas y adolescentes** (Ley 1581 de 2012, art. 7). Si un documento público contiene datos protegidos, se entrega una **versión pública** (Ley 1712, art. 21).

**Interpretación.** El informe puede ser útil para una veeduría ciudadana; lo que no puede hacerse es exponer la identidad y la salud de los niños.

**En este caso.** Se suprimen nombres, fotos y diagnósticos y se entrega el resto.

**Las trampas.** Pedir autorización a los niños no es la solución. Entregar todo por la finalidad del ciudadano. Negar todo sin hacer la versión pública.''',
'M08q26': '''**La regla.** El tratamiento de datos requiere **autorización previa e informada del titular** (Ley 1581 de 2012, art. 9) y debe respetar la **finalidad** para la que se recogieron (art. 4). Los datos no pueden entregarse a terceros sin esa autorización, salvo los casos legales.

**Interpretación.** Los usuarios dieron sus datos para obtener certificados. Entregarlos a una empresa privada para ofrecer cursos es otro fin y otro responsable.

**En este caso.** No se entrega la base.

**Las trampas.** Que sea gratis, que haya un acuerdo de confidencialidad o llamar públicos a datos personales no legalizan la entrega.''',
'M08q27': '''**La regla.** El término para resolver una petición se cuenta desde su **radicación** (Ley 1755, art. 14). Que el documento esté en el archivo central no suspende el término.

**Interpretación.** La dependencia debe organizarse: pedir de inmediato el préstamo al archivo central o la reproducción, para responder dentro de los 10 días. Si de verdad no alcanza, avisa la ampliación antes de vencer.

**En este caso.** La interpretación del auxiliar es errada.

**Las trampas.** Creer que el término espera al documento. Informar no suspende. El archivo central es de la propia PGN.''',
'M08q28': '''**La regla.** En la información parcialmente protegida, se entrega la parte no protegida en una **versión pública**, y solo se reserva lo indispensable (Ley 1712, art. 21, principio de divisibilidad).

**Interpretación.** Negar todo un documento por una parte protegida es la forma más común de restringir indebidamente el acceso a la información.

**En este caso.** El compañero se equivoca.

**Las trampas.** «Entregar a medias lo vuelve inexacto» ignora la ley. Con datos de menores también se hace versión pública. El periodista no tiene acceso a lo clasificado.''',
}
