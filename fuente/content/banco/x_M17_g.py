# -*- coding: utf-8 -*-
"""Banco v1.5 · M17 Servicio al ciudadano. Casos propios en estilo calibrado (q31-q35).
Ley 1437 de 2011 (CPACA), arts. 7, 8 y 9, verificados en el normograma de la Procuraduría (apps.procuraduria.gov.co)."""
from _h import MQ

QS = [
MQ('M17q31', 'Una señora entrega en la ventanilla de la Procuraduría Provincial de Zipaquirá una petición escrita contra una alcaldía y pide que le den una constancia de que la recibieron. El servidor que atiende recibe el documento, pero le dice que «aquí no se dan constancias; si quiere, vuelva en quince días a preguntar». El auxiliar escucha la conversación.',
   'De acuerdo con las prohibiciones que el CPACA establece para las autoridades, la respuesta del servidor',
  ('no se ajusta a la ley, porque está prohibido negarse a recibir peticiones o a expedir constancias sobre ellas, cualquiera que sea el medio', 'Ley 1437 de 2011, art. 9, num. 1.'),
  [('se ajusta a la ley, porque la constancia de recibo solo se expide cuando la petición se presenta por medios electrónicos', 'La prohibición cubre cualquier medio de presentación.'),
   ('se ajusta a la ley, siempre que la petición quede radicada en el sistema interno, aunque la ciudadana no reciba ningún soporte', 'La constancia es para el peticionario; negarla está prohibido.'),
   ('no se ajusta a la ley, porque la entidad tenía que resolver la petición de inmediato, en el mismo momento de recibirla', 'La ley da términos para resolver; lo que no admite es negar la constancia.')],
  'Ley 1437 de 2011, art. 9, num. 1', lib='L1437', d=1, b=3, f='quepasa',
  r='Prohibido negarse a recibir peticiones o a dar constancia de recibo.'),

MQ('M17q32', 'Para tramitar una certificación que expide una entidad territorial, la jefe de la oficina decide exigir, además de los documentos que señala la norma del trámite, una «carta de recomendación de un concejal» como garantía de seriedad. Un ciudadano se queja ante la Procuraduría Provincial y el auxiliar revisa el caso.',
   'De acuerdo con las prohibiciones que el CPACA establece para las autoridades, el auxiliar debe anotar que la exigencia',
  ('es contraria a la ley, porque las autoridades no pueden exigir documentos no previstos legalmente ni crear requisitos adicionales', 'Ley 1437 de 2011, art. 9, num. 5.'),
  [('es válida, porque cada jefe de oficina puede agregar requisitos a los trámites que administra si lo hace por escrito y de buena fe', 'Un jefe no puede crear requisitos que la ley no prevé.'),
   ('es válida, siempre que la carta se pida solo a los ciudadanos que no son conocidos por los servidores de la oficina que atiende', 'Además de ilegal, sería un trato desigual.'),
   ('es contraria a la ley solo si el concejal cobra por la carta, porque lo que se prohíbe es que el trámite tenga un costo adicional', 'El requisito es ilegal aunque sea gratuito.')],
  'Ley 1437 de 2011, art. 9, num. 5', lib='L1437', d=1, b=3, f='quepasa',
  r='Ningún requisito que la ley no prevea.'),

MQ('M17q33', 'Una gobernación prepara una resolución de carácter general que cambiará los requisitos para obtener un permiso que piden muchos comerciantes. El secretario quiere expedirla al día siguiente, sin darla a conocer antes, «para evitar presiones». La Procuraduría Regional, en su función preventiva, revisa el procedimiento.',
   'De acuerdo con el deber de información al público que establece el CPACA para las autoridades, la gobernación debe',
  ('dar a conocer el proyecto de regulación, con sus fundamentos, y fijar un plazo para que la ciudadanía presente observaciones', 'Ley 1437 de 2011, art. 8, num. 8.'),
  [('expedir la resolución de inmediato, porque los actos generales solo se publican después de firmados y nunca antes, durante su preparación', 'El proyecto también se da a conocer antes de expedirse.'),
   ('consultar solo a los comerciantes que tengan el permiso vigente, porque los demás ciudadanos no tienen interés en la regulación', 'La ley habla de información al público en general.'),
   ('enviar el proyecto a la Procuraduría para que lo apruebe, porque ningún acto general puede expedirse sin la autorización previa del órgano de control', 'La Procuraduría no aprueba los actos de las gobernaciones.')],
  'Ley 1437 de 2011, art. 8, num. 8', lib='L1437', d=2, b=3, f='mejor',
  r='Proyectos de regulación: publicar con sus fundamentos y abrir plazo para observaciones.'),

MQ('M17q34', 'En la sede de la Procuraduría Provincial de Valledupar, los lunes se forma una fila larga y desordenada; varias personas discuten porque otras se adelantan, y algunos se van sin ser atendidos. El coordinador le pide al auxiliar que proponga una medida que ordene la atención de las peticiones y quejas.',
   'De acuerdo con los deberes de las autoridades en la atención al público que fija el CPACA, la medida más adecuada es',
  ('establecer un sistema de turnos para ordenar la atención de peticiones, quejas, denuncias o reclamos, con atención preferente', 'Ley 1437 de 2011, art. 7, num. 4.'),
  [('atender los lunes solo a quienes traigan una cita previa por correo electrónico, y devolver a las demás personas para otro día', 'Cerrar la atención presencial a quien llega no ordena la fila; la restringe.'),
   ('pedir apoyo a la Policía para que retire de la sede a quienes discutan en la fila, aunque eso retrase la atención de los demás', 'La medida pedida es ordenar la atención, no retirar usuarios.'),
   ('atender primero a quienes presenten quejas contra servidores públicos, porque esas tienen prelación sobre cualquier otra solicitud', 'No hay esa prelación; la preferente es por condición de la persona.')],
  'Ley 1437 de 2011, art. 7, num. 4', lib='L1437', d=1, b=3, f='mejor',
  r='Para ordenar la atención: sistema de turnos.'),

MQ('M17q35', 'El apoderado de un servidor investigado pide consultar un expediente disciplinario en la Procuraduría Provincial de Montería. La única mesa disponible está en el pasillo, frente a la fila de usuarios, y el auxiliar propone prestarle el expediente para que lo revise en su oficina y lo devuelva al día siguiente.',
   'De acuerdo con los deberes de las autoridades en la atención al público que fija el CPACA, la actuación adecuada es',
  ('habilitar un espacio adecuado dentro de la sede para que el apoderado consulte el expediente, sin que este salga de la oficina', 'Ley 1437 de 2011, art. 7, num. 9.'),
  [('prestarle el expediente hasta el día siguiente, porque el apoderado tiene derecho a conocerlo y así lo revisa con tranquilidad', 'El expediente no sale de la sede.'),
   ('negarle la consulta hasta que haya una sala disponible, porque la entidad solo debe permitir la revisión en condiciones ideales', 'La falta de sala no justifica negar el acceso.'),
   ('dejarlo consultar en la mesa del pasillo, porque la ley solo exige permitir la consulta y no regula las condiciones del lugar', 'La ley pide espacios adecuados.')],
  'Ley 1437 de 2011, art. 7, num. 9', lib='L1437', d=2, b=3, f='mejor',
  r='Consulta de expedientes: en un espacio adecuado de la sede, sin sacarlos.'),
]

