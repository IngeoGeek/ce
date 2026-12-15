# -*- coding: utf-8 -*-
"""Banco ampliado v1.3 · M06 Gestión documental II (q13-q32)."""
from _h import MQ

QS = [
MQ('M06q13', 'El jefe de la División Financiera propone que su dependencia reciba y radique directamente las facturas de los proveedores en su propia oficina, con un libro de radicación interno, para no tener que esperar a que la ventanilla se las distribuya.', 'Esta propuesta',
  ('no es procedente, porque la ventanilla única centraliza la recepción, radicación y distribución de las comunicaciones oficiales', 'Correcto. Acuerdo 001 de 2024, art. 4.2.2.'),
  [('es procedente, porque cada dependencia puede tener su propio consecutivo si lo justifica', 'El consecutivo es único y centralizado.'),
   ('es procedente si el libro interno se entrega mensualmente a la ventanilla única', 'Sigue rompiendo la centralización.'),
   ('no es procedente, pero solo porque las facturas deben radicarse ante la Contraloría', 'La razón es la ventanilla única.')],
  'Acuerdo 001 de 2024 del AGN, art. 4.2.2', lib='A001', d=2, b=3, f='quien', r='Ventanilla única: recibe, radica y distribuye.'),
MQ('M06q14', 'Por una falla del sistema en la Procuraduría Regional de Instrucción de Santander, dos comunicaciones distintas quedaron con el mismo número de radicado. El coordinador propone dejar las dos con el mismo número y anotar «bis» en la segunda.', 'Lo correcto es',
  ('asignar a la segunda comunicación un número nuevo del consecutivo y dejar constancia, porque está prohibido repetir números', 'Correcto. Acuerdo 001 de 2024, art. 4.2.3.'),
  [('dejar las dos con el mismo número y la anotación «bis», porque así se conserva el orden de llegada', 'Prohibido repetir y enmendar números.'),
   ('anular las dos comunicaciones y pedir a los remitentes que las envíen de nuevo', 'Traslada la carga a los ciudadanos.'),
   ('tachar el número de la segunda y escribir a mano un número libre de días anteriores', 'Prohibido tachar y usar números reservados.')],
  'Acuerdo 001 de 2024 del AGN, art. 4.2.3', lib='A001', d=2, b=3, f='quesigue', r='Números únicos: no se repiten, ni tachan, ni reservan.'),
MQ('M06q15', 'Un ciudadano entrega en la ventanilla de la Procuraduría Provincial de Cali un escrito a las 4:55 p. m., cinco minutos antes del cierre. El auxiliar le pone el sello de radicado con el número, pero no anota la hora, porque «la fecha basta».', 'El radicado está incompleto porque',
  ('debe dejar constancia de la fecha y la hora de recibo, que son la base para contar los términos', 'Correcto. Acuerdo 001 de 2024, art. 4.2.3.'),
  [('debe incluir la firma del jefe de la dependencia que va a responder el escrito', 'No es requisito del radicado.'),
   ('debe anotar el número de folios en letras y en números', 'Puede registrarse, pero la falla es la hora.'),
   ('debe indicar el término de respuesta en días calendario', 'No es lo que falta.')],
  'Acuerdo 001 de 2024 del AGN, art. 4.2.3', lib='A001', d=1, b=2, f='quesigue', r='Radicado: número, fecha y hora.'),
MQ('M06q16', 'Un señor llega a la ventanilla de la Procuraduría Regional de Boyacá y presenta en forma verbal una petición de información sobre el estado de una queja. El auxiliar la atiende y deja constancia.', 'Respecto de la radicación, la petición verbal',
  ('también recibe número de radicado, igual que las escritas y las electrónicas', 'Correcto. Acuerdo 001 de 2024, art. 4.2.3, par. 3.'),
  [('no se radica, porque solo los documentos escritos tienen número', 'Las verbales también se radican.'),
   ('se radica solo si el ciudadano la firma después de que el auxiliar la transcriba', 'La firma no condiciona la radicación.'),
   ('se radica al día siguiente, cuando el auxiliar tenga tiempo de pasarla al sistema', 'Se radica de inmediato.')],
  'Acuerdo 001 de 2024 del AGN, art. 4.2.3, par. 3; Decreto 1166 de 2016', lib='A001', d=1, b=2, f='quesigue', r='Verbales y electrónicas también se radican.'),
MQ('M06q17', 'A las 11:30 p. m. de un domingo, una ciudadana envía una queja por el formulario electrónico de la página de la PGN. El lunes, el auxiliar de la ventanilla virtual la encuentra en la bandeja.', 'Lo que corresponde es',
  ('radicarla con el número del consecutivo e informarle a la ciudadana el número asignado', 'Correcto. Acuerdo 001 de 2024, art. 4.2.3.'),
  [('responderle que debe volver a enviarla en horario hábil, porque llegó un domingo', 'No se puede exigir.'),
   ('dejarla en la bandeja hasta que la ciudadana llame a preguntar por ella', 'Inacción.'),
   ('imprimirla y archivarla sin número, porque los formularios web no son comunicaciones oficiales', 'Sí son comunicaciones oficiales.')],
  'Acuerdo 001 de 2024 del AGN, art. 4.2.3', lib='A001', d=1, b=3, f='quesigue', r='Lo electrónico se radica y se informa el número.'),
MQ('M06q18', 'La Procuraduría Provincial de Tunja responde por oficio una petición que había recibido con el radicado de entrada 2026-ER-0451. El auxiliar va a enviar la respuesta.', 'La respuesta que se envía',
  ('lleva su propio número consecutivo de salida y hace referencia al radicado de entrada que responde', 'Correcto. Acuerdo 001 de 2024, art. 4.2.7.'),
  [('lleva el mismo número de entrada 2026-ER-0451, para que se sepa qué responde', 'Las salidas tienen su consecutivo.'),
   ('no necesita número, porque las respuestas no son comunicaciones oficiales nuevas', 'Toda salida se radica.'),
   ('lleva un número que el auxiliar reserva al principio del mes para las respuestas', 'Prohibido reservar números.')],
  'Acuerdo 001 de 2024 del AGN, art. 4.2.7', lib='A001', d=1, b=2, f='quesigue', r='Salida: radicado consecutivo de salida.'),
MQ('M06q19', 'El viernes en la tarde se radicaron en la ventanilla de la Procuraduría Regional de Instrucción del Cauca diez peticiones. El auxiliar decide guardarlas y distribuirlas el miércoles, cuando termine de organizar el archivo.', 'Esta decisión es inadecuada porque',
  ('los términos de respuesta corren desde la radicación, de modo que demorar la distribución le quita tiempo a la dependencia que responde', 'Correcto. Distribución oportuna; Ley 1755, art. 14.'),
  [('las peticiones deben distribuirse el mismo día en que se radican, sin ninguna excepción', 'Se pide oportunidad, no una regla absoluta del mismo día.'),
   ('el archivo de gestión solo puede organizarse los viernes en la tarde', 'Regla inventada.'),
   ('las peticiones radicadas un viernes se entienden recibidas el lunes siguiente', 'No hay tal regla.')],
  'Acuerdo 001 de 2024 del AGN, art. 4.2.2; Ley 1755 de 2015, art. 14', lib='A001', d=2, b=3, f='cuando', r='Distribuir a tiempo: los términos corren desde la radicación.'),
MQ('M06q20', 'Llega a la ventanilla de la Procuraduría Regional de Arauca un sobre dirigido «Señor Carlos Pérez, auxiliar», con el nombre del servidor. Al abrirlo con autorización, se ve que es una solicitud de copias de un expediente de la regional.', 'Este documento debe tratarse como',
  ('una comunicación oficial, porque se relaciona con las funciones de la entidad aunque venga a nombre de un servidor', 'Correcto.'),
  [('correspondencia personal, porque viene dirigida con nombre propio a un servidor', 'Manda el contenido, no el nombre del destinatario.'),
   ('una comunicación anónima, porque no se dirige a la dependencia', 'No es anónima: tiene remitente.'),
   ('un documento de apoyo, que el servidor puede responder directamente sin radicar', 'Debe radicarse y tramitarse.')],
  'Acuerdo 001 de 2024 del AGN, arts. 4.2.2 y 4.2.6', lib='A001', d=2, b=3, f='contrastado', r='Si se relaciona con las funciones, es comunicación oficial.'),
MQ('M06q21', 'Un abogado de la Procuraduría Provincial de Ibagué se lleva un expediente a su escritorio sin decirle a nadie. Dos días después, otro abogado lo busca y no aparece. El auxiliar es el responsable del archivo de gestión.', 'Para evitar que esto se repita, el auxiliar debe',
  ('registrar todo préstamo en la planilla o el sistema, con quién lo lleva, la fecha y la devolución', 'Correcto. Control de préstamos.'),
  [('prohibir que los abogados saquen expedientes del archivo para cualquier fin', 'Los abogados necesitan los expedientes para su función.'),
   ('dejar los expedientes en un estante abierto para que todos sepan dónde están', 'Eso no controla su ubicación.'),
   ('pedir a los abogados que le avisen por chat cuando se lleven un expediente', 'Un chat informal no es un registro.')],
  'Acuerdo 001 de 2024 del AGN; Ley 1952 de 2019, art. 38, num. 6', lib='A001', d=1, b=3, f='mejor', r='Préstamo: siempre registrado.'),
MQ('M06q22', 'Un contratista que apoya a la Oficina de Prensa le pide al auxiliar de la Delegada de Instrucción que le preste un expediente disciplinario reservado, para preparar una nota «sobre cómo trabaja la entidad».', 'El auxiliar debe',
  ('negar el préstamo, porque los expedientes reservados no se prestan a quien no tiene derecho a consultarlos', 'Correcto. Ley 1952, art. 115.'),
  [('prestarlo, porque el contratista trabaja para la misma entidad', 'Trabajar en la entidad no da acceso a lo reservado.'),
   ('prestarlo sin la parte de las pruebas, que es la única reservada', 'Toda la actuación es reservada en esa etapa.'),
   ('prestarlo si el contratista firma un compromiso de confidencialidad', 'El compromiso no habilita el acceso.')],
  'Ley 1952 de 2019, art. 115', lib='L1952', d=2, b=3, f='quepasa', r='Reservados: solo para quien tiene derecho.'),
MQ('M06q23', 'Un abogado devuelve al archivo de la Procuraduría Regional de Córdoba un expediente que se había llevado en préstamo. El expediente tenía 112 folios y, al revisarlo, el auxiliar cuenta 109.', 'Lo correcto es',
  ('dejar constancia del faltante, informarlo de inmediato al jefe y no recibir el expediente como completo', 'Correcto. Verificación al devolver.'),
  [('recibirlo y refoliar el expediente para que la numeración quede consecutiva', 'Ocultaría la pérdida.'),
   ('recibirlo sin comentarios, porque el abogado es responsable de lo que se llevó', 'El auxiliar debe verificar y reportar.'),
   ('pedirle al abogado que reponga los tres folios con fotocopias de otro expediente', 'No se reemplazan documentos.')],
  'Acuerdo 001 de 2024 del AGN; Ley 1952 de 2019, art. 38, num. 6', lib='A001', d=1, b=3, f='quesigue', r='Al devolver: verificar completo y misma foliación.'),
MQ('M06q24', 'El defensor de un investigado se presenta en la Procuraduría Provincial de Instrucción de Tunja para revisar el expediente de su cliente, que está en etapa reservada.', 'Lo correcto es',
  ('permitirle consultar el expediente en la sede, registrar la consulta y expedirle las copias que solicite', 'Correcto. La reserva no aplica al sujeto procesal.'),
  [('negarle el acceso, porque el expediente es reservado hasta que se formulen cargos', 'El defensor es sujeto procesal.'),
   ('prestárselo para que lo revise en su oficina y lo devuelva al día siguiente', 'Los expedientes no salen de la sede.'),
   ('mostrarle solo la queja y no las pruebas recaudadas por la procuraduría', 'Tiene derecho a conocer la actuación.')],
  'Ley 1952 de 2019, art. 115', lib='L1952', d=2, b=3, f='mejor', r='Sujeto procesal: consulta en la sede, con registro.'),
MQ('M06q25', 'Una auxiliar de la Secretaría General se va a pensionar. Quiere llevarse a su casa las carpetas con los informes y oficios que ella misma redactó durante quince años, «porque son su trabajo».', 'Esta pretensión',
  ('no es procedente, porque los documentos públicos producidos en ejercicio de las funciones son propiedad del Estado', 'Correcto. Acuerdo 001 de 2024, art. 1.3.3, par.'),
  [('es procedente, porque los documentos los produjo ella y le pertenecen como autora', 'Los produjo en ejercicio de funciones públicas.'),
   ('es procedente si deja copias de todos los documentos en el archivo de gestión', 'Los originales son de la entidad.'),
   ('es procedente solo para los documentos de más de diez años', 'No hay tal regla.')],
  'Acuerdo 001 de 2024 del AGN, art. 1.3.3', lib='A001', d=1, b=2, f='quepasa', r='Los documentos públicos son del Estado.'),
MQ('M06q26', 'Un auxiliar recién nombrado recibe el puesto en la Procuraduría Regional de Sucre. Su antecesor le entrega un inventario de los documentos a cargo, pero al revisar las cajas faltan dos expedientes que figuran en la lista.', 'Antes de firmar el recibido, el nuevo auxiliar debe',
  ('dejar constancia de los faltantes en el acta de entrega e informarlo al jefe, porque recibe con inventario', 'Correcto. Ley 594, art. 15; Acuerdo 001 de 2024.'),
  [('firmar el recibido completo y buscar después los expedientes con calma', 'Asumiría la responsabilidad por lo que no recibió.'),
   ('negarse a recibir el puesto hasta que aparezcan todos los documentos', 'Debe recibir, dejando constancia.'),
   ('borrar del inventario los dos expedientes para que coincida con lo recibido', 'Alteraría el inventario.')],
  'Ley 594 de 2000, art. 15; Acuerdo 001 de 2024, arts. 1.3.2 y 1.3.3', lib='L594', d=2, b=3, f='quesigue', r='Recibir el puesto: con inventario y constancia de faltantes.'),
MQ('M06q27', 'Un auxiliar que se trasladó de la División Gestión Humana entregó su archivo con inventario completo. Meses después se descubre que, cuando estaba en el cargo, alteró una historia laboral. Él alega que ya está a paz y salvo porque hizo la entrega.', 'Frente a este argumento, lo correcto es afirmar que',
  ('la entrega del puesto no lo exonera de responder por irregularidades cometidas mientras tuvo los documentos a cargo', 'Correcto. Ley 594, art. 15; Acuerdo 001 de 2024.'),
  [('la entrega con inventario completo lo libera de toda responsabilidad sobre esos documentos', 'No cubre irregularidades anteriores.'),
   ('solo responde si la alteración se descubre antes de un año de la entrega', 'Plazo inventado.'),
   ('la responsabilidad pasa a quien recibió el puesto, porque firmó el inventario', 'El que recibe no responde por lo anterior.')],
  'Ley 594 de 2000, art. 15', lib='L594', d=2, b=3, f='quepasa', r='La entrega no exonera de lo anterior.'),
MQ('M06q28', 'Un auxiliar de la División Administrativa se retiró de la entidad sin entregar los documentos a su cargo ni el inventario, porque «nadie se lo pidió».', 'Esta omisión',
  ('puede generar responsabilidad disciplinaria, fiscal, penal o administrativa, porque la entrega con inventario es obligatoria', 'Correcto. Ley 594, art. 15.'),
  [('no tiene consecuencias, porque la entrega solo es obligatoria si el jefe la solicita por escrito', 'Es obligación del servidor.'),
   ('solo tiene consecuencias si se pierde algún documento', 'La omisión misma es la infracción.'),
   ('se subsana con un correo en el que explique dónde dejó los documentos', 'Se exige entrega con inventario.')],
  'Ley 594 de 2000, art. 15', lib='L594', d=1, b=2, f='quepasa', r='Retiro: entregar documentos con inventario.'),
MQ('M06q29', 'La Procuraduría Provincial de Armenia conforma un expediente electrónico de un proceso. El abogado pregunta cómo se garantiza que no falten documentos y que se sepa su orden.', 'El elemento que cumple esa función es',
  ('el índice electrónico, que relaciona los documentos del expediente, su orden y su integridad', 'Correcto. Expediente electrónico.'),
  [('la carpeta del correo institucional donde se reciben los documentos del proceso', 'Un correo no garantiza la integridad.'),
   ('la impresión de todos los documentos en papel para foliarlos', 'Eso lo convertiría en otro expediente.'),
   ('el número de radicado de entrada del primer documento', 'Identifica una comunicación, no el expediente.')],
  'Acuerdo 001 de 2024 del AGN (expediente electrónico)', lib='A001', d=2, b=3, f='comprension', r='Expediente electrónico: documentos + índice electrónico.'),
MQ('M06q30', 'Un proceso de la Delegada de Instrucción tiene la queja y varios oficios en papel, y las declaraciones grabadas y los autos en formato electrónico. Una compañera propone abrir dos expedientes con números distintos, uno físico y otro digital.', 'Lo correcto es',
  ('mantener un solo expediente híbrido y vincular sus partes con referencias cruzadas en la hoja de control y el índice electrónico', 'Correcto. Acuerdo 001 de 2024.'),
  [('abrir dos expedientes distintos, porque los soportes no se pueden mezclar', 'El híbrido es uno solo.'),
   ('imprimir todo lo electrónico y archivarlo solo en papel', 'Pierde los originales electrónicos.'),
   ('escanear todo lo físico y destruir los originales en papel', 'No se destruyen originales sin TRD.')],
  'Acuerdo 001 de 2024 del AGN (expediente híbrido)', lib='A001', d=2, b=4, f='mejor', r='Híbrido: un solo expediente, partes vinculadas.'),
MQ('M06q31', 'Una ciudadana llama a la línea telefónica de la Procuraduría Regional de Atlántico y formula una queja contra un funcionario de la alcaldía. El auxiliar toma los datos durante la llamada.', 'Con esta queja telefónica, el auxiliar debe',
  ('dejar constancia, radicarla con número del consecutivo e informarle a la ciudadana el número', 'Correcto. Peticiones verbales se radican.'),
  [('pedirle que la envíe por escrito, porque las llamadas no se radican', 'Las verbales también se radican.'),
   ('anotarla en una libreta personal y tramitarla cuando llegue por escrito', 'Sin radicado no hay trámite.'),
   ('radicarla solo si la ciudadana da su número de cédula', 'La falta de datos no impide la radicación.')],
  'Acuerdo 001 de 2024 del AGN, art. 4.2.3, par. 3; Decreto 1166 de 2016', lib='A001', d=1, b=2, f='quesigue', r='Telefónica = verbal: se radica.'),
MQ('M06q32', 'A la ventanilla de la Procuraduría Regional del Chocó llega un sobre sin nombre ni firma con una queja detallada contra un funcionario. La compañera dice que como no tiene remitente «no hay a quién responder» y que lo mejor es botarlo.', 'Lo correcto es',
  ('radicarlo y darle el trámite que corresponda, porque los escritos anónimos también se atienden', 'Correcto. Acuerdo 001 de 2024, art. 4.2.6, par. 2.'),
  [('botarlo, porque sin remitente no se puede dar respuesta', 'Se radica y se atiende.'),
   ('guardarlo sin radicar hasta que alguien pregunte por él', 'Sin radicado se pierde.'),
   ('devolverlo a la oficina de correo para que localice al remitente', 'No corresponde.')],
  'Acuerdo 001 de 2024 del AGN, art. 4.2.6, par. 2', lib='A001', d=1, b=2, f='quesigue', r='Anónimo: se radica y se atiende.'),
]

