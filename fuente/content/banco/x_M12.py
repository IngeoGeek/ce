# -*- coding: utf-8 -*-
"""Banco ampliado v1.3 · M12 Control de asuntos, términos y soportes (q09-q24)."""
from _h import MQ

QS = [
MQ('M12q09', 'El auxiliar de la Procuraduría Regional de Santander arma su tablero de control. Un compañero le dice que no necesita la columna «Tipo de petición» porque «todas se responden en 15 días».', 'La columna es necesaria porque',
  ('el tipo define el término: 15, 10 o 30 días, o 10 entre autoridades', 'Correcto. Ley 1755, arts. 14 y 30.'),
  [('permite clasificar las peticiones para el informe anual al Congreso de la República que rinde el Procurador', 'No es su función principal.'),
   ('la exige la Contraloría en todas las auditorías que realiza a las entidades del Estado', 'No es la razón.'),
   ('sirve para decidir qué peticiones pueden dejarse sin respuesta', 'Todas se responden.')],
  'Ley 1755 de 2015, arts. 14 y 30; OPEC, función 7', lib='L1755', d=1, b=3, f='comprension', r='El tipo de petición define el término.'),
MQ('M12q10', 'El viernes 11 de diciembre de 2026 se radica en la Procuraduría Provincial de Tunja una petición general. Son festivos el 25 de diciembre de 2026 y el 1 de enero de 2027.', 'El término de 15 días hábiles vence el',
  ('martes 5 de enero de 2027', 'Correcto. Días: 14-18 dic (5), 21-24 (9), 28-31 (13), 4 ene (14), 5 ene (15).'),
  [('jueves 31 de diciembre de 2026, porque en diciembre la entidad atiende en jornada especial', 'No hay tal regla.'),
   ('lunes 4 de enero de 2027, porque los festivos de fin de año no se descuentan', 'Sí se descuentan.'),
   ('sábado 26 de diciembre de 2026, porque se cuentan días calendario', 'Son días hábiles.')],
  'Ley 1755 de 2015, art. 14', lib='L1755', d=3, b=3, f='calculo', r='15 días hábiles, descontando festivos de fin de año.'),
MQ('M12q11', 'Una petición de documentos se radica el lunes 15 de marzo de 2027 en la División Gestión Humana. Son festivos el lunes 22 (San José) y el jueves 25 y viernes 26 de marzo (Semana Santa).', 'El término de 10 días hábiles vence el',
  ('jueves 1 de abril de 2027', 'Correcto. Días: 16-19 (4), 23-24 (6), 29-31 (9), 1 abr (10).'),
  [('lunes 29 de marzo de 2027, porque en Semana Santa no se descuentan los festivos religiosos', 'Se descuentan.'),
   ('jueves 25 de marzo de 2027, porque se cuentan 10 días calendario desde la radicación', 'Son hábiles.'),
   ('viernes 26 de marzo de 2027, porque el término se extiende un día por cada festivo', 'Cálculo errado.')],
  'Ley 1755 de 2015, art. 14, num. 1', lib='L1755', d=3, b=3, f='calculo', r='Descontar todos los festivos, también los de Semana Santa.'),
MQ('M12q12', 'El auxiliar de la Procuraduría Regional de Atlántico tiene hoy, en orden de llegada: una petición general que vence en 8 días, un requerimiento de un juez de tutela que debe contestarse en 48 horas y una consulta que vence en 20 días.', 'Lo primero que debe tramitar es',
  ('el requerimiento del juez de tutela', 'Correcto. Prelación por término más corto y derecho fundamental.'),
  [('la petición general, porque fue la primera que llegó a la dependencia y debe respetarse el orden', 'El orden cede ante la prelación legal.'),
   ('la consulta, porque requiere más análisis jurídico y conviene empezar temprano', 'Tiene más tiempo.'),
   ('las tres al mismo tiempo, repartiendo la jornada en partes iguales', 'Hay que priorizar.')],
  'Ley 1952 de 2019, art. 38, num. 13', lib='L1952', d=2, b=4, f='mejor', r='Prelación: tutelas y términos más cortos.'),
MQ('M12q13', 'En el tablero de la Delegada de Instrucción, el auxiliar marcó como «Respondida» una petición cuya respuesta se firmó ayer, pero que todavía no se ha enviado al peticionario.', 'El estado correcto es',
  ('respondida, pero no notificada: falta enviarla', 'Correcto. Estados: respondida y notificada.'),
  [('notificada, porque la respuesta ya fue firmada por el funcionario competente y está en el expediente', 'Firmar no es notificar.'),
   ('archivada, porque el trámite de la dependencia ya terminó con la firma', 'Falta comunicarla.'),
   ('vencida, porque toda petición que no se envía el día de la firma se vence', 'No es así.')],
  'OPEC, función 7; Ley 1755 de 2015', lib='L1755', d=2, b=3, f='quesigue', r='Respondida ≠ notificada.'),
MQ('M12q14', 'Un ciudadano dice que la Procuraduría Provincial de Armenia nunca le respondió. En el tablero, la petición aparece como «Respondida», pero no hay ningún dato adicional.', 'Para que el tablero sirva como evidencia, cada respuesta debe registrar',
  ('la fecha y el radicado de salida de la respuesta', 'Correcto.'),
  [('el nombre del auxiliar que cambió el estado a «Respondida» en el tablero de la dependencia', 'No prueba la respuesta.'),
   ('un comentario que diga «el ciudadano quedó satisfecho»', 'No es evidencia.'),
   ('la firma del jefe en la celda de estado', 'No es posible ni útil.')],
  'OPEC, función 7; Acuerdo 001 de 2024, art. 4.2.7', lib='A001', d=1, b=3, f='mejor', r='Evidencia: fecha y radicado de salida.'),
MQ('M12q15', 'El jefe de la Procuraduría Regional de Boyacá pregunta al auxiliar por qué la petición 2026-ER-0873 lleva 12 días sin respuesta. El tablero tiene la fecha y el tipo, pero no dice a quién se asignó.', 'Para responder esta pregunta, el tablero debe tener',
  ('la columna del responsable', 'Correcto.'),
  [('una columna con el nombre del peticionario y su número de teléfono para llamarlo', 'No responde a quién preguntar.'),
   ('una columna con el valor económico de lo que se pide en la petición', 'No es relevante.'),
   ('una columna con el número de folios de cada petición', 'No responde la pregunta.')],
  'OPEC, función 7', lib='', d=1, b=2, f='comprension', r='Responsable: saber a quién preguntar.'),
MQ('M12q16', 'Al revisar los soportes de un pago de la División Financiera, el auxiliar encuentra que la factura dice 4.500.000 pesos, pero el contrato y la certificación del supervisor dicen 4.050.000.', 'Lo correcto es',
  ('devolver el trámite indicando por escrito la diferencia', 'Correcto. Función 6: los valores deben coincidir.'),
  [('tramitar el pago por el valor de la factura, porque es el documento que presenta el proveedor para cobrar', 'Los valores no coinciden.'),
   ('corregir a mano el valor de la factura para que coincida con el contrato', 'No se corrigen documentos ajenos.'),
   ('tramitar el pago por el valor menor y no informar a nadie de la diferencia', 'Debe informarse.')],
  'OPEC, función 6', lib='', d=2, b=3, f='quesigue', r='Fechas, valores y nombres deben coincidir.'),
MQ('M12q17', 'Un abogado entrega al auxiliar de la Secretaría General una solicitud de comisión diligenciada en un formato que tiene el código de una versión de hace tres años. El Sistema de Gestión publicó una nueva versión el año pasado.', 'Lo correcto es',
  ('devolverla para que se diligencie en el formato vigente', 'Correcto. Lista de chequeo: versión vigente.'),
  [('tramitarla, porque el contenido es el mismo y cambiar de formato solo es una formalidad', 'Se usa la versión vigente.'),
   ('pasar él mismo los datos al formato nuevo y firmarlo por el abogado', 'No se firma por otro.'),
   ('tramitarla y avisar a calidad que el abogado usa formatos antiguos', 'Primero se corrige.')],
  'Resolución PGN 329 de 2021 (Sistema de Gestión de Calidad)', lib='R329', d=1, b=3, f='quesigue', r='Formato vigente del sistema de gestión.'),
MQ('M12q18', 'A un auxiliar de la Procuraduría Provincial de Cali le llega una solicitud de pago incompleta. Para no perder tiempo, la devuelve al área de origen con una nota adhesiva que dice «Falta algo».', 'Esta devolución es inadecuada porque',
  ('debe hacerse por escrito, indicando exactamente qué falta, y registrarse en el tablero', 'Correcto.'),
  [('las solicitudes incompletas nunca se devuelven: se tramitan y se completan después del pago', 'Se devuelven para completar.'),
   ('el auxiliar debía completarla él mismo con los datos que tuviera a mano', 'No se completa por cuenta propia.'),
   ('debía archivarla, porque las solicitudes incompletas no se pueden volver a presentar', 'Se devuelven.')],
  'OPEC, función 6', lib='', d=1, b=3, f='contrastado', r='Devolver por escrito, diciendo qué falta.'),
MQ('M12q19', 'Un informe de comisión de la Procuraduría Regional del Cauca llega sin la fecha de regreso. El auxiliar sabe que el servidor volvió el jueves porque lo vio en la oficina, y propone escribir la fecha él mismo para no devolver el informe.', 'Esta propuesta',
  ('no es adecuada: el auxiliar no completa soportes ajenos; se devuelve para que lo complete quien lo elaboró', 'Correcto.'),
  [('es adecuada, porque el auxiliar tiene certeza del dato y así agiliza el trámite de la comisión', 'No completa documentos ajenos.'),
   ('es adecuada si escribe la fecha con un esfero de otro color', 'No cambia nada.'),
   ('es adecuada siempre que deje una nota al jefe explicando que él escribió la fecha', 'Sigue alterando un soporte ajeno.')],
  'OPEC, función 6', lib='', d=2, b=3, f='quepasa', r='No se completan soportes ajenos.'),
MQ('M12q20', 'El auxiliar de la Procuraduría Regional de Sucre devolvió por escrito una cuenta de cobro incompleta. Una semana después, el contratista dice que nunca le avisaron.', 'Para poder demostrar la devolución, el auxiliar debió',
  ('registrar en el tablero la devolución, con la fecha y el radicado del oficio', 'Correcto.'),
  [('llamar al contratista por teléfono y no dejar ningún registro', 'No queda evidencia.'),
   ('guardar una copia de la cuenta de cobro en su escritorio', 'No prueba la devolución.'),
   ('avisarle a su jefe de manera verbal', 'No queda evidencia.')],
  'OPEC, funciones 6 y 7', lib='', d=1, b=2, f='mejor', r='Toda devolución queda registrada.'),
MQ('M12q21', 'El auxiliar de la Delegada de Instrucción quiere que su tablero en Excel le muestre cuántos días hábiles le quedan a cada petición. La fecha de vencimiento está en F2 y los festivos en el rango Festivos.', 'La fórmula adecuada para G2 es',
  ('=DIAS.LAB(HOY();F2;Festivos)', 'Correcto. Días hábiles desde hoy hasta el vencimiento.'),
  [('=DIA.LAB(HOY();F2;Festivos), porque esa función calcula los días hábiles que faltan entre dos fechas', 'DIA.LAB devuelve una fecha.'),
   ('=F2-HOY()', 'Da días calendario.'),
   ('=HOY()-F2', 'Da días calendario y negativos.')],
  'Excel: DIAS.LAB y HOY', lib='', d=2, b=4, f='calculo', r='Días hábiles que faltan: DIAS.LAB(HOY(); vencimiento; festivos).'),
MQ('M12q22', 'La Procuraduría Provincial de Juzgamiento de Cúcuta tiene programadas cinco audiencias en las próximas tres semanas. El jefe le pide al auxiliar que ninguna se le pase.', 'Como parte del control de asuntos programados, el auxiliar debe',
  ('registrarlas en el tablero o la agenda, con alertas previas y verificación de citaciones', 'Correcto. Función 7: asuntos asignados y programados.'),
  [('recordar las fechas y avisarle al jefe el mismo día de cada audiencia, cuando ya esté por empezar', 'Sin margen para preparar.'),
   ('pedirles a los abogados de las partes que le recuerden las fechas', 'El control es de la dependencia.'),
   ('anotarlas en un papel pegado en su pantalla', 'No es un control confiable.')],
  'OPEC, función 7', lib='', d=1, b=3, f='mejor', r='Asuntos programados: agenda con alertas.'),
MQ('M12q23', 'La alcaldía de Ibagué pide por escrito a la Procuraduría Provincial copia de un informe para un asunto de su competencia. En el tablero, el auxiliar clasifica la petición como «general» con 15 días.', 'La clasificación es errada porque',
  ('las peticiones entre autoridades se resuelven en 10 días', 'Correcto. Ley 1755, art. 30.'),
  [('las peticiones de alcaldías se resuelven en 30 días, porque se tratan como consultas jurídicas', 'No es consulta.'),
   ('las peticiones de autoridades no tienen término, porque se resuelven cuando haya tiempo', 'Tienen término.'),
   ('las autoridades deben pedir la información por medio de un juez', 'No se exige.')],
  'Ley 1755 de 2015, art. 30', lib='L1755', d=1, b=2, f='cuando', r='Entre autoridades: 10 días.'),
MQ('M12q24', 'El viernes 4 de diciembre de 2026 se radica en la Procuraduría Regional de Córdoba una solicitud de copias. El martes 8 de diciembre es festivo.', 'El término de 10 días hábiles vence el',
  ('lunes 21 de diciembre de 2026', 'Correcto. Días: 7 (1), 9-11 (4), 14-18 (9), 21 (10).'),
  [('viernes 18 de diciembre de 2026, porque el 8 de diciembre es festivo solo para la rama judicial', 'Es festivo nacional.'),
   ('lunes 14 de diciembre de 2026, porque se cuentan 10 días calendario', 'Son días hábiles.'),
   ('martes 22 de diciembre de 2026, porque el término empieza el lunes siguiente a la radicación', 'Empieza al día siguiente.')],
  'Ley 1755 de 2015, art. 14, num. 1', lib='L1755', d=3, b=3, f='calculo', r='10 días hábiles, sin el festivo del 8 de diciembre.'),
]

