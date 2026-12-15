# -*- coding: utf-8 -*-
"""Fase 2 · Núcleo del cargo (parte B): M08 copias e información, M09 documentos de oficina, M10 ofimática, M11 inventarios, M12 control de asuntos."""
from _h import MOD, MQ, L, C, T

# ---------------------------------------------------------------- M08
M08 = MOD('M08', '8', 'Expedir copias y proteger la información', 'Información pública, clasificada y reservada, costo de las copias y datos personales', '#D6E4FF', 'oficial', [9],
 'Función 9 (expedir copias) · Conocimientos: atención al usuario y gestión documental', 3,
 [L('M08l1', '¿Se puede entregar? La regla de las tres puertas', '''
Antes de expedir una copia, el auxiliar se hace tres preguntas:

1. **¿Quién la pide?** Un sujeto procesal, otra autoridad para sus funciones o cualquier persona.
2. **¿Qué tipo de información es?** (Ley 1712 de 2014)
   - **Pública:** se entrega (Ley 594, art. 27).
   - **Clasificada** (art. 18): su divulgación puede dañar derechos de **personas** (intimidad, vida, salud, seguridad, secretos comerciales). Ejemplo: la historia clínica o los datos de contacto privados de un tercero.
   - **Reservada** (art. 19): su divulgación puede dañar **intereses públicos** (defensa, seguridad, investigación de delitos, debido proceso). Ejemplo: un expediente disciplinario antes del pliego de cargos (Ley 1952, art. 115).
3. **¿Es todo o solo una parte?** Si solo una parte está protegida, se entrega una **versión pública** que reserva únicamente lo indispensable (Ley 1712, art. 21).

**La negativa** se hace por escrito, **motivada**, citando la norma que establece la reserva (Ley 1755, art. 25). La **carga de probar** que la información está protegida es de la entidad (Ley 1712, art. 28).

**Otra autoridad** que pide información reservada para cumplir sus funciones sí puede recibirla, y asume la reserva (Ley 1755, art. 27).
''', rec='Pública: se entrega. Clasificada: protege a personas. Reservada: protege intereses públicos. Parte protegida: versión pública.', trampa='«Como una parte es reservada, se niega todo» es falso: se entrega lo demás.', fuentes=['L1712', 'L1755', 'L594']),
  L('M08l2', 'El costo de las copias y los datos personales', '''
**Costo:** el acceso a la información pública es **gratuito**; solo se cobra el **costo de reproducción** (Ley 1712, arts. 3 y 26). El precio de las copias **no puede exceder el valor de la reproducción** y corre por cuenta del interesado (Ley 1755, art. 29). Cada entidad fija el valor por resolución; los documentos enviados por correo electrónico normalmente no tienen costo de reproducción.

**Plazo:** una petición de copias es petición de **documentos**: 10 días hábiles; si vence sin respuesta, ya no se pueden negar y se entregan en **3 días** (Ley 1755, art. 14).

**Datos personales** (Ley 1581 de 2012, régimen general de protección de datos):
- Los **datos sensibles** (salud, orientación sexual, origen étnico, afiliación política o religiosa, datos biométricos) exigen especial protección.
- El servidor solo usa los datos para la finalidad del trámite y **no los comparte** con terceros sin autorización legal.

**Situaciones típicas:**
- Un periodista pide la dirección de residencia de un quejoso: es **clasificada**; no se entrega.
- Un investigado (sujeto procesal) pide copia de su expediente: tiene derecho, asumiendo el costo de reproducción (Ley 1952, art. 17).
- Un ciudadano pide copia de un contrato de papelería de la PGN: es **pública**.
''', rec='Copias: solo el costo de reproducción (Ley 1755, art. 29). Datos sensibles: protección reforzada (Ley 1581).', trampa='Cobrar «por el trabajo de buscar el documento» no está permitido.', fuentes=['L1712', 'L1755'], v=True),
 ],
 T('Copias', T('!¿Qué información es?', 'Pública: se entrega', 'Clasificada: daño a personas (art. 18)', 'Reservada: daño a intereses públicos (art. 19)'),
   T('!Parte protegida', 'Versión pública (art. 21)'),
   T('Negativa', 'Escrita y motivada con la norma (Ley 1755, art. 25)', 'Carga de la prueba: la entidad'),
   T('Costo', 'Solo reproducción (Ley 1755, art. 29)', 'Plazo: 10 días')),
 [
 MQ('M08q01', 'Un ciudadano pide en la División Administrativa copia del contrato de suministro de papelería que firmó la PGN el año pasado. El contrato no contiene información de seguridad ni datos sensibles.', 'Lo que corresponde es',
   ('entregar la copia dentro de los 10 días, cobrando solo el costo de reproducción si aplica', 'Correcto. Información pública (Ley 594, art. 27); costo de reproducción (Ley 1755, art. 29); 10 días (art. 14).'),
   [('negarla, porque los contratos solo se entregan a los contratistas', 'Razón falsa: la información contractual es pública.'),
    ('exigirle que explique para qué necesita la copia', 'No se exige motivación para acceder a información pública.'),
    ('entregarla cobrando el valor de las horas que tome buscarla', 'Solo se cobra la reproducción.')],
   'Ley 594 de 2000, art. 27; Ley 1755 de 2015, arts. 14 y 29', lib='L1755', d=1, b=3, f='quesigue', r='Información pública: se entrega; solo costo de reproducción.'),
 MQ('M08q02', 'Un periodista pide a la Procuraduría Regional de Córdoba la dirección de residencia y el número de celular de la persona que presentó una queja contra un alcalde.', 'El auxiliar debe tener en cuenta que esos datos',
   ('son información clasificada que protege la intimidad y la seguridad del quejoso, por lo que no se entregan', 'Correcto. Ley 1712, art. 18.'),
   [('son públicos, porque la queja se presentó ante una entidad pública', 'Que la queja sea ante una entidad no hace públicos los datos privados.'),
    ('se pueden entregar si el periodista firma un compromiso de confidencialidad', 'Atajo sin autorización legal.'),
    ('se pueden entregar solo el número de celular, pero no la dirección', 'Ambos son datos protegidos.')],
   'Ley 1712 de 2014, art. 18', lib='L1712', d=2, b=3, f='quepasa', r='Datos de contacto privados de terceros: clasificados.'),
 MQ('M08q03', 'Una ciudadana pide copia de un informe de visita preventiva de la PGN a un hospital. El informe es público, salvo dos páginas con historias clínicas de pacientes.', 'Lo correcto es',
   ('entregar el informe en versión pública, reservando solo las páginas con historias clínicas y motivando esa reserva', 'Correcto. Ley 1712, art. 21 (divulgación parcial); art. 18 (clasificada).'),
   [('negar todo el informe, porque contiene información protegida', 'Atajo: se reserva solo lo indispensable.'),
    ('entregar todo el informe, porque la ciudadana tiene derecho a la información pública', 'Expone datos sensibles de terceros.'),
    ('entregar solo un resumen elaborado por el auxiliar', 'No reemplaza el documento.')],
   'Ley 1712 de 2014, arts. 18 y 21', lib='L1712', d=2, b=4, f='mejor', r='Parte protegida → versión pública.'),
 MQ('M08q04', 'La Fiscalía pide por oficio a una Procuraduría Provincial copia de un expediente disciplinario que está en etapa reservada, para una investigación penal por los mismos hechos.', 'Frente a esta solicitud, la reserva',
   ('no es oponible a la autoridad que pide la información para cumplir sus funciones, que asume la reserva', 'Correcto. Ley 1755, art. 27.'),
   [('impide entregar cualquier documento hasta que termine el proceso disciplinario', 'La reserva no aplica frente a autoridades en ejercicio de funciones.'),
    ('obliga a que la Fiscalía pida autorización al investigado', 'Requisito inventado.'),
    ('solo permite entregar copias si las autoriza el Procurador General', 'Requisito inventado.')],
   'Ley 1755 de 2015, art. 27', lib='L1755', d=3, b=4, f='quepasa', r='Reserva no se opone a otra autoridad en ejercicio de sus funciones; ella la asume.'),
 MQ('M08q05', 'El investigado en un proceso de la Procuraduría Regional de Boyacá pide copia de su expediente. El auxiliar no sabe si cobrarle.', 'Lo correcto es',
   ('expedirle las copias cobrando solo el costo de reproducción, porque la actuación disciplinaria es gratuita salvo las copias', 'Correcto. Ley 1952, art. 17; Ley 1755, art. 29.'),
   [('expedirlas gratis siempre, porque el investigado es sujeto procesal', 'La ley permite cobrar el costo de las copias.'),
    ('negarlas, porque el expediente es reservado', 'El investigado es sujeto procesal; la reserva no se le opone.'),
    ('cobrar un valor fijo por página que incluya el trabajo del auxiliar', 'Solo la reproducción.')],
   'Ley 1952 de 2019, art. 17; Ley 1755 de 2015, art. 29', lib='L1952', d=2, b=3, f='quepasa', r='Sujeto procesal: copias con costo de reproducción.'),
 MQ('M08q06', 'En la Oficina de Prensa se niega a un ciudadano copia de un documento reservado. El auxiliar redacta la respuesta.', 'Para que la negativa sea válida, la respuesta debe',
   ('estar motivada e indicar las normas legales que establecen la reserva', 'Correcto. Ley 1755, art. 25.'),
   [('limitarse a decir que el documento es reservado', 'Falta la motivación.'),
    ('remitir al ciudadano a un juez para que solicite la información', 'No se reemplaza la motivación.'),
    ('dar la respuesta de forma verbal para no dejar constancia', 'Debe ser escrita y motivada.')],
   'Ley 1755 de 2015, art. 25', lib='L1755', d=2, b=2, f='quesigue', r='Negativa por reserva: escrita, motivada y con la norma.'),
 MQ('M08q07', 'Una petición de copias radicada en la División Gestión Humana no se respondió dentro de los 10 días hábiles. El peticionario reclama.', 'La consecuencia es que la entidad',
   ('ya no puede negar la entrega y debe expedir las copias dentro de los 3 días siguientes', 'Correcto. Ley 1755, art. 14, num. 1.'),
   [('puede responder en cualquier momento, porque el término es solo orientador', 'Contradice la norma.'),
    ('debe pagarle una multa al peticionario por cada día de retraso', 'Consecuencia inventada.'),
    ('entiende negada la petición por silencio administrativo', 'Aquí la ley prevé un efecto positivo.')],
   'Ley 1755 de 2015, art. 14, num. 1', lib='L1755', d=2, b=2, f='quepasa', r='Copias no respondidas en 10 días: se entregan en 3, sin poder negarlas.'),
 MQ('M08q08', 'Un compañero de la División Gestión Humana comparte por WhatsApp, con un grupo de amigos, la lista de servidores con incapacidades médicas «para que sepan quién está enfermo».', 'Esta conducta',
   ('vulnera la protección de datos sensibles de salud y el deber de custodiar la información', 'Correcto. Datos sensibles (Ley 1581 de 2012) y deber del art. 38, num. 6, de la Ley 1952.'),
   [('es aceptable si los amigos también son servidores de la PGN', 'La finalidad no es la del trámite.'),
    ('es aceptable porque no incluye el diagnóstico', 'La condición de incapacidad es dato de salud.'),
    ('solo sería falta si alguien presenta una queja', 'La falta no depende de queja.')],
   'Ley 1581 de 2012; Ley 1952 de 2019, art. 38, num. 6', lib='L1952', d=1, b=3, f='quepasa', r='Datos de salud: sensibles; solo para la finalidad del trámite.'),
 ],
 [C('Información clasificada (Ley 1712, art. 18).', 'Su divulgación puede dañar derechos de personas: intimidad, vida, salud, seguridad.'),
  C('Información reservada (art. 19).', 'Su divulgación puede dañar intereses públicos.'),
  C('Documento con una parte protegida.', 'Versión pública que reserva solo lo indispensable (art. 21).'),
  C('Valor de las copias.', 'No puede exceder el costo de reproducción (Ley 1755, art. 29).'),
  C('Negativa por reserva.', 'Escrita, motivada y con la norma (Ley 1755, art. 25).'),
  C('Otra autoridad pide información reservada para sus funciones.', 'Se le entrega; asume la reserva (art. 27).'),
  C('Copias no respondidas en 10 días.', 'Ya no se niegan; se entregan en 3 días.'),
 ])

