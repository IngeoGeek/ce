# -*- coding: utf-8 -*-
"""Banco ampliado v1.3 · M05 Gestión documental I (q13-q34)."""
from _h import MQ

QS = [
MQ('M05q13', 'En una capacitación de archivo de la Procuraduría Regional de Instrucción de Santander, la instructora muestra un expediente del proceso disciplinario contra un inspector y saca de él el auto de apertura de investigación. Pregunta cómo se llama ese documento dentro de la organización archivística.', 'El auto de apertura, dentro del expediente, es',
  ('un tipo documental, porque es cada uno de los documentos que conforman el expediente del trámite', 'Correcto. Estructura: fondo, sección, serie, subserie, expediente, tipo documental.'),
  [('una subserie, porque es una parte del proceso disciplinario que se puede separar del resto', 'La subserie agrupa expedientes, no es un documento.'),
   ('una serie documental, porque se produce en todos los procesos disciplinarios de la regional', 'La serie es el conjunto de expedientes de una función.'),
   ('una sección, porque lo produce una dependencia específica de la Procuraduría', 'La sección es la dependencia productora.')],
  'Acuerdo 001 de 2024 del AGN, art. 4.3.1.7', lib='A001', d=1, b=2, f='comprension', r='Cada documento del expediente es un tipo documental.'),
MQ('M05q14', 'Al diligenciar el inventario del archivo de gestión de la Delegada Disciplinaria de Instrucción 2 para Vigilancia Administrativa, el auxiliar debe registrar la unidad «Procesos disciplinarios ordinarios», que forma parte de «Procesos disciplinarios».', 'En el cuadro de clasificación, «Procesos disciplinarios ordinarios» corresponde a',
  ('una subserie, porque es una división de la serie Procesos disciplinarios', 'Correcto.'),
  [('una serie, porque agrupa todos los expedientes de una función de la dependencia', 'La serie es «Procesos disciplinarios».'),
   ('un fondo, porque reúne todos los procesos que adelanta la Procuraduría', 'El fondo es el conjunto de documentos de la entidad.'),
   ('un tipo documental, porque cada proceso ordinario es un documento independiente', 'Cada proceso es un expediente.')],
  'Acuerdo 001 de 2024 del AGN', lib='A001', d=1, b=2, f='comprension', r='Subserie: división de una serie.'),
MQ('M05q15', 'Un auxiliar recién vinculado a la División Financiera recibe un oficio de una aseguradora y no sabe en qué carpeta del archivo de gestión debe ir. Su jefe le dice que consulte el instrumento que lista, en forma jerárquica, las series y subseries de la dependencia.', 'El instrumento que debe consultar es',
  ('el cuadro de clasificación documental, porque es la base para ubicar cada documento en su serie y subserie', 'Correcto.'),
  [('la tabla de retención documental, porque dice cuánto tiempo se guarda cada documento de la dependencia', 'La TRD fija tiempos y disposición final; la base de la clasificación es el CCD.'),
   ('el inventario documental, porque registra todas las carpetas que existen en el archivo', 'Describe unidades; no clasifica.'),
   ('la tabla de valoración documental, porque se aplica a los documentos nuevos de la dependencia', 'La TVD se aplica a fondos acumulados.')],
  'Acuerdo 001 de 2024 del AGN', lib='A001', d=2, b=3, f='quesigue', r='Clasificar: cuadro de clasificación documental.'),
MQ('M05q16', 'Una compañera de la Secretaría General propone que, en la tabla de retención documental, se fije un tiempo de retención distinto para cada documento: dos años para los oficios, cinco para los autos y diez para las resoluciones, aunque todos pertenecen al mismo expediente.', 'Usted le explica que la propuesta no es correcta porque',
  ('los tiempos de retención se fijan para series y subseries, y el expediente se conserva completo', 'Correcto. TRD: tiempos por serie y subserie.'),
  [('los tiempos de retención los fija cada servidor según la importancia del documento', 'Los fija la TRD aprobada.'),
   ('todos los documentos públicos deben conservarse de forma permanente, sin tiempos de retención', 'No todos tienen conservación total.'),
   ('la tabla de retención solo se aplica a los documentos del archivo histórico', 'Se aplica desde el archivo de gestión.')],
  'Acuerdo 001 de 2024 del AGN (TRD)', lib='A001', d=2, b=3, f='comprension', r='Retención por serie y subserie, no por documento suelto.'),
MQ('M05q17', 'La tabla de retención de la Oficina de Prensa dice que la serie «Boletines de prensa» tiene como disposición final la conservación total. Terminó su tiempo en el archivo central y el encargado pregunta qué sigue.', 'Lo que corresponde es',
  ('hacer la transferencia secundaria al archivo histórico, porque esos documentos son de conservación permanente', 'Correcto. Ley 594, art. 23.'),
  [('eliminarlos con acta, porque ya cumplieron su tiempo en el archivo central', 'La disposición es conservación total.'),
   ('devolverlos al archivo de gestión de Prensa, porque son documentos de la dependencia', 'El ciclo vital no regresa.'),
   ('hacer una transferencia primaria, porque es la primera vez que salen del archivo central', 'La primaria es de gestión a central.')],
  'Ley 594 de 2000, art. 23', lib='L594', d=2, b=3, f='quesigue', r='Conservación total: transferencia secundaria al histórico.'),
MQ('M05q18', 'Los expedientes de la Procuraduría Provincial de Armenia que ya cumplieron su tiempo en el archivo de gestión se van a enviar, según el cronograma, al archivo central de la entidad.', 'Este paso del ciclo vital se denomina',
  ('transferencia primaria', 'Correcto. Gestión → central.'),
  [('transferencia secundaria', 'Es la de central a histórico.'),
   ('eliminación documental', 'No se eliminan: se transfieren.'),
   ('valoración documental', 'La valoración es otro proceso.')],
  'Ley 594 de 2000, art. 23', lib='L594', d=1, b=1, f='comprension', r='Primaria: gestión → central. Secundaria: central → histórico.'),
MQ('M05q19', 'En la Procuraduría Regional del Cauca, el jefe pregunta quién debe responder por la organización de los expedientes en trámite que se consultan a diario en la dependencia.', 'Esa responsabilidad corresponde a',
  ('la misma dependencia productora, que maneja su archivo de gestión, con el apoyo del auxiliar', 'Correcto. Ciclo vital, archivo de gestión.'),
  [('el archivo central de la entidad, porque organiza todos los documentos de la Procuraduría', 'El central recibe lo transferido.'),
   ('el Archivo General de la Nación, porque es el ente rector de la función archivística', 'Es rector, no organiza archivos de gestión.'),
   ('el archivo histórico, porque allí se conservan los expedientes más importantes', 'Recibe documentos de conservación permanente.')],
  'Ley 594 de 2000, art. 23', lib='L594', d=1, b=2, f='quien', r='Archivo de gestión: la dependencia productora.'),
MQ('M05q20', 'Por falta de cajas, un auxiliar propone guardar en la misma caja y carpeta los expedientes de la Procuraduría Provincial de Juzgamiento de Cúcuta junto con los de la Procuraduría Provincial de Instrucción, porque comparten la sede.', 'Esta propuesta',
  ('vulnera el principio de procedencia, porque los documentos de cada dependencia productora deben mantenerse separados', 'Correcto. Ley 594, art. 11.'),
  [('es válida, porque los dos despachos pertenecen a la misma entidad y al mismo fondo', 'El fondo es el mismo, pero las secciones son distintas.'),
   ('es válida siempre que se respete el orden cronológico dentro de la caja', 'El orden no corrige la mezcla de procedencias.'),
   ('vulnera solo el principio de orden original, porque mezcla las fechas de los documentos', 'El principio principal afectado es la procedencia.')],
  'Ley 594 de 2000, art. 11', lib='L594', d=2, b=3, f='quepasa', r='Procedencia: no se mezclan documentos de dependencias distintas.'),
MQ('M05q21', 'Llegan a la Delegada Disciplinaria de Instrucción 3 los documentos sueltos de un proceso nuevo. El auxiliar quiere foliarlos de inmediato, a medida que los saca de la bolsa, para no perder tiempo, y ordenarlos después.', 'Lo correcto es',
  ('ordenar primero el expediente en orden cronológico y foliar después, empezando por el documento más antiguo', 'Correcto. Foliar después de ordenar.'),
  [('foliar primero y ordenar después, porque así se evita que se pierda algún documento', 'Si se ordena después, la foliación queda desordenada.'),
   ('foliar en el orden en que llegaron los documentos en la bolsa, porque ese es el orden original', 'El orden original es el de producción.'),
   ('no foliar, porque los expedientes nuevos solo se folian al momento de la transferencia', 'La foliación se hace desde la conformación.')],
  'Acuerdo 001 de 2024 del AGN, art. 4.3.1.8', lib='A001', d=1, b=3, f='quesigue', r='Primero ordenar, luego foliar desde el más antiguo.'),
MQ('M05q22', 'Al empezar a foliar un expediente en la Procuraduría Regional de Instrucción de Atlántico, el auxiliar solo tiene a mano un esfero rojo y un lápiz rojo de corrección. La compañera le sugiere usar el lápiz rojo porque «se ve mejor».', 'Según las prácticas de foliación que siguen las instrucciones del AGN, debe',
  ('conseguir un lápiz de mina negra y blanda, porque no se folia con lápiz rojo ni con esfero', 'Correcto.'),
  [('usar el lápiz rojo, porque la foliación debe resaltar sobre el texto del documento', 'El rojo no se usa para foliar.'),
   ('usar el esfero rojo, porque la tinta impide que alguien borre o cambie el número', 'No se folia con esfero.'),
   ('usar cualquiera de los dos, porque lo importante es que la numeración sea consecutiva', 'El instrumento también importa.')],
  'Acuerdo 001 de 2024 del AGN (foliación); instructivos de foliación', lib='A001', d=1, b=2, f='mejor', r='Foliar con lápiz de mina negra y blanda.'),
MQ('M05q23', 'Un auxiliar de la División Gestión Humana escribe los números de folio en la esquina inferior izquierda del reverso de cada hoja, para que no tapen el texto. Su jefe revisa el expediente.', 'El jefe le indica que el número debe ir',
  ('en la esquina superior derecha de la cara recta del folio, en el mismo sentido del texto', 'Correcto.'),
  [('en la esquina inferior derecha de ambas caras de la hoja, para que se vea siempre', 'Se folia solo la cara recta.'),
   ('en cualquier esquina, siempre que el número sea consecutivo y legible', 'La ubicación está definida.'),
   ('en el centro del margen superior, encima del encabezado del documento', 'No es la ubicación indicada.')],
  'Acuerdo 001 de 2024 del AGN (foliación); instructivos de foliación', lib='A001', d=1, b=1, f='mejor', r='Esquina superior derecha, cara recta.'),
MQ('M05q24', 'Un expediente de la Procuraduría Provincial de Ibagué está foliado hasta el folio 87. Hoy llegó el oficio de respuesta de una alcaldía, fechado esta semana, que debe incorporarse al expediente.', 'El nuevo oficio se incorpora',
  ('al final del expediente con el folio 88, porque es el documento más reciente y la numeración es consecutiva', 'Correcto. Orden original y consecutivo.'),
  [('al inicio del expediente como folio 1, porque es el documento más importante del trámite', 'El orden es cronológico.'),
   ('junto al oficio que lo pidió, con el número 15A, para mantener unido el tema', 'No se usan letras ni bis.'),
   ('en una carpeta aparte sin foliar, hasta que se cierre el expediente', 'Debe incorporarse y foliarse.')],
  'Ley 594 de 2000, art. 11; Acuerdo 001 de 2024', lib='A001', d=1, b=2, f='quesigue', r='Documento nuevo: al final, siguiente número.'),
MQ('M05q25', 'Al revisar un expediente foliado de 60 folios, el auxiliar de la Procuraduría Regional de Sucre encuentra un memorando de la fecha correspondiente al folio 15 que nunca se incorporó. Un compañero le sugiere ponerle el número «15A» para no refoliar.', 'Lo correcto es',
  ('incorporarlo en su lugar cronológico y volver a foliar, anulando los números anteriores con una línea oblicua', 'Correcto. No se usan letras ni bis; los errores se anulan con línea oblicua.'),
  [('ponerle el número 15A, porque así se respeta el orden sin dañar la foliación', 'Prohibido usar letras.'),
   ('ponerlo al final con el número 61, aunque su fecha sea anterior', 'Rompe el orden original.'),
   ('borrar todos los números y escribirlos de nuevo con esfero, para que no se confundan', 'No se borra ni se folia con esfero.')],
  'Acuerdo 001 de 2024 del AGN (foliación)', lib='A001', d=2, b=4, f='contrastado', r='Sin «A» ni «bis»: refoliar y anular con línea oblicua.'),
MQ('M05q26', 'En un expediente complejo de la Delegada de Instrucción, con varias carpetas y documentos de distintos remitentes, el jefe pide al auxiliar llevar un registro de cada documento que entra, con su fecha y número de folios.', 'El instrumento adecuado para ese registro es',
  ('la hoja de control del expediente, que relaciona cada documento y se firma al cierre', 'Correcto. Acuerdo 001 de 2024, art. 4.3.1.8.'),
  [('el cuadro de clasificación documental de la dependencia', 'El CCD lista series, no documentos de un expediente.'),
   ('la tabla de retención documental', 'La TRD fija tiempos por serie.'),
   ('el libro de radicación de la ventanilla', 'Registra comunicaciones recibidas, no el contenido del expediente.')],
  'Acuerdo 001 de 2024 del AGN, art. 4.3.1.8', lib='A001', d=1, b=2, f='quesigue', r='Hoja de control: registro de cada documento del expediente.'),
MQ('M05q27', 'Para ahorrar espacio, un compañero de la División Administrativa propone sacar los originales de unas actas de toma física de inventario y dejar fotocopias en el expediente, guardando los originales en una caja aparte.', 'Esta propuesta',
  ('no es procedente, porque no se reemplazan los originales por copias dentro del expediente', 'Correcto.'),
  [('es procedente si las fotocopias se autentican ante el jefe de la dependencia', 'Sigue rompiendo la integridad del expediente.'),
   ('es procedente porque las fotocopias tienen el mismo valor que los originales', 'No en el expediente.'),
   ('es procedente solo para los documentos de más de cinco años', 'Regla inventada.')],
  'Acuerdo 001 de 2024 del AGN; Ley 594 de 2000', lib='A001', d=1, b=3, f='quepasa', r='En el expediente van los originales.'),
MQ('M05q28', 'El procedimiento de archivo de la Procuraduría Provincial de Tunja indica usar ganchos plásticos para legajar. En el almacén solo hay ganchos metálicos, y la compañera propone usarlos «mientras tanto».', 'Lo más adecuado es',
  ('pedir los ganchos plásticos al almacén y no usar los metálicos, porque pueden oxidarse y dañar el papel', 'Correcto. Conservación documental.'),
  [('usar los metálicos, porque lo importante es que el expediente quede legajado cuanto antes', 'Daña la conservación.'),
   ('dejar los documentos sueltos dentro de la carpeta hasta que lleguen los ganchos plásticos', 'Dejarlos sueltos arriesga su pérdida y orden.'),
   ('pegar los documentos con cinta adhesiva a la carpeta para que no se muevan', 'La cinta daña los documentos.')],
  'Acuerdo 001 de 2024 del AGN (conservación)', lib='A001', d=1, b=2, f='mejor', r='Materiales que no dañen el papel.'),
MQ('M05q29', 'La jefe de la Procuraduría Regional de Boyacá explica a un auxiliar nuevo que organizar el archivo tiene tres operaciones. Después de clasificar los documentos y ordenarlos, el auxiliar elabora el inventario de las carpetas en el formato único.', 'Elaborar el inventario corresponde a la operación de',
  ('describir, que permite identificar y controlar las unidades documentales', 'Correcto. Organizar = clasificar + ordenar + describir.'),
  [('clasificar, porque se ubica cada carpeta en su serie', 'Clasificar es antes.'),
   ('ordenar, porque se pone cada carpeta en su lugar del estante', 'Ordenar es la secuencia.'),
   ('valorar, porque se decide qué documentos tienen valor', 'Valorar es otro proceso.')],
  'Acuerdo 001 de 2024 del AGN, art. 4.3.1.6', lib='A001', d=1, b=2, f='comprension', r='Organizar: clasificar, ordenar, describir.'),
MQ('M05q30', 'La tabla de retención de la División Financiera indica «selección» como disposición final de una subserie de comprobantes. El auxiliar pregunta qué significa antes de preparar la transferencia.', 'La selección como disposición final significa',
  ('conservar una muestra representativa de la subserie y eliminar el resto, según el procedimiento aprobado', 'Correcto.'),
  [('conservar todos los documentos, escogiendo solo el lugar donde se guardarán', 'Eso sería conservación total.'),
   ('eliminar todos los documentos al cumplir el tiempo de retención', 'Eso sería eliminación.'),
   ('digitalizar todos los documentos y conservar los originales', 'Eso es otra disposición.')],
  'Acuerdo 001 de 2024 del AGN (TRD)', lib='A001', d=2, b=2, f='comprension', r='Selección: se conserva una muestra.'),
MQ('M05q31', 'En una audiencia de un proceso de la Procuraduría Provincial de Juzgamiento de Cúcuta se grabó un CD con la diligencia. El auxiliar no sabe si guardarlo en el expediente o en un cajón aparte, porque «no es papel».', 'Lo correcto es',
  ('incorporarlo al expediente del trámite y registrarlo en la hoja de control, porque forma parte del mismo asunto', 'Correcto. El expediente reúne todos los documentos del trámite, en cualquier soporte.'),
  [('guardarlo en un cajón aparte, porque los soportes digitales no forman parte del expediente', 'Sí forman parte.'),
   ('foliarlo como si fuera una hoja más del expediente', 'Se registra; se le da el tratamiento de anexo.'),
   ('entregárselo al abogado del investigado, porque es una prueba de la defensa', 'Es parte del expediente.')],
  'Acuerdo 001 de 2024 del AGN, art. 4.3.1.7', lib='A001', d=2, b=3, f='quesigue', r='Todos los soportes del trámite forman el expediente.'),
MQ('M05q32', 'Un abogado de la Procuraduría Provincial de Ibagué necesita consultar un expediente que ya fue transferido al archivo central.', 'Para consultarlo, la dependencia debe',
  ('solicitarlo en préstamo al archivo central, que lo custodia y registra su salida y devolución', 'Correcto.'),
  [('pedir que el expediente se devuelva de forma definitiva al archivo de gestión', 'El ciclo vital no se devuelve.'),
   ('solicitarlo al Archivo General de la Nación, que custodia los archivos centrales', 'El central es de la entidad.'),
   ('pedirle al investigado una copia, porque la entidad ya no tiene el expediente', 'La entidad sí lo tiene.')],
  'Ley 594 de 2000, art. 23', lib='L594', d=1, b=2, f='quien', r='Archivo central: custodia y presta lo transferido.'),
MQ('M05q33', 'Un expediente de la Secretaría General se cerró hace un año. La tabla de retención fija dos años en el archivo de gestión para esa subserie. Un compañero quiere transferirlo ya al archivo central porque «ya está cerrado».', 'Lo que corresponde es',
  ('mantenerlo en el archivo de gestión hasta completar el tiempo que fija la tabla de retención', 'Correcto.'),
  [('transferirlo de inmediato, porque los expedientes cerrados ya no son de gestión', 'Manda el tiempo de la TRD.'),
   ('eliminarlo, porque al cerrarse perdió su valor administrativo', 'Sin TRD no se elimina.'),
   ('enviarlo directamente al archivo histórico, porque ya no tiene trámite pendiente', 'No hay salto de fases.')],
  'Ley 594 de 2000, art. 24; Acuerdo 001 de 2024 (TRD)', lib='L594', d=2, b=3, f='cuando', r='Las transferencias siguen los tiempos de la TRD.'),
MQ('M05q34', 'En la inducción, un compañero pregunta qué es el «fondo documental» de la Procuraduría.', 'El fondo documental de la Procuraduría es',
  ('el conjunto de todos los documentos producidos y recibidos por la entidad en ejercicio de sus funciones', 'Correcto.'),
  [('el conjunto de expedientes de una sola dependencia, como una regional', 'Eso es una sección.'),
   ('el presupuesto destinado a comprar cajas y carpetas para el archivo', 'Confusión de términos.'),
   ('el archivo histórico donde se guardan los documentos más antiguos', 'El fondo incluye todas las fases.')],
  'Acuerdo 001 de 2024 del AGN', lib='A001', d=1, b=1, f='comprension', r='Fondo: todos los documentos de la entidad.'),
]

