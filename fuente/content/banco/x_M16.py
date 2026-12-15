# -*- coding: utf-8 -*-
"""Banco ampliado v1.3 · M16 El procedimiento administrativo (CPACA) paso a paso (q15-q38)."""
from _h import MQ

QS = [
MQ('M16q15', 'En una actuación de la División Gestión Humana para reconocer una prima, la entidad expidió un auto que ordena pedir certificados a otra entidad antes de decidir. El peticionario, molesto por la demora, presenta reposición contra ese auto.', 'El recurso resulta',
  ('improcedente, porque el auto es un acto de trámite y no decide el fondo', 'Correcto. CPACA, art. 75.'),
  [('procedente, porque contra todos los actos de la administración caben los recursos de reposición y apelación', 'No contra los de trámite.'),
   ('procedente, si se presenta dentro de los 10 días siguientes', 'El término no cambia la naturaleza del acto.'),
   ('improcedente, porque contra los autos solo procede la apelación ante el superior', 'Tampoco procede la apelación.')],
  'Ley 1437 de 2011, art. 75', lib='L1437', d=2, b=3, f='quepasa', r='No hay recursos contra actos de trámite.'),
MQ('M16q16', 'El Procurador General expidió una resolución de carácter general que fija los horarios de atención al público de todas las sedes. Un ciudadano presenta reposición contra ella porque no le conviene el horario.', 'El recurso',
  ('no procede, porque contra los actos de carácter general no hay recursos', 'Correcto. CPACA, art. 75.'),
  [('procede, porque el ciudadano se ve afectado directamente por el horario y tiene derecho a controvertirlo ante la entidad', 'No hay recursos contra actos generales.'),
   ('procede, pero solo la apelación ante el superior', 'Tampoco.'),
   ('procede si el ciudadano demuestra un perjuicio económico', 'No cambia la regla.')],
  'Ley 1437 de 2011, art. 75', lib='L1437', d=2, b=2, f='quepasa', r='No hay recursos contra actos generales.'),
MQ('M16q17', 'La resolución general que fija los nuevos horarios de atención de la PGN ya está firmada. El auxiliar pregunta cómo se da a conocer a los ciudadanos.', 'Los actos administrativos de carácter general',
  ('se publican en el diario oficial o en la gaceta correspondiente y en la página web', 'Correcto. CPACA, art. 65.'),
  [('se notifican personalmente a cada ciudadano interesado, con copia íntegra del acto y los recursos que proceden', 'Los generales se publican.'),
   ('se comunican solo a los servidores de la entidad', 'Deben publicarse.'),
   ('no requieren publicación, porque rigen desde su firma', 'Sin publicación no son obligatorios.')],
  'Ley 1437 de 2011, art. 65', lib='L1437', d=1, b=2, f='quesigue', r='Actos generales: publicación.'),
MQ('M16q18', 'A un servidor le notificaron personalmente una resolución el 1 de septiembre. Los 10 días hábiles para recurrir vencieron el 15 de septiembre. El 17 de septiembre presenta apelación.', 'La autoridad debe',
  ('rechazar el recurso por haberse presentado fuera de término', 'Correcto. CPACA, arts. 76 y 78.'),
  [('tramitarlo, porque la presentación tardía de dos días es un defecto menor que la eficacia obliga a pasar por alto', 'El término es requisito.'),
   ('tramitarlo como revocatoria directa sin informar al servidor', 'No se cambia de oficio la naturaleza.'),
   ('pedirle que explique por escrito la razón del retraso', 'No hay tal trámite.')],
  'Ley 1437 de 2011, arts. 76, 77 y 78', lib='L1437', d=2, b=3, f='cuando', r='Recurso extemporáneo: se rechaza.'),
MQ('M16q19', 'A una contratista le notificaron una resolución que le impone una multa. Quiere que la revise directamente el superior del funcionario que la expidió, sin pasar por reposición.', 'Frente a su intención, es correcto afirmar que',
  ('puede interponer directamente la apelación, sin presentar antes la reposición', 'Correcto. CPACA, art. 76.'),
  [('debe presentar primero la reposición, porque la apelación solo procede como subsidiaria de ella', 'Puede apelar directamente.'),
   ('no puede apelar, porque las multas solo admiten reposición', 'Admiten apelación si hay superior.'),
   ('debe presentar una queja, porque es el recurso ante el superior', 'La queja es cuando rechazan la apelación.')],
  'Ley 1437 de 2011, art. 76', lib='L1437', d=2, b=3, f='quesigue', r='La apelación puede interponerse directamente.'),
MQ('M16q20', 'Un ciudadano interpuso apelación contra una resolución de la Secretaría General. Una semana después, presenta un escrito en el que desiste del recurso porque llegó a un acuerdo.', 'Con la aceptación del desistimiento, el acto',
  ('queda en firme desde el día siguiente a la aceptación', 'Correcto. CPACA, arts. 81 y 87, num. 4.'),
  [('queda sin efectos, porque el desistimiento del recurso equivale a anular el acto recurrido por la entidad', 'El acto sigue vigente.'),
   ('debe resolverse de todas formas por el superior', 'Desistido, no se resuelve.'),
   ('vuelve a quedar sujeto a recursos por otros 10 días', 'No se reabren términos.')],
  'Ley 1437 de 2011, arts. 81 y 87', lib='L1437', d=2, b=3, f='cuando', r='Desistimiento aceptado: firmeza.'),
MQ('M16q21', 'Al resolver una reposición, el funcionario se pronuncia solo sobre uno de los tres argumentos que presentó el recurrente y guarda silencio sobre los otros dos.', 'Esta decisión es deficiente porque',
  ('la decisión del recurso debe ser motivada y resolver todas las peticiones planteadas', 'Correcto. CPACA, art. 80.'),
  [('el funcionario solo puede pronunciarse sobre el argumento principal, y los demás se resuelven en la apelación', 'Debe resolver todo.'),
   ('los recursos no requieren motivación cuando se confirma el acto', 'Siempre se motivan.'),
   ('el recurrente debió presentar un recurso por cada argumento', 'No se exige.')],
  'Ley 1437 de 2011, art. 80', lib='L1437', d=2, b=3, f='quepasa', r='La decisión del recurso resuelve todas las cuestiones.'),
MQ('M16q22', 'En una resolución de la División Gestión Humana que reconoce vacaciones, el apellido del servidor quedó escrito «Gomes» en lugar de «Gómez». La decisión de fondo es correcta.', 'Lo que procede es',
  ('corregir el error formal en cualquier tiempo, sin cambiar el sentido de la decisión, y comunicarlo', 'Correcto. CPACA, art. 45.'),
  [('revocar la resolución y expedir una nueva, porque cualquier error vicia la validez del acto administrativo', 'Basta corregir.'),
   ('esperar a que el servidor interponga reposición para corregirlo', 'Se puede corregir de oficio.'),
   ('dejar el error, porque los actos en firme no pueden modificarse', 'Los errores formales se corrigen.')],
  'Ley 1437 de 2011, art. 45', lib='L1437', d=1, b=3, f='quesigue', r='Errores formales: corregir en cualquier tiempo.'),
MQ('M16q23', 'La Procuraduría Regional de Atlántico debe citar a una persona para notificarle una resolución, pero en el expediente no hay ninguna dirección, teléfono ni correo de ella.', 'Lo que corresponde es',
  ('publicar la citación en la página web o en un lugar de acceso al público de la entidad por 5 días', 'Correcto. CPACA, art. 68.'),
  [('archivar la actuación, porque si no se conoce la dirección del interesado no hay forma de notificarle', 'La ley prevé la publicación.'),
   ('notificarla por correo electrónico a una dirección que se encuentre en internet', 'Requiere autorización.'),
   ('dar por notificada la resolución el día de su firma', 'No hay notificación automática.')],
  'Ley 1437 de 2011, art. 68', lib='L1437', d=2, b=3, f='quesigue', r='Destinatario desconocido: publicar la citación por 5 días.'),
MQ('M16q24', 'Para notificar por aviso a un interesado cuya dirección se desconoce, la Procuraduría Provincial de Tunja publicó el aviso con copia del acto en su página web y en la cartelera por 5 días. El aviso se retiró el viernes 10.', 'La notificación se considera surtida',
  ('al finalizar el día siguiente al retiro del aviso', 'Correcto. CPACA, art. 69, inc. 2.'),
  [('el mismo día en que se publicó el aviso en la página web y en la cartelera de la provincial', 'Se surte después del retiro.'),
   ('cuando el interesado se presente a reclamar el acto', 'No depende de su comparecencia.'),
   ('a los 10 días del retiro, que es el término de los recursos', 'Confunde términos.')],
  'Ley 1437 de 2011, art. 69', lib='L1437', d=3, b=3, f='cuando', r='Aviso publicado: surtido al finalizar el día siguiente al retiro.'),
MQ('M16q25', 'Un ciudadano se presenta a la Procuraduría Regional del Cauca para notificarse de una resolución. El auxiliar le lee la parte resolutiva y le pide que firme la constancia, sin entregarle copia.', 'La notificación personal es deficiente porque',
  ('debe entregarse copia íntegra, auténtica y gratuita del acto e indicar los recursos, ante quién y en qué plazo', 'Correcto. CPACA, art. 67.'),
  [('debe leerse en voz alta todo el acto, incluidos los considerandos, y no solo la parte resolutiva de la decisión', 'Lo que falta es la copia y los recursos.'),
   ('debe cobrarse la copia del acto antes de entregarla', 'Es gratuita.'),
   ('debe hacerse en presencia de un abogado', 'No se exige.')],
  'Ley 1437 de 2011, art. 67', lib='L1437', d=1, b=3, f='quepasa', r='Notificación personal: copia íntegra, auténtica, gratuita y recursos.'),
MQ('M16q26', 'La División Financiera envió por correo electrónico una resolución a un proveedor que nunca autorizó ser notificado por ese medio. El proveedor dice que nunca abrió el correo.', 'Esta notificación',
  ('no es válida, porque la notificación electrónica requiere que el interesado la haya aceptado', 'Correcto. CPACA, art. 56.'),
  [('es válida, porque el correo del proveedor aparece en su página web, que es pública', 'Se requiere aceptación.'),
   ('es válida desde el envío, porque los correos se presumen recibidos', 'No hay tal presunción.'),
   ('es válida si el proveedor contesta cualquier otro correo de la entidad', 'No es aceptación del medio.')],
  'Ley 1437 de 2011, art. 56 (mod. Ley 2080 de 2021)', lib='L2080', d=2, b=3, f='quepasa', r='Notificación electrónica: solo con aceptación.'),
MQ('M16q27', 'En una audiencia pública dentro de una actuación administrativa, el funcionario adopta y lee la decisión ante los asistentes, incluido el interesado.', 'Esta decisión se notifica',
  ('en estrados, de forma verbal, en la misma audiencia', 'Correcto. CPACA, art. 67, inc. final.'),
  [('por aviso, dentro de los 5 días siguientes a la audiencia, con copia íntegra de la decisión adoptada', 'Se notifica en estrados.'),
   ('por citación para notificación personal en la sede', 'No es necesario.'),
   ('por publicación en el diario oficial', 'Es un acto particular.')],
  'Ley 1437 de 2011, art. 67', lib='L1437', d=2, b=2, f='quesigue', r='Decisión en audiencia: notificación en estrados.'),
MQ('M16q28', 'Un ciudadano tiene a su favor un silencio administrativo positivo que una ley especial prevé para su trámite. Quiere hacerlo valer ante otras autoridades.', 'Para invocarlo, debe',
  ('protocolizar la constancia o copia de la petición, junto con una declaración jurada de no haber recibido respuesta', 'Correcto. CPACA, art. 85.'),
  [('pedir a la entidad que expida una resolución reconociendo el silencio positivo, que es el único soporte válido', 'Se protocoliza; no requiere resolución.'),
   ('presentar una tutela para que el juez declare el silencio', 'No es el mecanismo.'),
   ('esperar 3 meses adicionales para que el silencio quede en firme', 'No hay tal término.')],
  'Ley 1437 de 2011, art. 85', lib='L1437', d=3, b=3, f='quesigue', r='Silencio positivo: protocolizar con declaración jurada.'),
MQ('M16q29', 'Pasaron cuatro meses desde que un ciudadano pidió a la División Gestión Humana el reconocimiento de un derecho, sin respuesta. El jefe dice que «ya no hay que responder, porque operó el silencio negativo».', 'El auxiliar debe advertir que',
  ('el silencio negativo no exime a la entidad de su deber de decidir la petición', 'Correcto. CPACA, art. 83.'),
  [('el jefe tiene razón, porque el silencio negativo equivale a una respuesta y la entidad queda liberada de responder', 'No libera del deber de decidir.'),
   ('el silencio negativo obliga a reconocer el derecho', 'Es negativo.'),
   ('la petición se entiende desistida por el ciudadano', 'No hay desistimiento.')],
  'Ley 1437 de 2011, art. 83', lib='L1437', d=2, b=3, f='quepasa', r='El silencio negativo no exime de decidir.'),
MQ('M16q30', 'Una alcaldía expidió un permiso que, aunque es legal, resulta abiertamente contrario al interés público porque pone en riesgo el suministro de agua del municipio. El titular del permiso no ha dado su consentimiento para revocarlo.', 'Sobre la revocatoria directa, es correcto afirmar que',
  ('la causal existe (contrariedad con el interés público), pero al ser un acto particular se requiere el consentimiento del titular', 'Correcto. CPACA, arts. 93, num. 2, y 97.'),
  [('la alcaldía puede revocarlo de inmediato, porque el interés público prevalece sobre cualquier derecho particular del titular', 'Se requiere el consentimiento o demandar.'),
   ('no existe causal, porque el acto es legal', 'La causal 2 no exige ilegalidad.'),
   ('solo puede revocarlo un juez de tutela', 'No es el mecanismo.')],
  'Ley 1437 de 2011, arts. 93 y 97', lib='L1437', d=3, b=4, f='quepasa', r='Causal de interés público; acto particular: consentimiento.'),
MQ('M16q31', 'Un acto que fijó una tarifa de servicio le impuso a un usuario una carga mucho mayor que a los demás, sin ninguna justificación. El usuario pide la revocatoria directa.', 'La causal que puede invocar es',
  ('que el acto le causa un agravio injustificado', 'Correcto. CPACA, art. 93, num. 3.'),
  [('que el acto es manifiestamente contrario a la Constitución, porque toda diferencia de trato es inconstitucional', 'La causal adecuada es el agravio injustificado.'),
   ('que el acto perdió su fuerza ejecutoria', 'No es causal de revocatoria.'),
   ('que el acto no se publicó en el diario oficial', 'Es un tema de eficacia.')],
  'Ley 1437 de 2011, art. 93', lib='L1437', d=2, b=3, f='comprension', r='Agravio injustificado a una persona: causal 3.'),
MQ('M16q32', 'Un ciudadano interpuso reposición contra una resolución alegando que era ilegal. Se la negaron. Ahora pide la revocatoria directa por la misma razón: que el acto es manifiestamente contrario a la ley.', 'Esta solicitud',
  ('es improcedente, porque la revocatoria por esa causal no procede a petición de quien interpuso recursos', 'Correcto. CPACA, art. 94.'),
  [('es procedente, porque la revocatoria directa puede pedirse en cualquier tiempo y por cualquier causal, sin límites', 'Tiene límites.'),
   ('es procedente si la presenta dentro de los 10 días siguientes', 'No es el criterio.'),
   ('es improcedente solo si ya pasó el término de caducidad', 'También por haber recurrido.')],
  'Ley 1437 de 2011, art. 94', lib='L1437', d=3, b=4, f='quepasa', r='Causal 1, a petición: no si interpuso recursos.'),
MQ('M16q33', 'Un ciudadano radicó una solicitud de revocatoria directa ante la Secretaría General. El auxiliar debe anotar en el tablero el término para resolverla.', 'La solicitud de revocatoria directa debe resolverse dentro de',
  ('los 2 meses siguientes a su presentación', 'Correcto. CPACA, art. 95.'),
  [('los 15 días hábiles siguientes, como cualquier petición de interés particular presentada ante la entidad', 'Tiene término especial.'),
   ('los 10 días siguientes, como los recursos', 'No es un recurso.'),
   ('los 4 meses siguientes, como la nulidad y restablecimiento', 'No es el término.')],
  'Ley 1437 de 2011, art. 95', lib='L1437', d=2, b=2, f='cuando', r='Revocatoria: resolver en 2 meses.'),
MQ('M16q34', 'Un juez administrativo decretó la suspensión provisional de una resolución de la entidad mientras decide la demanda. Un funcionario quiere seguir ejecutándola porque «todavía no la han anulado».', 'El auxiliar debe advertir que',
  ('la suspensión provisional hace que el acto pierda su fuerza ejecutoria mientras dure', 'Correcto. CPACA, art. 91, num. 1.'),
  [('el acto sigue siendo ejecutable hasta la sentencia definitiva, porque se presume legal mientras no sea anulado', 'La suspensión impide ejecutarlo.'),
   ('la suspensión solo obliga si la entidad la acepta', 'Es una orden judicial.'),
   ('la suspensión solo aplica a los actos de carácter general', 'Aplica a los actos suspendidos.')],
  'Ley 1437 de 2011, art. 91', lib='L1437', d=2, b=3, f='quepasa', r='Suspensión provisional: pierde ejecutoriedad.'),
MQ('M16q35', 'Una resolución de una entidad se basaba en un decreto que fue anulado por el Consejo de Estado. La entidad todavía no ha ejecutado la resolución.', 'Respecto de la resolución, es correcto afirmar que',
  ('pierde su fuerza ejecutoria, porque desaparecieron sus fundamentos de derecho', 'Correcto. CPACA, art. 91, num. 2.'),
  [('sigue siendo ejecutable, porque la anulación del decreto no afecta automáticamente a la resolución particular', 'Desaparecen sus fundamentos.'),
   ('queda anulada automáticamente por la sentencia', 'Pierde ejecutoriedad; no se anula.'),
   ('debe ejecutarse de inmediato, antes de que alguien la demande', 'No puede ejecutarse.')],
  'Ley 1437 de 2011, art. 91', lib='L1437', d=3, b=4, f='quepasa', r='Desaparecen los fundamentos: pierde ejecutoriedad.'),
MQ('M16q36', 'En un procedimiento administrativo sancionatorio contra un proveedor, la entidad expidió el auto de formulación de cargos. El proveedor presenta apelación contra ese auto.', 'Frente a esta apelación, la entidad debe',
  ('rechazarla, porque contra la formulación de cargos no procede recurso', 'Correcto. CPACA, art. 47.'),
  [('concederla ante el superior, porque la formulación de cargos afecta gravemente los derechos del proveedor investigado', 'No procede recurso.'),
   ('tramitarla como reposición', 'Tampoco procede.'),
   ('suspender el procedimiento hasta que el juez decida', 'No hay tal suspensión.')],
  'Ley 1437 de 2011, art. 47', lib='L1437', d=2, b=3, f='quepasa', r='Formulación de cargos: sin recursos.'),
MQ('M16q37', 'Al proveedor investigado se le notificó la formulación de cargos el 2 de febrero. Pregunta cuánto tiempo tiene para defenderse.', 'El investigado puede presentar descargos y solicitar o aportar pruebas dentro de',
  ('los 15 días siguientes a la notificación de la formulación de cargos', 'Correcto. CPACA, art. 47.'),
  [('los 10 días siguientes, como en los recursos de reposición y apelación contra los actos definitivos', 'El término es de 15 días.'),
   ('los 30 días siguientes, como en las consultas', 'No es el término.'),
   ('cualquier momento antes de la decisión final', 'Hay término.')],
  'Ley 1437 de 2011, art. 47', lib='L1437', d=2, b=2, f='cuando', r='Descargos: 15 días.'),
MQ('M16q38', 'Una entidad quiere sancionar a un contratista por un incumplimiento ocurrido hace tres años y medio. No hay norma especial que fije otro término.', 'La actuación sancionatoria es',
  ('inviable, porque la facultad sancionatoria caduca a los 3 años del hecho', 'Correcto. CPACA, art. 52.'),
  [('viable, porque la entidad puede sancionar en cualquier tiempo mientras el contratista siga vinculado con ella', 'Hay caducidad.'),
   ('viable, si el contratista no alega la caducidad', 'Opera de todos modos.'),
   ('inviable solo si el contratista ya pagó una multa anterior', 'No es el criterio.')],
  'Ley 1437 de 2011, art. 52', lib='L1437', d=2, b=3, f='cuando', r='Potestad sancionatoria: caduca a los 3 años.'),
]