# ---------------------------------------------------------------- M09
M09 = MOD('M09', '9', 'Elaboración de documentos de oficina', 'Oficio, memorando, circular, acta, orden de pedido, cuenta e informe; lenguaje claro', '#FFE0EC', 'oficial', [1, 2],
 'Conocimiento esencial específico: elaboración de documentos de oficina · Funciones 1 y 2', 3,
 [L('M09l1', 'Cada documento para lo suyo', '''
La **GTC 185 de 2009** del ICONTEC orienta la presentación de los documentos organizacionales; en la PGN mandan las **plantillas de su Sistema de Gestión**.

| Documento | Para qué | Partes que no pueden faltar |
|---|---|---|
| **Oficio o carta** | Comunicación **externa** (a ciudadanos, otras entidades) | Radicado o código, lugar y fecha, destinatario (nombre, cargo, entidad, dirección), **asunto**, saludo, texto, despedida, firma (nombre y cargo), anexos, copia, quien elaboró |
| **Memorando** | Comunicación **interna** entre dependencias o servidores | **PARA**, **DE**, **ASUNTO**, fecha, texto, firma |
| **Circular** | Información o instrucción **general** para un grupo de destinatarios | Número, fecha, destinatarios, asunto, texto, firma |
| **Acta** | Registro de lo **tratado y decidido** en una reunión | Lugar, fecha y hora, asistentes, orden del día, desarrollo, **compromisos con responsable y fecha**, firmas |
| **Informe** | Presentar resultados o datos de una gestión | Objetivo, desarrollo o hallazgos, conclusiones, anexos |
| **Orden de pedido** | Solicitar elementos al almacén | Dependencia, elementos, cantidades, justificación, firma de quien autoriza |
| **Orden de trabajo** | Solicitar un servicio (mantenimiento, reparación) | Descripción del trabajo, lugar, responsable, fecha |
| **Cuenta de cobro** | Que un contratista persona natural cobre lo pactado | Datos del contrato, período, valor, soportes del cumplimiento |

**Elegir mal el tipo de documento** es una trampa frecuente: una instrucción general para todas las regionales es **circular**, no memorando individual; la respuesta a un ciudadano es **oficio**, no memorando.
''', rec='Externo: oficio. Interno: memorando. A muchos: circular. Reunión: acta con compromisos. Almacén: orden de pedido.', trampa='Un acta sin compromisos, responsables y fechas no sirve para hacer seguimiento.', fuentes=['GTC185'], tipo='mixto'),
  L('M09l2', 'Escribir claro y revisar antes de firmar', '''
**Lenguaje claro** (programa del Gobierno nacional y buena práctica en las entidades):
1. **Primero lo importante:** la respuesta o la decisión en el primer párrafo.
2. **Frases cortas**, una idea por párrafo, en voz activa.
3. **Palabras comunes**; si usa un término técnico, explíquelo.
4. **Dígale al lector qué tiene que hacer**, cuándo y dónde.
5. Cite la norma cuando sea necesaria, sin transcribirla completa.

**Antes de pasar a firma, revise:**
- que el **asunto** diga de qué se trata en pocas palabras;
- que el **destinatario** y la dirección sean correctos (una respuesta mal dirigida no está notificada);
- que se anuncien y adjunten **todos los anexos**;
- **ortografía**, nombres y cifras;
- que la respuesta **conteste todo lo pedido** (de fondo y congruente).

**Obtener información para informes (función 2):** pedir los datos por escrito, con plazo y formato definidos; verificar las cifras con la fuente; citar de dónde sale cada dato.
''', rec='Lo importante primero, frases cortas, palabras comunes, qué debe hacer el lector. Revisar asunto, destinatario, anexos y que responda todo.', trampa='Un oficio impecable que no responde lo que se preguntó no es una respuesta de fondo.', fuentes=['L1755'], tipo='inferido'),
 ],
 T('Documentos', T('!Externo', 'Oficio o carta'), T('!Interno', 'Memorando: PARA, DE, ASUNTO'), T('!A un grupo', 'Circular'), T('Reunión', 'Acta: asistentes, orden del día, compromisos'),
   T('Administración', 'Orden de pedido (almacén)', 'Orden de trabajo (servicio)', 'Cuenta de cobro (contratista)'),
   T('Lenguaje claro', 'Lo importante primero', 'Frases cortas', 'Qué debe hacer el lector')),
 [
 MQ('M09q01', 'El secretario general necesita informar a todas las procuradurías regionales que el horario de atención cambiará durante la Semana Santa. Le pide al auxiliar elaborar el documento.', 'El documento más adecuado es',
   ('una circular dirigida a todas las procuradurías regionales', 'Correcto. La circular comunica información o instrucciones generales a un grupo de destinatarios.'),
   [('un memorando individual para cada procurador regional', 'Funciona, pero multiplica documentos para un mismo mensaje general.'),
    ('un acta, porque deja constancia de la decisión del secretario', 'El acta registra una reunión.'),
    ('un oficio externo publicado en la página web', 'El oficio es para destinatarios externos.')],
   'GTC 185 de 2009 (documentación organizacional)', lib='GTC185', d=1, b=2, f='mejor', r='Mensaje general a un grupo: circular.'),
 MQ('M09q02', 'La auxiliar de la Procuraduría Provincial de Cali debe informar a la División Administrativa que el aire acondicionado de la sala de audiencias está dañado y pedir su reparación.', 'El documento que corresponde elaborar es',
   ('una orden de trabajo o solicitud de servicio con la descripción del daño y el lugar', 'Correcto. La orden de trabajo pide un servicio de mantenimiento o reparación (función 1).'),
   [('una orden de pedido al almacén para que entregue un aire acondicionado nuevo', 'Pide un bien, no la reparación.'),
    ('una circular a todos los servidores avisando del daño', 'No es el canal para pedir el servicio.'),
    ('un acta de reunión con el procurador provincial', 'No corresponde.')],
   'Funciones 1 y 8 de la OPEC', lib='', d=1, b=2, f='mejor', r='Servicio o reparación: orden de trabajo. Elementos: orden de pedido.', v=True),
 MQ('M09q03', 'Termina en la Secretaría General una reunión en la que se acordaron tres tareas para mejorar la atención en la ventanilla. El jefe le pide al auxiliar el acta.', 'Para que el acta sirva para hacer seguimiento, debe incluir',
   ('los compromisos con su responsable y su fecha de cumplimiento', 'Correcto. Sin responsable y fecha no hay seguimiento.'),
   [('la transcripción literal de todo lo que dijo cada asistente', 'No es necesario y dificulta el uso.'),
    ('solo la lista de asistentes y la hora de inicio', 'Faltan las decisiones.'),
    ('la opinión del auxiliar sobre cada intervención', 'El acta es objetiva.')],
   'GTC 185 de 2009', lib='GTC185', d=1, b=2, f='mejor', r='Acta útil: compromisos + responsable + fecha.'),
 MQ('M09q04', 'Un ciudadano preguntó por escrito tres cosas a la Procuraduría Regional de Santander. El auxiliar redactó un oficio muy completo que responde dos de ellas y anexa un folleto.', 'Antes de pasar el oficio a firma, el auxiliar debe',
   ('completar la respuesta a la tercera pregunta, porque la respuesta debe ser de fondo y congruente con todo lo pedido', 'Correcto. Ley 1755: respuesta de fondo, clara, precisa y congruente.'),
   [('enviarlo así, porque el folleto anexo explica lo que falta', 'Remitir a un folleto no garantiza respuesta a lo pedido.'),
    ('enviarlo y esperar a que el ciudadano vuelva a preguntar lo que falta', 'Respuesta incompleta.'),
    ('quitar la tercera pregunta de la referencia del oficio', 'Altera lo pedido.')],
   'Ley 1755 de 2015 (respuesta de fondo)', lib='L1755', d=2, b=4, f='mejor', r='Responder todo lo pedido.'),
 MQ('M09q05', 'La Oficina de Prensa debe responder una petición de un campesino que preguntó cómo presentar una queja. El borrador que recibió el auxiliar empieza con tres párrafos de citas de artículos y la respuesta aparece en el quinto.', 'Para aplicar lenguaje claro, el auxiliar debe',
   ('poner la respuesta al inicio, con frases cortas, y explicar qué debe hacer el ciudadano', 'Correcto. Lo importante primero, y qué hacer, cuándo y dónde.'),
   [('agregar más citas legales para que la respuesta tenga mayor sustento', 'Aumenta la dificultad para el lector.'),
    ('dejarlo igual, porque los oficios de una entidad deben ser formales', 'Formal no es incomprensible.'),
    ('resumir todo en una sola frase sin explicar los pasos', 'Claridad sin la información necesaria.')],
   'Buenas prácticas de lenguaje claro', lib='', d=1, b=3, f='mejor', r='Lenguaje claro: lo importante primero y qué debe hacer el lector.', v=True),
 MQ('M09q06', 'La División Financiera le pide al auxiliar consolidar un informe con los datos de gastos de papelería de cinco dependencias. Dos dependencias envían cifras en formatos distintos y una no ha respondido.', 'La forma más adecuada de obtener la información es',
   ('solicitarla por escrito con un formato y un plazo definidos, verificar las cifras y hacer seguimiento a quien no ha respondido', 'Correcto. Función 2: obtener la información conforme a las directrices, con trazabilidad.'),
   [('completar con cifras estimadas las de la dependencia que no respondió', 'Inventa datos.'),
    ('entregar el informe solo con las dependencias que respondieron, sin decir nada', 'Oculta la falta de información.'),
    ('pedir los datos por teléfono y no dejar registro', 'Sin trazabilidad.')],
   'Función 2 de la OPEC', lib='', d=2, b=4, f='mejor', r='Datos para informes: pedir por escrito, con formato y plazo; verificar; hacer seguimiento.', v=True),
 MQ('M09q07', 'La auxiliar de la División Gestión Humana debe comunicarle al jefe de la División Financiera, en la misma PGN, la lista de servidores que salen a vacaciones.', 'El documento indicado es',
   ('un memorando, porque se trata de una comunicación interna entre dependencias', 'Correcto. Memorando: comunicación interna con PARA, DE y ASUNTO.'),
   [('un oficio externo con radicado de salida', 'Es interna.'),
    ('una circular a todos los servidores de la PGN', 'El destinatario es uno.'),
    ('una resolución de vacaciones firmada por la auxiliar', 'No le corresponde expedir actos administrativos.')],
   'GTC 185 de 2009', lib='GTC185', d=1, b=1, f='mejor', r='Interno: memorando.'),
 MQ('M09q08', 'Un oficio de respuesta de la Procuraduría Provincial de Ibagué anuncia «anexo: copia del auto de archivo (3 folios)», pero el auxiliar nota que el sobre solo lleva el oficio.', 'Lo correcto es',
   ('incluir los anexos anunciados antes de enviar el oficio', 'Correcto. Se revisa que se adjunten todos los anexos anunciados.'),
   [('enviarlo así y mandar los anexos cuando el ciudadano los reclame', 'Respuesta incompleta.'),
    ('borrar la línea de anexos para que coincida con el contenido del sobre', 'Altera el documento firmado.'),
    ('enviar los anexos por correo personal sin dejar registro', 'Sin trazabilidad.')],
   'GTC 185 de 2009; control de calidad del documento', lib='GTC185', d=1, b=2, f='quesigue', r='Anexos anunciados = anexos enviados.'),
 MQ('M09q09', 'Un contratista persona natural de la Oficina de Prensa debe cobrar el servicio prestado en el mes. Le pregunta al auxiliar qué documento presenta.', 'Lo usual es que presente',
   ('una cuenta de cobro con los datos del contrato, el período, el valor y los soportes de cumplimiento', 'Correcto. La función 1 incluye elaborar y tramitar cuentas siguiendo el procedimiento.'),
   [('un memorando dirigido al ordenador del gasto', 'El memorando es interno entre servidores.'),
    ('un acta de reunión con el supervisor', 'No es el documento de cobro.'),
    ('una petición de información de 10 días', 'No es una petición.')],
   'Función 1 de la OPEC; procedimientos de pago', lib='', d=1, b=2, f='quien', r='Contratista persona natural: cuenta de cobro con soportes.', v=True),
 MQ('M09q10', 'Al revisar un oficio de respuesta, el auxiliar de la Procuraduría Regional de Sucre nota que la dirección del destinatario corresponde a otro peticionario con el mismo apellido.', 'El auxiliar debe',
   ('corregir la dirección antes de enviar, porque una respuesta mal dirigida no llega al peticionario', 'Correcto. La respuesta debe ser notificada al peticionario.'),
   [('enviarlo así, porque el apellido coincide y alguien lo entregará', 'No garantiza la notificación y expone datos.'),
    ('enviar el oficio a ambas direcciones', 'Expone la respuesta a un tercero.'),
    ('archivar el oficio y no enviarlo', 'Deja sin respuesta.')],
   'Ley 1755 de 2015 (respuesta notificada)', lib='L1755', d=1, b=3, f='quesigue', r='Revisar destinatario y dirección antes de enviar.'),
 ],
 [C('Comunicación externa.', 'Oficio o carta.'),
  C('Comunicación interna.', 'Memorando: PARA, DE, ASUNTO.'),
  C('Instrucción para muchas dependencias.', 'Circular.'),
  C('Acta útil.', 'Asistentes, orden del día, desarrollo, compromisos con responsable y fecha, firmas.'),
  C('Pedir elementos al almacén.', 'Orden de pedido.'),
  C('Pedir una reparación.', 'Orden de trabajo.'),
  C('Lenguaje claro: primera regla.', 'Lo importante primero.'),
  C('Antes de firmar.', 'Asunto, destinatario, anexos, ortografía y que responda todo.'),
 ])

