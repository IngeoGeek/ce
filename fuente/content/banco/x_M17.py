# -*- coding: utf-8 -*-
"""Banco ampliado v1.3 · M17 Servicio al ciudadano, accesibilidad y trámites (q11-q24)."""
from _h import MQ

QS = [
MQ('M17q11', 'Una ciudadana deja en el buzón de la Procuraduría Provincial de Armenia una nota: «Sería bueno que pusieran sillas en la fila de la ventanilla, porque muchas personas mayores esperan de pie».', 'El escrito debe clasificarse como',
  ('una sugerencia', 'Correcto. Propuesta para mejorar el servicio.'),
  [('una queja, porque la ciudadana expresa inconformidad con la forma en que la entidad atiende a las personas mayores', 'No señala la conducta de un servidor.'),
   ('una denuncia, porque se pone en conocimiento una situación irregular', 'No hay conducta irregular que investigar.'),
   ('un reclamo, porque se presta mal el servicio', 'No reclama una falla concreta de su trámite.')],
  'Ley 1474 de 2011, art. 76; política de servicio al ciudadano', lib='L1474', d=1, b=2, f='comprension', r='Sugerencia: propuesta de mejora.'),
MQ('M17q12', 'Un usuario escribe a la Procuraduría Regional de Boyacá: «El funcionario de la ventanilla me habló de forma grosera y se negó a recibirme los anexos». Identifica al servidor por su nombre.', 'El escrito debe clasificarse como',
  ('una queja', 'Correcto. Inconformidad con la conducta de un servidor.'),
  [('un reclamo, porque el usuario no pudo radicar sus anexos y eso significa que el servicio se prestó mal', 'El centro es la conducta del servidor.'),
   ('una sugerencia', 'No propone mejoras.'),
   ('una petición de información', 'No pide información.')],
  'Ley 1474 de 2011, art. 76', lib='L1474', d=1, b=2, f='contrastado', r='Queja: conducta de un servidor.'),
MQ('M17q13', 'Una persona en silla de ruedas no puede llegar a la ventanilla de la Procuraduría Provincial de Tunja porque hay tres escalones y la ventanilla está a 1,40 metros de altura.', 'El obstáculo que enfrenta es una barrera',
  ('física', 'Correcto. Ley 1618, art. 2, num. 5.'),
  [('actitudinal, porque los servidores de la provincial no se han preocupado por adecuar la sede para las personas con discapacidad', 'Lo que impide el acceso es el espacio.'),
   ('comunicativa', 'No es un problema de información.'),
   ('tecnológica', 'No es una categoría de la Ley 1618.')],
  'Ley 1618 de 2013, art. 2', lib='L1618', d=1, b=2, f='comprension', r='Física: escalones, alturas, espacios.'),
MQ('M17q14', 'Una persona sorda llega a la Procuraduría Regional de Santander para presentar una queja. Nadie en la sede sabe lengua de señas.', 'Lo más adecuado es',
  ('atenderla con apoyo del Centro de Relevo o de un intérprete, y por escrito si ella lo prefiere', 'Correcto. Ajuste razonable para la barrera comunicativa.'),
  [('pedirle que regrese otro día con un familiar que pueda interpretar lo que quiere decir en la queja', 'Traslada la carga.'),
   ('negarse a recibirla hasta conseguir un intérprete oficial', 'Es una barrera.'),
   ('remitirla a la Defensoría del Pueblo, que atiende personas con discapacidad', 'La PGN debe atenderla.')],
  'Ley 1618 de 2013; Ley 1712 de 2014, art. 8', lib='L1618', d=1, b=3, f='mejor', r='Barrera comunicativa: Centro de Relevo, intérprete o escrito.'),
MQ('M17q15', 'El formulario de quejas de la Procuraduría Provincial de Cali usa términos como «sujeto disciplinable», «hechos constitutivos de presunta falta» y «medios de prueba conducentes». Muchos ciudadanos lo dejan a medias.', 'Desde el lenguaje claro, lo más adecuado es proponer',
  ('preguntas sencillas, como «¿contra quién se queja?» y «¿qué pasó?»', 'Correcto.'),
  [('mantener los términos técnicos, porque son los que usa la ley y cualquier cambio podría generar confusiones jurídicas', 'Se puede explicar con palabras comunes.'),
   ('eliminar el formulario y recibir solo quejas verbales', 'No es necesario.'),
   ('agregar un glosario de cinco páginas al final del formulario', 'Lo complica más.')],
  'Política de servicio al ciudadano (lenguaje claro)', lib='D1499', d=1, b=3, f='mejor', r='Formularios en lenguaje claro.'),
MQ('M17q16', 'Un ciudadano pregunta por el chat de la página de la PGN qué documentos necesita para pedir copias de un expediente. El auxiliar que atiende el chat le responde.', 'Para cumplir la política de servicio al ciudadano, la respuesta debe',
  ('coincidir con lo que se informa en ventanilla y en la web, y quedar registrada', 'Correcto.'),
  [('ser más corta que en ventanilla, porque los chats solo sirven para dar orientaciones generales sin compromiso', 'La información debe ser la misma.'),
   ('remitir siempre al ciudadano a la ventanilla presencial', 'El chat es un canal válido.'),
   ('darse solo en horario laboral y sin dejar constancia', 'Debe quedar registro.')],
  'Decreto 1499 de 2017 (MIPG, política de servicio al ciudadano)', lib='D1499', d=1, b=3, f='mejor', r='Canales: misma información y registro.'),
MQ('M17q17', 'Un señor de 80 años que no sabe leer ni escribir llega a la Procuraduría Regional del Chocó para presentar una petición. La entidad tiene un formulario escrito.', 'Desde el enfoque diferencial, lo más adecuado es',
  ('atenderlo de forma preferente y recibir su petición verbal, dejando constancia', 'Correcto.'),
  [('entregarle el formulario y pedirle que lo traiga diligenciado por alguien de su confianza en los próximos días', 'Es una barrera.'),
   ('negarle la atención hasta que venga con un acompañante', 'Es una barrera.'),
   ('pedirle que presente la petición por internet', 'No es accesible para él.')],
  'Ley 1437 de 2011, art. 5, num. 6; Ley 1755 de 2015, art. 15', lib='L1437', d=1, b=3, f='mejor', r='Enfoque diferencial: adaptar la atención a la persona.'),
MQ('M17q18', 'Para tramitar una constancia de residencia, la Procuraduría Provincial de Ibagué le exige a una ciudadana una declaración extrajuicio ante notario en la que conste dónde vive.', 'Esta exigencia',
  ('está prohibida, salvo que una ley la ordene', 'Correcto. Decreto Ley 019 de 2012, art. 7.'),
  [('es válida, porque la declaración extrajuicio da mayor seguridad a la entidad sobre la información que suministra la ciudadana', 'Está prohibida.'),
   ('es válida si la ciudadana no tiene recibos de servicios a su nombre', 'Sigue prohibida.'),
   ('es válida si se cobra a la ciudadana el valor de la notaría', 'Agrava el problema.')],
  'Decreto Ley 019 de 2012, art. 7', lib='D019', d=1, b=2, f='quepasa', r='Prohibido exigir declaraciones extrajuicio.'),
MQ('M17q19', 'Para un trámite, la División Gestión Humana le pide a un exservidor el certificado de antecedentes fiscales de la Contraloría, que la PGN puede consultar en línea.', 'Esta exigencia',
  ('no procede, porque no se puede exigir información que repose en otra entidad pública cuando se puede consultar', 'Correcto. Decreto Ley 019 de 2012, art. 9.'),
  [('procede, porque el certificado es de otra entidad y por eso le corresponde al exservidor tramitarlo y aportarlo', 'Se consulta directamente.'),
   ('procede si el exservidor no tiene internet', 'No es el criterio.'),
   ('procede solo para exservidores de cargos directivos', 'No hay tal distinción.')],
  'Decreto Ley 019 de 2012, art. 9', lib='D019', d=2, b=3, f='quepasa', r='No se pide lo que se puede consultar en otra entidad.'),
MQ('M17q20', 'La jefe de la Procuraduría Regional de Atlántico dice que la rendición de cuentas ya se cumplió porque el año pasado hicieron una audiencia de dos horas.', 'Frente a esta afirmación, debe precisarse que la rendición de cuentas',
  ('es un proceso permanente, que no se agota en un evento', 'Correcto. Ley 1757 de 2015, art. 48.'),
  [('se cumple con una audiencia al año, siempre que en ella se presenten los resultados de la gestión de la regional', 'No se agota en un evento.'),
   ('solo es obligatoria para las entidades territoriales', 'Aplica en general.'),
   ('solo es obligatoria en años de elecciones', 'No.')],
  'Ley 1757 de 2015, art. 48', lib='L1757', d=1, b=3, f='quepasa', r='Rendición de cuentas: permanente.'),
MQ('M17q21', 'Un compañero no entiende la diferencia entre transparencia activa y pasiva.', 'Usted le explica que la transparencia activa es',
  ('publicar información sin que nadie la pida, y la pasiva, responder las solicitudes', 'Correcto. Ley 1712 de 2014.'),
  [('responder las solicitudes de información de los ciudadanos dentro de los términos legales, y la pasiva publicar en la web', 'Está al revés.'),
   ('la que hacen los servidores activos, y la pasiva la de los pensionados', 'Confusión de términos.'),
   ('publicar información reservada con autorización del jefe', 'La reservada no se publica.')],
  'Ley 1712 de 2014, arts. 9 y 24', lib='L1712', d=1, b=2, f='comprension', r='Activa: publicar. Pasiva: responder solicitudes.'),
MQ('M17q22', 'Un reclamo radicado en la Procuraduría Provincial de Cali por la demora en un trámite lleva 18 días hábiles sin respuesta. El auxiliar cree que, como no es una petición, no tiene término.', 'La interpretación correcta es que',
  ('quejas, reclamos y sugerencias se tramitan con los términos del derecho de petición: 15 días', 'Correcto. Ley 1755, art. 14.'),
  [('los reclamos no tienen término, porque no son peticiones en sentido estricto y se responden según la carga de trabajo', 'Son modalidades de petición.'),
   ('los reclamos tienen 30 días, como las consultas', 'No.'),
   ('los reclamos solo se responden si el ciudadano insiste', 'Siempre se responden.')],
  'Ley 1755 de 2015, arts. 13 y 14', lib='L1755', d=1, b=3, f='cuando', r='PQRSD: términos del derecho de petición.'),
MQ('M17q23', 'La jefe de la Oficina de Control Interno de la PGN pregunta qué responsabilidad le asigna la ley frente a la dependencia que atiende quejas, sugerencias y reclamos.', 'La Oficina de Control Interno debe',
  ('vigilar que la atención se preste conforme a las normas y rendir un informe semestral a la administración', 'Correcto. Ley 1474 de 2011, art. 76.'),
  [('responder directamente todas las quejas y reclamos que lleguen a la entidad, porque es la dependencia que evalúa la gestión', 'Vigila; no responde.'),
   ('sancionar a los servidores que no respondan a tiempo', 'No sanciona.'),
   ('aprobar cada respuesta antes de enviarla', 'No coadministra.')],
  'Ley 1474 de 2011, art. 76', lib='L1474', d=2, b=3, f='quien', r='OCI: vigila la atención de PQRS e informa semestralmente.'),
MQ('M17q24', 'En la revisión de la página web de una entidad, se encuentra que no existe ningún enlace para que los ciudadanos presenten quejas, sugerencias o reclamos.', 'Este hallazgo incumple el deber de',
  ('tener en la página web principal un enlace para quejas, sugerencias y reclamos', 'Correcto. Ley 1474 de 2011, art. 76.'),
  [('publicar todos los actos administrativos de carácter general en el diario oficial y en la página web de la entidad', 'Es otro deber.'),
   ('expedir la carta de trato digno', 'Es otro deber.'),
   ('atender 40 horas a la semana', 'Es otro deber.')],
  'Ley 1474 de 2011, art. 76', lib='L1474', d=1, b=2, f='comprension', r='Web: enlace para quejas, sugerencias y reclamos.'),
]