EX = {
'M16q15': '''**La regla.** «No habrá recurso contra los actos de carácter general, ni contra los **de trámite**, preparatorios o de ejecución, excepto en los casos previstos en norma expresa» (CPACA, art. 75). Los recursos proceden contra los actos **definitivos**, los que deciden el fondo o hacen imposible continuar la actuación (art. 43).

**Interpretación.** Si cada auto de trámite admitiera recursos, las actuaciones no avanzarían. Las inconformidades sobre el trámite se plantean al recurrir la decisión final.

**En este caso.** El auto que pide certificados es de trámite: el recurso es improcedente.

**Las trampas.** Creer que todo acto es recurrible. Presentarlo a tiempo no lo vuelve procedente. Tampoco cabe la apelación.''',
'M16q16': '''**La regla.** Contra los **actos de carácter general** no proceden recursos (CPACA, art. 75). Su legalidad se discute ante el juez con el medio de control de **nulidad** (art. 137).

**Interpretación.** Un acto general rige para todos; si cada persona pudiera recurrirlo, nunca quedaría en firme.

**En este caso.** El recurso no procede; el ciudadano puede presentar una petición para sugerir el cambio o, si cree que es ilegal, demandar la nulidad.

**Las trampas.** La afectación personal no vuelve recurrible un acto general. Tampoco procede la apelación. El perjuicio económico no cambia la regla.''',
'M16q17': '''**La regla.** Los **actos de carácter general** no son obligatorios mientras no se publiquen en el **diario oficial** o en la gaceta correspondiente; además, se publican en la página web de la entidad (CPACA, art. 65).

**Interpretación.** La notificación personal es para actos particulares. Los generales llegan a todos por la publicación.

**En este caso.** La resolución se publica en el Diario Oficial y en la página de la PGN, y se divulga en las sedes.

**Las trampas.** Notificar a cada ciudadano es imposible e innecesario. Comunicar solo a los servidores no basta. Sin publicación el acto no es oponible.''',
'M16q18': '''**La regla.** Los recursos se presentan dentro de los **10 días** siguientes a la notificación (CPACA, art. 76). Si el escrito no cumple los requisitos de oportunidad y forma del art. 77, el funcionario debe **rechazarlo** (art. 78).

**Paso a paso.** Notificación: 1 de septiembre → los 10 días hábiles vencen el 15 → el 17 está fuera de término.

**Interpretación.** El término protege la seguridad jurídica: vencido, el acto queda en firme (art. 87).

**En este caso.** Se rechaza por extemporáneo; contra el rechazo de la apelación procede la queja.

**Las trampas.** La eficacia no salva un término vencido. No se convierte de oficio en revocatoria. No hay trámite de explicación.''',
'M16q19': '''**La regla.** «El recurso de apelación **podrá interponerse directamente, o como subsidiario** del de reposición» (CPACA, art. 76). La reposición no es obligatoria.

**Interpretación.** Si la contratista sabe que el funcionario que firmó no cambiará de opinión, puede ir directo al superior.

**En este caso.** Presenta apelación dentro de los 10 días.

**Las trampas.** Creer que la reposición es previa obligatoria. Decir que las multas solo admiten reposición. Confundir la queja con la apelación.''',
'M16q20': '''**La regla.** De los recursos podrá **desistirse** en cualquier tiempo (CPACA, art. 81). El acto queda **en firme** desde el día siguiente a la aceptación del desistimiento (art. 87, num. 4).

**Interpretación.** Al desistir, el recurrente acepta la decisión: el acto queda definitivo en sede administrativa.

**En este caso.** El acto queda en firme desde el día siguiente a la aceptación.

**Las trampas.** Desistir del recurso no anula el acto. El superior ya no resuelve. No se reabren términos.''',
'M16q21': '''**La regla.** La decisión de los recursos debe ser **motivada** y resolver **todas las peticiones** que se hayan planteado, y las que surjan con motivo del recurso (CPACA, art. 80).

**Interpretación.** El recurrente tiene derecho a saber por qué se acepta o rechaza cada argumento. Si el funcionario calla sobre dos, la decisión es incompleta y puede ser cuestionada ante el juez.

**En este caso.** La decisión es deficiente.

**Las trampas.** No se resuelve «solo lo principal». La motivación también aplica cuando se confirma. No se exige un recurso por argumento.''',
'M16q22': '''**La regla.** En cualquier tiempo, de oficio o a petición de parte, se pueden **corregir los errores simplemente formales** contenidos en los actos administrativos (aritméticos, de digitación, de transcripción o de omisión de palabras), **sin que se dé lugar a cambios en el sentido material** de la decisión. La corrección se notifica o comunica (CPACA, art. 45).

**Interpretación.** Un apellido mal escrito no cambia lo decidido: basta corregirlo.

**En este caso.** Se expide la corrección y se comunica al servidor.

**Las trampas.** Revocar es desproporcionado. No hay que esperar un recurso. La firmeza no impide corregir errores formales.''',
'M16q23': '''**La regla.** Si no hay otro medio más eficaz, se envía citación a la dirección del interesado. **«Cuando se desconozca la información sobre el destinatario, la citación se publicará en la página electrónica o en un lugar de acceso al público de la respectiva entidad por el término de cinco (5) días»** (CPACA, art. 68).

**Interpretación.** La ley no deja la actuación bloqueada por falta de dirección: prevé la publicación.

**En este caso.** Se publica la citación en la web y en la cartelera por 5 días.

**Las trampas.** Archivar sin intentar notificar. Usar un correo sin autorización. La notificación no es automática.''',
'M16q24': '''**La regla.** Cuando se desconozca la dirección del destinatario, el **aviso**, con copia íntegra del acto, se publica en la página electrónica y en un lugar de acceso al público de la entidad por **5 días**, «con la advertencia de que la notificación se considerará surtida **al finalizar el día siguiente al retiro del aviso**» (CPACA, art. 69, inc. 2).

**Interpretación.** Es la versión del aviso para cuando no hay a dónde enviarlo: el plazo cuenta desde el retiro, no desde la publicación.

**En este caso.** Se retiró el viernes 10: la notificación queda surtida al finalizar el siguiente día hábil.

**Las trampas.** Contar desde la publicación, esperar la comparecencia o confundir con los 10 días de recursos.''',
'M16q25': '''**La regla.** En la **notificación personal** se entrega al interesado **copia íntegra, auténtica y gratuita** del acto, con anotación de la fecha y hora, los **recursos** que legalmente proceden, las **autoridades** ante quienes deben interponerse y los **plazos** (CPACA, art. 67).

**Interpretación.** Sin copia y sin indicación de recursos, el interesado no puede defenderse bien. Si la notificación es irregular, no produce efectos, salvo conducta concluyente (art. 72).

**En este caso.** Se le entrega copia y se le informan los recursos.

**Las trampas.** Leer todo el acto no reemplaza la copia. La copia es gratuita. No se exige abogado.''',
'M16q26': '''**La regla.** Las autoridades pueden notificar por medios electrónicos **siempre que el administrado haya aceptado** este medio de notificación (CPACA, art. 56, mod. Ley 2080 de 2021).

**Interpretación.** Que el correo sea público no equivale a aceptarlo como canal de notificación. Sin aceptación, la notificación debe hacerse por los medios ordinarios (citación, notificación personal, aviso).

**En este caso.** No es válida; si el proveedor recurre o muestra conocer el acto, podría operar la conducta concluyente (art. 72).

**Las trampas.** Correo público, presunción de recibo o respuesta a otros correos no son aceptación.''',
'M16q27': '''**La regla.** «Las decisiones adoptadas en audiencias públicas serán **notificadas verbalmente en estrados**, debiéndose dejar precisa constancia de las decisiones adoptadas y de la circunstancia de que dichas decisiones quedaron notificadas» (CPACA, art. 67, inc. final).

**Interpretación.** Si el interesado está presente cuando se adopta la decisión, no tiene sentido citarlo después.

**En este caso.** La decisión queda notificada en estrados; los recursos se interponen según las reglas aplicables.

**Las trampas.** El aviso, la citación y la publicación son para otros supuestos.''',
'M16q28': '''**La regla.** La persona que invoque un **silencio administrativo positivo** debe **protocolizar** la constancia o copia de la presentación de la petición, junto con una **declaración jurada** de no haber sido notificada de decisión dentro del término. La escritura y sus copias autorizadas surten los efectos del acto presunto favorable (CPACA, art. 85).

**Interpretación.** El silencio positivo no necesita resolución: la protocolización es el soporte.

**En este caso.** El ciudadano protocoliza ante notario.

**Las trampas.** Exigir resolución. Usar tutela. Inventar términos adicionales.''',
'M16q29': '''**La regla.** El silencio negativo se configura a los **3 meses** sin decisión, pero **no exime de responsabilidad** a las autoridades **ni las libera del deber de decidir** sobre la petición, salvo que el interesado ya haya demandado y se haya notificado el auto admisorio (CPACA, art. 83).

**Interpretación.** El silencio es una herramienta para el ciudadano, no para la entidad: le permite ir al juez, pero la entidad sigue obligada.

**En este caso.** La entidad debe decidir cuanto antes.

**Las trampas.** Creer que el silencio libera a la entidad. Confundirlo con silencio positivo. El ciudadano no desistió.''',
'M16q30': '''**La regla.** Una causal de revocatoria es que el acto **no esté conforme con el interés público o social, o atente contra él** (CPACA, art. 93, num. 2); no exige que sea ilegal. Pero si el acto es **particular**, se requiere el **consentimiento previo, expreso y escrito** del titular; si no lo da, la autoridad debe demandarlo (art. 97).

**Interpretación.** El interés público justifica revisar el acto, pero no autoriza a desconocer el derecho del titular sin su consentimiento o sin juez.

**En este caso.** Hay causal, pero se necesita consentimiento o demandar.

**Las trampas.** Revocar de inmediato. Creer que la causal exige ilegalidad. Usar tutela.''',
'M16q31': '''**La regla.** El art. 93 del CPACA prevé tres causales de revocatoria directa: (1) oposición manifiesta a la Constitución o la ley; (2) no conformidad con el interés público o social; (3) **agravio injustificado a una persona**.

**Interpretación.** El caso describe una carga desproporcionada e injustificada para un usuario: encaja de forma directa en la causal 3, sin necesidad de argumentar inconstitucionalidad manifiesta.

**En este caso.** La causal es el agravio injustificado.

**Las trampas.** No toda diferencia es «manifiestamente» inconstitucional. La pérdida de ejecutoriedad no es causal de revocatoria. La falta de publicación es un tema de eficacia.''',
'M16q32': '''**La regla.** La revocación directa de los actos administrativos **a solicitud de parte** no procede **por la causal del numeral 1 del art. 93** (contrariedad manifiesta con la Constitución o la ley) **cuando el peticionario haya interpuesto los recursos** contra el acto, ni cuando haya operado la caducidad del medio de control (CPACA, art. 94).

**Interpretación.** Quien ya discutió la legalidad mediante recursos no puede reabrir la misma discusión por la vía de la revocatoria: debe acudir al juez.

**En este caso.** La solicitud es improcedente.

**Las trampas.** La revocatoria no es ilimitada. No hay término de 10 días. Haber recurrido basta para la improcedencia por esa causal.''',
'M16q33': '''**La regla.** Las solicitudes de revocatoria directa deben resolverse por la autoridad competente **dentro de los dos (2) meses** siguientes a su presentación; contra la decisión no procede recurso (CPACA, art. 95).

**Interpretación.** La revocatoria tiene su propio término, distinto del derecho de petición general (15 días) y de los recursos.

**En este caso.** Se registran 2 meses en el tablero.

**Las trampas.** Aplicar los 15 días de la petición general, los 10 de los recursos o los 4 meses de la nulidad y restablecimiento.''',
'M16q34': '''**La regla.** Los actos administrativos en firme son obligatorios mientras no hayan sido anulados por la jurisdicción, pero **pierden su obligatoriedad y no pueden ser ejecutados** cuando sean **suspendidos provisionalmente** por la jurisdicción de lo contencioso administrativo (CPACA, art. 91, num. 1).

**Interpretación.** La suspensión provisional es una medida cautelar: mientras dura, el acto no se ejecuta, aunque no se haya anulado.

**En este caso.** El funcionario no puede ejecutar la resolución.

**Las trampas.** La presunción de legalidad cede ante la suspensión. La orden judicial no depende de la aceptación de la entidad. Aplica a actos particulares y generales.''',
'M16q35': '''**La regla.** Los actos pierden su fuerza ejecutoria **cuando desaparezcan sus fundamentos de hecho o de derecho** (CPACA, art. 91, num. 2). Es el llamado decaimiento del acto.

**Interpretación.** Si el decreto en que se apoyaba la resolución fue anulado, la resolución se queda sin base jurídica: no se anula automáticamente, pero ya no puede ejecutarse.

**En este caso.** La resolución pierde fuerza ejecutoria.

**Las trampas.** Creer que nada cambia. Confundir pérdida de ejecutoriedad con anulación. Apurar la ejecución.''',
'M16q36': '''**La regla.** En el procedimiento administrativo sancionatorio, si hay mérito, la autoridad **formula cargos** mediante acto que se notifica personalmente; **contra esta decisión no procede recurso** (CPACA, art. 47).

**Interpretación.** La formulación de cargos es un acto de trámite: abre la etapa de defensa, no decide. La defensa se ejerce con descargos y pruebas.

**En este caso.** Se rechaza la apelación y se le recuerda el término para descargos.

**Las trampas.** La gravedad no vuelve recurrible el acto. Tampoco procede reposición. No hay suspensión por la apelación improcedente.''',
'M16q37': '''**La regla.** Los investigados pueden, **dentro de los quince (15) días siguientes** a la notificación de la formulación de cargos, presentar los **descargos** y solicitar o aportar las pruebas que pretendan hacer valer (CPACA, art. 47).

**Interpretación.** El término de descargos es más amplio que el de los recursos porque es la oportunidad central de defensa.

**En este caso.** El proveedor tiene 15 días hábiles desde el 2 de febrero.

**Las trampas.** Confundir con los 10 días de los recursos o con los 30 de las consultas. No es en cualquier momento.''',
'M16q38': '''**La regla.** Salvo lo dispuesto en leyes especiales, **la facultad que tienen las autoridades para imponer sanciones caduca a los tres (3) años** de ocurrido el hecho, la conducta u omisión que pudiere ocasionarlas; en ese término el acto sancionatorio debe haber sido expedido y notificado (CPACA, art. 52).

**Interpretación.** La caducidad sancionatoria protege la seguridad jurídica: la administración no puede tener indefinidamente la amenaza de sanción.

**En este caso.** Pasaron tres años y medio: la actuación es inviable.

**Las trampas.** No hay sanción en cualquier tiempo. La caducidad opera aunque no se alegue. No depende de multas anteriores.''',
}
