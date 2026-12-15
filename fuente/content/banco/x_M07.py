# -*- coding: utf-8 -*-
"""Banco ampliado v1.3 · M07 Atención al usuario y derecho de petición (q15-q40)."""
from _h import MQ

QS = [
MQ('M07q15', 'El lunes 3 de agosto de 2026 se radica en la Procuraduría Regional de Instrucción de Santander una petición de interés particular. En ese mes son festivos el viernes 7 de agosto y el lunes 17 de agosto. El auxiliar debe anotar en el tablero la fecha de vencimiento.', 'Contando días hábiles desde el día siguiente a la radicación, el término de 15 días vence el',
  ('miércoles 26 de agosto', 'Correcto. Del 4 al 26 de agosto hay 15 días hábiles, descontando fines de semana y los festivos del 7 y el 17.'),
  [('lunes 24 de agosto, porque los festivos no se descuentan cuando caen en lunes o viernes', 'Todos los festivos se descuentan.'),
   ('martes 18 de agosto, porque los 15 días se cuentan como días calendario desde la radicación', 'Son días hábiles.'),
   ('viernes 28 de agosto, porque el término empieza a contar el lunes siguiente a la radicación', 'Empieza al día siguiente de la radicación.')],
  'Ley 1755 de 2015, art. 14', lib='L1755', d=3, b=3, f='calculo', r='15 días hábiles, desde el día siguiente, sin fines de semana ni festivos.'),
MQ('M07q16', 'Un ciudadano radica en la Procuraduría Provincial de Armenia, el miércoles 4 de marzo de 2026, una solicitud de copia de un informe preventivo. No hay festivos en las dos semanas siguientes.', 'El plazo de 10 días hábiles para responder vence el',
  ('miércoles 18 de marzo', 'Correcto. Del jueves 5 al miércoles 18 hay 10 días hábiles.'),
  [('sábado 14 de marzo, porque se cuentan 10 días calendario desde el día siguiente a la radicación', 'Son días hábiles.'),
   ('martes 17 de marzo, porque el día de la radicación cuenta como el primer día del término', 'Se cuenta desde el día siguiente.'),
   ('miércoles 25 de marzo, porque las solicitudes de copias tienen 15 días como toda petición', 'Las de documentos tienen 10 días.')],
  'Ley 1755 de 2015, art. 14, num. 1', lib='L1755', d=2, b=3, f='calculo', r='Documentos: 10 días hábiles.'),
MQ('M07q17', 'Un alcalde pide a la Procuraduría Regional de Boyacá un concepto sobre si puede contratar a un exconcejal del mismo municipio. Es una consulta sobre materias a cargo de la PGN. El auxiliar debe registrar el término en el tablero.', 'Por tratarse de una consulta, el término es de',
  ('30 días hábiles', 'Correcto. Ley 1755, art. 14, num. 2.'),
  [('10 días hábiles, porque la consulta la presenta una autoridad y no un particular', 'El término entre autoridades (art. 30) aplica a información o documentos, no a consultas.'),
   ('15 días hábiles, porque toda petición tiene el mismo término general, sin excepción', 'La consulta tiene término especial.'),
   ('3 meses, porque es el tiempo que tarda en configurarse el silencio administrativo negativo', 'El silencio no fija el término de respuesta.')],
  'Ley 1755 de 2015, art. 14, num. 2', lib='L1755', d=2, b=3, f='cuando', r='Consulta: 30 días.'),
MQ('M07q18', 'Una petición general radicada en la Secretaría General venció ayer sin respuesta. Hoy, el abogado responsable le pide al auxiliar que envíe un oficio al peticionario diciéndole que se ampliará el plazo por 15 días más, «para quedar cubiertos».', 'Ese oficio',
  ('no sirve para ampliar el plazo, porque el aviso de ampliación debe enviarse antes del vencimiento', 'Correcto. Ley 1755, art. 14, par.'),
  [('sirve, siempre que la ampliación no supere el doble del término inicialmente previsto', 'El límite del doble aplica a un aviso oportuno.'),
   ('sirve, porque informar al peticionario siempre sanea la demora en la respuesta', 'Avisar tarde no sanea.'),
   ('sirve, si el jefe de la dependencia lo firma y explica las razones de la demora', 'La firma no cambia la oportunidad.')],
  'Ley 1755 de 2015, art. 14, parágrafo', lib='L1755', d=2, b=3, f='cuando', r='Ampliación: avisar antes de vencer.'),
MQ('M07q19', 'En la División Financiera, una petición general de 15 días no se podrá resolver a tiempo porque se requiere información de un banco. Faltan cinco días para vencer. El abogado propone avisarle al peticionario que la respuesta llegará en 45 días hábiles adicionales.', 'Frente a esta propuesta, el auxiliar debe advertir que',
  ('el nuevo plazo no puede exceder el doble del inicialmente previsto, es decir, 30 días para una petición de 15', 'Correcto. Ley 1755, art. 14, par.'),
  [('el plazo puede ser el que la dependencia considere razonable, siempre que lo avise antes', 'Hay un límite: el doble.'),
   ('el nuevo plazo no puede pasar de 15 días, porque la ampliación es igual al término inicial', 'El límite es el doble, no igual.'),
   ('la ampliación solo procede para consultas de 30 días, no para peticiones generales de 15', 'Aplica a todas las peticiones.')],
  'Ley 1755 de 2015, art. 14, parágrafo', lib='L1755', d=2, b=3, f='cuando', r='Ampliación máxima: el doble del término inicial.'),
MQ('M07q20', 'Hace 25 días, la Procuraduría Provincial de Cali le pidió a un peticionario que completara su solicitud. Hoy el peticionario escribe diciendo que necesita más tiempo para conseguir un documento del notario.', 'Frente a esta solicitud, lo que procede es',
  ('concederle una prórroga hasta por un término igual al inicial, porque la pidió antes de que venciera el mes', 'Correcto. Ley 1755, art. 17.'),
  [('negársela y declarar el desistimiento tácito, porque la ley no permite ampliar el mes', 'Sí permite una prórroga a solicitud.'),
   ('concederle todo el tiempo que necesite, porque el término está suspendido mientras completa', 'La prórroga tiene límite.'),
   ('archivar la petición y pedirle que la presente nuevamente cuando tenga el documento', 'Puede pedir prórroga.')],
  'Ley 1755 de 2015, art. 17', lib='L1755', d=2, b=3, f='cuando', r='Incompleta: 1 mes, prorrogable por otro igual si lo pide.'),
MQ('M07q21', 'Una ciudadana que presentó una queja contra un funcionario de un hospital escribe a la Procuraduría Regional de Córdoba diciendo que desiste de su queja porque «ya se arregló con él». La regional considera que los hechos son graves y afectan a otros pacientes.', 'Frente al desistimiento, la regional',
  ('puede continuar de oficio la actuación si la considera necesaria por razones de interés público, mediante resolución motivada', 'Correcto. Ley 1755, art. 18.'),
  [('debe archivar la actuación, porque el desistimiento de la peticionaria la obliga a terminarla', 'Puede continuar de oficio.'),
   ('no puede aceptar el desistimiento, porque las quejas no admiten desistimiento en ningún caso', 'El desistimiento sí se admite.'),
   ('debe pedirle a la peticionaria que justifique por escrito las razones del arreglo con el funcionario', 'No es requisito.')],
  'Ley 1755 de 2015, art. 18', lib='L1755', d=2, b=4, f='quepasa', r='Desistimiento expreso; la entidad puede seguir de oficio por interés público.'),
MQ('M07q22', 'Llega a la Procuraduría Provincial de Ibagué un escrito de tres páginas en el que no se entiende qué pide el ciudadano: mezcla quejas sobre su vecino, una deuda con un banco y comentarios sobre la política nacional.', 'Lo que corresponde es',
  ('devolverlo al interesado para que lo aclare dentro de los 10 días siguientes; si no lo hace, se archiva', 'Correcto. Ley 1755, art. 19.'),
  [('archivarlo de inmediato, porque una petición que no se entiende no genera obligación de responder', 'Primero se devuelve para aclarar.'),
   ('responder sobre todos los temas mencionados, porque la entidad debe pronunciarse de fondo', 'No se puede responder lo que no se entiende.'),
   ('remitirlo al banco, porque uno de los temas es una deuda financiera', 'No se sabe qué pide.')],
  'Ley 1755 de 2015, art. 19', lib='L1755', d=2, b=3, f='quesigue', r='Petición oscura: devolver para aclarar en 10 días.'),
MQ('M07q23', 'Un ciudadano presenta por cuarta vez en la Secretaría General la misma petición, con los mismos argumentos y sin documentos nuevos. La entidad ya le respondió de fondo las tres veces anteriores.', 'La entidad puede',
  ('remitirse a las respuestas anteriores, porque se trata de una petición reiterativa ya resuelta', 'Correcto. Ley 1755, art. 19.'),
  [('rechazarla por irrespetuosa, porque insistir tanto es una falta de respeto con la entidad', 'Insistir no es irrespeto.'),
   ('abstenerse de responder, porque las peticiones repetidas no generan ningún término', 'Debe responder, aunque sea remitiéndose a lo anterior.'),
   ('iniciar una actuación disciplinaria contra el ciudadano por abuso del derecho de petición', 'No es procedente.')],
  'Ley 1755 de 2015, art. 19', lib='L1755', d=2, b=3, f='quepasa', r='Reiterativa ya resuelta: remitirse a la respuesta anterior.'),
MQ('M07q24', 'Llega a la Procuraduría Regional del Atlántico un escrito que, en lugar de pedir algo, insulta con palabras soeces y amenazas a los servidores de la regional, sin formular ninguna solicitud concreta.', 'Frente a este escrito, la entidad',
  ('puede rechazarlo, porque toda petición debe ser respetuosa, so pena de rechazo', 'Correcto. Ley 1755, art. 19.'),
  [('debe responderlo de fondo, porque toda petición escrita genera la obligación de responder', 'La petición irrespetuosa se puede rechazar.'),
   ('debe devolverlo para que el remitente lo corrija en 10 días, como una petición oscura', 'No es oscura: es irrespetuosa.'),
   ('debe archivarlo sin radicar, porque los insultos no son comunicaciones oficiales', 'Se radica y se decide su rechazo.')],
  'Ley 1755 de 2015, art. 19', lib='L1755', d=2, b=3, f='contrastado', r='Irrespetuosa: se puede rechazar (el mal genio no basta).'),
MQ('M07q25', 'Un señor le explica en voz alta al auxiliar de la Procuraduría Provincial de Tunja que quiere que le arreglen la vía de su vereda. La Procuraduría no es competente para eso.', 'Como la petición es verbal, el auxiliar debe',
  ('informarle de inmediato que la PGN no es competente y orientarlo sobre la autoridad que sí lo es', 'Correcto. Ley 1755, art. 21.'),
  [('radicarla y remitirla dentro de los 5 días siguientes a la alcaldía, con copia al ciudadano', 'Eso es para la petición escrita.'),
   ('pedirle que la presente por escrito para poder remitirla a la autoridad competente', 'No se exige escrito.'),
   ('decirle que la Procuraduría no atiende ese tipo de solicitudes, sin más explicaciones', 'Debe orientarlo.')],
  'Ley 1755 de 2015, art. 21', lib='L1755', d=1, b=3, f='contrastado', r='Sin competencia y verbal: informar de inmediato.'),
MQ('M07q26', 'Un ciudadano pide en un solo escrito a la Procuraduría Regional de Sucre dos cosas: copia de un informe preventivo que elaboró la regional y el pago de una indemnización por un accidente con un vehículo de la gobernación.', 'Frente a esta petición, lo correcto es',
  ('responder lo que es de competencia de la Procuraduría y remitir lo demás a la autoridad competente, informándolo al ciudadano', 'Correcto. Ley 1755, arts. 14 y 21.'),
  [('remitir toda la petición a la gobernación, porque una de las solicitudes es de su competencia', 'Lo propio se responde.'),
   ('devolver el escrito para que el ciudadano presente dos peticiones separadas', 'No se puede exigir.'),
   ('responder solo la copia y no decir nada sobre la indemnización, porque no es competencia de la PGN', 'Debe remitir esa parte.')],
  'Ley 1755 de 2015, arts. 14 y 21', lib='L1755', d=2, b=4, f='mejor', r='Competencia parcial: responder lo propio y remitir lo ajeno.'),
MQ('M07q27', 'Una adolescente de 15 años llega sola a la Procuraduría Provincial de Cali para presentar una petición contra el colegio público que le negó el cupo. El auxiliar duda si puede recibirla sin un adulto.', 'Lo correcto es',
  ('recibirla y tramitarla, porque los menores pueden presentar directamente peticiones para el ejercicio de sus derechos', 'Correcto. Ley 1755, art. 13; C-951 de 2014.'),
  [('pedirle que regrese con sus padres, porque los menores no tienen capacidad para presentar peticiones', 'Sí pueden presentarlas.'),
   ('recibirla, pero sin radicarla hasta que un adulto la firme como representante', 'No se exige.'),
   ('remitirla al ICBF, que es la única entidad que atiende peticiones de menores de edad', 'Cualquier autoridad debe recibirla.')],
  'Ley 1755 de 2015, art. 13; Corte Constitucional, C-951 de 2014', lib='L1755', d=2, b=3, f='quesigue', r='Los menores pueden presentar peticiones directamente.'),
MQ('M07q28', 'Una periodista de un diario regional pide a la Procuraduría Regional del Cauca información sobre el número de investigaciones abiertas por el plan de alimentación escolar, para publicar un reportaje.', 'Sobre el trámite, la ley establece que la petición de un periodista para el ejercicio de su actividad',
  ('se tramita de manera preferencial', 'Correcto. Ley 1755, art. 20.'),
  [('se tramita como cualquier petición, sin ninguna diferencia respecto de las demás que lleguen ese día', 'Tiene trámite preferencial.'),
   ('debe pasar primero por la Oficina de Prensa, que decide si la responde en cualquier tiempo', 'Prensa puede ayudar, pero los términos y la preferencia aplican.'),
   ('solo procede si el medio de comunicación presenta su certificado de existencia y representación legal', 'Requisito inventado.')],
  'Ley 1755 de 2015, art. 20', lib='L1755', d=2, b=2, f='cuando', r='Periodistas: trámite preferencial.'),
MQ('M07q29', 'Un ciudadano llega a la Procuraduría Regional de Chocó con una petición: su hijo necesita una cirugía urgente que la EPS no autoriza y el médico dice que, si no se hace en dos días, su vida corre peligro.', 'Además de tramitar la petición, la autoridad debe',
  ('adoptar de inmediato las medidas de urgencia que estén a su alcance para conjurar el peligro', 'Correcto. Ley 1755, art. 20.'),
  [('esperar el término de 15 días, porque la urgencia la debe resolver la EPS y no la Procuraduría', 'La ley exige medidas de urgencia.'),
   ('rechazar la petición, porque los asuntos de salud son de competencia exclusiva de la Supersalud', 'La PGN puede actuar preventivamente.'),
   ('pedir al ciudadano que presente primero una tutela, como requisito previo para atenderlo', 'No es requisito.')],
  'Ley 1755 de 2015, art. 20', lib='L1755', d=2, b=4, f='mejor', r='Vida o integridad en peligro: medidas de urgencia inmediatas.'),
MQ('M07q30', 'A una petición sobre el estado de una queja, la Procuraduría Provincial de Armenia respondió dentro del término con un oficio que dice: «Su solicitud está siendo revisada y pronto le daremos respuesta».', 'Esta respuesta',
  ('no cumple, porque la respuesta debe ser de fondo, clara, precisa y congruente con lo pedido', 'Correcto. Ley 1755, art. 13; jurisprudencia constitucional.'),
  [('cumple, porque se envió dentro del término de 15 días hábiles previsto en la ley', 'Responder a tiempo no basta si no es de fondo.'),
   ('cumple, siempre que se le indique al ciudadano un número de contacto para consultar el avance', 'Sigue sin ser de fondo.'),
   ('cumple, porque la ley solo exige que se acuse recibo de la petición dentro del término', 'Exige respuesta de fondo.')],
  'Ley 1755 de 2015, art. 13', lib='L1755', d=1, b=3, f='quepasa', r='«Estamos revisando» no es respuesta de fondo.'),
MQ('M07q31', 'La Procuraduría Regional de Boyacá firmó la respuesta de fondo a una petición el último día del término, pero la dejó en una carpeta sin enviarla al peticionario. Cinco días después el ciudadano reclama.', 'Respecto del término, la entidad',
  ('no cumplió, porque la respuesta debe ponerse en conocimiento del peticionario dentro del término', 'Correcto. La respuesta debe notificarse o comunicarse.'),
  [('cumplió, porque la respuesta se firmó el último día del término', 'Firmar no es responder al ciudadano.'),
   ('cumplió, porque el ciudadano pudo acercarse a la sede a reclamar la respuesta', 'La carga es de la entidad.'),
   ('cumplió, si demuestra que el retraso se debió al volumen de correspondencia', 'No es excusa.')],
  'Ley 1755 de 2015, arts. 13 y 14', lib='L1755', d=2, b=3, f='cuando', r='Respuesta: de fondo y puesta en conocimiento a tiempo.'),
MQ('M07q32', 'Un municipio le pidió a la Procuraduría Regional de Santander un concepto sobre cómo liquidar un contrato. La regional respondió la consulta. Ahora el contratista exige que el municipio «cumpla lo que dijo la Procuraduría» como si fuera una orden.', 'Frente a esta exigencia, debe precisarse que el concepto',
  ('no es de obligatorio cumplimiento, salvo disposición legal en contrario', 'Correcto. Ley 1755, art. 28.'),
  [('es obligatorio, porque lo emitió un órgano de control sobre un asunto de su competencia', 'Los conceptos no obligan.'),
   ('es obligatorio solo para el municipio que lo pidió, pero no para el contratista', 'No obliga a ninguno.'),
   ('es obligatorio si quedó en firme sin que nadie lo recurriera dentro de 10 días', 'Los conceptos no son actos recurribles.')],
  'Ley 1755 de 2015, art. 28', lib='L1755', d=2, b=3, f='quepasa', r='Conceptos de consultas: no obligatorios.'),
MQ('M07q33', 'Una mujer del pueblo wayuu llega a la Procuraduría Regional del Atlántico y formula verbalmente una petición en su lengua nativa. En ese momento no hay intérprete disponible.', 'Según el Decreto 1166 de 2016, el auxiliar debe',
  ('dejar constancia y grabar la petición, para que se traduzca y se le dé respuesta', 'Correcto. Decreto 1166 de 2016 (peticiones en lengua nativa).'),
  [('pedirle que regrese con un familiar que hable español, para poder radicarla', 'Es una barrera.'),
   ('negarse a recibirla, porque el idioma oficial de la Procuraduría es el español', 'Las lenguas nativas son oficiales en sus territorios.'),
   ('remitirla al Ministerio del Interior, que atiende los asuntos de los pueblos indígenas', 'La competencia depende del asunto.')],
  'Decreto 1166 de 2016', lib='D1166', d=2, b=3, f='quesigue', r='Lengua nativa sin intérprete: constancia y grabación.'),
MQ('M07q34', 'En la revisión anual de la Procuraduría Regional de Córdoba, el auditor nota que en la sala de atención no está publicada la carta de trato digno y que la última versión es de hace tres años.', 'Esto incumple el deber de',
  ('expedir, hacer visible y actualizar periódicamente la carta de trato digno al usuario', 'Correcto. CPACA, art. 7, num. 5.'),
  [('tener un sistema de turnos que respete la atención preferente', 'Es otro deber.'),
   ('atender al público por lo menos 40 horas a la semana', 'Es otro deber.'),
   ('contar con una dependencia de quejas, sugerencias y reclamos', 'Es otro deber.')],
  'Ley 1437 de 2011, art. 7', lib='L1437', d=1, b=2, f='comprension', r='Carta de trato digno: visible y actualizada.'),
MQ('M07q35', 'El jefe de la Procuraduría Provincial de Ibagué propone atender al público solo de lunes a jueves, de 8 a 12 del día, para dedicar el resto del tiempo a los expedientes.', 'Esta propuesta',
  ('incumple el deber de atender personalmente al público por lo menos 40 horas a la semana', 'Correcto. CPACA, art. 7, num. 2.'),
  [('es válida, porque cada dependencia fija su horario según sus cargas de trabajo', 'Hay un mínimo legal.'),
   ('es válida si se publica el horario en la página web y en la sede', 'Publicar no salva el mínimo.'),
   ('incumple solo si los usuarios presentan quejas por el cambio de horario', 'El mínimo es obligatorio.')],
  'Ley 1437 de 2011, art. 7, num. 2', lib='L1437', d=1, b=2, f='quepasa', r='Atención personal: mínimo 40 horas semanales.'),
MQ('M07q36', 'La Procuraduría Regional de Sucre cobra 5.000 pesos por el formulario que deben diligenciar los ciudadanos para pedir certificaciones, porque «el papel cuesta».', 'Este cobro',
  ('es improcedente, porque cuando la entidad exige formularios debe ponerlos a disposición sin costo', 'Correcto. Ley 1755, art. 15.'),
  [('es procedente, porque cubre el costo de reproducción del formulario', 'Los formularios se entregan sin costo.'),
   ('es procedente si el valor se consigna en la cuenta de la entidad', 'Sigue siendo indebido.'),
   ('es procedente solo para las personas que no están en condición de vulnerabilidad', 'No hay tal distinción.')],
  'Ley 1755 de 2015, art. 15', lib='L1755', d=1, b=2, f='quepasa', r='Formularios: gratuitos.'),
MQ('M07q37', 'Un ciudadano presenta en la Procuraduría Provincial de Cali una petición en la que pide la revisión de un caso, pero no explica las razones ni cita ninguna norma. La compañera propone rechazarla por falta de fundamentación.', 'Frente a esta propuesta, el auxiliar debe recordar que',
  ('en ningún caso puede rechazarse una petición por fundamentación inadecuada o incompleta', 'Correcto. Ley 1755, art. 16, par. 2.'),
  [('las peticiones sin fundamentos jurídicos se archivan después de 10 días si no se completan', 'No se rechazan por eso.'),
   ('el ciudadano debe presentar las normas que sustentan su petición, como requisito de forma', 'No es exigible.'),
   ('la petición sin razones se tramita como una petición reiterativa ya resuelta', 'No tiene relación.')],
  'Ley 1755 de 2015, art. 16, par. 2', lib='L1755', d=2, b=3, f='quepasa', r='No se rechaza por fundamentación inadecuada o incompleta.'),
MQ('M07q38', 'Un ciudadano manda a la Secretaría General, por correo electrónico institucional, una petición de información. No tiene firma escaneada, pero incluye su nombre, su número de cédula y su dirección.', 'Esta petición',
  ('es válida y debe radicarse, porque puede presentarse por cualquier medio idóneo', 'Correcto. Ley 1755, art. 15; CPACA, art. 5, num. 1.'),
  [('no es válida, porque las peticiones electrónicas deben tener firma digital certificada', 'No se exige.'),
   ('es válida solo si el ciudadano la ratifica de forma presencial dentro de los 5 días siguientes', 'No se exige.'),
   ('debe responderse solo por correo, sin necesidad de radicarla en la ventanilla', 'Debe radicarse.')],
  'Ley 1755 de 2015, art. 15', lib='L1755', d=1, b=2, f='quesigue', r='Cualquier medio idóneo, incluido el electrónico.'),
MQ('M07q39', 'Un compañero de la Procuraduría Provincial de Tunja afirma: «Las peticiones de interés general tienen 30 días para responderse, y las de interés particular, 15».', 'Usted le responde que su compañero',
  ('no tiene razón, porque tanto las de interés general como las de interés particular tienen 15 días hábiles', 'Correcto. Ley 1755, art. 14.'),
  [('tiene razón, porque las de interés general afectan a más personas y requieren más análisis', 'Ambas tienen 15 días.'),
   ('no tiene razón, porque las de interés general tienen 10 días y las particulares 15', 'Ambas tienen 15.'),
   ('tiene razón, pero solo cuando la petición de interés general la presenta una autoridad', 'Las de autoridades tienen 10.')],
  'Ley 1755 de 2015, art. 14', lib='L1755', d=1, b=1, f='comprension', r='General o particular: 15 días.'),
MQ('M07q40', 'El 20 de abril se radicó en la División Gestión Humana una petición de copias de unas resoluciones. El término de 10 días venció sin respuesta. El 6 de mayo, el jefe le dice al auxiliar que ahora sí revisará si las entrega o las niega por alguna razón.', 'El auxiliar le advierte al jefe que',
  ('vencido el término, la entidad ya no puede negar la entrega y debe expedir las copias dentro de los 3 días siguientes', 'Correcto. Ley 1755, art. 14, num. 1.'),
  [('aún puede negarlas si el jefe considera que entregarlas no es conveniente para la entidad', 'La conveniencia no es causal: el vencimiento impide negar.'),
   ('tiene 15 días adicionales para decidir, porque la petición se convierte en general', 'No existe esa conversión.'),
   ('debe esperar a que se cumplan 3 meses para que opere el silencio negativo', 'Para documentos hay regla especial.')],
  'Ley 1755 de 2015, art. 14, num. 1', lib='L1755', d=2, b=3, f='quepasa', r='Documentos vencidos: no se niegan; entrega en 3 días.'),
]

