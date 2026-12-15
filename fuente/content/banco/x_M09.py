# -*- coding: utf-8 -*-
"""Banco ampliado v1.3 · M09 Elaboración de documentos de oficina (q11-q26)."""
from _h import MQ

QS = [
MQ('M09q11', 'La Procuraduría Regional de Instrucción del Cauca necesita pedirle a la alcaldía de Popayán copia de unos contratos para una investigación. El auxiliar debe proyectar el documento para la firma del procurador regional.', 'El documento adecuado es',
  ('un oficio, porque es una comunicación externa dirigida a otra entidad', 'Correcto. Oficio o carta: comunicación externa.'),
  [('un memorando, porque se dirige a un servidor público que pertenece al Estado', 'El memorando es interno de la entidad.'),
   ('una circular, porque la solicitud podría interesar a varias dependencias de la alcaldía', 'Va a un destinatario concreto.'),
   ('un acta, porque deja constancia formal de lo que la Procuraduría está pidiendo', 'El acta registra reuniones.')],
  'GTC 185 de 2009; plantillas del Sistema de Gestión de la PGN', lib='GTC185', d=1, b=2, f='quien', r='Externa = oficio.'),
MQ('M09q12', 'La División Administrativa debe informarle a la División Financiera que el almacén recibió a satisfacción unos computadores, para que proceda con el pago. Ambas dependencias son de la Secretaría General.', 'El documento adecuado es',
  ('un memorando, con los campos PARA, DE, ASUNTO, fecha, texto y firma', 'Correcto. Comunicación interna.'),
  [('un oficio dirigido al jefe de la División Financiera con su dirección completa', 'Entre dependencias se usa memorando.'),
   ('una circular dirigida a todas las dependencias de la Secretaría General', 'Va a un destinatario concreto.'),
   ('una cuenta de cobro, porque se trata del pago de unos computadores', 'La cuenta de cobro la presenta el contratista.')],
  'GTC 185 de 2009; plantillas del Sistema de Gestión de la PGN', lib='GTC185', d=1, b=2, f='quien', r='Interna entre dependencias = memorando.'),
MQ('M09q13', 'El procurador regional de Boyacá quiere que todos los servidores de la regional sepan que, desde el próximo lunes, las solicitudes de vacaciones se tramitarán solo por el aplicativo de Gestión Humana.', 'El documento adecuado es',
  ('una circular numerada dirigida a todos los servidores de la regional', 'Correcto. Instrucción general para un grupo.'),
  [('un memorando individual para cada servidor, para que quede constancia personal', 'Para una instrucción general, circular.'),
   ('un acta de reunión firmada por todos los servidores de la regional', 'No es una reunión.'),
   ('un oficio dirigido a la División de Gestión Humana en Bogotá', 'El destinatario son los servidores de la regional.')],
  'GTC 185 de 2009', lib='GTC185', d=1, b=2, f='quien', r='Instrucción general = circular.'),
MQ('M09q14', 'El auxiliar de la Procuraduría Provincial de Tunja redacta el acta de una reunión de seguimiento. El borrador tiene el orden del día, el desarrollo y los compromisos, pero no indica quiénes asistieron ni tiene espacio para firmas.', 'Antes de pasarla a revisión, el auxiliar debe',
  ('incluir la lista de asistentes y el espacio para las firmas, porque son partes esenciales del acta', 'Correcto.'),
  [('dejarla así, porque los asistentes pueden consultarse en el correo de convocatoria a la reunión', 'El acta debe ser completa por sí misma.'),
   ('agregar solo las firmas, porque los asistentes se deducen de quienes firman', 'Pueden asistir personas que no firman.'),
   ('convertirla en un informe, porque sin asistentes no puede ser un acta', 'Se completa el acta.')],
  'GTC 185 de 2009', lib='GTC185', d=1, b=2, f='quesigue', r='Acta: lugar, fecha, hora, asistentes, orden del día, desarrollo, compromisos, firmas.'),
MQ('M09q15', 'En la Oficina de Prensa, un compañero propone que el acta de la reunión de comité incluya la transcripción completa de todo lo que dijo cada asistente, palabra por palabra, «para que no se pierda nada».', 'Usted le explica que el acta debe',
  ('registrar en forma resumida lo tratado y lo decidido, con los compromisos, su responsable y su fecha', 'Correcto.'),
  [('incluir la transcripción literal, porque es la única forma de que tenga valor de prueba', 'No se exige transcripción.'),
   ('limitarse a la lista de asistentes y la hora, porque lo demás se puede consultar en la grabación', 'Debe registrar lo tratado y decidido.'),
   ('registrar solo las opiniones del jefe, porque es quien toma las decisiones', 'Registra lo tratado y decidido por el grupo.')],
  'GTC 185 de 2009', lib='GTC185', d=1, b=3, f='contrastado', r='Acta: lo tratado y decidido, no la transcripción.'),
MQ('M09q16', 'El auxiliar de la División Financiera prepara un informe sobre los pagos del trimestre. En el cuerpo del informe pegó 14 páginas de tablas con cada pago, y al final escribió una conclusión de una línea.', 'Para mejorar el informe, lo más adecuado es',
  ('presentar en el cuerpo los resultados principales y las conclusiones, y llevar las tablas detalladas a los anexos', 'Correcto. Estructura del informe.'),
  [('dejar las tablas en el cuerpo y suprimir la conclusión, porque los datos hablan por sí solos', 'El informe debe concluir.'),
   ('eliminar las tablas, porque un informe no debe tener información detallada en ninguna parte', 'Se llevan a anexos.'),
   ('convertir el informe en un memorando de una página, sin anexos', 'Se pierde la información.')],
  'GTC 185 de 2009', lib='GTC185', d=2, b=3, f='mejor', r='Informe: objetivo, hallazgos, conclusiones; el detalle a anexos.'),
MQ('M09q17', 'El almacén de la Secretaría General devuelve una orden de pedido de la Procuraduría Regional de Sucre. La orden tiene la lista de elementos y las cantidades, pero no explica para qué se necesitan y no tiene firma.', 'Para que el pedido se tramite, la orden debe incluir',
  ('la justificación del pedido y la firma de quien lo autoriza', 'Correcto.'),
  [('el valor de cada elemento y el número del contrato con el proveedor', 'Lo maneja el almacén.'),
   ('la firma de todos los servidores que van a usar los elementos', 'Basta la de quien autoriza.'),
   ('el número de radicado de entrada de la ventanilla única', 'No es lo que falta.')],
  'Procedimiento de almacén; GTC 185 de 2009', lib='GTC185', d=1, b=2, f='quesigue', r='Orden de pedido: elementos, cantidades, justificación, firma de quien autoriza.'),
MQ('M09q18', 'Un contratista de la Procuraduría Provincial de Cali entrega su cuenta de cobro del mes. Tiene los datos del contrato, el período y el valor, pero no adjunta el informe de actividades ni la certificación del supervisor.', 'El auxiliar que la recibe debe',
  ('devolverla para que se completen los soportes del cumplimiento, sin los cuales no se puede tramitar el pago', 'Correcto. Función 6 de la OPEC.'),
  [('tramitarla, porque los soportes se pueden pedir después de que se haga el pago', 'Sin soportes no se paga.'),
   ('elaborar él mismo la certificación de cumplimiento para no retrasar el pago', 'No le corresponde certificar.'),
   ('archivarla, porque una cuenta de cobro incompleta no puede volver a presentarse', 'Se devuelve para completar.')],
  'OPEC, función 6; GTC 185 de 2009', lib='GTC185', d=1, b=3, f='quesigue', r='Cuenta de cobro: con soportes del cumplimiento.'),
MQ('M09q19', 'Un oficio de la Procuraduría Regional de Atlántico tiene como asunto «Respuesta». La regional responde ese mismo día otras doce peticiones sobre temas distintos.', 'El asunto debe corregirse porque',
  ('debe indicar en pocas palabras de qué se trata el documento, para identificarlo y archivarlo', 'Correcto.'),
  [('debe repetir textualmente lo que el ciudadano pidió en su petición', 'Debe ser breve.'),
   ('debe incluir el nombre completo del procurador que firma el oficio', 'No es su función.'),
   ('no se usa en los oficios, sino solo en los memorandos', 'El oficio también lleva asunto.')],
  'GTC 185 de 2009', lib='GTC185', d=1, b=1, f='mejor', r='Asunto: de qué se trata, en pocas palabras.'),
MQ('M09q20', 'Un oficio dice: «Por parte de esta Procuraduría fue realizada la revisión de la documentación allegada por usted, siendo encontrado que la misma no fue completada en su totalidad». El jefe pide reescribirlo en lenguaje claro.', 'La mejor versión es',
  ('«Revisamos los documentos que nos envió y faltan dos: el certificado laboral y la copia de la cédula»', 'Correcto. Voz activa, frase corta, dato concreto.'),
  [('«Se procedió a la revisión de la documentación allegada, encontrándose la misma incompleta en su totalidad»', 'Sigue en voz pasiva y no dice qué falta.'),
   ('«La documentación allegada por usted no cumple con lo establecido en la normatividad vigente aplicable»', 'No dice qué falta.'),
   ('«Su solicitud fue revisada. Gracias por escribirnos. Le informaremos cualquier novedad oportunamente»', 'No da el dato.')],
  'Programa de lenguaje claro; GTC 185 de 2009', lib='GTC185', d=2, b=4, f='mejor', r='Lenguaje claro: voz activa, frase corta, dato concreto.'),
MQ('M09q21', 'Una respuesta de la Procuraduría Provincial de Ibagué explica bien por qué falta un documento, pero no le dice al ciudadano qué debe hacer, en qué plazo ni dónde entregarlo.', 'Para que la respuesta sea clara, debe agregarse',
  ('qué tiene que hacer el ciudadano, en qué plazo y dónde, en un párrafo corto', 'Correcto. Lenguaje claro.'),
  [('la transcripción completa de la norma que exige el documento, para que no queden dudas', 'Se cita, no se transcribe.'),
   ('una explicación más larga de las razones jurídicas, con jurisprudencia', 'Más extensión no ayuda.'),
   ('el número de teléfono del jefe de la dependencia para que lo llame', 'No reemplaza la instrucción.')],
  'Programa de lenguaje claro', lib='GTC185', d=1, b=3, f='mejor', r='Decir al lector qué hacer, cuándo y dónde.'),
MQ('M09q22', 'Para el informe mensual de la Procuraduría Regional de Córdoba, el jefe le pide al auxiliar el número de quejas recibidas. El auxiliar recuerda que «fueron como 150» y lo escribe así en el informe.', 'Lo correcto es',
  ('verificar la cifra exacta en el sistema de radicación y citar de dónde sale el dato', 'Correcto. Función 2 de la OPEC.'),
  [('dejar la cifra aproximada, porque los informes mensuales no exigen datos exactos', 'Los informes requieren datos verificados.'),
   ('redondear a 200, para mostrar una gestión más amplia de la regional', 'Sería falsear.'),
   ('pedirle a un compañero que confirme si también recuerda que fueron unas 150', 'La memoria no es una fuente.')],
  'OPEC, función 2', lib='GTC185', d=1, b=3, f='mejor', r='Cifras: verificadas en la fuente.'),
MQ('M09q23', 'El auxiliar consolida un informe de la Secretaría General con datos que le enviaron cuatro divisiones. En el borrador aparecen las cifras, pero no se sabe de qué dependencia o sistema sale cada una.', 'Para mejorar el informe, el auxiliar debe',
  ('indicar la fuente de cada dato, con la dependencia o el sistema y la fecha de corte', 'Correcto.'),
  [('quitar las cifras, porque sin fuente no pueden usarse', 'Se completa la fuente.'),
   ('firmar él mismo como responsable de todas las cifras del informe', 'Debe identificar la fuente.'),
   ('poner al final una nota general que diga «fuente: varias dependencias»', 'No permite verificar cada dato.')],
  'OPEC, función 2', lib='GTC185', d=1, b=2, f='mejor', r='Cada dato con su fuente y fecha de corte.'),
MQ('M09q24', 'El auxiliar de la Procuraduría Regional de Santander usa para los oficios una plantilla que guardó hace cuatro años en su computador. El Sistema de Gestión de la PGN publicó hace un año una nueva versión del formato.', 'Lo correcto es',
  ('usar la versión vigente del formato publicada en el Sistema de Gestión', 'Correcto. Control de documentos del SGC.'),
  [('seguir usando la plantilla antigua, porque el contenido del oficio es lo que importa', 'Se usan los formatos vigentes.'),
   ('usar cualquiera de las dos, siempre que tenga el logo de la entidad', 'Debe ser la vigente.'),
   ('mezclar las dos plantillas, para conservar lo mejor de cada una', 'Se pierde el control de documentos.')],
  'Resolución PGN 329 de 2021 (Sistema de Gestión de Calidad)', lib='R329', d=1, b=2, f='mejor', r='Formatos: siempre la versión vigente del SGC.'),
MQ('M09q25', 'La Procuraduría Provincial de Armenia responde un oficio a una alcaldía, pero también quiere que la personería del municipio conozca la respuesta.', 'En el oficio, la personería debe figurar',
  ('en el campo «con copia a», para que reciba la comunicación sin ser el destinatario principal', 'Correcto.'),
  [('como destinataria principal junto con la alcaldía, en el mismo encabezado', 'La destinataria es la alcaldía.'),
   ('en un oficio separado con un texto diferente, para no mezclar las entidades', 'No es necesario.'),
   ('en la firma del oficio, para que la personería también lo suscriba', 'La personería no firma.')],
  'GTC 185 de 2009', lib='GTC185', d=1, b=2, f='mejor', r='«Con copia a» para quien debe conocer.'),
MQ('M09q26', 'Antes de pasar a firma un oficio de la Procuraduría Regional de Chocó, el auxiliar nota que el apellido del destinatario está mal escrito y que la cifra de una tabla no coincide con el anexo.', 'Lo correcto es',
  ('corregir el apellido y la cifra antes de pasar el oficio a firma', 'Correcto. Revisión antes de firmar.'),
  [('pasarlo a firma y corregir los errores después, en un oficio aclaratorio', 'Se corrige antes.'),
   ('dejar el apellido y corregir solo la cifra, porque el nombre no afecta el contenido', 'Ambos errores importan.'),
   ('pedirle al jefe que firme y que él decida si los errores son importantes', 'Revisar es tarea del auxiliar.')],
  'GTC 185 de 2009', lib='GTC185', d=1, b=2, f='quesigue', r='Revisar nombres, cifras y anexos antes de firmar.'),
]