EX = {
'M17q11': '''**La regla.** En la atención de PQRSD (Ley 1474 de 2011, art. 76; política de servicio al ciudadano), la **sugerencia** es una propuesta para **mejorar** el servicio o la gestión.

**Interpretación.** La ciudadana no se queja de una persona ni reclama una falla de su propio trámite: propone una mejora concreta.

**En este caso.** Se clasifica como sugerencia, se responde agradeciendo e informando qué se hará, y se traslada al área que administra la sede.

**Las trampas.** No es queja (no hay conducta de un servidor), ni denuncia (no hay irregularidad), ni reclamo (no hay falla en un trámite suyo).''',
'M17q12': '''**La regla.** La **queja** es la manifestación de inconformidad con la **conducta** o actuación de un servidor en el ejercicio de sus funciones; el **reclamo** se refiere a la prestación deficiente de un **servicio** (política de servicio al ciudadano; Ley 1474, art. 76).

**Interpretación.** Es el caso contrastado de M17q01 (reclamo por demora sin señalar a nadie). Aquí el usuario identifica a un servidor y describe su conducta (grosería y negativa a recibir anexos).

**En este caso.** Es una queja; puede tener consecuencias disciplinarias.

**Las trampas.** Aunque hubo una falla del servicio, el centro del escrito es la conducta del servidor.''',
'M17q13': '''**La regla.** Las **barreras físicas** son los obstáculos materiales, tangibles o construidos que impiden o dificultan el acceso y el uso de los espacios por las personas con discapacidad (Ley 1618 de 2013, art. 2, num. 5).

**Interpretación.** Los escalones sin rampa y la ventanilla alta impiden el acceso. La solución puede incluir ajustes razonables inmediatos (atender en otro punto accesible) y adecuaciones de la sede.

**En este caso.** Es una barrera física.

**Las trampas.** La falta de adecuación puede tener origen actitudinal, pero el obstáculo descrito es físico. No es comunicativo. «Tecnológica» no es categoría de la ley.''',
'M17q14': '''**La regla.** Las **barreras comunicativas** son obstáculos para la expresión y la recepción de información (Ley 1618, art. 2). Los **ajustes razonables** buscan superarlas sin carga desproporcionada. La información debe darse en formatos accesibles (Ley 1712, art. 8).

**Interpretación.** El **Centro de Relevo** (servicio del Estado para personas sordas) permite la comunicación por videollamada con intérprete. La persona también puede preferir comunicarse por escrito.

**En este caso.** Se le atiende con apoyo del Centro de Relevo o por escrito.

**Las trampas.** Exigir un familiar o un intérprete oficial traslada la carga. La PGN no remite lo que le corresponde atender.''',
'M17q15': '''**La regla.** El **lenguaje claro** pide palabras comunes y frases cortas; si se usa un término técnico, se explica. Los formularios deben ser fáciles de diligenciar (política de servicio al ciudadano; Ley 1755, art. 15).

**Interpretación.** Si muchos ciudadanos dejan el formulario a medias, el formulario es una barrera. Preguntas sencillas obtienen la misma información.

**En este caso.** Se propone reformular el formulario con preguntas simples.

**Las trampas.** Los términos legales pueden quedar en el procedimiento interno, no en el formulario del ciudadano. Eliminar el formulario o agregar un glosario largo no resuelve.''',
'M17q16': '''**La regla.** La política de **servicio al ciudadano** de MIPG pide que la entidad atienda por varios canales con **información unificada** y que las interacciones queden **registradas** para su seguimiento.

**Interpretación.** El chat es un canal oficial: lo que se dice ahí compromete a la entidad igual que la ventanilla.

**En este caso.** El auxiliar responde con la misma información oficial y deja registro.

**Las trampas.** Responder distinto por el chat, mandar siempre a la ventanilla o no dejar constancia.''',
'M17q17': '''**La regla.** Las personas en situación de debilidad (adultos mayores, personas con discapacidad, entre otras) tienen **atención especial y preferente** (CPACA, art. 5, num. 6). Las peticiones pueden presentarse **verbalmente**, dejando constancia (Ley 1755, art. 15).

**Interpretación.** El enfoque diferencial adapta la atención a la persona: si no sabe leer ni escribir, el formulario escrito no puede ser un requisito.

**En este caso.** Se le atiende de forma preferente, se recibe la petición verbal y se le lee la constancia.

**Las trampas.** Pedir el formulario diligenciado por otro, exigir acompañante o mandarlo a internet.''',
'M17q18': '''**La regla.** Se prohíbe exigir **declaraciones extrajuicio** como requisito para un trámite, salvo que la ley lo ordene en forma expresa (Decreto Ley 019 de 2012, art. 7).

**Interpretación.** La norma antitrámites parte de la **buena fe** del ciudadano (CP, art. 83): la entidad puede verificar, pero no trasladarle costos notariales.

**En este caso.** La exigencia está prohibida.

**Las trampas.** «Mayor seguridad» no justifica el requisito. La falta de recibos no lo autoriza. Cobrar la notaría lo empeora.''',
'M17q19': '''**La regla.** El Decreto Ley 019 de 2012 (art. 9) prohíbe exigir documentos que ya reposan en la entidad y dispone que **no se podrá exigir el suministro de información que repose en los archivos de otra entidad pública**, cuando pueda obtenerse por los medios de intercambio de información.

**Interpretación.** Si la PGN puede consultar el certificado en línea, pedírselo al exservidor es un trámite innecesario.

**En este caso.** La División consulta el certificado directamente.

**Las trampas.** «Es de otra entidad» es la excusa que la norma eliminó. La conectividad del ciudadano o su antiguo cargo no cambian la regla.''',
'M17q20': '''**La regla.** La **rendición de cuentas** es un **proceso** mediante el cual las entidades informan, explican y dan a conocer los resultados de su gestión, y los someten a diálogo con la ciudadanía. Sus elementos son información, diálogo y responsabilidad (Ley 1757 de 2015, art. 48). Es permanente.

**Interpretación.** La audiencia es una herramienta valiosa, pero la rendición de cuentas incluye publicaciones, espacios de diálogo durante el año y acciones de mejora.

**En este caso.** La afirmación de la jefe es incompleta.

**Las trampas.** Reducirla a un evento, a entidades territoriales o a años electorales.''',
'M17q21': '''**La regla.** La **transparencia activa** es la obligación de **publicar** de manera proactiva la información mínima (estructura, directorio, contratos, presupuesto, planes) sin que nadie la pida (Ley 1712, art. 9). La **transparencia pasiva** es la obligación de **responder** las solicitudes de acceso a la información (Ley 1712, art. 24 y siguientes, con los términos de la Ley 1755).

**Interpretación.** Las dos son complementarias: entre más información se publique, menos solicitudes habrá que responder.

**En este caso.** Activa = publicar; pasiva = responder.

**Las trampas.** Invertirlas o confundirlas con la situación laboral de los servidores. La información reservada no se publica.''',
'M17q22': '''**La regla.** El derecho de petición incluye presentar **quejas, reclamos, sugerencias y denuncias** (Ley 1755, art. 13). Salvo norma especial, toda petición se resuelve en **15 días** (art. 14). Ley 1474 de 2011 (art. 76) ordena que las PQRS se resuelvan dentro de los términos legales.

**Interpretación.** El reclamo de este caso lleva 18 días hábiles: ya está vencido.

**En este caso.** Se responde de inmediato y se revisa por qué se venció.

**Las trampas.** Los reclamos no son ajenos al derecho de petición. No tienen 30 días. Se responden siempre, sin necesidad de insistencia.''',
'M17q23': '''**La regla.** En toda entidad debe existir una dependencia que reciba, tramite y resuelva quejas, sugerencias y reclamos. **«La oficina de control interno deberá vigilar que la atención se preste de acuerdo con las normas legales vigentes y rendirá a la administración de la entidad un informe semestral sobre el particular»** (Ley 1474 de 2011, art. 76).

**Interpretación.** La OCI vigila y evalúa; no responde PQRS (eso es de la dependencia de atención) ni sanciona.

**En este caso.** La OCI hace seguimiento y presenta el informe semestral.

**Las trampas.** Responder, sancionar o aprobar respuestas son funciones que no le corresponden a la OCI.''',
'M17q24': '''**La regla.** La Ley 1474 de 2011 (art. 76) ordena que **en la página web principal** de toda entidad pública exista un **enlace de quejas, sugerencias y reclamos** de fácil acceso, para que los ciudadanos realicen sus comentarios.

**Interpretación.** El canal virtual es obligatorio: no basta con la ventanilla física.

**En este caso.** La entidad debe habilitar el enlace en su página principal.

**Las trampas.** La publicación de actos generales (CPACA, art. 65), la carta de trato digno y las 40 horas de atención son deberes reales, pero distintos.''',
}