EX = {
'M12q09': '''**La regla.** El término depende de la **modalidad**: general 15 días, documentos e información 10, consultas 30 (Ley 1755, art. 14) y entre autoridades 10 (art. 30). Por eso el tablero de control (función 7 de la OPEC) necesita la columna **tipo**.

**Interpretación.** Si todas se registran a 15 días, las de documentos y las de autoridades se vencerán sin que el tablero avise.

**En este caso.** La columna es indispensable para calcular la fecha de vencimiento.

**En Excel.** Con una tabla auxiliar de tipos y días: `=DIA.LAB(B2;BUSCARV(C2;Tipos;2;FALSO);Festivos)`.

**Las trampas.** Las razones del informe al Congreso o la Contraloría no son el motivo; ninguna petición se deja sin respuesta.''',
'M12q10': '''**La regla.** El término de 15 días se cuenta en días **hábiles**, desde el día siguiente a la radicación, sin sábados, domingos ni festivos (Ley 1755, art. 14).

**Paso a paso.**
1. Radicación: viernes 11 de diciembre. Empieza el lunes 14.
2. 14 a 18 de diciembre → 5 días.
3. 21 a 24 de diciembre → 9 días (el 25 es festivo).
4. 28 a 31 de diciembre → 13 días (el 1 de enero es festivo).
5. Lunes 4 de enero → 14; **martes 5 de enero → 15**.

**En Excel:** `=DIA.LAB("11/12/2026";15;Festivos)` con 25/12/2026 y 1/01/2027 en la lista.

**Las trampas.** Inventar jornadas especiales, no descontar festivos o contar días calendario.''',
'M12q11': '''**La regla.** Documentos e información: **10 días hábiles** (Ley 1755, art. 14, num. 1). Todos los festivos se descuentan, incluidos los de Semana Santa.

**Paso a paso.**
1. Radicación: lunes 15 de marzo. Empieza el martes 16.
2. 16, 17, 18 y 19 → 4 días.
3. Lunes 22: festivo. Martes 23 y miércoles 24 → 6 días.
4. Jueves 25 y viernes 26: festivos.
5. Lunes 29, martes 30 y miércoles 31 → 9 días.
6. **Jueves 1 de abril → 10 días.**

**En Excel:** `=DIA.LAB("15/03/2027";10;Festivos)` con 22/03, 25/03 y 26/03/2027.

**Las trampas.** No descontar los festivos religiosos o contar calendario.''',
'M12q12': '''**La regla.** Los asuntos se atienden en el **orden de llegada**, salvo **prelación legal** o **urgencia** (Ley 1952, art. 38, num. 13). Los requerimientos de los jueces de tutela tienen términos muy cortos y protegen derechos fundamentales.

**Interpretación.** Priorizar no es desordenar: el tablero muestra qué vence primero. Aquí, 48 horas contra 8 y 20 días.

**En este caso.** Se tramita primero el requerimiento de tutela; luego la petición general; después la consulta.

**Las trampas.** Aplicar el orden de llegada de forma rígida, empezar por lo que más análisis exige o repartir el tiempo sin prioridad.''',
'M12q13': '''**La regla.** El tablero distingue estados: **recibida · en trámite · respondida · notificada · archivada**. Una respuesta firmada pero no enviada está **respondida**, no **notificada**. La respuesta debe ponerse en conocimiento del peticionario dentro del término (Ley 1755).

**Interpretación.** Si el tablero dice «respondida» y nadie la envía, el ciudadano no recibe nada y la entidad incumple.

**En este caso.** Se marca como respondida pendiente de envío y se envía hoy.

**Las trampas.** Firmar no es notificar. No se archiva antes de comunicar. No hay regla de vencimiento por no enviar el mismo día.''',
'M12q14': '''**La regla.** El tablero de control debe registrar la **fecha y el radicado de la respuesta** como evidencia de cumplimiento (función 7 de la OPEC). Toda salida lleva radicado consecutivo (Acuerdo 001 de 2024, art. 4.2.7).

**Interpretación.** Con el radicado de salida se puede buscar el oficio, su fecha de envío y la constancia de entrega. Sin él, la palabra del tablero no prueba nada.

**En este caso.** El auxiliar debe buscar el oficio por fecha o expediente y completar el registro.

**Las trampas.** El nombre de quien cambió el estado, un comentario de satisfacción o una firma en la celda no prueban la respuesta.''',
'M12q15': '''**La regla.** El tablero de control incluye la columna **responsable**, para saber a quién preguntar por cada asunto (función 7 de la OPEC).

**Interpretación.** Sin responsable, nadie responde por el retraso. El tablero no es solo una lista de fechas: es una herramienta de seguimiento.

**En este caso.** Hay que registrar a quién se asignó la petición 0873 y preguntarle por el avance.

**Las trampas.** El teléfono del peticionario, el valor económico o los folios no responden la pregunta del jefe.''',
'M12q16': '''**La regla.** La función 6 de la OPEC exige **revisar los soportes** antes de tramitarlos: que estén completos, que **fechas, valores y nombres coincidan** entre documentos, que firme quien es competente y que se use la versión vigente del formato.

**Interpretación.** Una diferencia de 450.000 pesos entre factura y contrato puede ser un error de digitación o un cobro indebido. No le corresponde al auxiliar decidir cuál es el correcto.

**En este caso.** Se devuelve por escrito indicando la diferencia.

**Las trampas.** Pagar lo que dice la factura, corregir el documento del proveedor o pagar el menor valor en silencio.''',
'M12q17': '''**La regla.** En la lista de chequeo de soportes se verifica que el formato sea la **versión vigente** del Sistema de Gestión (Resolución PGN 329 de 2021). Los formatos obsoletos no se tramitan.

**Interpretación.** Las versiones nuevas pueden incluir campos obligatorios, firmas o códigos que la versión antigua no tiene.

**En este caso.** Se devuelve al abogado con el enlace al formato vigente.

**Las trampas.** «Es solo una formalidad» desconoce el control de documentos. El auxiliar no firma por otro. Avisar a calidad no sustituye la corrección.''',
'M12q18': '''**La regla.** Si a un soporte le falta algo, **no se completa por cuenta propia ni se devuelve sin explicar**: se **devuelve por escrito indicando qué falta** y se **registra en el tablero** (función 6 de la OPEC).

**Interpretación.** Una nota que dice «falta algo» obliga al área de origen a adivinar y genera ida y vuelta. El escrito deja constancia y acelera la corrección.

**En este caso.** Se devuelve con oficio o memorando que enumera lo que falta.

**Las trampas.** Tramitar incompleto, completarla él mismo o archivarla.''',
'M12q19': '''**La regla.** El auxiliar **no completa** soportes elaborados por otros: se **devuelven** para que los complete quien los elaboró (función 6 de la OPEC).

**Interpretación.** Aunque el auxiliar crea saber el dato, el informe de comisión es responsabilidad del comisionado. Escribir en un documento ajeno lo altera y puede tener consecuencias en viáticos o pagos.

**En este caso.** Se devuelve al servidor para que registre la fecha de regreso.

**Las trampas.** La certeza personal, el color del esfero o la nota al jefe no legalizan la alteración.''',
'M12q20': '''**La regla.** Toda devolución de soportes se **registra** en el tablero con fecha y radicado del oficio o memorando (funciones 6 y 7 de la OPEC).

**Interpretación.** El registro protege al auxiliar y a la entidad: demuestra cuándo y por qué se devolvió, y permite hacer seguimiento a que el contratista complete.

**En este caso.** Con el registro, el auxiliar puede mostrar la fecha y el radicado de la devolución.

**Las trampas.** Una llamada, una copia en el escritorio o un aviso verbal no dejan evidencia verificable.''',
'M12q21': '''**La regla.** `DIAS.LAB(inicio; fin; festivos)` cuenta los días hábiles entre dos fechas; `HOY()` da la fecha actual.

**Paso a paso.**
1. En G2: `=DIAS.LAB(HOY();F2;Festivos)`.
2. Ojo: la función incluye el día de hoy y el de vencimiento. Si quiere los días que faltan sin contar hoy: `=DIAS.LAB(HOY();F2;Festivos)-1`.
3. Semáforo: Formato condicional → Nueva regla → fórmula `=$G2<=2` en rojo, `=$G2<=5` en amarillo.
4. Si el resultado es negativo, la petición ya venció.

**Las trampas.** `DIA.LAB` devuelve una fecha; restar fechas da días calendario, con fines de semana y festivos.''',
'M12q22': '''**La regla.** La función 7 de la OPEC incluye llevar el control de los asuntos **asignados y programados**: audiencias, diligencias, entregas de informes.

**Interpretación.** Una audiencia que se pierde puede afectar el debido proceso, generar nulidades o retrasar el caso. El control exige registrar con anticipación, poner alertas (por ejemplo, 5 días y 1 día antes) y verificar que las citaciones se enviaron.

**En este caso.** Las cinco audiencias van al tablero o a la agenda compartida con alertas.

**Las trampas.** Avisar el mismo día, delegar el recuerdo en los abogados de las partes o usar notas sueltas.''',
'M12q23': '''**La regla.** Las peticiones de información o documentos que formule **otra autoridad** se resuelven en un término no mayor de **10 días** (Ley 1755, art. 30).

**Interpretación.** Las autoridades necesitan la información para cumplir sus propias funciones y términos; por eso la ley les da un término más corto que el general.

**En este caso.** El auxiliar corrige el tipo y la fecha de vencimiento en el tablero.

**Las trampas.** No es consulta (30 días). Las peticiones de autoridades sí tienen término. No se exige intermediación judicial.''',
'M12q24': '''**La regla.** Documentos e información: **10 días hábiles** (Ley 1755, art. 14, num. 1). El 8 de diciembre (Inmaculada Concepción) es festivo nacional.

**Paso a paso.**
1. Radicación: viernes 4 de diciembre. Empieza el lunes 7.
2. Lunes 7 → 1. Martes 8: festivo.
3. Miércoles 9 a viernes 11 → 4.
4. Lunes 14 a viernes 18 → 9.
5. **Lunes 21 de diciembre → 10.**

**En Excel:** `=DIA.LAB("4/12/2026";10;"8/12/2026")` devuelve 21/12/2026.

**Las trampas.** Creer que el festivo es solo judicial, contar calendario o empezar después del día siguiente.''',
}
