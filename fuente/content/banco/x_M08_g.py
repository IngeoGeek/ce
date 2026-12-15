# -*- coding: utf-8 -*-
"""Banco v1.5 · M08 Acceso a la información. Casos propios en estilo calibrado (q43-q49).
Ley 1712 de 2014, arts. 11, 18, 19, 21 y 22, verificados en el normograma de la Procuraduría (apps.procuraduria.gov.co)."""
from _h import MQ

QS = [
MQ('M08q43', 'La Procuraduría Regional del Chocó revisa su sección de transparencia en la página web. Están publicados el directorio, el presupuesto y los informes de gestión, pero no hay ningún dato sobre las quejas y reclamos recibidos ni sobre el tiempo que tarda la regional en responderlos. El coordinador cree que eso «es información interna».',
   'De acuerdo con la información mínima obligatoria sobre servicios y funcionamiento que exige la Ley 1712 de 2014, el coordinador debe saber que',
  ('debe publicarse, junto con los mecanismos para presentar solicitudes, quejas y reclamos, un informe sobre estos y sus tiempos de respuesta', 'Ley 1712 de 2014, art. 11, lit. h.'),
  [('no debe publicarse, porque los datos sobre quejas y reclamos solo se entregan a quien los pida mediante un derecho de petición escrito y motivado', 'Es información que se publica de forma proactiva.'),
   ('basta con publicar el número de quejas recibidas, porque los tiempos de respuesta son un dato interno de cada dependencia', 'La ley pide también los tiempos de respuesta.'),
   ('no debe publicarse, porque divulgar las quejas contra servidores viola su intimidad y su derecho a la presunción de inocencia', 'Se publica un informe agregado, no datos personales.')],
  'Ley 1712 de 2014, art. 11, lit. h', lib='L1712', d=2, b=3, f='mejor',
  r='Transparencia activa: también el informe de PQR y sus tiempos de respuesta.'),

MQ('M08q44', 'Un ciudadano de Mocoa escribe a la Procuraduría Provincial porque quiere solicitar una certificación y no encuentra en la página web qué requisitos debe cumplir, si tiene algún costo ni qué formato debe diligenciar. El auxiliar responde la consulta y propone a su jefe que esa información quede publicada para todos.',
   'De acuerdo con la información mínima obligatoria que la Ley 1712 de 2014 exige publicar sobre los trámites, la propuesta del auxiliar',
  ('es adecuada, porque deben publicarse los trámites con su normativa, su proceso, sus costos asociados y los formatos y formularios requeridos', 'Ley 1712 de 2014, art. 11, lit. b.'),
  [('no es adecuada, porque los requisitos de los trámites solo se informan a quien los consulta por escrito y no se publican en la web', 'La ley ordena publicarlos de forma proactiva.'),
   ('es adecuada solo si el trámite cuesta dinero, porque los trámites gratuitos no hacen parte de la información mínima obligatoria de cada entidad', 'Se publica todo trámite, con o sin costo.'),
   ('no es adecuada, porque publicar formatos en la web permite que terceros los falsifiquen, y por eso deben entregarse solo en ventanilla', 'Ese riesgo no exime del deber de publicar.')],
  'Ley 1712 de 2014, art. 11, lit. b', lib='L1712', d=1, b=3, f='mejor',
  r='Trámites: normativa, proceso, costos y formatos, publicados en la web.'),

MQ('M08q45', 'En una visita de seguimiento, la Procuraduría Provincial de Puerto Carreño revisa la sección de transparencia de una alcaldía. La alcaldía publicó sus informes y contratos, pero no tiene un listado que identifique la información que produce, en qué formato la tiene y dónde la publica. El auxiliar debe anotar qué instrumento falta.',
   'De acuerdo con la información mínima obligatoria que exige la Ley 1712 de 2014 a los sujetos obligados, el instrumento que falta es',
  ('el registro de activos de información, que la ley exige junto con un registro de publicaciones de los documentos divulgados', 'Ley 1712 de 2014, art. 11, lit. j.'),
  [('el índice de información clasificada y reservada, porque es el único listado general de la información que produce la entidad', 'Ese índice solo recoge lo clasificado o reservado.'),
   ('el programa de gestión documental, porque es el instrumento que contiene el inventario de todos los datos abiertos de la alcaldía', 'El PGD es un instrumento archivístico distinto.'),
   ('la tabla de retención documental, porque es el listado que la Ley 1712 de 2014 exige publicar con los formatos de la información', 'La TRD fija tiempos de conservación; no es el registro de activos.')],
  'Ley 1712 de 2014, arts. 11, lit. j, y 20', lib='L1712', d=3, b=3, f='quien',
  r='Qué información tengo, en qué formato y dónde: registro de activos de información.'),

MQ('M08q46', 'Una periodista pregunta por escrito a la Procuraduría Regional del Magdalena si en sus archivos existe un informe sobre la contratación de un hospital, y pide copia. El informe existe y contiene información reservada. El coordinador propone contestar que «no existe ningún documento con esas características», para evitar más preguntas.',
   'De acuerdo con las reglas de divulgación de documentos públicos que fija la Ley 1712 de 2014, la propuesta del coordinador',
  ('no es adecuada, porque la reserva opera sobre el contenido del documento, no sobre su existencia, que por regla no puede negarse', 'Ley 1712 de 2014, art. 21.'),
  [('es adecuada, porque negar la existencia de un documento reservado es la forma más segura y eficaz de proteger la información que contiene', 'Por regla general, la existencia no puede negarse.'),
   ('es adecuada, siempre que el coordinador deje una constancia interna de que el documento sí existe y de por qué se ocultó', 'Una constancia interna no corrige la respuesta falsa.'),
   ('no es adecuada, porque los periodistas tienen derecho a recibir completa la información reservada para ejercer su profesión', 'La reserva también se aplica a los periodistas.')],
  'Ley 1712 de 2014, art. 21', lib='L1712', d=3, b=3, f='mejor',
  r='La reserva protege el contenido, no la existencia del documento.'),

MQ('M08q47', 'Una organización de víctimas pide a una entidad territorial copia de los documentos sobre operativos en los que, según la investigación judicial, se cometieron graves violaciones de derechos humanos. La entidad responde que la información es reservada por seguridad pública. La Procuraduría Provincial revisa la respuesta.',
   'De acuerdo con las reglas de la Ley 1712 de 2014 sobre las excepciones de acceso a la información, la respuesta de la entidad',
  ('no se ajusta a la ley, porque las excepciones de acceso no se aplican en casos de violación de derechos humanos o delitos de lesa humanidad', 'Ley 1712 de 2014, art. 21.'),
  [('se ajusta a la ley, porque la seguridad pública es una causal de reserva y prevalece sobre cualquier otra consideración', 'La ley excluye las excepciones en estos casos.'),
   ('se ajusta a la ley, siempre que la entidad haya negado la solicitud por escrito y de manera motivada, citando la causal', 'La motivación no salva una excepción que no aplica.'),
   ('no se ajusta a la ley, porque toda la información de las entidades territoriales es pública y nunca puede tener ninguna reserva', 'Hay reservas legales, pero no aplican a estos casos.')],
  'Ley 1712 de 2014, art. 21', lib='L1712', d=3, b=3, f='quepasa',
  r='Violaciones de derechos humanos o lesa humanidad: no se aplican las excepciones.'),

MQ('M08q48', 'El auxiliar de la Procuraduría Provincial de Tumaco organiza el índice de información clasificada y reservada. Tiene dos documentos: la historia clínica de un servidor, protegida por su intimidad, y un informe protegido por una norma legal de seguridad pública. Debe anotar cuánto tiempo puede durar la protección de cada uno.',
   'De acuerdo con lo que dispone la Ley 1712 de 2014 sobre la duración de las excepciones, el auxiliar debe anotar que',
  ('la protección de la intimidad tiene duración ilimitada, y la reserva por seguridad pública no puede extenderse más de quince años', 'Ley 1712 de 2014, art. 18, par., y art. 22.'),
  [('las dos protecciones duran como máximo quince años, porque la ley fija un único plazo para toda la información exceptuada de acceso público', 'El plazo de quince años es solo para la reservada del art. 19.'),
   ('las dos protecciones tienen duración ilimitada, porque una vez exceptuada la información ya no vuelve a ser pública', 'La reservada por interés público tiene un límite de quince años.'),
   ('la protección de la intimidad dura quince años, y la reserva por seguridad pública es ilimitada porque protege a toda la sociedad', 'Es al contrario.')],
  'Ley 1712 de 2014, arts. 18, 19 y 22', lib='L1712', d=3, b=3, f='contrastado',
  r='Clasificada (derechos de personas): ilimitada. Reservada (interés público): máximo 15 años.'),

MQ('M08q49', 'El jefe de una dependencia de una entidad territorial expide una circular interna que declara «reservada» toda la información sobre la ejecución de un contrato de obra, para evitar críticas en la prensa local. Un ciudadano pide copia de las actas de avance y la entidad la niega citando esa circular. La Procuraduría Provincial revisa el caso.',
   'De acuerdo con lo que dispone la Ley 1712 de 2014 sobre la información exceptuada por daño a los intereses públicos, la negativa',
  ('no se ajusta a la ley, porque la reserva exige que el acceso esté prohibido expresamente por una norma legal o constitucional', 'Ley 1712 de 2014, art. 19, inc. 1.'),
  [('se ajusta a la ley, porque cada jefe de dependencia puede declarar reservada la información que produce su área por medio de una circular', 'Una circular no es norma legal ni constitucional.'),
   ('se ajusta a la ley, porque evitar críticas en la prensa protege la estabilidad de la entidad, que es un interés público', 'Esa no es una causal de reserva.'),
   ('no se ajusta a la ley, porque la información sobre contratos solo puede reservarse cuando lo ordena la Procuraduría', 'La reserva la crea la ley, no la Procuraduría.')],
  'Ley 1712 de 2014, art. 19', lib='L1712', d=2, b=3, f='quepasa',
  r='Reserva: solo si una norma legal o constitucional prohíbe el acceso.'),
]