EX = {
'M06q13': '''**La regla.** El Acuerdo 001 de 2024 del AGN (art. 4.2.2) ordena una **ventanilla única** que centraliza la **recepción, radicación y distribución** de las comunicaciones oficiales, con un **consecutivo único** (art. 4.2.3).

**Interpretación.** Si cada dependencia radica por su cuenta, se pierde el control de lo que entra, se duplican números y no hay prueba confiable de las fechas de recibo.

**En este caso.** Las facturas se radican en la ventanilla única, que las distribuye a la Financiera.

**Las trampas.** Un consecutivo propio rompe la unicidad. Entregar el libro cada mes no corrige el problema. La razón no es la Contraloría.''',
'M06q14': '''**La regla.** Está prohibido **reservar, repetir, enmendar, corregir o tachar** números de radicado (Acuerdo 001 de 2024, art. 4.2.3). Si un número se asignó mal, se anula con **acta** justificada y firmada por el jefe de la unidad (par. 4).

**Interpretación.** Cada radicado debe identificar una sola comunicación: es la prueba de cuándo llegó y la base del conteo de términos.

**En este caso.** La segunda comunicación recibe un número nuevo y se deja constancia de la falla del sistema.

**Las trampas.** El «bis» repite el número. Pedir a los remitentes que reenvíen traslada la carga. Tachar y usar números libres de días anteriores es doblemente prohibido.''',
'M06q15': '''**La regla.** El radicado debe dejar constancia de la **fecha y hora** de recibo o de envío (Acuerdo 001 de 2024, art. 4.2.3), además del número consecutivo.

**Interpretación.** La hora importa: un escrito recibido a las 4:55 p. m. se entiende presentado ese día, y desde ahí corren los términos. Sin hora, se abren discusiones sobre si llegó antes o después del cierre.

**En este caso.** El auxiliar completa la constancia con la hora.

**Las trampas.** La firma del jefe, los folios en letras o el término en días calendario no son lo que falta.''',
'M06q16': '''**La regla.** Las peticiones **verbales** y **electrónicas** también reciben número de radicado (Acuerdo 001 de 2024, art. 4.2.3, par. 3). La petición verbal se recibe dejando constancia con los datos mínimos (Ley 1755, art. 15; Decreto 1166 de 2016).

**Interpretación.** El radicado es lo que permite controlar el término de respuesta y demostrar que la petición se presentó.

**En este caso.** La petición verbal se radica de inmediato.

**Las trampas.** No solo lo escrito se radica. La firma del ciudadano no es condición. Dejarlo para el día siguiente altera la fecha real.''',
'M06q17': '''**La regla.** Las comunicaciones que llegan por medios electrónicos (formularios web, correo institucional) son **comunicaciones oficiales** y se radican con el consecutivo (Acuerdo 001 de 2024, art. 4.2.3). El ciudadano tiene derecho a conocer el número de su radicado.

**Interpretación.** Los canales electrónicos funcionan todo el tiempo; si algo llega en día no hábil, se entiende recibido el siguiente día hábil para contar los términos, pero no se le exige al ciudadano reenviarlo.

**En este caso.** Se radica el lunes y se informa el número a la ciudadana.

**Las trampas.** Exigir reenvío, esperar a que llame o archivar sin número son obstáculos.''',
'M06q18': '''**La regla.** Las comunicaciones que se **envían** llevan un **radicado consecutivo de salida** (Acuerdo 001 de 2024, art. 4.2.7). La respuesta hace referencia al radicado de entrada para mantener la trazabilidad.

**Interpretación.** Entrada y salida son dos comunicaciones distintas: una prueba cuándo llegó la petición y la otra cuándo se respondió.

**En este caso.** El oficio de respuesta lleva su número de salida y cita el 2026-ER-0451.

**Las trampas.** Reutilizar el número de entrada, no numerar la salida o reservar números al principio del mes están prohibidos.''',
'M06q19': '''**La regla.** La ventanilla recibe, radica y **distribuye** a la dependencia competente (Acuerdo 001 de 2024, art. 4.2.2). Los términos de respuesta de las peticiones se cuentan desde la **radicación** (Ley 1755, art. 14).

**Interpretación.** Cada día que la petición se queda en la ventanilla es un día menos para que la dependencia responda. La distribución oportuna es parte del control de términos.

**En este caso.** El auxiliar debe distribuir las diez peticiones el mismo viernes o a primera hora del lunes, no el miércoles.

**Las trampas.** No hay una regla rígida de «mismo día sin excepción»; tampoco una regla de archivo de los viernes ni de recepción el lunes.''',
'M06q20': '''**La regla.** Una **comunicación oficial** es la que se produce o recibe en ejercicio de las funciones y genera trámite. La **correspondencia personal** que llega a un servidor sin relación con sus funciones no genera trámite institucional (Acuerdo 001 de 2024).

**Interpretación.** Es el caso contrastado de M06q11: allí la carta era personal; aquí, aunque el sobre trae el nombre del servidor, su contenido es una solicitud de copias de un expediente de la regional.

**En este caso.** Se radica como comunicación oficial y se tramita.

**Las trampas.** Decidir por el nombre del sobre y no por el contenido. No es anónima ni un documento de apoyo.''',
'M06q21': '''**La regla.** El **préstamo** de expedientes se registra en planilla o sistema: quién lo lleva, la fecha y la devolución. El servidor debe custodiar la documentación e impedir su sustracción u ocultamiento (Ley 1952, art. 38, num. 6).

**Interpretación.** El registro no es desconfianza: es la forma de saber dónde está cada expediente y de responder cuando alguien lo necesita.

**En este caso.** El auxiliar implementa (o hace cumplir) el registro de préstamos.

**Las trampas.** Prohibir todo préstamo paraliza el trabajo. Un estante abierto no controla. Un chat no es un registro formal.''',
'M06q22': '''**La regla.** Las actuaciones disciplinarias son **reservadas** en la etapa de instrucción (Ley 1952, art. 115). Los expedientes reservados **no se prestan a terceros**: solo los consulta quien tiene derecho (el servidor que los necesita para su función o los sujetos procesales).

**Interpretación.** Ser contratista de la entidad no da derecho a conocer una investigación reservada, y menos para una nota de prensa.

**En este caso.** El auxiliar niega el préstamo.

**Las trampas.** Trabajar en la entidad no da acceso. No se puede «partir» la reserva. Un compromiso de confidencialidad no reemplaza el derecho de acceso.''',
'M06q23': '''**La regla.** Al recibir un expediente devuelto, se verifica que esté **completo y con la misma foliación**. El servidor debe custodiar la documentación (Ley 1952, art. 38, num. 6).

**Interpretación.** Si el auxiliar recibe sin revisar, asume que el expediente llegó completo. La verificación protege al expediente y al propio auxiliar.

**En este caso.** Deja constancia del faltante, informa al jefe y no da el recibido como completo.

**Las trampas.** Refoliar oculta la pérdida. Recibir sin comentarios lo hace corresponsable. Reponer con documentos de otro expediente es una alteración.''',
'M06q24': '''**La regla.** La reserva de la actuación disciplinaria es **sin perjuicio de los derechos de los sujetos procesales** (Ley 1952, art. 115). El defensor puede consultar el expediente y pedir copias. Los expedientes, sin embargo, **no salen de la sede**.

**Interpretación.** Consultar en la sede, con registro, equilibra el derecho de defensa con la custodia.

**En este caso.** El defensor revisa el expediente en la procuraduría y solicita las copias que necesite.

**Las trampas.** Negar el acceso viola la defensa. Prestarlo fuera rompe la custodia. Mostrar solo la queja limita sin base legal.''',
'M06q25': '''**La regla.** Los documentos públicos son **propiedad del Estado** (Acuerdo 001 de 2024, art. 1.3.3, par.) y el servidor, al retirarse, los **entrega con inventario** (Ley 594, art. 15).

**Interpretación.** Los informes y oficios se produjeron en ejercicio de funciones públicas, con recursos públicos, y forman parte del fondo de la entidad. Su autora no puede apropiárselos.

**En este caso.** La auxiliar entrega los documentos; si quiere conservar memoria de su trabajo, puede pedir copias de lo que sea público.

**Las trampas.** La autoría no da propiedad. Dejar copias no autoriza a llevarse originales. No hay regla de diez años.''',
'M06q26': '''**La regla.** Al **vincularse, trasladarse o retirarse**, el servidor **entrega o recibe** los documentos con **inventario** (Ley 594, art. 15; Acuerdo 001 de 2024, arts. 1.3.2 y 1.3.3).

**Interpretación.** Quien recibe debe verificar: si firma «completo» sin revisar, asume la responsabilidad por lo que no está.

**En este caso.** Deja constancia de los dos faltantes en el acta e informa al jefe.

**Las trampas.** Firmar completo y buscar después. Negarse a recibir el puesto (debe recibir con constancia). Borrar del inventario es alterar un documento.''',
'M06q27': '''**La regla.** La entrega de los documentos con inventario **no exonera** al servidor de responder por las irregularidades cometidas mientras los tuvo a cargo (Ley 594, art. 15; Acuerdo 001 de 2024).

**Interpretación.** El paz y salvo de entrega certifica que se entregó lo que figuraba en el inventario; no borra lo que el servidor hizo antes.

**En este caso.** El auxiliar puede ser investigado por la alteración de la historia laboral.

**Las trampas.** Creer que el inventario completo libera de todo. Inventar plazos de un año. Trasladar la responsabilidad a quien recibió.''',
'M06q28': '''**La regla.** El servidor que se retira debe **entregar** los documentos y archivos a su cargo, debidamente inventariados; la omisión genera **responsabilidad disciplinaria, fiscal, penal o administrativa** según el caso (Ley 594, art. 15).

**Interpretación.** No es un trámite opcional que dependa de que alguien lo pida: es una obligación personal del servidor.

**En este caso.** La omisión puede generar responsabilidad aunque no se haya perdido nada.

**Las trampas.** No se requiere solicitud escrita del jefe. La infracción no depende de la pérdida. Un correo no sustituye la entrega con inventario.''',
'M06q29': '''**La regla.** El **expediente electrónico** se conforma con documentos electrónicos y su **índice electrónico**, que relaciona los documentos, su orden y elementos para garantizar su integridad (Acuerdo 001 de 2024).

**Interpretación.** El índice electrónico cumple en lo digital la función que la foliación y la hoja de control cumplen en el papel.

**En este caso.** El índice electrónico es el que garantiza el orden y la completitud.

**Las trampas.** El correo no es un expediente. Imprimir todo crea una copia, no el expediente original. El radicado identifica una comunicación, no el expediente.''',
'M06q30': '''**La regla.** El **expediente híbrido** tiene una parte en papel y otra electrónica, y **ambas forman un solo expediente** (Acuerdo 001 de 2024). Las partes se vinculan con **referencias cruzadas** en la hoja de control y en el índice electrónico.

**Interpretación.** Si se abren dos expedientes, se rompe la unidad del trámite y nadie sabe dónde está la historia completa.

**En este caso.** Un solo expediente híbrido, con sus partes vinculadas.

**Las trampas.** Dos números distintos dividen el trámite. Imprimir lo electrónico pierde los originales digitales. Escanear y destruir el papel sin TRD está prohibido.''',
'M06q31': '''**La regla.** Las peticiones **verbales** (presenciales o telefónicas) se reciben, se deja constancia y se **radican** con número del consecutivo (Acuerdo 001 de 2024, art. 4.2.3, par. 3; Decreto 1166 de 2016).

**Interpretación.** El canal no cambia el derecho: una queja por teléfono es una petición y debe tener trámite y control de términos.

**En este caso.** El auxiliar deja constancia, radica e informa el número a la ciudadana.

**Las trampas.** Exigir el escrito es un obstáculo. Una libreta personal no es radicación. La falta de un dato no impide radicar.''',
'M06q32': '''**La regla.** El escrito sin firma ni nombre se considera **anónimo**, pero **se radica y se atiende** según la Ley 1755 (Acuerdo 001 de 2024, art. 4.2.6, par. 2). En materia disciplinaria, las quejas anónimas se tramitan cuando aportan datos o pruebas que permitan adelantar la actuación.

**Interpretación.** Muchas personas temen represalias; la ley permite que la información llegue sin exponer su identidad.

**En este caso.** Se radica y se envía a la dependencia competente.

**Las trampas.** Botarlo destruye un documento recibido. Guardarlo sin número lo deja sin control. No se busca al remitente por el correo.''',
}