EX = {
'M07q15': '''**La regla.** La petición se resuelve dentro de los **15 días siguientes** a su recepción (Ley 1755, art. 14). Los términos de días se entienden **hábiles**, se empiezan a contar desde el día siguiente y excluyen fines de semana y festivos.

**Paso a paso.**
1. Radicación: lunes 3 de agosto. Se empieza el martes 4.
2. Semana 1: 4, 5 y 6 (el 7 es festivo) → 3 días.
3. Semana 2: 10 al 14 → 8 días.
4. Semana 3: 18 al 21 (el 17 es festivo) → 12 días.
5. Semana 4: 24, 25 y 26 → **15 días: miércoles 26 de agosto**.

**En Excel:** `=DIA.LAB("3/08/2026";15;festivos)`, con un rango «festivos» que tenga el 7/08 y el 17/08.

**Las trampas.** No descontar festivos, contar calendario o empezar el lunes siguiente.''',
'M07q16': '''**La regla.** Las peticiones de **documentos e información** se resuelven en **10 días** hábiles (Ley 1755, art. 14, num. 1), contados desde el día siguiente a la radicación.

**Paso a paso.** Radicación: miércoles 4 de marzo. Días: jueves 5 (1), viernes 6 (2), lunes 9 a viernes 13 (7), lunes 16 (8), martes 17 (9), **miércoles 18 (10)**.

**En Excel:** `=DIA.LAB("4/03/2026";10)` devuelve 18/03/2026 si no hay festivos en el rango.

**Interpretación.** El día de la radicación nunca cuenta; el término corre en días hábiles.

**Las trampas.** Contar calendario (14 de marzo, sábado), incluir el día de radicación (17) o aplicar el término general de 15 días (25 de marzo).''',
'M07q17': '''**La regla.** Las **consultas** a las autoridades en relación con las materias a su cargo se resuelven dentro de los **30 días** siguientes a su recepción (Ley 1755, art. 14, num. 2).

**Interpretación.** El término no depende de quién consulta, sino de la **modalidad**: pedir un concepto exige estudio jurídico y por eso tiene más tiempo. El término especial de 10 días entre autoridades (art. 30) es para pedir información o documentos.

**En este caso.** Aunque la pide un alcalde, es una consulta: 30 días.

**Las trampas.** Aplicar los 10 días entre autoridades, el término general de 15 días o confundir el silencio de 3 meses con el término de respuesta.''',
'M07q18': '''**La regla.** Cuando no sea posible resolver en el plazo, la autoridad debe **informarlo al interesado antes del vencimiento** del término, expresando los motivos y el plazo razonable en que responderá, que no puede exceder el doble del inicial (Ley 1755, art. 14, par.).

**Interpretación.** El aviso es una garantía para el ciudadano, que sabe de antemano cuándo tendrá respuesta. Si llega tarde, la petición ya está vencida y la entidad incumplió.

**En este caso.** El oficio enviado después del vencimiento no amplía el plazo: hay que responder cuanto antes.

**Las trampas.** El límite del doble solo opera si el aviso fue oportuno. La firma del jefe o el hecho de informar no sanean la demora.''',
'M07q19': '''**La regla.** La ampliación avisada a tiempo fija un plazo razonable que **no puede exceder del doble del inicialmente previsto** (Ley 1755, art. 14, par.). Para una petición de 15 días, el nuevo plazo no puede pasar de 30 días.

**Interpretación.** La ley quiere evitar que la ampliación se vuelva indefinida. 45 días triplica el término.

**En este caso.** El auxiliar advierte el límite y propone un plazo de hasta 30 días, avisado antes de vencer.

**Las trampas.** No hay plazo libre. El límite no es igual al término inicial, sino el doble. La regla aplica a todas las modalidades de petición.''',
'M07q20': '''**La regla.** Si la petición está incompleta, se requiere al peticionario **dentro de los 10 días** siguientes; él tiene **un mes** para completarla, que se **prorroga hasta por un término igual** si lo pide antes de vencer. Si no completa ni pide prórroga, se declara el desistimiento tácito (Ley 1755, art. 17).

**Interpretación.** La prórroga existe porque a veces el documento depende de un tercero (un notario, otra entidad).

**En este caso.** Pidió la prórroga a los 25 días, antes del mes: se le concede hasta un mes más.

**Las trampas.** Negar la prórroga. Concederla sin límite. Archivar y pedir que la presente de nuevo.''',
'M07q21': '''**La regla.** Los interesados pueden **desistir** en cualquier tiempo de sus peticiones, pero las autoridades **pueden continuar de oficio la actuación** si la consideran necesaria por razones de **interés público**, expidiendo resolución motivada (Ley 1755, art. 18).

**Interpretación.** En lo disciplinario, el interés público es evidente: la conducta de los servidores no es un asunto privado que se arregle entre quejoso y funcionario.

**En este caso.** La regional puede continuar por la gravedad de los hechos.

**Las trampas.** Creer que el desistimiento obliga a archivar. Decir que las quejas no admiten desistimiento. Exigir explicaciones del arreglo.''',
'M07q22': '''**La regla.** Solo cuando **no se comprenda la finalidad u objeto** de la petición, esta se **devuelve** al interesado para que la corrija o aclare dentro de los **10 días** siguientes. Si no lo hace, se archiva (Ley 1755, art. 19).

**Interpretación.** Responder sin saber qué se pide sería una respuesta vacía; archivar sin dar la oportunidad de aclarar sería negar el derecho.

**En este caso.** Se devuelve con una explicación sencilla de qué debe aclarar.

**Las trampas.** Archivar de inmediato. Responder todo lo mencionado. Remitir a una entidad sin saber qué se pide.''',
'M07q23': '''**La regla.** Respecto de **peticiones reiterativas ya resueltas**, la autoridad puede **remitirse a las respuestas anteriores**, salvo que se trate de derechos imprescriptibles o de peticiones negadas por no acreditar requisitos que en la nueva petición se subsanan (Ley 1755, art. 19).

**Interpretación.** La regla protege la eficiencia sin dejar al ciudadano sin respuesta: se le responde indicando dónde y cuándo se resolvió.

**En este caso.** Se responde remitiéndose a las tres respuestas anteriores.

**Las trampas.** Insistir no es irrespeto. No responder deja la petición sin trámite. No hay proceso disciplinario contra el ciudadano por pedir.''',
'M07q24': '''**La regla.** «Toda petición debe ser respetuosa so pena de rechazo» (Ley 1755, art. 19).

**Interpretación.** Es el caso contrastado de M07q11: allí el usuario levantaba la voz por la demora, sin insultar; su petición no era irrespetuosa. Aquí el escrito no pide nada y está lleno de insultos y amenazas: es irrespetuoso.

**En este caso.** Se radica y se rechaza por escrito, con la razón. Si hay amenazas, se informa al jefe para las medidas de seguridad y, si corresponde, a las autoridades.

**Las trampas.** Creer que todo escrito exige respuesta de fondo. Confundir irrespetuosa con oscura. Archivar sin radicar.''',
'M07q25': '''**La regla.** Si la autoridad no es competente, **informa de inmediato** al interesado **si este actúa verbalmente**, o dentro de los 5 días siguientes si obró por escrito, y remite la petición al competente (Ley 1755, art. 21).

**Interpretación.** Es el contraste con M07q04 (escrita: remitir en 5 días). En la ventanilla, lo útil es orientar al ciudadano en el momento: decirle a qué entidad acudir.

**En este caso.** Le explica que la vía la arregla la alcaldía o la gobernación y le indica cómo presentarla.

**Las trampas.** Aplicar la regla escrita a una petición verbal. Exigir escrito. Despedirlo sin orientarlo.''',
'M07q26': '''**La regla.** La autoridad debe resolver lo que es de su **competencia** (Ley 1755, art. 14) y, frente a lo que no lo es, **remitir** al competente e informarlo al peticionario (art. 21).

**Interpretación.** Una petición puede tener varias solicitudes: cada una se trata según su naturaleza. Remitir todo dejaría sin respuesta la parte propia; ignorar la otra parte dejaría al ciudadano sin orientación.

**En este caso.** Se expide la copia del informe en el término de documentos y se remite la parte de la indemnización a la gobernación.

**Las trampas.** Remitir todo, exigir dos peticiones o ignorar una parte.''',
'M07q27': '''**La regla.** Toda persona puede presentar peticiones. La Ley 1755 (art. 13) dice que no se necesita persona mayor cuando los menores se dirigen a las entidades dedicadas a su protección o formación, y la Corte Constitucional (C-951 de 2014) precisó que eso no les impide presentar peticiones directamente ante otras entidades para ejercer sus derechos fundamentales.

**Interpretación.** El derecho a la educación de la adolescente está en juego: exigir un adulto sería una barrera.

**En este caso.** Se recibe, se radica y se tramita.

**Las trampas.** Exigir padres o representante. Condicionar la radicación. Mandarla al ICBF como única vía.''',
'M07q28': '''**La regla.** «Si la petición la realiza un periodista, para el ejercicio de su actividad, se tramitará preferencialmente» (Ley 1755, art. 20).

**Interpretación.** La prensa cumple una función social de control: por eso la ley le da prioridad, sin cambiar las reglas sobre reserva o clasificación de la información.

**En este caso.** La petición se atiende con prelación; si alguna parte es reservada, se niega en forma motivada.

**Las trampas.** Tratarla como cualquier otra. Dejar que Prensa decida «en cualquier tiempo». Exigir requisitos del medio.''',
'M07q29': '''**La regla.** Las autoridades dan **atención prioritaria** a las peticiones de reconocimiento de un derecho fundamental cuando deban resolverse para evitar un perjuicio irremediable. Si por razones de salud o seguridad personal está en **peligro inminente la vida o la integridad** del destinatario de la medida, se adoptan **de inmediato las medidas de urgencia** necesarias, sin perjuicio del trámite de la petición (Ley 1755, art. 20).

**En este caso.** La regional puede comunicarse de inmediato con la EPS o la Superintendencia, hacer un requerimiento urgente y orientar al padre sobre la tutela.

**Las trampas.** Esperar 15 días. Declararse sin competencia. Exigir tutela previa.''',
'M07q30': '''**La regla.** El derecho de petición incluye **obtener pronta resolución completa y de fondo** (Ley 1755, art. 13). La jurisprudencia constitucional exige que la respuesta sea **de fondo, clara, precisa, congruente** con lo pedido y **puesta en conocimiento** del peticionario.

**Interpretación.** Una respuesta que solo dice «estamos revisando» no resuelve: equivale a no responder, aunque se envíe a tiempo.

**En este caso.** El oficio no cumple; si no se podía responder a tiempo, debía avisarse la ampliación con fecha.

**Las trampas.** Creer que responder a tiempo basta. Un teléfono de contacto no reemplaza la respuesta. La ley no se satisface con un acuse de recibo.''',
'M07q31': '''**La regla.** La respuesta debe resolver de fondo **y ponerse en conocimiento** del peticionario dentro del término (Ley 1755, arts. 13 y 14). Si la respuesta es un acto administrativo, se notifica; si no, se comunica por el medio más eficaz.

**Interpretación.** Desde el punto de vista del ciudadano, una respuesta que no recibe no existe.

**En este caso.** La entidad incumplió: la respuesta debió enviarse ese mismo día.

**Las trampas.** Confundir firmar con responder. Trasladar al ciudadano la carga de ir por la respuesta. Justificar con el volumen de trabajo.''',
'M07q32': '''**La regla.** «Salvo disposición legal en contrario, los conceptos emitidos por las autoridades como respuestas a peticiones realizadas en ejercicio del derecho a formular consultas **no serán de obligatorio cumplimiento o ejecución**» (Ley 1755, art. 28).

**Interpretación.** El concepto orienta e ilustra a quien consulta, pero la decisión sigue siendo de la autoridad competente (aquí, el municipio que liquida el contrato).

**En este caso.** El contratista no puede exigir el concepto como una orden.

**Las trampas.** Que lo emita un órgano de control no lo vuelve obligatorio. No obliga ni a quien consultó. Los conceptos no son actos que queden en firme.''',
'M07q33': '''**La regla.** El Decreto 1166 de 2016 regula las **peticiones verbales en lengua nativa o dialecto oficial**: si no hay intérprete, se deja **constancia** y se **graba** la petición para traducirla y responderla.

**Interpretación.** Las lenguas de los grupos étnicos son oficiales en sus territorios (CP, art. 10). Exigir español sería una barrera para ejercer el derecho de petición.

**En este caso.** El auxiliar deja constancia, graba la petición y la radica para su traducción y trámite.

**Las trampas.** Exigir un familiar que traduzca, negarse a recibir o remitir al Ministerio del Interior sin saber el asunto.''',
'M07q34': '''**La regla.** Entre los deberes de las autoridades está **expedir, hacer visible y actualizar anualmente una carta de trato digno** al usuario, donde se especifiquen sus derechos y los medios para garantizarlos (CPACA, art. 7, num. 5).

**Interpretación.** La carta informa al ciudadano qué puede exigir y por qué canales; si no está visible o está desactualizada, pierde su función.

**En este caso.** El hallazgo es por la carta de trato digno.

**Las trampas.** Los turnos, las 40 horas y la oficina de quejas son deberes reales, pero distintos del que muestra el caso.''',
'M07q35': '''**La regla.** Las autoridades deben **garantizar atención personal al público, como mínimo durante 40 horas a la semana**, distribuidas de acuerdo con las necesidades del servicio (CPACA, art. 7, num. 2).

**Interpretación.** Cuatro mañanas de cuatro horas suman 16 horas: menos de la mitad del mínimo legal. La carga de expedientes no justifica reducir la atención.

**En este caso.** La propuesta incumple el art. 7.

**Las trampas.** El horario no es libre. Publicarlo no lo legaliza. El deber no depende de que haya quejas.''',
'M07q36': '''**La regla.** Las autoridades pueden exigir que ciertas peticiones se presenten por escrito y **pondrán a disposición de los interesados, sin costo**, formularios y otros instrumentos para facilitar su diligenciamiento (Ley 1755, art. 15).

**Interpretación.** Cobrar por el formulario es poner un precio al ejercicio de un derecho fundamental.

**En este caso.** El cobro es improcedente.

**Las trampas.** Confundir el formulario con las copias (que sí tienen costo de reproducción). Consignar en la cuenta oficial no cambia nada. No hay distinción por vulnerabilidad.''',
'M07q37': '''**La regla.** El art. 16 de la Ley 1755 fija el contenido mínimo de la petición (autoridad, identificación, objeto, razones, documentos, firma), pero su parágrafo 2 es claro: **«En ningún caso podrá ser rechazada la petición por motivos de fundamentación inadecuada o incompleta»**.

**Interpretación.** El ciudadano no tiene que ser abogado: si se entiende qué pide, la autoridad responde, aunque no cite normas.

**En este caso.** La petición se tramita.

**Las trampas.** Convertir la falta de fundamentos en causal de archivo o de requerimiento. Exigir normas. Confundir con la reiterativa.''',
'M07q38': '''**La regla.** Las peticiones pueden presentarse **verbalmente, por escrito o por cualquier otro medio idóneo**, incluidos los medios electrónicos (Ley 1755, art. 15; CPACA, art. 5, num. 1).

**Interpretación.** Si el escrito permite identificar al peticionario y saber qué pide, es válido. Exigir firma digital sería una barrera.

**En este caso.** Se reenvía a la ventanilla, se radica y se tramita con el término de información (10 días).

**Las trampas.** Exigir firma digital o ratificación presencial. Responder sin radicar, lo que deja la petición sin control.''',
'M07q39': '''**La regla.** Salvo norma especial, **toda petición** se resuelve dentro de los **15 días** siguientes (Ley 1755, art. 14), sea de **interés general o particular**. Los términos especiales son: documentos e información (10), consultas (30) y peticiones entre autoridades (10, art. 30).

**Interpretación.** El interés general o particular no cambia el término: lo cambia la modalidad (documentos, consulta) o el sujeto (autoridad).

**En este caso.** El compañero se equivoca.

**Las trampas.** Inventar términos distintos para lo general y lo particular. Confundir con el término entre autoridades.''',
'M07q40': '''**La regla.** Si una petición de documentos no se resuelve en **10 días**, se entiende aceptada: la administración **ya no puede negar la entrega** y las copias se entregan dentro de los **3 días** siguientes (Ley 1755, art. 14, num. 1).

**Interpretación.** Es un caso de silencio positivo previsto por la ley: la sanción para la entidad morosa es perder la posibilidad de negar.

**En este caso.** El jefe ya no puede revisar si las niega; debe entregarlas.

**Las trampas.** Creer que la entidad todavía puede negar por conveniencia. Inventar 15 días adicionales. Aplicar el silencio negativo de 3 meses, que es la regla general.''',
}