EX = {
'M05q13': '''**La regla.** La organización archivística va de lo general a lo particular: **fondo** (la entidad), **sección** (la dependencia), **serie** (documentos de una misma función), **subserie**, **expediente** (todos los documentos de un mismo trámite, Acuerdo 001 de 2024, art. 4.3.1.7) y **tipo documental** (cada documento).

**Interpretación.** El auto de apertura es una pieza del expediente del inspector: es un tipo documental. Lo mismo la queja, los oficios o el fallo.

**En este caso.** La respuesta es tipo documental.

**Las trampas.** La subserie y la serie agrupan expedientes; la sección es la dependencia que produce. Confundir niveles es la trampa clásica de este tema.''',
'M05q14': '''**La regla.** La **serie** agrupa los documentos de una misma función o asunto; la **subserie** es una división de la serie. «Procesos disciplinarios» es la serie; «Procesos disciplinarios ordinarios» es una subserie.

**Interpretación.** El Cuadro de Clasificación Documental de cada dependencia muestra esa jerarquía y es la guía para registrar el inventario.

**En este caso.** En el inventario se registra como subserie, dentro de la serie Procesos disciplinarios.

**Las trampas.** No es la serie (la serie es la categoría mayor). No es el fondo (que es toda la entidad). Cada proceso individual es un expediente, no un tipo documental.''',
'M05q15': '''**La regla.** El **Cuadro de Clasificación Documental (CCD)** es la lista jerárquica de las series y subseries de cada dependencia. Es la base para **clasificar** cada documento. La **TRD** dice cuánto tiempo se conserva cada serie; el **inventario** (FUID) describe las unidades; la **TVD** se aplica a fondos acumulados.

**Interpretación.** Para saber «en qué carpeta va», se necesita el CCD: identifica la serie a la que pertenece el oficio de la aseguradora según el asunto.

**En este caso.** El auxiliar consulta el CCD de la División Financiera.

**Las trampas.** La TRD y el CCD van juntos, pero la clasificación parte del CCD.''',
'M05q16': '''**La regla.** La **Tabla de Retención Documental** fija, para cada **serie y subserie**, el tiempo de permanencia en el archivo de gestión y en el central, y su disposición final. Los tiempos **no** se fijan por tipo documental.

**Interpretación.** Un expediente es una unidad: si cada documento tuviera su tiempo, el expediente se desintegraría y se perdería la historia del trámite.

**En este caso.** El expediente se conserva completo según el tiempo de su subserie.

**Las trampas.** Los tiempos no los fija cada servidor. No todo es de conservación total. La TRD se aplica desde la fase de gestión.''',
'M05q17': '''**La regla.** El ciclo vital del documento tiene tres fases: gestión, central e histórico (Ley 594, art. 23). La **transferencia secundaria** lleva al archivo **histórico** los documentos de **conservación total** cuando terminan su tiempo en el central.

**Interpretación.** Los boletines de prensa son memoria institucional: por eso su disposición es conservación permanente.

**En este caso.** Se prepara la transferencia secundaria con su inventario.

**Las trampas.** Eliminar contradice la TRD. El ciclo no regresa a gestión. La transferencia primaria es la de gestión a central.''',
'M05q18': '''**La regla.** El paso de los documentos del **archivo de gestión** al **archivo central** se llama **transferencia primaria**; el paso del central al **histórico**, **transferencia secundaria** (Ley 594, art. 23; Acuerdo 001 de 2024).

**Interpretación.** Las transferencias se hacen según un cronograma y los tiempos de la TRD, con inventario.

**En este caso.** Es una transferencia primaria.

**Las trampas.** Confundir primaria con secundaria. Tampoco es eliminación (los documentos se conservan) ni valoración (que es el análisis de los valores del documento para fijar su disposición).''',
'M05q19': '''**La regla.** El **archivo de gestión** reúne los documentos en trámite o de consulta frecuente y lo maneja **la dependencia productora** (Ley 594, art. 23). La función 3 de la OPEC le asigna al auxiliar organizar el archivo, los expedientes y las carpetas.

**Interpretación.** Quien produce y usa a diario los documentos es quien los organiza: así se garantiza que estén disponibles y completos.

**En este caso.** La responsabilidad es de la regional, con el apoyo del auxiliar.

**Las trampas.** El archivo central recibe lo transferido. El AGN es el ente rector nacional. El histórico solo recibe documentos de conservación permanente.''',
'M05q20': '''**La regla.** Por el principio de **procedencia**, los documentos producidos por una dependencia no se mezclan con los de otra (Ley 594, art. 11; Acuerdo 001 de 2024).

**Interpretación.** Las dos procuradurías provinciales son secciones distintas aunque compartan sede. Mezclarlas impide saber quién produjo cada documento y complica las transferencias.

**En este caso.** Cada dependencia conserva sus cajas y carpetas separadas.

**Las trampas.** Que sean del mismo fondo no permite mezclar secciones. El orden cronológico es otro principio y no corrige la mezcla de procedencias.''',
'M05q21': '''**La regla.** Se folia **después de ordenar** el expediente, empezando por el **documento más antiguo** (folio 1), con numeración consecutiva. El orden original es el de producción del trámite, por regla cronológico (Ley 594, art. 11).

**Interpretación.** Si se folia antes de ordenar, la numeración queda en un orden que no corresponde al trámite y luego habría que anular y refoliar.

**En este caso.** El auxiliar ordena por fecha y luego folia.

**Las trampas.** El orden de la bolsa no es el orden original. La foliación no se aplaza hasta la transferencia.''',
'M05q22': '''**La regla.** Las instrucciones de foliación que siguen al AGN indican foliar con **lápiz de mina negra y blanda** (HB o B). No se usa lápiz rojo (el rojo no siempre es legible al digitalizar o fotocopiar) ni esfero.

**Interpretación.** El lápiz permite corregir con la técnica de la línea oblicua sin dañar el documento.

**En este caso.** El auxiliar consigue el lápiz adecuado antes de empezar.

**Las trampas.** «Que resalte» no es un criterio válido. La tinta no es el método de seguridad: la seguridad está en la hoja de control y la custodia.''',
'M05q23': '''**La regla.** El número de folio se escribe en la **esquina superior derecha** de la **cara recta** del folio, en el mismo sentido del texto, según las instrucciones de foliación que siguen al AGN.

**Interpretación.** Una ubicación uniforme permite revisar rápido el expediente y detectar faltantes.

**En este caso.** El jefe le pide refoliar con la ubicación correcta, anulando los números mal ubicados.

**Las trampas.** No se folian ambas caras. La ubicación no es libre.''',
'M05q24': '''**La regla.** Dentro del expediente se respeta el **orden original** (cronológico) y la foliación es **consecutiva**, sin omitir ni repetir números y sin letras (Ley 594, art. 11; instrucciones de foliación).

**Interpretación.** Un documento nuevo, posterior a todos los demás, va al final y recibe el número siguiente.

**En este caso.** El oficio se incorpora como folio 88.

**Las trampas.** No va al inicio por importancia. No se usan números como 15A. No se deja suelto hasta el cierre.''',
'M05q25': '''**La regla.** La foliación no admite letras ni «bis». Si hay que incorporar un documento en una posición intermedia, se **refolia** y los números errados se **anulan con una línea oblicua**, sin tachones, escribiendo el número correcto.

**Interpretación.** Es el caso contrastado de M05q24: allí el documento era posterior y iba al final; aquí la fecha lo ubica en medio del expediente.

**En este caso.** Se incorpora en su lugar cronológico y se refolia desde ahí.

**Las trampas.** El «15A» es el atajo prohibido. Ponerlo al final rompe el orden original. Borrar y usar esfero dañan el expediente.''',
'M05q26': '''**La regla.** La **hoja de control** relaciona cada documento del expediente (fecha, tipo, folios) en los expedientes complejos. **No se folia** y se firma al cierre (Acuerdo 001 de 2024, art. 4.3.1.8, num. 5).

**Interpretación.** Es la herramienta que garantiza la integridad: permite saber en cualquier momento qué tiene el expediente y detectar si falta algo.

**En este caso.** El auxiliar diligencia la hoja de control.

**Las trampas.** El CCD clasifica series. La TRD fija tiempos. El libro de radicación registra comunicaciones, no la composición del expediente.''',
'M05q27': '''**La regla.** En el expediente se conservan los **originales**: no se reemplazan por copias. Los documentos públicos son propiedad del Estado y el servidor debe custodiarlos (Acuerdo 001 de 2024; Ley 1952, art. 38, num. 6).

**Interpretación.** Sacar los originales rompe la integridad del expediente y crea el riesgo de pérdida de los documentos con valor probatorio.

**En este caso.** La propuesta no procede; si falta espacio, se gestiona la transferencia según la TRD.

**Las trampas.** Autenticar copias no las convierte en originales del expediente. No existe una regla de cinco años.''',
'M05q28': '''**La regla.** La conservación documental exige materiales que no deterioren el papel. Los ganchos metálicos se oxidan y manchan o rompen los documentos; por eso los procedimientos indican ganchos plásticos y prohíben cintas adhesivas.

**Interpretación.** El auxiliar es la primera línea de la conservación: lo que hoy parece un detalle afecta documentos que pueden conservarse por décadas.

**En este caso.** Pide los ganchos plásticos y mientras tanto guarda los documentos ordenados dentro de la carpeta, sin materiales dañinos.

**Las trampas.** La rapidez no justifica dañar. Dejar todo suelto arriesga el orden. La cinta deteriora el papel.''',
'M05q29': '''**La regla.** Organizar el archivo implica tres operaciones: **clasificar** (ubicar en la serie según el CCD), **ordenar** (secuencia de series, subseries y documentos) y **describir** (inventario documental en el FUID y metadatos, Acuerdo 001 de 2024, art. 4.3.1.6).

**Interpretación.** El inventario es la descripción que permite saber qué hay, dónde está y en qué estado.

**En este caso.** Elaborar el inventario es describir.

**Las trampas.** Clasificar y ordenar ya se hicieron. Valorar es un proceso distinto, que determina los tiempos y la disposición final.''',
'M05q30': '''**La regla.** La TRD fija la **disposición final** de cada serie o subserie: conservación total, **selección**, eliminación o digitalización. La selección consiste en **conservar una muestra representativa** de la documentación según un método aprobado, y eliminar el resto con los procedimientos y actas de la entidad.

**Interpretación.** La selección equilibra la memoria y el espacio: no se guarda todo, pero se conserva evidencia de cómo funcionaba el proceso.

**En este caso.** El auxiliar prepara la transferencia aplicando la selección prevista.

**Las trampas.** Conservar todo es conservación total; eliminar todo es eliminación; digitalizar es otra disposición.''',
'M05q31': '''**La regla.** El expediente reúne **todos los documentos de un mismo trámite** (Acuerdo 001 de 2024, art. 4.3.1.7), en cualquier soporte: papel, CD, audio o archivo electrónico.

**Interpretación.** La grabación de una audiencia es una prueba del proceso. Si se guarda aparte, se pierde el vínculo con el expediente y puede extraviarse.

**En este caso.** El CD se incorpora (en sobre o contenedor adecuado) y se registra en la hoja de control.

**Las trampas.** Creer que solo el papel es expediente. Foliar el CD como una hoja. Entregárselo a una de las partes.''',
'M05q32': '''**La regla.** El **archivo central** custodia los documentos transferidos por las dependencias, de consulta menos frecuente pero aún vigentes (Ley 594, art. 23). Las dependencias los consultan mediante **préstamo** registrado.

**Interpretación.** Transferir no significa perder el acceso: significa que otro custodia y que la consulta se hace con control.

**En este caso.** La provincial pide el préstamo al archivo central.

**Las trampas.** El expediente no vuelve definitivamente a gestión. El archivo central es de la entidad, no del AGN. No se pide copia al investigado.''',
'M05q33': '''**La regla.** Las transferencias se hacen según los **tiempos de retención** de la TRD, aplicados a series y subseries (Ley 594, art. 24; Acuerdo 001 de 2024). El tiempo en el archivo de gestión se cuenta, por lo general, desde el cierre del expediente.

**Interpretación.** Cerrar el expediente no significa que se transfiera de inmediato: la dependencia puede necesitarlo para consultas durante el tiempo que fija la TRD.

**En este caso.** Se mantiene en gestión hasta completar los dos años.

**Las trampas.** Transferir antes, eliminar sin TRD o saltar al histórico desconocen el ciclo vital.''',
'M05q34': '''**La regla.** El **fondo documental** es la totalidad de los documentos producidos y recibidos por una entidad en ejercicio de sus funciones. En la estructura archivística es el nivel más alto: fondo, sección, serie, subserie, expediente y tipo documental.

**Interpretación.** El fondo de la PGN incluye los documentos de todas sus dependencias y de todas las fases del ciclo vital: gestión, central e histórico.

**En este caso.** La respuesta es el conjunto de todos los documentos de la entidad.

**Las trampas.** Una dependencia es una sección. «Fondo» no es presupuesto. El histórico es una fase, no todo el fondo.''',
}