EX = {
'M09q11': '''**La regla.** El **oficio o carta** es la comunicación **externa**: la que se dirige a ciudadanos o a otras entidades. Lleva radicado, lugar y fecha, destinatario (nombre, cargo, entidad y dirección), asunto, saludo, texto, despedida y firma con nombre y cargo (GTC 185 de 2009; plantillas del Sistema de Gestión de la PGN).

**Interpretación.** El criterio es si el destinatario está **dentro** o **fuera** de la PGN, no si es servidor público.

**En este caso.** La alcaldía es otra entidad: oficio.

**Las trampas.** Memorando (interno), circular (general) o acta (reuniones) no sirven para pedir información a otra entidad.''',
'M09q12': '''**La regla.** El **memorando** es la comunicación **interna** entre dependencias o servidores de la misma entidad. Lleva **PARA, DE, ASUNTO**, fecha, texto y firma (GTC 185 de 2009).

**Interpretación.** Las dos divisiones son de la PGN: la comunicación no sale de la entidad.

**En este caso.** Memorando de la División Administrativa a la Financiera, con el soporte del recibo a satisfacción.

**Las trampas.** El oficio es externo. La circular es para un grupo. La cuenta de cobro la presenta el contratista, no la entidad.''',
'M09q13': '''**La regla.** La **circular** comunica una información o instrucción **general** a un grupo de destinatarios. Lleva número, fecha, destinatarios, asunto, texto y firma.

**Interpretación.** Cuando la misma instrucción va para todos, una circular numerada deja una sola fuente oficial y facilita consultarla después.

**En este caso.** Circular del procurador regional para todos los servidores.

**Las trampas.** Memorandos individuales multiplican documentos. No hubo reunión (acta). El destinatario no es Gestión Humana sino los servidores.''',
'M09q14': '''**La regla.** El **acta** registra lo tratado y decidido en una reunión. Sus partes esenciales: **lugar, fecha y hora, asistentes, orden del día, desarrollo, compromisos con responsable y fecha, y firmas** (GTC 185 de 2009).

**Interpretación.** Sin asistentes no se sabe quién participó ni quién asumió compromisos; sin firmas, el acta no tiene validación.

**En este caso.** El auxiliar completa la lista de asistentes y deja el espacio de firmas.

**Las trampas.** El correo de convocatoria no reemplaza el acta. Quienes firman no siempre son todos los asistentes. No hay que cambiar el tipo de documento.''',
'M09q15': '''**La regla.** El acta registra de forma **resumida** lo **tratado y decidido**, con los **compromisos, su responsable y su fecha**. No es una transcripción literal (GTC 185 de 2009).

**Interpretación.** Es el caso contrastado de M09q03 (allí faltaban los compromisos). Una transcripción palabra por palabra hace el acta difícil de leer y esconde lo importante: qué se decidió y quién debe hacer qué.

**En este caso.** El auxiliar resume y destaca decisiones y compromisos.

**Las trampas.** La transcripción no es requisito de validez. Solo asistentes y hora no bastan. No se registran solo las opiniones del jefe.''',
'M09q16': '''**La regla.** El **informe** presenta resultados de una gestión con una estructura clara: **objetivo, desarrollo o hallazgos, conclusiones y anexos** (GTC 185 de 2009).

**Interpretación.** El lector necesita encontrar rápido lo importante. Las tablas de detalle sirven como soporte, por eso van en anexos.

**En este caso.** El cuerpo resume los resultados (totales, comparaciones, hallazgos) y la conclusión dice qué significan; las tablas pasan a anexos.

**Las trampas.** Los datos no hablan solos. Eliminar el detalle pierde el soporte. Un memorando de una página no es un informe.''',
'M09q17': '''**La regla.** La **orden de pedido** al almacén indica la dependencia, los elementos, las cantidades, la **justificación** y la **firma de quien autoriza**. La función 1 de la OPEC le asigna al auxiliar elaborar órdenes de pedido siguiendo los procedimientos.

**Interpretación.** El almacén necesita saber para qué se piden los elementos (control del gasto) y quién responde por el pedido.

**En este caso.** El auxiliar completa la justificación y la pasa a firma del jefe autorizado.

**Las trampas.** Valores y contratos los maneja el almacén. No firman todos los usuarios. El radicado de ventanilla no es lo que falta.''',
'M09q18': '''**La regla.** La **cuenta de cobro** de un contratista persona natural incluye los datos del contrato, el período, el valor y los **soportes del cumplimiento** (informe de actividades y certificación del supervisor). La función 6 de la OPEC: **revisar los documentos soporte** y tramitarlos según los procedimientos.

**Interpretación.** Sin la certificación del supervisor no hay prueba de que se cumplió lo contratado; pagar así sería un riesgo fiscal.

**En este caso.** Se devuelve al contratista indicando qué soportes faltan.

**Las trampas.** Pagar primero y pedir soportes después. Certificar sin ser supervisor. Archivar en lugar de devolver.''',
'M09q19': '''**La regla.** El **asunto** dice, en pocas palabras, de qué trata el documento (GTC 185 de 2009). Sirve para identificar, clasificar y buscar la comunicación.

**Interpretación.** «Respuesta» no distingue un oficio de otros doce. Un buen asunto sería, por ejemplo: «Respuesta a solicitud de copias del radicado 2026-ER-0451».

**En este caso.** Se corrige el asunto.

**Las trampas.** No se transcribe la petición. El nombre del firmante va en la firma. El oficio sí lleva asunto.''',
'M09q20': '''**La regla.** El lenguaje claro pide **voz activa**, **frases cortas**, **palabras comunes** y el **dato importante primero**.

**Interpretación.** La versión original usa voz pasiva («fue realizada»), gerundios («siendo encontrado») y no dice qué falta. La versión clara dice quién hizo qué y qué documentos faltan.

**En este caso.** La mejor versión es la que nombra los dos documentos faltantes en una frase activa.

**Las trampas.** Las otras opciones mantienen la voz pasiva, se refugian en «la normatividad» o son amables pero vacías.''',
'M09q21': '''**La regla.** Una regla del lenguaje claro es **decirle al lector qué tiene que hacer, cuándo y dónde**. La respuesta de fondo debe ser útil para el ciudadano.

**Interpretación.** Explicar el problema sin decir cómo resolverlo obliga al ciudadano a volver a preguntar, lo que genera nuevas peticiones y demoras.

**En este caso.** Se agrega un párrafo: «Envíe el certificado antes del 30 de junio a la ventanilla de la regional, carrera…».

**Las trampas.** Transcribir normas, alargar la explicación o dar un teléfono no reemplazan la instrucción concreta.''',
'M09q22': '''**La regla.** La función 2 de la OPEC le asigna al auxiliar **participar en la obtención de la información** para informes. Los datos deben **verificarse con la fuente** y citarse.

**Interpretación.** Un informe con cifras de memoria puede llevar a decisiones equivocadas y afecta la credibilidad de la entidad. Inflar cifras sería falsear información.

**En este caso.** El auxiliar consulta el sistema de radicación con los filtros del mes y anota la fuente.

**Las trampas.** Dejar la aproximación, redondear hacia arriba o confirmar con la memoria de otro compañero.''',
'M09q23': '''**La regla.** En un informe consolidado, cada dato debe indicar **de dónde sale** (dependencia, sistema) y su **fecha de corte**, para que pueda verificarse.

**Interpretación.** Si alguien cuestiona una cifra, la fuente permite revisar el origen sin depender de la memoria del auxiliar.

**En este caso.** Se agrega, en cada tabla o cifra, la fuente y la fecha de corte.

**Las trampas.** Eliminar las cifras empobrece el informe. Firmar como responsable de todo no identifica el origen. Una nota genérica no permite verificar.''',
'M09q24': '''**La regla.** En un **Sistema de Gestión de Calidad**, los documentos y formatos están **controlados**: se usa siempre la **versión vigente** publicada (en la PGN, Resolución 329 de 2021). Las versiones antiguas son obsoletas.

**Interpretación.** El formato nuevo puede tener cambios en logos, datos de contacto, códigos o campos obligatorios. Usar uno viejo genera documentos que no cumplen el procedimiento.

**En este caso.** El auxiliar descarga la plantilla vigente del Sistema de Gestión.

**Las trampas.** «El contenido es lo que importa». El logo no define la vigencia. Mezclar formatos rompe el control documental.''',
'M09q25': '''**La regla.** En el oficio, el campo **«con copia a»** (o «copia:») indica quién más recibe la comunicación sin ser el destinatario principal (GTC 185 de 2009).

**Interpretación.** Así se informa a la personería sin cambiar a quién va dirigida la respuesta ni duplicar documentos.

**En este caso.** La personería figura en «con copia a».

**Las trampas.** Ponerla como destinataria principal confunde a quién se responde. Un oficio separado duplica el trabajo. La personería no firma un oficio de la PGN.''',
'M09q26': '''**La regla.** Antes de pasar a firma se revisan: **asunto**, **destinatario y dirección**, **anexos**, **ortografía, nombres y cifras**, y que la respuesta **conteste todo lo pedido**.

**Interpretación.** Un apellido mal escrito puede impedir que el oficio llegue a la persona correcta; una cifra que no coincide con el anexo resta credibilidad. Corregir después obliga a un nuevo oficio.

**En este caso.** Se corrigen los dos errores antes de la firma.

**Las trampas.** Firmar y aclarar después. Despreciar el nombre. Trasladar al jefe la revisión que le corresponde al auxiliar.''',
}