EX = {
'M17q31': "**La regla.** La Ley 1437 de 2011, art. 9, num. 1, prohíbe a las autoridades negarse a recibir las peticiones o a expedir constancias sobre las mismas. El art. 7 les impone dar trato respetuoso, considerado y diligente a todas las personas. **Interpretación.** La constancia de recibo protege al peticionario: con ella prueba cuándo presentó la petición y desde cuándo corre el término para responder. Recibir el escrito y negar la constancia sigue siendo una conducta prohibida. **En este caso.** El servidor debe expedir la constancia o entregar el radicado. **Las trampas.** Limitar la constancia a lo electrónico; creer que basta con el registro interno; confundir la constancia con la respuesta inmediata.",
'M17q32': "**La regla.** La Ley 1437 de 2011, art. 9, num. 5, prohíbe a las autoridades exigir documentos no previstos legalmente o crear requisitos adicionales a los que la ley establece. El Decreto Ley 019 de 2012 desarrolla la misma idea para los trámites. **Interpretación.** Los requisitos de un trámite son los que fija la norma; ni la buena fe ni la forma escrita autorizan a un jefe a crear otros. Pedir una recomendación política, además, abre la puerta a tratos desiguales. **En este caso.** La exigencia es contraria a la ley y debe retirarse. **Las trampas.** Dar al jefe la facultad de crear requisitos; aplicarlos solo a algunos; creer que lo gratuito es legal.",
'M17q33': "**La regla.** La Ley 1437 de 2011, art. 8, num. 8, impone a las autoridades el deber de mantener a disposición de todas las personas información completa y actualizada, y en particular dar a conocer los proyectos específicos de regulación y la información en que se fundamenten, con el objeto de recibir opiniones, sugerencias o propuestas alternativas, para lo cual deben señalar el plazo dentro del cual se podrán presentar observaciones y dejar registro público de ellas. **Interpretación.** La publicación previa permite la participación de los afectados. **En este caso.** La gobernación debe publicar el proyecto y abrir el plazo. **Las trampas.** Creer que solo se publica lo firmado; limitarlo a un grupo; inventar una aprobación previa de la Procuraduría.",
'M17q34': "**La regla.** La Ley 1437 de 2011, art. 7, num. 4, impone a las autoridades establecer un sistema de turnos acorde con las necesidades del servicio y las nuevas tecnologías, para la ordenada atención de peticiones, quejas, denuncias o reclamos, sin perjuicio de la atención preferente a personas en situación de discapacidad, niños, gestantes, adultos mayores y quienes estén en estado de indefensión. **Interpretación.** El turno respeta el orden de llegada y deja a salvo la atención preferente. **En este caso.** La medida es implementar los turnos. **Las trampas.** Exigir cita previa y devolver a quien llega; acudir a la Policía en lugar de organizar; inventar una prelación por tipo de solicitud.",
'M17q35': "**La regla.** La Ley 1437 de 2011, art. 7, num. 9, impone a las autoridades habilitar espacios idóneos para la consulta de expedientes y documentos, así como para la atención cómoda y ordenada del público. La Ley 1952 de 2019, art. 38, exige custodiar los documentos que estén bajo cuidado del servidor. **Interpretación.** El derecho a consultar se garantiza dentro de la sede y en condiciones adecuadas; el expediente no sale de la oficina. **En este caso.** El auxiliar debe gestionar un espacio apropiado para la consulta, con la reserva propia de lo disciplinario. **Las trampas.** Prestar el expediente; negar la consulta por falta de sala; aceptar un lugar inadecuado.",
}