# ---------------------------------------------------------------- M10
M10 = MOD('M10', '10', 'Herramientas ofimáticas', 'Word, Excel, correo y seguridad de la información en situaciones de oficina', '#E2F0CB', 'oficial', [1, 2, 7],
 'Conocimiento esencial específico: herramientas ofimáticas', 3,
 [L('M10l1', 'Word para documentos que se repiten', '''
| Necesidad | Herramienta | Dónde |
|---|---|---|
| Que el índice se actualice solo | Aplicar **estilos de título** (Título 1, 2…) y luego **Tabla de contenido** | Referencias → Tabla de contenido |
| Enviar la misma carta a 200 personas con sus datos | **Combinar correspondencia** con una lista de Excel | Correspondencia |
| Ver qué cambió un revisor | **Control de cambios** y comentarios | Revisar |
| Una página horizontal dentro de un documento vertical | **Salto de sección** (página siguiente) y cambiar la orientación solo en esa sección | Disposición → Saltos |
| Número de página y logo en todas las hojas | **Encabezado y pie de página** | Insertar |
| Que el texto no se deforme al enviarlo | **Guardar como PDF** | Archivo → Exportar |
| Que la lista numerada continúe o reinicie | Clic derecho en el número → **Continuar numeración** o **Reiniciar en 1** | — |

**Atajos útiles:** Ctrl+C copiar, Ctrl+V pegar, Ctrl+Z deshacer, Ctrl+F buscar, Ctrl+H reemplazar, Ctrl+P imprimir.
''', rec='Índice automático: estilos + tabla de contenido. Cartas masivas: combinar correspondencia. Una hoja horizontal: salto de sección.', trampa='Un salto de página no permite cambiar la orientación de una sola hoja; se necesita salto de sección.', fuentes=[], tipo='inferido'),
  L('M10l2', 'Excel para controlar y contar', '''
| Necesidad | Fórmula o herramienta | Ejemplo |
|---|---|---|
| Sumar una columna | `=SUMA(B2:B50)` | Total de folios |
| Contar cuántas cumplen una condición | `=CONTAR.SI(D2:D50;"Vencida")` | Peticiones vencidas |
| Sumar las que cumplen una condición | `=SUMAR.SI(C2:C50;"Papelería";E2:E50)` | Gasto en papelería |
| Decidir según una condición | `=SI(F2<HOY();"Vencida";"En término")` | Estado de cada petición |
| Traer un dato de otra tabla | `=BUSCARV(A2;Inventario!A:D;3;FALSO)` | Responsable de un bien por su placa |
| Días hábiles entre dos fechas | `=DIAS.LAB(B2;C2;Festivos)` | Control de términos |
| Fecha de vencimiento en días hábiles | `=DIA.LAB(B2;15;Festivos)` | Vencimiento de una petición general |
| Fijar una celda al copiar la fórmula | Referencia absoluta **$A$1** (tecla F4) | Valor del IVA en una celda |
| Resaltar automáticamente lo vencido | **Formato condicional** | Celdas en rojo |
| Evitar que escriban cualquier cosa | **Validación de datos** (lista desplegable) | Estado: Recibida / En trámite / Respondida |
| Resumir miles de filas por categoría | **Tabla dinámica** | Peticiones por dependencia y mes |
| Ver los títulos al bajar | **Inmovilizar paneles** | Encabezado fijo |

**Regla de oro:** en BUSCARV, el último argumento **FALSO** busca la coincidencia **exacta** (lo que se necesita con placas, cédulas y radicados).
''', rec='CONTAR.SI cuenta; SUMAR.SI suma con condición; BUSCARV con FALSO = exacta; $A$1 fija; DIA.LAB para términos.', trampa='Copiar una fórmula sin $ hace que la referencia se corra y dé resultados errados.', fuentes=[], tipo='inferido'),
  L('M10l3', 'Correo y seguridad de la información', '''
| Situación | Qué hacer |
|---|---|
| Enviar a muchos ciudadanos sin que vean los correos de los demás | **CCO** (copia oculta) |
| Que el jefe vea el mensaje sin ser el destinatario principal | **CC** |
| Llega un correo que pide la contraseña «para actualizar el buzón» | Es **phishing**: no se abre el enlace, no se da la contraseña y se reporta a soporte |
| Un compañero pide prestado el usuario «solo un momento» | Las credenciales son **personales e intransferibles** |
| Se va a almorzar | **Bloquear** el equipo (Windows + L) |
| Archivo con datos personales para enviar | Enviar solo lo necesario, al destinatario correcto y por el canal institucional |

**Nube y carpetas compartidas:** los documentos de trabajo se guardan en los repositorios institucionales, no en memorias USB personales ni en correos personales.
''', rec='CCO oculta destinatarios. Contraseña: nunca se comparte. Equipo: Windows + L al levantarse.', trampa='Responder un correo sospechoso «para preguntar si es real» confirma al atacante que la cuenta existe.', fuentes=[], tipo='inferido'),
 ],
 T('Ofimática', T('!Word', 'Estilos → tabla de contenido', 'Combinar correspondencia', 'Control de cambios', 'Salto de sección'),
   T('!Excel', 'SUMA · CONTAR.SI · SUMAR.SI', 'SI · BUSCARV (FALSO)', 'DIAS.LAB · DIA.LAB', '$A$1 con F4', 'Formato condicional · Validación · Tabla dinámica'),
   T('Correo', 'CC visible · CCO oculto', 'Phishing: no dar contraseñas')),
 [
 MQ('M10q01', 'El auxiliar de la Procuraduría Regional de Atlántico lleva en Excel el control de 300 peticiones, con una columna «Estado» que dice «Vencida» o «En término». El jefe le pide saber rápidamente cuántas están vencidas.', 'La fórmula más adecuada es',
   ('=CONTAR.SI(rango del estado;"Vencida")', 'Correcto. CONTAR.SI cuenta las celdas que cumplen una condición.'),
   [('=SUMA(rango del estado)', 'SUMA opera sobre números, no cuenta textos.'),
    ('=PROMEDIO(rango del estado)', 'No aplica a textos.'),
    ('=CONTAR(rango del estado)', 'CONTAR solo cuenta celdas con números.')],
   'Microsoft Excel (funciones)', lib='', d=1, b=3, f='calculo', r='Contar con condición: CONTAR.SI.', v=True),
 MQ('M10q02', 'La auxiliar de la División Administrativa tiene en una hoja «Inventario» la placa, el bien, el responsable y la ubicación. En otra hoja tiene solo las placas que debe verificar y quiere traer el responsable de cada una.', 'Para traer el dato exacto, la función recomendada es',
   ('BUSCARV con el último argumento en FALSO', 'Correcto. FALSO busca la coincidencia exacta de la placa.'),
   [('BUSCARV con el último argumento en VERDADERO', 'Busca coincidencias aproximadas y puede traer otro responsable.'),
    ('SUMAR.SI sobre la columna de responsables', 'Suma números; no trae textos.'),
    ('CONCATENAR entre las dos hojas', 'Une textos; no busca.')],
   'Microsoft Excel (funciones)', lib='', d=2, b=3, f='calculo', r='BUSCARV exacto: último argumento FALSO.', v=True),
 MQ('M10q03', 'En la Secretaría General, el auxiliar elabora un informe de 40 páginas con muchos títulos. El jefe quiere un índice que se actualice solo cuando se agreguen secciones.', 'Lo que debe hacer es',
   ('aplicar estilos de título a los encabezados e insertar una tabla de contenido automática', 'Correcto. La tabla de contenido se construye a partir de los estilos de título.'),
   [('escribir el índice a mano y actualizarlo cada vez que cambie el documento', 'No se actualiza solo.'),
    ('poner en negrita los títulos para que Word los reconozca', 'La negrita no es un estilo de título.'),
    ('insertar un comentario al inicio de cada sección', 'Los comentarios no generan índice.')],
   'Microsoft Word', lib='', d=1, b=3, f='mejor', r='Índice automático: estilos de título + tabla de contenido.', v=True),
 MQ('M10q04', 'La Oficina de Prensa debe enviar la misma invitación a 250 periodistas, cada una con el nombre y el medio del destinatario, que están en una hoja de Excel.', 'La herramienta adecuada es',
   ('la combinación de correspondencia de Word con la lista de Excel', 'Correcto. Genera una carta personalizada por cada fila.'),
   [('copiar y pegar 250 veces la carta cambiando el nombre a mano', 'Lento y propenso a errores.'),
    ('el control de cambios de Word', 'Sirve para revisar ediciones.'),
    ('una tabla dinámica de Excel', 'Resume datos; no genera cartas.')],
   'Microsoft Word', lib='', d=1, b=2, f='mejor', r='Cartas masivas personalizadas: combinar correspondencia.', v=True),
 MQ('M10q05', 'El auxiliar de la Procuraduría Provincial de Tunja envía un correo informativo a 80 ciudadanos que presentaron peticiones similares.', 'Para no exponer los correos de unos ciudadanos a los otros, debe poner las direcciones en',
   ('el campo CCO', 'Correcto. La copia oculta impide que los destinatarios vean las demás direcciones.'),
   [('el campo Para, separadas por punto y coma', 'Todos ven todas las direcciones.'),
    ('el campo CC', 'La copia visible también expone las direcciones.'),
    ('el asunto del correo', 'No es un campo de destinatarios.')],
   'Seguridad de la información; Ley 1581 de 2012', lib='', d=1, b=3, f='mejor', r='Correo masivo a ciudadanos: CCO.', v=True),
 MQ('M10q06', 'Llega al correo institucional del auxiliar de la División Financiera un mensaje con el logo de la PGN que dice que su buzón será cerrado si no ingresa su contraseña en un enlace en las próximas dos horas.', 'Lo correcto es',
   ('no abrir el enlace ni dar la contraseña y reportar el correo a la mesa de ayuda o al área de seguridad', 'Correcto. Es un intento de phishing.'),
   [('ingresar la contraseña rápido para evitar que cierren el buzón', 'Entrega las credenciales.'),
    ('responder el correo preguntando si es real', 'Confirma al atacante que la cuenta existe.'),
    ('reenviarlo a todos los compañeros para advertirles', 'Propaga el riesgo; se reporta al área competente.')],
   'Política de seguridad de la información', lib='', d=1, b=3, f='mejor', r='Phishing: no abrir, no dar datos, reportar.', v=True),
 MQ('M10q07', 'En una hoja de Excel, el auxiliar escribió en C2 la fórmula =B2*E1, donde E1 tiene el valor unitario de las resmas. Al copiar la fórmula hacia abajo, los resultados salen en cero.', 'El problema se corrige',
   ('fijando la celda del valor unitario con referencia absoluta, $E$1', 'Correcto. Sin $, la referencia se desplaza a E2, E3… que están vacías.'),
   [('cambiando la fórmula por =SUMA(B2:E1)', 'Cambia el cálculo.'),
    ('copiando la fórmula con Ctrl+X en lugar de Ctrl+C', 'Mover no corrige la referencia.'),
    ('aplicando formato de moneda a la columna C', 'El formato no cambia el valor.')],
   'Microsoft Excel (referencias)', lib='', d=2, b=4, f='calculo', r='Referencia fija al copiar: $E$1 (F4).', v=True),
 MQ('M10q08', 'El jefe de la Procuraduría Regional de Santander quiere un resumen del número de peticiones por dependencia y por mes, a partir de una base de 4.000 filas.', 'La herramienta más eficiente es',
   ('una tabla dinámica', 'Correcto. Resume y agrupa grandes volúmenes por categorías.'),
   [('filtrar mes por mes y contar a mano', 'Lento y propenso a errores.'),
    ('un gráfico de torta de toda la base', 'No resume por dos variables de forma legible.'),
    ('la combinación de correspondencia', 'No resume datos.')],
   'Microsoft Excel', lib='', d=1, b=2, f='mejor', r='Resumir por categorías: tabla dinámica.', v=True),
 MQ('M10q09', 'El auxiliar de la Delegada de Instrucción quiere que en su hoja de control de términos las peticiones vencidas aparezcan en rojo sin tener que pintarlas a mano.', 'Debe usar',
   ('formato condicional con una regla basada en la fecha de vencimiento', 'Correcto. Aplica el color automáticamente según la condición.'),
   [('validación de datos con lista desplegable', 'Controla lo que se escribe; no colorea según la fecha.'),
    ('inmovilizar paneles', 'Fija filas y columnas visibles.'),
    ('proteger la hoja', 'Impide modificaciones.')],
   'Microsoft Excel', lib='', d=1, b=2, f='mejor', r='Colorear según condición: formato condicional.', v=True),
 MQ('M10q10', 'En la División Gestión Humana, un compañero le pide al auxiliar su usuario y contraseña del sistema de nómina para «adelantar unas consultas» mientras le asignan el suyo.', 'Lo correcto es',
   ('no compartir sus credenciales y orientar al compañero para que solicite su propio acceso', 'Correcto. Las credenciales son personales; quien las presta responde por lo que se haga con ellas.'),
   [('prestarlas, porque el compañero también es servidor de la PGN', 'Viola la seguridad de la información y la trazabilidad.'),
    ('prestarlas y cambiar la contraseña al día siguiente', 'Durante ese tiempo no hay trazabilidad.'),
    ('hacer él mismo las consultas con su usuario y enviarle los datos sin preguntar para qué son', 'Entrega información sin verificar la finalidad.')],
   'Política de seguridad de la información; Ley 1952, art. 38, num. 5', lib='L1952', d=1, b=3, f='mejor', r='Usuario y contraseña: personales e intransferibles.'),
 MQ('M10q11', 'La auxiliar debe calcular en Excel la fecha de vencimiento de peticiones generales (15 días hábiles) a partir de la fecha de radicación en B2, con una lista de festivos llamada Festivos.', 'La fórmula adecuada es',
   ('=DIA.LAB(B2;15;Festivos)', 'Correcto. DIA.LAB suma días hábiles excluyendo fines de semana y festivos.'),
   [('=B2+15', 'Suma días calendario.'),
    ('=DIAS.LAB(B2;15;Festivos)', 'DIAS.LAB cuenta los días entre dos fechas; no calcula una fecha final.'),
    ('=HOY()+15', 'Parte de la fecha actual, no de la radicación.')],
   'Microsoft Excel (funciones de fecha)', lib='', d=3, b=3, f='calculo', r='Fecha final en días hábiles: DIA.LAB. Días entre fechas: DIAS.LAB.', v=True),
 MQ('M10q12', 'En un informe en Word, toda la información va en hojas verticales, pero una tabla muy ancha debe ir en una sola hoja horizontal.', 'Para lograrlo, el auxiliar debe',
   ('insertar saltos de sección antes y después de la tabla y cambiar la orientación solo en esa sección', 'Correcto. La orientación se aplica por sección.'),
   [('insertar un salto de página y girar la hoja', 'El salto de página no permite orientación distinta.'),
    ('cambiar la orientación de todo el documento', 'Afecta todas las hojas.'),
    ('reducir la letra de la tabla a 6 puntos', 'Ilegible y no resuelve la orientación.')],
   'Microsoft Word', lib='', d=2, b=3, f='mejor', r='Una hoja horizontal: saltos de sección.', v=True),
 ],
 [C('Contar celdas que cumplen una condición.', '=CONTAR.SI(rango;criterio).'),
  C('Sumar con condición.', '=SUMAR.SI(rango;criterio;rango_suma).'),
  C('Traer un dato exacto de otra tabla.', '=BUSCARV(valor;tabla;columna;FALSO).'),
  C('Fecha de vencimiento a 15 días hábiles.', '=DIA.LAB(fecha;15;festivos).'),
  C('Fijar una celda al copiar fórmula.', '$A$1 (tecla F4).'),
  C('Índice automático en Word.', 'Estilos de título + tabla de contenido.'),
  C('Cartas masivas con datos de Excel.', 'Combinar correspondencia.'),
  C('Correo a muchos ciudadanos.', 'CCO para no exponer direcciones.'),
  C('Correo que pide su contraseña.', 'Phishing: no abrir, no dar datos, reportar.'),
 ])