EX = {
'M08q43': "**La regla.** La Ley 1712 de 2014, art. 11, enumera la información mínima obligatoria respecto a servicios, procedimientos y funcionamiento que todo sujeto obligado debe publicar. Su lit. h incluye todos los mecanismos de presentación directa de solicitudes, quejas y reclamos a disposición del público, junto con un informe de todas las solicitudes, denuncias y los tiempos de respuesta. **Interpretación.** Es transparencia activa: se publica sin que nadie lo pida, y el informe es agregado, sin datos personales de los servidores. **En este caso.** La regional debe publicar los canales y el informe con los tiempos de respuesta. **Las trampas.** Tratarlo como información interna; publicar solo el número de quejas; confundir un informe agregado con la exposición de datos personales.",
'M08q44': "**La regla.** La Ley 1712 de 2014, art. 11, lit. b, obliga a publicar toda la información correspondiente a los trámites que se pueden agotar en la entidad, incluida la normativa relacionada, el proceso, los costos asociados y los distintos formatos o formularios requeridos. **Interpretación.** La obligación es proactiva y cubre todos los trámites, con costo o gratuitos; precisamente informar que un trámite no cuesta nada evita cobros indebidos. **En este caso.** La propuesta del auxiliar es adecuada y conviene llevarla por el canal de la dependencia que administra la página. **Las trampas.** Limitarlo a quien pregunta; excluir los gratuitos; usar el riesgo de falsificación como excusa para no publicar.",
'M08q45': "**La regla.** La Ley 1712 de 2014, art. 11, lit. j, exige publicar un registro de publicaciones con los documentos divulgados, y el Registro de Activos de Información, que identifica la información que produce la entidad, su formato y dónde está disponible. El art. 20 exige, aparte, un índice de información clasificada y reservada. **Interpretación.** Son instrumentos distintos: el registro de activos cubre toda la información; el índice, solo la exceptuada. El programa de gestión documental y la tabla de retención son instrumentos archivísticos. **En este caso.** Falta el registro de activos de información. **Las trampas.** Confundirlo con el índice del art. 20, con el PGD o con la TRD.",
'M08q46': "**La regla.** La Ley 1712 de 2014, art. 21, dispone que la reserva de acceso a la información opera respecto del contenido de un documento público, pero no de su existencia, y que, como regla general, ninguna autoridad puede negarse a indicar si un documento obra o no en su poder, salvo que el daño al interés protegido sea mayor que el interés público en acceder a la información. Si solo una parte está protegida, se hace una versión pública que reserve únicamente lo indispensable. **Interpretación.** Lo ordinario es reconocer que el documento existe y negar el acceso a la parte reservada, por escrito y motivadamente. **En este caso.** Responder que «no existe» es contrario a la ley y, además, falso. **Las trampas.** Creer que negar la existencia protege mejor; pensar que una constancia interna lo arregla; suponer que los periodistas no tienen límites de reserva.",
'M08q47': "**La regla.** La Ley 1712 de 2014, art. 21, dispone que las excepciones de acceso a la información contenidas en la ley no aplican en casos de violación de derechos humanos o delitos de lesa humanidad, y que en todo caso deberá protegerse el derecho de las víctimas de dichas violaciones. **Interpretación.** La regla busca que la reserva no sirva para ocultar graves violaciones; la protección de las víctimas puede exigir versiones públicas que cuiden sus datos. **En este caso.** La negativa por seguridad pública no se ajusta a la ley; la provincial puede advertirlo en ejercicio de su función preventiva. **Las trampas.** Dar prevalencia absoluta a la seguridad pública; creer que la motivación lo resuelve; afirmar que nunca hay reservas.",
'M08q48': "**La regla.** La Ley 1712 de 2014, art. 18, protege la información cuyo acceso pueda causar daño a la intimidad, a la vida, la salud o la seguridad, o a los secretos comerciales, y su parágrafo dispone que estas excepciones tienen duración ilimitada (salvo consentimiento o publicidad obligatoria). El art. 19 protege la información reservada por daño a intereses públicos, y el art. 22 dispone que esa reserva no puede extenderse por más de quince años. **Interpretación.** La información de personas (clasificada) se protege sin límite de tiempo; la reservada por interés público, como máximo quince años. **En este caso.** La historia clínica: ilimitada; el informe de seguridad pública: máximo quince años. **Las trampas.** Igualar los dos plazos o invertirlos.",
'M08q49': "**La regla.** La Ley 1712 de 2014, art. 19, dispone que es información exceptuada por daño a los intereses públicos aquella cuyo acceso pueda ser rechazado o denegado de manera motivada y por escrito, siempre que dicho acceso estuviere expresamente prohibido por una norma legal o constitucional, en las circunstancias que enumera (defensa y seguridad nacional, seguridad pública, relaciones internacionales, prevención y persecución de delitos y faltas disciplinarias, entre otras). **Interpretación.** Una circular interna no puede crear una reserva; tampoco el deseo de evitar críticas. **En este caso.** Las actas de avance del contrato son información pública y deben entregarse. **Las trampas.** Dar a una circular fuerza de ley; inventar una causal; creer que la reserva la decide la Procuraduría.",
}