# ---------------------------------------------------------------- M11
M11 = MOD('M11', '11', 'Manejo de inventarios y almacén', 'Bienes de consumo y devolutivos, pedidos, salidas, kardex, toma física, faltantes y responsabilidad', '#F6E2C9', 'oficial', [8, 6],
 'Conocimiento esencial específico: manejo de inventarios · Función 8 · Competencia: gestión de recursos', 3,
 [L('M11l1', 'El ciclo del bien en la dependencia', '''
Procedimiento general de las entidades públicas (cada entidad lo detalla en su manual; en la PGN, el de la División Administrativa):

| Paso | Qué pasa | Soporte |
|---|---|---|
| **Ingreso al almacén** | El bien comprado se recibe y se verifica contra la factura y el contrato | Acta de recibo y **comprobante de entrada** |
| **Pedido** | La dependencia solicita lo que necesita | **Orden de pedido** firmada por quien autoriza |
| **Salida** | El almacén entrega según **existencias** y el pedido | **Comprobante de salida** con firma de recibido |
| **Asignación** | El bien devolutivo queda a cargo de un servidor | **Inventario individual** del responsable |
| **Traslado** | Un bien pasa de un servidor o dependencia a otro | Formato de traslado; se actualizan ambos inventarios |
| **Reintegro** | El bien que ya no se usa vuelve al almacén | Comprobante de reintegro |
| **Baja** | El bien inservible u obsoleto sale del inventario | Concepto técnico y **acto administrativo** de baja |

**Dos tipos de bienes:**
- **De consumo:** se gastan con el uso (papel, tóner, carpetas). Se controlan por **cantidades** en el kardex.
- **Devolutivos:** duran y se devuelven (computadores, sillas, impresoras). Tienen **placa** y un **responsable**.

**Kardex:** registro de entradas, salidas y saldo de cada elemento. El saldo físico debe coincidir con el kardex y con contabilidad.
''', rec='Ingreso (comprobante de entrada) → pedido → salida (comprobante, firma) → inventario individual → traslado/reintegro → baja (acto).', trampa='No se entrega lo que no hay en existencias ni lo que no tiene pedido autorizado.', fuentes=['L1952'], tipo='inferido', v=True),
  L('M11l2', 'Toma física, diferencias y responsabilidad', '''
**Toma física (verificar inventarios, función 8):** contar y revisar uno a uno los bienes de la dependencia y comparar con el inventario registrado.

| Hallazgo | Qué hacer |
|---|---|
| **Faltante** (está en el inventario y no aparece) | Informar **por escrito** al jefe y al almacén de inmediato; no reponerlo por cuenta propia ni «ajustar» el registro |
| **Sobrante** (aparece y no está en el inventario) | Informar para que se identifique y se registre |
| **Bien en otro sitio** sin traslado | Hacer el traslado formal para que el inventario refleje la realidad |
| **Bien dañado** | Reportar para mantenimiento o reintegro; no desecharlo |
| **Placa ilegible o caída** | Reportar para volver a plaquetear |

**Responsabilidad del servidor** (Ley 1952, art. 38):
- **Num. 22:** vigilar y salvaguardar los bienes y valores encomendados y cuidar que se usen debida y racionalmente.
- **Num. 23:** responder por la conservación de útiles, equipos y bienes confiados y **rendir cuenta oportuna** de su uso.
- **Num. 5:** usar los bienes solo para los fines a que están destinados.

**Gestión de recursos (competencia, nivel D):** programar y racionalizar los recursos asignados. Pedir solo lo que se necesita, cuando se necesita.
''', rec='Faltante: informe escrito inmediato. Bien movido sin traslado: hacer el traslado. Deberes 5, 22 y 23 del art. 38.', trampa='«Reponer con su plata» o «darlo de baja para cuadrar» oculta el hecho y genera responsabilidad.', fuentes=['L1952', 'DICC'], tipo='mixto'),
 ],
 T('Inventarios', T('!Bienes', 'Consumo: cantidades, kardex', 'Devolutivos: placa y responsable'),
   T('!Ciclo', 'Entrada', 'Pedido', 'Salida con firma', 'Traslado', 'Reintegro', 'Baja por acto'),
   T('!Toma física', 'Faltante: informe escrito', 'Sobrante: registrar', 'Sin traslado: formalizar'),
   T('Deberes', 'Art. 38-5 uso para su fin', '38-22 salvaguardar', '38-23 rendir cuenta')),
 [
 MQ('M11q01', 'En la toma física de la Procuraduría Provincial de Armenia, el auxiliar encuentra que un computador portátil que figura a cargo del procurador provincial no está en la oficina, y nadie sabe dónde está.', 'Lo que corresponde es',
   ('informar por escrito el faltante al jefe y al almacén para que se adelante el trámite correspondiente', 'Correcto. Deberes del art. 38, nums. 22 y 23, de la Ley 1952; el faltante se reporta con soporte.'),
   [('marcarlo como «dado de baja» en el inventario para que cuadre la toma física', 'Falsea el registro.'),
    ('esperar a la siguiente toma física por si aparece', 'Inacción.'),
    ('comprar un portátil igual con aportes de los compañeros', 'Oculta el hecho.')],
   'Ley 1952 de 2019, art. 38, nums. 22 y 23', lib='L1952', d=1, b=3, f='quesigue', r='Faltante: informe escrito inmediato.'),
 MQ('M11q02', 'La Procuraduría Regional de Córdoba pide al almacén 20 cajas de tóner. El almacén solo tiene 8 en existencia.', 'El auxiliar del almacén debe',
   ('entregar lo que hay en existencia, registrar la salida por esa cantidad e informar el faltante para su reposición', 'Correcto. Las salidas se elaboran según existencias y pedidos (función 8).'),
   [('registrar la salida por 20 y entregar 8, para que el pedido quede cumplido', 'Falsea la salida.'),
    ('no entregar nada hasta tener las 20 cajas completas', 'Paraliza la dependencia sin necesidad.'),
    ('pedirle a otra regional que le preste 12 cajas sin registro', 'Movimiento sin soporte.')],
   'Función 8 de la OPEC; procedimiento de almacén', lib='', d=2, b=3, f='quesigue', r='Salida = lo realmente entregado, según existencias.', v=True),
 MQ('M11q03', 'El auxiliar de la División Financiera nota que la silla ergonómica con placa 4512, registrada en la oficina del contador, lleva tres meses en la oficina de tesorería por decisión verbal del jefe.', 'Lo correcto es',
   ('tramitar el formato de traslado para que el inventario de ambos responsables quede actualizado', 'Correcto. El inventario debe reflejar dónde está el bien y quién responde.'),
   [('dejarlo así, porque la silla sigue dentro de la misma división', 'El responsable registrado no es quien la usa.'),
    ('devolver la silla a la oficina del contador sin consultar a nadie', 'Desconoce la decisión del jefe sin formalizarla.'),
    ('quitarle la placa para que no aparezca en las tomas físicas', 'Altera el control.')],
   'Ley 1952 de 2019, art. 38, nums. 22 y 23', lib='L1952', d=1, b=3, f='quesigue', r='Bien movido: traslado formal.'),
 MQ('M11q04', 'Una impresora de la Oficina de Prensa ya no funciona y el técnico dice que no tiene arreglo. Un compañero propone botarla en el shut de reciclaje.', 'Lo que procede es',
   ('reintegrarla al almacén con el concepto técnico para que se tramite su baja mediante acto administrativo', 'Correcto. Un bien devolutivo solo sale del inventario por el procedimiento de baja.'),
   [('botarla, porque un bien dañado ya no tiene valor', 'Sale del control sin soporte.'),
    ('llevársela a la casa para aprovechar las piezas', 'Apropiación de un bien público.'),
    ('dejarla en un rincón de la oficina hasta la próxima toma física', 'Inacción.')],
   'Procedimiento de bajas; Ley 1952 de 2019, art. 38, num. 23', lib='L1952', d=1, b=3, f='quesigue', r='Bien inservible: reintegro + concepto técnico + acto de baja.'),
 MQ('M11q05', 'En la verificación del inventario de la Secretaría General aparece un escáner que no figura en ningún registro.', 'Lo correcto es',
   ('reportar el sobrante para que se identifique su origen y se incorpore al inventario', 'Correcto. Todo bien debe estar registrado y tener responsable.'),
   [('dejarlo sin registrar, porque no le falta nada a la oficina', 'Bien sin control.'),
    ('llevarlo al almacén y no informar de dónde salió', 'Pierde la trazabilidad.'),
    ('regalarlo a la regional que más lo necesite', 'Disposición sin competencia.')],
   'Control de inventarios', lib='', d=1, b=2, f='quesigue', r='Sobrante: reportar e incorporar.', v=True),
 MQ('M11q06', 'Un servidor de la Procuraduría Provincial de Juzgamiento de Cúcuta pide 10 resmas de papel cada semana, aunque la oficina usa unas 2. Las demás se acumulan en un armario.', 'Desde la competencia de gestión de recursos, lo adecuado es',
   ('ajustar los pedidos al consumo real y programar las necesidades', 'Correcto. Gestión de recursos, nivel D: programar y racionalizar los recursos asignados.'),
   [('seguir pidiendo 10 resmas para no quedarse sin papel', 'Uso ineficiente.'),
    ('repartir las resmas sobrantes entre los servidores para uso personal', 'Uso indebido de bienes (art. 38, num. 5).'),
    ('devolver todo el papel al almacén y no volver a pedir', 'Extremo que paraliza la oficina.')],
   'Diccionario de competencias PGN (gestión de recursos, nivel D)', lib='DICC', d=1, b=4, f='mejor', r='Pedir según el consumo real.'),
 MQ('M11q07', 'El auxiliar recibe en la División Administrativa una entrega de 30 sillas de un proveedor. La factura dice 30, pero al contar hay 28.', 'Lo correcto es',
   ('dejar constancia en el acta de recibo de que se recibieron 28 sillas e informar la diferencia', 'Correcto. El recibo se verifica contra la factura y el contrato.'),
   [('firmar el recibido por 30, porque el proveedor prometió traer las 2 al día siguiente', 'Certifica algo falso.'),
    ('devolver todas las sillas hasta que traigan las 30', 'Desproporcionado si la entrega parcial está permitida.'),
    ('firmar sin contar, porque el proveedor es de confianza', 'Sin verificación.')],
   'Procedimiento de ingreso al almacén', lib='', d=1, b=3, f='quesigue', r='Recibir lo que realmente llega; diferencias, por escrito.', v=True),
 MQ('M11q08', 'Al revisar el kardex del papel en la Procuraduría Regional de Sucre, el saldo dice 50 resmas, pero en el depósito hay 42.', 'El auxiliar debe',
   ('revisar los comprobantes de entradas y salidas para encontrar la diferencia e informarla si no se aclara', 'Correcto. El kardex debe coincidir con el físico; la diferencia se investiga y se reporta.'),
   [('corregir el kardex a 42 sin ningún soporte', 'Ajuste sin soporte.'),
    ('comprar 8 resmas para cuadrar', 'Oculta la diferencia.'),
    ('ignorar la diferencia porque es pequeña', 'Inacción.')],
   'Control de inventarios (kardex)', lib='', d=2, b=4, f='mejor', r='Diferencia kardex-físico: revisar soportes y reportar.', v=True),
 MQ('M11q09', 'Un servidor que se pensiona en la Procuraduría Provincial de Cali tiene a su cargo un computador, una silla y un archivador.', 'Antes de su retiro, se debe',
   ('verificar y recibir los bienes a su cargo y actualizar su inventario individual', 'Correcto. Rendir cuenta de los bienes confiados (art. 38, num. 23) y descargar su inventario.'),
   [('dejar los bienes a su nombre hasta que llegue el reemplazo', 'Quedan sin responsable real.'),
    ('permitir que se lleve el computador como reconocimiento', 'Bien público.'),
    ('retirarlo del inventario sin revisar el estado de los bienes', 'Sin verificación.')],
   'Ley 1952 de 2019, art. 38, num. 23', lib='L1952', d=1, b=3, f='quesigue', r='Retiro: entregar bienes y descargar el inventario.'),
 MQ('M11q10', 'Un compañero de la División Administrativa quiere usar el vehículo oficial el sábado para trasladar el trasteo de un familiar, «ya que el vehículo está parqueado sin uso».', 'Esta propuesta',
   ('desconoce el deber de usar los bienes solo para los fines a que están destinados', 'Correcto. Ley 1952, art. 38, num. 5.'),
   [('es válida si el compañero paga la gasolina', 'Sigue siendo uso indebido.'),
    ('es válida porque el vehículo no se estaba usando', 'La disponibilidad no cambia la finalidad.'),
    ('es válida si el jefe la autoriza de palabra', 'Una autorización verbal no legitima un uso personal.')],
   'Ley 1952 de 2019, art. 38, num. 5', lib='L1952', d=1, b=2, f='quepasa', r='Bienes públicos: solo para su fin.'),
 ],
 [C('Bien de consumo vs. devolutivo.', 'Consumo: se gasta (papel, tóner). Devolutivo: dura, tiene placa y responsable.'),
  C('¿Qué es el kardex?', 'Registro de entradas, salidas y saldo de cada elemento.'),
  C('Faltante en la toma física.', 'Informe escrito inmediato al jefe y al almacén.'),
  C('Bien movido sin papeles.', 'Formato de traslado y actualización de inventarios.'),
  C('Bien inservible.', 'Reintegro con concepto técnico y acto de baja.'),
  C('Llegan menos elementos que los facturados.', 'Recibir lo real y dejar constancia de la diferencia.'),
  C('Pedido mayor que las existencias.', 'Entregar lo existente y registrar la salida real.'),
  C('Deberes sobre bienes (Ley 1952, art. 38).', 'Num. 5 uso para su fin; 22 salvaguardar; 23 conservar y rendir cuenta.'),
 ])

# ---------------------------------------------------------------- M12
M12 = MOD('M12', '12', 'Control de asuntos, términos y soportes', 'Tablero de control, conteo de días hábiles, revisión de soportes y seguimiento a lo asignado', '#DCD3F2', 'inferido', [6, 7, 2],
 'Inferido de las funciones 2, 6 y 7: llevar el control de asuntos y revisar soportes', 2,
 [L('M12l1', 'Un tablero para no dejar vencer nada', '''
**Función 7:** llevar el control de los asuntos asignados y programados. En la práctica, una hoja (o el sistema de la entidad) con estas columnas:

| Columna | Para qué |
|---|---|
| Radicado y fecha de radicación | Identificar y empezar a contar |
| Tipo (general, documentos, consulta, entre autoridades, queja disciplinaria) | Saber qué término aplica |
| Fecha de vencimiento (días hábiles) | Alarma |
| Responsable | Saber a quién preguntar |
| Estado | Recibida · en trámite · respondida · notificada · archivada |
| Fecha y radicado de la respuesta | Evidencia de cumplimiento |

**Contar días hábiles:**
1. El término empieza a correr **el día siguiente** a la radicación.
2. No se cuentan sábados, domingos ni festivos.
3. Si el último día es inhábil, vence el siguiente día hábil.

**Ejemplo:** petición de documentos (10 días hábiles) radicada el **jueves 4 de marzo de 2027**. Si no hay festivos, se cuenta: viernes 5 (1), lunes 8 a viernes 12 (2 a 6), lunes 15 a jueves 18 (7 a 10). **Vence el jueves 18 de marzo.**

**Prioridad:** se atiende **en el orden de llegada**, salvo prelación legal (por ejemplo, términos más cortos o tutelas) o urgencia (Ley 1952, art. 38, num. 13).
''', rec='El término empieza el día siguiente; solo días hábiles; orden de llegada salvo prelación legal o urgencia.', trampa='Contar el mismo día de la radicación como día 1 adelanta el vencimiento.', fuentes=['L1755', 'L1952'], tipo='inferido'),
  L('M12l2', 'Revisar soportes antes de tramitar', '''
**Función 6:** revisar los documentos soporte que respaldan las actividades de la dependencia y tramitarlos según el procedimiento.

**Lista de chequeo general:**
- ¿Está **completo** lo que exige el procedimiento (formato, firmas, anexos)?
- ¿Las **fechas, valores y nombres** coinciden entre documentos?
- ¿Lo firma **quien tiene competencia** para autorizarlo?
- ¿Es la **versión vigente** del formato del sistema de gestión?

**Si falta algo:** no se «completa» por cuenta propia ni se devuelve sin explicar. Se **devuelve por escrito** indicando qué falta, o se requiere al interesado según el procedimiento, y se registra en el tablero.

**Ejemplo:** una cuenta de cobro de un contratista llega sin el informe de actividades firmado por el supervisor. El auxiliar no la tramita incompleta ni firma por el supervisor: la devuelve indicando el soporte faltante.
''', rec='Completo, coherente, firmado por quien corresponde y en formato vigente. Si falta algo: devolver por escrito diciendo qué falta.', trampa='Firmar o completar un soporte «para agilizar» es una falsedad, aunque el dato sea cierto.', fuentes=['L1952'], tipo='inferido'),
 ],
 T('Control de asuntos', T('!Tablero', 'Radicado y fecha', 'Tipo y término', 'Vencimiento', 'Responsable', 'Estado'),
   T('!Días hábiles', 'Desde el día siguiente', 'Sin sábados, domingos ni festivos'),
   T('Soportes', 'Completo', 'Coherente', 'Firmado por el competente', 'Formato vigente')),
 [
 MQ('M12q01', 'Una petición de documentos se radica en la Procuraduría Regional de Santander el jueves 4 de marzo de 2027. No hay festivos en las dos semanas siguientes.', 'En el tablero de control, la fecha de vencimiento que debe registrarse es',
   ('el jueves 18 de marzo de 2027', 'Correcto. 10 días hábiles contados desde el viernes 5 (Ley 1755, art. 14, num. 1).'),
   [('el miércoles 17 de marzo de 2027', 'Cuenta el día de la radicación como día 1.'),
    ('el domingo 14 de marzo de 2027', 'Cuenta días calendario.'),
    ('el jueves 25 de marzo de 2027', 'Aplica 15 días a una petición de documentos.')],
   'Ley 1755 de 2015, art. 14, num. 1', lib='L1755', d=2, b=3, f='calculo', r='Se cuenta desde el día siguiente, solo hábiles.'),
 MQ('M12q02', 'Una cuenta de cobro de un contratista de la Oficina de Prensa llega a la División Financiera sin el informe de actividades firmado por el supervisor. El contratista insiste en que necesita el pago urgente.', 'El auxiliar debe',
   ('devolverla por escrito indicando el soporte faltante, sin tramitarla incompleta', 'Correcto. Función 6: revisar soportes y tramitar según el procedimiento.'),
   [('tramitarla y pedir el informe después, porque el contratista sí trabajó', 'Pago sin soporte de cumplimiento.'),
    ('firmar el informe en nombre del supervisor, que está de viaje', 'Falsedad.'),
    ('guardarla sin decir nada hasta que llegue el informe', 'Inacción sin informar.')],
   'Función 6 de la OPEC; procedimiento de pagos', lib='', d=1, b=3, f='mejor', r='Soporte faltante: devolver por escrito diciendo qué falta.', v=True),
 MQ('M12q03', 'El auxiliar de la Delegada de Instrucción tiene el mismo día tres asuntos: una petición radicada hace 12 días hábiles (término de 15), una petición de documentos radicada hace 9 días hábiles (término de 10) y un informe interno que pidió el jefe para el viernes.', 'Para no dejar vencer términos, debe atender primero',
   ('la petición de documentos, que vence mañana', 'Correcto. Es la de vencimiento más cercano y tiene término legal.'),
   [('la petición general, porque llegó antes', 'Llegó antes, pero vence después.'),
    ('el informe del jefe, porque lo pidió el superior', 'Tiene plazo el viernes; la petición vence antes.'),
    ('las tres al tiempo, sin priorizar', 'Sin priorizar arriesga el vencimiento.')],
   'Ley 1755 de 2015, art. 14; Ley 1952, art. 38, num. 13', lib='L1755', d=2, b=4, f='mejor', r='Prioriza el término legal más próximo.'),
 MQ('M12q04', 'El último día del término de una petición de la Procuraduría Provincial de Ibagué cae en un festivo.', 'En ese caso, el término',
   ('vence el siguiente día hábil', 'Correcto. Los términos en días hábiles no vencen en días inhábiles.'),
   [('vence el día hábil anterior al festivo', 'Recorta el término.'),
    ('vence el festivo y la respuesta debe enviarse ese día', 'No es día hábil.'),
    ('se amplía automáticamente al doble', 'Regla inventada.')],
   'Conteo de términos en días hábiles', lib='', d=1, b=2, f='cuando', r='Vence en inhábil → siguiente día hábil.', v=True),
 MQ('M12q05', 'Un auxiliar de la División Gestión Humana revisa una solicitud de vacaciones que llega en un formato del sistema de gestión que ya fue reemplazado por una versión nueva.', 'Lo correcto es',
   ('devolverla indicando que debe presentarse en la versión vigente del formato', 'Correcto. Se tramita con el formato vigente del sistema de gestión.'),
   [('tramitarla, porque el contenido es el mismo', 'Desconoce el control de documentos del sistema.'),
    ('pasar él mismo los datos al formato nuevo y firmar por el servidor', 'Firma por otro.'),
    ('rechazarla sin explicar la razón', 'No orienta.')],
   'Sistema de gestión de calidad (control de documentos)', lib='R329', d=2, b=3, f='quesigue', r='Formato obsoleto: devolver y pedir el vigente.'),
 MQ('M12q06', 'El jefe de la Procuraduría Regional de Boyacá le pide al auxiliar un reporte semanal de las peticiones próximas a vencer. El auxiliar las tiene anotadas en una libreta.', 'La herramienta más adecuada para cumplir la función de control es',
   ('un tablero en hoja de cálculo o en el sistema con radicado, tipo, vencimiento, responsable y estado', 'Correcto. Permite filtrar, alertar y reportar.'),
   [('seguir con la libreta y revisar cada página el viernes', 'Lento y sin alertas.'),
    ('pedirle a cada abogado que le avise cuando algo esté por vencer', 'Traslada el control.'),
    ('reportar solo las que ya se vencieron', 'Tarde para actuar.')],
   'Función 7 de la OPEC', lib='', d=1, b=3, f='mejor', r='Control de asuntos: tablero con vencimientos y estado.', v=True),
 MQ('M12q07', 'Una petición general se radicó en la Secretaría General el viernes 5 de febrero de 2027 y se respondió el 1 de marzo. Entre esas fechas no hubo festivos.', 'Al revisar el tablero, el auxiliar concluye que la respuesta',
   ('se dio por fuera del término, porque los 15 días hábiles vencieron el viernes 26 de febrero', 'Correcto. Desde el lunes 8 de febrero, 15 días hábiles llegan al viernes 26.'),
   [('se dio a tiempo, porque se cuentan 30 días calendario', 'Confunde días calendario con hábiles.'),
    ('se dio a tiempo, porque el término vencía el 1 de marzo', 'Error de conteo.'),
    ('no tenía término, porque era una petición general', 'La general tiene 15 días.')],
   'Ley 1755 de 2015, art. 14', lib='L1755', d=3, b=3, f='calculo', r='General: 15 días hábiles desde el día siguiente.'),
 MQ('M12q08', 'Un abogado de la Procuraduría Provincial de Tunja le entrega al auxiliar un oficio para radicar y enviar, pero el auxiliar nota que no tiene firma.', 'Lo correcto es',
   ('devolverlo al abogado para que lo firme quien corresponde antes de radicarlo', 'Correcto. Revisar soportes: firma de quien tiene competencia.'),
   [('enviarlo así, porque el texto ya está aprobado', 'Documento sin firma.'),
    ('escanear una firma anterior del abogado y pegarla', 'Falsedad.'),
    ('radicarlo y enviarlo, y que lo firme después', 'Envía un documento incompleto.')],
   'Función 6 de la OPEC', lib='', d=1, b=2, f='quesigue', r='Sin firma: no se radica ni se envía.', v=True),
 ],
 [C('¿Desde cuándo se cuenta un término en días hábiles?', 'Desde el día siguiente a la radicación.'),
  C('El término vence en festivo.', 'Vence el siguiente día hábil.'),
  C('Columnas mínimas del tablero de control.', 'Radicado y fecha, tipo y término, vencimiento, responsable, estado, respuesta.'),
  C('Cuenta de cobro sin informe del supervisor.', 'Se devuelve por escrito indicando lo que falta.'),
  C('Formato desactualizado.', 'Se pide en la versión vigente.'),
  C('Tres asuntos el mismo día.', 'Primero el de término legal más próximo.'),
 ])

MODS = [M08, M09, M10, M11, M12]
