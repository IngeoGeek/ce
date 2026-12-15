# -*- coding: utf-8 -*-
"""Banco ampliado v1.3 · M03 Estado, función pública e integridad (q11-q30)."""
from _h import MQ

QS = [
MQ('M03q11', 'La Secretaría General de la PGN expidió una circular que cambia el horario de atención al público en todas las sedes desde el próximo mes. El jefe de la Procuraduría Regional de Sucre le pide al auxiliar que la guarde en el archivo de gestión y que no la divulgue, «para evitar reclamos de los usuarios».', 'Frente a esta instrucción, el auxiliar debe advertir que la circular',
  ('debe darse a conocer a los usuarios, porque el principio de publicidad obliga a informar las decisiones que los afectan', 'Correcto. CP, art. 209; CPACA, art. 3, num. 9.'),
  [('puede guardarse sin divulgar, porque las circulares internas solo obligan a los servidores de la entidad', 'El cambio de horario afecta a los usuarios.'),
   ('puede guardarse sin divulgar, porque el principio de economía permite evitar trámites que generen reclamos', 'Economía no autoriza ocultar decisiones.'),
   ('debe publicarse solo si un usuario la pide por escrito mediante un derecho de petición', 'La publicidad es de oficio, no a solicitud.')],
  'Constitución Política, art. 209; Ley 1437 de 2011, art. 3, num. 9', lib='CP', d=1, b=3, f='mejor', r='Publicidad: dar a conocer de oficio lo que afecta a los usuarios.'),
MQ('M03q12', 'En la ventanilla de la Procuraduría Provincial de Cali hay doce personas en turno. Llega el hermano del procurador provincial, sin ninguna condición de atención preferente, y pide que lo atiendan de una vez porque «es de la casa». Una compañera le sugiere al auxiliar que lo pase primero para no tener problemas con el jefe.', 'De acuerdo con los principios de la función administrativa, el auxiliar debe',
  ('atenderlo en el turno que le corresponde, porque la imparcialidad impide dar tratos preferentes por relaciones personales', 'Correcto. CP, art. 209; CPACA, art. 3, num. 3.'),
  [('atenderlo primero, porque los familiares de los servidores tienen prelación por ser parte de la institución', 'No existe esa prelación.'),
   ('atenderlo primero, pero dejar constancia escrita de que lo hizo por orden de la compañera', 'La constancia no corrige la parcialidad.'),
   ('pedirle que regrese otro día, para evitar el conflicto con los demás usuarios de la fila', 'Negarle la atención también es un trato desigual.')],
  'Constitución Política, art. 209; Ley 1437 de 2011, art. 3, num. 3', lib='CP', d=1, b=3, f='mejor', r='Imparcialidad: sin preferencias por relaciones personales.'),
MQ('M03q13', 'Un ciudadano radica en la Procuraduría Regional de Boyacá una petición en la que escribió mal el número de su cédula en un dígito, pero adjuntó la copia de la cédula, que es legible. La compañera de turno propone devolverle la petición para que la corrija y la vuelva a radicar.', 'Aplicando el principio de eficacia, lo correcto es',
  ('tramitar la petición tomando el número correcto de la copia de la cédula, porque los errores formales subsanables no deben impedir la actuación', 'Correcto. CPACA, art. 3, num. 11.'),
  [('devolverla para que el ciudadano la corrija, porque así se garantiza la exactitud de los datos', 'Es un obstáculo formal que la entidad puede resolver.'),
   ('rechazarla por falta de requisitos, porque la identificación es un dato obligatorio de toda petición', 'El dato está en la copia anexa.'),
   ('tramitarla con el número equivocado, porque la entidad no puede modificar lo que escribe el ciudadano', 'Tramitar con un dato erróneo genera problemas posteriores.')],
  'Ley 1437 de 2011, art. 3, num. 11', lib='L1437', d=2, b=3, f='mejor', r='Eficacia: remover obstáculos formales y sanear lo subsanable.'),
MQ('M03q14', 'En la Delegada Disciplinaria de Instrucción 2 para Vigilancia Administrativa, un expediente lleva dos semanas en el escritorio del auxiliar esperando a que el abogado sustanciador «lo pida». La única actividad pendiente es enviarle una comunicación al investigado, que el auxiliar puede proyectar según el procedimiento.', 'Según el principio de celeridad, el auxiliar debe',
  ('impulsar el trámite proyectando la comunicación y pasándola a firma, sin esperar a que se la pidan', 'Correcto. CPACA, art. 3, num. 13: impulso oficioso.'),
  [('esperar la solicitud del abogado, porque el impulso de los expedientes solo le corresponde a él', 'La celeridad pide impulso oficioso de todos.'),
   ('archivar provisionalmente el expediente hasta que el abogado lo solicite de nuevo', 'Archivar sin decisión es un error.'),
   ('enviar la comunicación sin firma del abogado, para ganar tiempo en el trámite', 'Celeridad no autoriza saltarse la firma competente.')],
  'Ley 1437 de 2011, art. 3, num. 13', lib='L1437', d=2, b=3, f='quesigue', r='Celeridad: impulso oficioso, sin dilaciones.'),
MQ('M03q15', 'Un auxiliar de la División Financiera conoce, por su trabajo, la fecha exacta en que se pagarán unas facturas atrasadas a varios proveedores. Un amigo suyo, que le compra facturas a esos proveedores con descuento, le pide que le avise el día del pago a cambio de una comisión.', 'Esta propuesta debe rechazarse porque',
  ('viola el principio de moralidad y el deber de usar la información solo para los fines a los que está destinada', 'Correcto. CP, art. 209; Ley 1952, art. 38, num. 5.'),
  [('el pago a proveedores es información reservada que solo el jefe financiero puede divulgar libremente', 'El problema no es quién la divulga, sino el uso indebido para beneficio privado.'),
   ('viola el principio de economía, porque las comisiones aumentan el costo de los pagos de la entidad', 'El principio afectado es la moralidad.'),
   ('la información de pagos debe solicitarse mediante derecho de petición y responderse en 10 días', 'No se trata de una petición, sino de un beneficio indebido.')],
  'Constitución Política, art. 209; Ley 1952 de 2019, art. 38, num. 5', lib='L1952', d=2, b=4, f='quepasa', r='Moralidad: la información del cargo no se usa para beneficio privado.'),
MQ('M03q16', 'Para un informe trimestral, el jefe de la Procuraduría Provincial de Armenia pide imprimir tres copias completas, de 400 páginas cada una, de una base de datos que ya está disponible en una carpeta compartida a la que tienen acceso todos los que la van a consultar.', 'Aplicando el principio de economía, lo más adecuado es',
  ('proponer al jefe compartir el archivo digital y evitar las impresiones, porque la información ya está disponible para todos', 'Correcto. CPACA, art. 3, num. 12: uso eficiente de recursos.'),
  [('imprimir las tres copias, porque el principio de obediencia prevalece sobre el de economía', 'No hay tal prevalencia; el auxiliar puede proponer la alternativa.'),
   ('imprimir solo una copia y no informarle al jefe, porque así se ahorra papel', 'Cambiar la orden sin consultarla es inadecuado.'),
   ('negarse a imprimir, porque el gasto de papel es siempre una falta disciplinaria', 'Exagera: se trata de proponer una forma más eficiente.')],
  'Ley 1437 de 2011, art. 3, num. 12', lib='L1437', d=1, b=3, f='mejor', r='Economía: optimizar recursos y evitar gastos innecesarios.'),
MQ('M03q17', 'En la Procuraduría Regional de Santander, un usuario reclama porque a una señora de 82 años la atendieron antes que a él, que llegó primero. Dice que eso viola el principio de igualdad.', 'El auxiliar le explica que',
  ('no se viola la igualdad, porque la atención preferente a personas mayores es una medida para garantizar igualdad real', 'Correcto. CP, art. 13; CPACA, art. 5, num. 6.'),
  [('sí se viola la igualdad, pero la ley permite excepciones cuando el jefe lo autoriza', 'No es una excepción autorizada por el jefe, sino un mandato legal.'),
   ('sí se viola la igualdad, por eso él podrá ser atendido primero la próxima vez', 'Promesa inventada.'),
   ('no se viola la igualdad, porque las personas mayores siempre llegan primero a las sedes', 'Argumento falso.')],
  'Constitución Política, art. 13; Ley 1437 de 2011, art. 5, num. 6', lib='L1437', d=1, b=3, f='contrastado', r='Atención preferente = igualdad real, no privilegio.'),
MQ('M03q18', 'En la Procuraduría Regional de Atlántico un ciudadano dice que quiere denunciar a la Fiscalía porque «es parte del gobierno y no investiga a los alcaldes del mismo partido». Le pregunta al auxiliar a qué rama pertenece la Fiscalía.', 'El auxiliar le responde que la Fiscalía General de la Nación',
  ('forma parte de la rama judicial, y no de la ejecutiva ni de los órganos de control', 'Correcto. CP, arts. 116 y 249.'),
  [('es un órgano de control como la Procuraduría, por eso ambas vigilan a los alcaldes', 'La Fiscalía es rama judicial.'),
   ('pertenece a la rama ejecutiva, porque el Fiscal General es elegido por el Presidente', 'Lo elige la Corte Suprema de terna del Presidente; no es rama ejecutiva.'),
   ('es una entidad autónoma que no pertenece a ninguna rama del poder público', 'Pertenece a la rama judicial.')],
  'Constitución Política, arts. 116 y 249', lib='CP', d=2, b=2, f='comprension', r='Fiscalía: rama judicial.'),
MQ('M03q19', 'Un señor llega a la Procuraduría Provincial de Ibagué a pedir un duplicado de su cédula, porque la perdió. Dice que pensó que «la Procuraduría y la Registraduría son lo mismo».', 'El auxiliar debe orientarlo explicándole que',
  ('el duplicado lo expide la Registraduría, que pertenece a la organización electoral, y le indica dónde queda la oficina más cercana', 'Correcto. CP, arts. 120 y 266.'),
  [('debe radicar la solicitud en la Procuraduría para que se remita a la Registraduría en 5 días hábiles', 'Una orientación verbal basta: se le informa de inmediato quién es competente.'),
   ('la Procuraduría puede expedir un certificado provisional de identidad mientras tanto', 'La PGN no expide documentos de identidad.'),
   ('debe presentar primero una denuncia por pérdida ante la Procuraduría para iniciar el trámite', 'La pérdida no se denuncia ante la PGN.')],
  'Constitución Política, arts. 120 y 266; Ley 1755 de 2015, art. 21', lib='CP', d=1, b=2, f='quien', r='Organización electoral: Registraduría y CNE.'),
MQ('M03q20', 'Un campesino llega a la Procuraduría Regional de Boyacá a pedir que le otorguen una concesión de aguas para su finca. Dice que la Procuraduría «vigila el ambiente» y por eso debe darle el permiso.', 'La orientación correcta es que',
  ('la concesión la otorga la corporación autónoma regional, mientras que la Procuraduría vigila que las autoridades ambientales cumplan', 'Correcto. La PGN defiende el ambiente vigilando; no otorga permisos (CP, art. 277, num. 4).'),
  [('la Procuraduría puede otorgar el permiso porque defiende los intereses colectivos y el ambiente', 'Vigilar no es otorgar permisos.'),
   ('la concesión la otorga el Ministerio de Ambiente directamente para todo el país', 'En la región, la autoridad es la CAR.'),
   ('debe presentar una acción popular para que un juez le otorgue la concesión de aguas', 'La acción popular no es el trámite de una concesión.')],
  'Constitución Política, art. 277, num. 4; Ley 99 de 1993', lib='CP', d=2, b=3, f='quien', r='La PGN vigila a las autoridades ambientales; no otorga permisos.'),
MQ('M03q21', 'El procurador provincial está de vacaciones y su secretario está incapacitado. Llega una petición sencilla y el auxiliar, que conoce bien el tema, redacta la respuesta de fondo y la firma él mismo «para no dejar vencer el término».', 'Con esta actuación, el auxiliar',
  ('se extralimitó, porque firmó una decisión que la ley no le asigna, aunque su intención fuera cumplir el término', 'Correcto. CP, arts. 6 y 121.'),
  [('actuó correctamente, porque el principio de celeridad le permite firmar en ausencia del jefe', 'La celeridad no crea competencias.'),
   ('actuó correctamente, porque las respuestas sencillas no requieren firma de un funcionario competente', 'Toda respuesta de fondo debe firmarla quien es competente.'),
   ('incurrió en omisión, porque debió esperar a que el procurador regresara de vacaciones', 'El problema es la extralimitación; lo correcto era informar a quien lo reemplaza.')],
  'Constitución Política, arts. 6 y 121', lib='CP', d=2, b=4, f='quepasa', r='Firmar lo que no le corresponde es extralimitación.'),
MQ('M03q22', 'Por un aumento de quejas, el jefe de la Procuraduría Regional de Instrucción del Cauca le pide al auxiliar que durante un mes apoye el escaneo y la organización de expedientes de otra área de la misma regional. Esa tarea no está literalmente en su manual, pero es de apoyo administrativo y documental.', 'Frente a esta orden, el auxiliar debe',
  ('cumplirla, porque es una orden legítima acorde con el nivel y el propósito de su cargo, como prevé la función de «las demás asignadas»', 'Correcto. Función 10 de la OPEC; Ley 1952, art. 38, num. 1.'),
  [('negarse, porque solo puede hacer las tareas que aparecen literalmente en su manual de funciones', 'El manual incluye las demás funciones acordes con el nivel.'),
   ('cumplirla solo si le reconocen horas extras, porque es una función de otra área', 'Exigencia sin fundamento.'),
   ('pedir que la orden pase por la Oficina de Control Interno para que verifique su legalidad', 'No es necesario: es una orden legítima.')],
  'Constitución Política, art. 122; OPEC, función 10; Ley 1952 de 2019, art. 38, num. 1', lib='L1952', d=2, b=3, f='contrastado', r='Orden legítima, acorde con el nivel y el propósito del cargo: se cumple.'),
MQ('M03q23', 'Un contratista de prestación de servicios que apoya el archivo de la Procuraduría Provincial de Tunja le comenta al auxiliar que, como trabaja en la PGN, ya es servidor público y que por eso puede firmar las constancias de radicación.', 'El auxiliar le explica que',
  ('los contratistas de prestación de servicios no son servidores públicos y no pueden asumir funciones permanentes de la planta', 'Correcto. CP, art. 123.'),
  [('sí es servidor público, porque recibe un pago del presupuesto de la Procuraduría', 'Recibir pagos públicos no lo convierte en empleado.'),
   ('sí es servidor público mientras dure el contrato y luego vuelve a ser particular', 'El contrato no crea la calidad de servidor.'),
   ('es servidor público solo si el contrato dura más de un año', 'Regla inventada.')],
  'Constitución Política, art. 123', lib='CP', d=2, b=2, f='comprension', r='Servidores: miembros de corporaciones, empleados y trabajadores del Estado.'),
MQ('M03q24', 'En una reunión de la División Administrativa, un compañero propone que la vacante de técnico que quedó libre se llene ascendiendo directamente al auxiliar con más antigüedad, porque «se lo merece por los años de trabajo».', 'Frente a esta propuesta, lo correcto es recordar que',
  ('el ascenso en la carrera se hace por concurso de méritos, aunque la antigüedad pueda valorarse dentro de él', 'Correcto. CP, arts. 125 y 279.'),
  [('el ascenso por antigüedad es válido si lo aprueba el jefe inmediato por escrito', 'El mérito se acredita por concurso, no por aprobación del jefe.'),
   ('la antigüedad es el criterio principal de la carrera administrativa en la Procuraduría', 'El criterio es el mérito.'),
   ('el ascenso solo requiere que el auxiliar cumpla los requisitos mínimos del cargo de técnico', 'Cumplir requisitos permite concursar; no da el cargo.')],
  'Constitución Política, arts. 125 y 279', lib='CP', d=1, b=3, f='quepasa', r='Ingreso y ascenso: concurso de méritos.'),
MQ('M03q25', 'Durante un taller de inducción, el instructor pregunta para qué existe el Estado según la Constitución. Un compañero responde que su fin principal es «recaudar impuestos y mantener el orden».', 'La respuesta más completa, según el artículo 2 de la Constitución, es que el Estado existe para',
  ('servir a la comunidad, promover la prosperidad general y garantizar la efectividad de los principios, derechos y deberes', 'Correcto. CP, art. 2.'),
  [('recaudar los impuestos necesarios y administrar los bienes públicos de la Nación', 'Son medios, no fines.'),
   ('mantener el orden público y la seguridad de las fronteras por encima de los derechos', 'Los derechos no se subordinan así.'),
   ('elegir a los gobernantes y garantizar el funcionamiento de las tres ramas del poder', 'Es organización, no fin del Estado.')],
  'Constitución Política, art. 2', lib='CP', d=1, b=2, f='comprension', r='Fines del Estado: servir, promover la prosperidad, garantizar derechos.'),
MQ('M03q26', 'Al revisar el libro de radicación de la Procuraduría Regional de Córdoba, el auxiliar descubre que él mismo registró hace tres días una queja con la fecha equivocada, lo que puede afectar el conteo de términos. Nadie lo ha notado.', 'Desde el valor de la honestidad, el auxiliar debe',
  ('informar el error a su jefe y corregirlo dejando constancia, para que los términos se cuenten con la fecha real', 'Correcto. Código de Integridad: honestidad.'),
  [('corregir la fecha sin dejar constancia, porque así nadie se ve afectado por el error', 'Corregir sin constancia altera el registro.'),
   ('dejar la fecha equivocada, porque cambiar un registro oficial está prohibido', 'Mantener un error que afecta términos no es honesto ni diligente.'),
   ('esperar a ver si alguien lo nota y, en ese caso, explicar lo sucedido', 'La honestidad no espera a ser descubierta.')],
  'Código de Integridad del Servicio Público (MIPG, política de integridad)', lib='D1499', d=1, b=3, f='mejor', r='Honestidad: reconocer y corregir con constancia.'),
MQ('M03q27', 'En la ventanilla de la Procuraduría Regional de Chocó, el auxiliar atiende con detalle a un abogado conocido de la entidad, pero a una mujer indígena que habla poco español le dice que «vuelva con alguien que le traduzca». Otro compañero lo nota.', 'La conducta del auxiliar desconoce, ante todo, el valor de',
  ('respeto, porque reconocer y tratar con igual dignidad a todas las personas es la base del servicio', 'Correcto. Código de Integridad: respeto.'),
  [('diligencia, porque atendió más rápido al abogado que a la usuaria', 'El problema principal no es la rapidez sino el trato.'),
   ('honestidad, porque no le dijo la verdad sobre los trámites que podía hacer', 'No hay engaño; hay trato discriminatorio.'),
   ('compromiso, porque no conocía la lengua de la usuaria y no podía ayudarla', 'Desconocer la lengua no justifica el trato.')],
  'Código de Integridad del Servicio Público; Decreto 1166 de 2016', lib='D1499', d=2, b=3, f='comprension', r='Respeto: igual dignidad para todos.'),
MQ('M03q28', 'Una madre llega angustiada a la Procuraduría Provincial de Cali porque la EPS no autoriza el tratamiento de su hijo. El auxiliar, aunque está a punto de salir a almuerzo, la escucha, revisa qué necesita y le explica con calma a qué dependencia acudir y qué documentos llevar.', 'Esta conducta refleja principalmente el valor de',
  ('compromiso, porque el servidor se pone en el lugar de la persona y busca resolver su necesidad', 'Correcto. Código de Integridad: compromiso.'),
  [('justicia, porque decidió a quién atender primero según la gravedad del caso', 'No decidió entre usuarios.'),
   ('diligencia, porque cumplió exactamente el horario establecido de atención', 'Más que el horario, lo que destaca es la empatía.'),
   ('honestidad, porque le dijo que la Procuraduría no puede obligar a la EPS', 'El caso no trata de eso.')],
  'Código de Integridad del Servicio Público', lib='D1499', d=1, b=2, f='comprension', r='Compromiso: ponerse en los zapatos del ciudadano.'),
MQ('M03q29', 'En la División Administrativa, el auxiliar tiene que entregar el informe de inventario el viernes. Desde el lunes organiza las planillas, verifica las placas y el jueves revisa el documento antes de entregarlo; además apaga los equipos que no se usan para ahorrar energía.', 'Esta forma de trabajar refleja principalmente el valor de',
  ('diligencia, porque cumple a tiempo, con cuidado y usando bien los recursos públicos', 'Correcto. Código de Integridad: diligencia.'),
  [('respeto, porque trata con consideración a los compañeros de la división', 'No es lo que destaca el caso.'),
   ('justicia, porque reparte el trabajo por igual entre todos los compañeros', 'El caso no trata del reparto.'),
   ('compromiso, porque se pone en el lugar de los usuarios externos de la entidad', 'No hay usuario externo en el caso.')],
  'Código de Integridad del Servicio Público', lib='D1499', d=1, b=2, f='comprension', r='Diligencia: a tiempo, con cuidado y cuidando los recursos.'),
MQ('M03q30', 'Al auxiliar de la Procuraduría Regional de Santander le toca repartir las solicitudes de copias entre tres abogados. Uno de ellos, con quien tiene amistad, le pide que le pase solo las solicitudes cortas. El auxiliar las reparte por orden de llegada y en partes iguales.', 'La decisión del auxiliar refleja principalmente el valor de',
  ('justicia, porque actúa con imparcialidad y sin favorecer a nadie por razones personales', 'Correcto. Código de Integridad: justicia.'),
  [('compromiso, porque se esfuerza por entender las necesidades de su amigo', 'Lo que hizo fue no favorecerlo.'),
   ('diligencia, porque repartió las solicitudes en el menor tiempo posible', 'El caso destaca la equidad, no la rapidez.'),
   ('honestidad, porque le contó a su jefe la petición del abogado', 'El caso no dice que lo haya contado.')],
  'Código de Integridad del Servicio Público', lib='D1499', d=1, b=2, f='comprension', r='Justicia: imparcialidad, sin favoritismos.'),
]

EX = {
'M03q11': '''**La regla.** La función administrativa se desarrolla con fundamento en el principio de **publicidad** (CP, art. 209): las autoridades dan a conocer al público y a los interesados, de forma sistemática y permanente, sus actuaciones y decisiones (CPACA, art. 3, num. 9).

**Interpretación.** Un cambio de horario afecta directamente a los usuarios: si no se divulga, la gente llega y encuentra cerrado. Ocultarlo para «evitar reclamos» es justamente lo contrario de la publicidad.

**En este caso.** El auxiliar advierte al jefe que la circular debe publicarse (cartelera, página web, ventanilla).

**Las trampas.** «Solo obliga a servidores» ignora a los usuarios afectados. La economía no autoriza ocultar. La publicidad es de oficio, no a petición.''',
'M03q12': '''**La regla.** Por el principio de **imparcialidad**, las autoridades actúan para asegurar los derechos de todas las personas sin discriminación y sin tener en cuenta factores de afecto o de interés (CPACA, art. 3, num. 3; CP, art. 209). La única prelación es la **atención preferente** que fija la ley (CPACA, art. 5, num. 6).

**Interpretación.** Ser familiar de un servidor no es causa de prelación. Atenderlo primero sería favoritismo.

**En este caso.** El hermano del procurador hace la fila como los demás.

**Las trampas.** Inventar una prelación institucional. Creer que una constancia legaliza el favor. Negar la atención también es trato desigual.''',
'M03q13': '''**La regla.** Por el principio de **eficacia**, las autoridades buscan que los procedimientos logren su finalidad y, para ello, **remueven de oficio los obstáculos puramente formales** y sanean las irregularidades (CPACA, art. 3, num. 11).

**Interpretación.** La petición cumple su objetivo: se sabe quién es el ciudadano porque anexó su cédula. Devolverla por un dígito sería poner la forma por encima del fondo.

**En este caso.** Se tramita con el número correcto, tomado de la copia, y se deja nota en el radicado.

**Las trampas.** Devolver o rechazar crea obstáculos que la ley prohíbe. Tramitar con el dato equivocado generaría errores después.''',
'M03q14': '''**La regla.** Por el principio de **celeridad**, las autoridades **impulsan oficiosamente** los procedimientos y los adelantan sin dilaciones injustificadas (CPACA, art. 3, num. 13).

**Interpretación.** El impulso no es solo del abogado: el auxiliar, dentro de su función de controlar los asuntos asignados (función 7), debe mover lo que le corresponde.

**En este caso.** Proyecta la comunicación según el procedimiento y la pasa a firma del abogado o del procurador.

**Las trampas.** Esperar a que lo pidan es inacción. Archivar sin decisión es irregular. Enviar sin firma salta la competencia.''',
'M03q15': '''**La regla.** El principio de **moralidad** (CP, art. 209) exige actuar con rectitud, lealtad y honestidad. El servidor debe usar la información a la que accede **solo para los fines a que está destinada** (Ley 1952, art. 38, num. 5) y no puede buscar beneficios distintos a su remuneración.

**Interpretación.** Vender información del cargo para que un tercero obtenga ganancias es usar la función pública como negocio privado. Puede ser falta disciplinaria y, según el caso, delito.

**En este caso.** El auxiliar rechaza la propuesta.

**Las trampas.** El problema no es quién puede divulgar el dato, sino el beneficio indebido. No es un asunto de economía ni de derecho de petición.''',
'M03q16': '''**La regla.** Por el principio de **economía**, las autoridades proceden con austeridad y eficiencia, optimizan el uso del tiempo y de los recursos y evitan gastos innecesarios (CPACA, art. 3, num. 12).

**Interpretación.** Cumplir una orden legítima no impide proponer una forma más eficiente de hacerlo. Imprimir 1.200 páginas que todos pueden consultar en digital es un gasto evitable.

**En este caso.** El auxiliar sugiere al jefe compartir el archivo; si el jefe insiste por una razón válida, imprime.

**Las trampas.** No hay un principio de obediencia que anule la economía. Cambiar la orden en silencio no es correcto. Exagerar hasta llamarlo falta tampoco.''',
'M03q17': '''**La regla.** La igualdad (CP, art. 13) incluye la obligación del Estado de proteger especialmente a quienes están en circunstancias de debilidad. Por eso la ley ordena **atención especial y preferente** a personas mayores, con discapacidad, gestantes, niños y personas en indefensión (CPACA, art. 5, num. 6).

**Interpretación.** Tratar igual a quienes están en situaciones distintas produce desigualdad. La atención preferente es una medida de igualdad real, no un privilegio.

**En este caso.** El auxiliar le explica con respeto al usuario la razón legal.

**Las trampas.** No es una excepción que autorice el jefe. No se promete atención prioritaria futura. El argumento de «llegan primero» es falso.''',
'M03q18': '''**La regla.** La Fiscalía General de la Nación **forma parte de la rama judicial** (CP, art. 249) y administra justicia junto con las altas cortes y los jueces (art. 116). Los órganos de control son el Ministerio Público y la Contraloría (art. 117).

**Interpretación.** Confundir la Fiscalía con un órgano de control o con el gobierno es una trampa frecuente. El Fiscal General lo elige la Corte Suprema de terna del Presidente, pero eso no la vuelve rama ejecutiva.

**En este caso.** El auxiliar aclara la naturaleza de la Fiscalía y, si el ciudadano quiere quejarse de un servidor, le indica el trámite.

**Las trampas.** Llamarla órgano de control, rama ejecutiva o entidad sin rama.''',
'M03q19': '''**La regla.** La **Registraduría Nacional del Estado Civil** y el Consejo Nacional Electoral forman la **organización electoral** (CP, art. 120). La Registraduría dirige la identificación de las personas (art. 266) y expide la cédula y sus duplicados.

**Interpretación.** La PGN no expide documentos de identidad. Cuando la persona está en la ventanilla y pregunta algo que no es de la PGN, se le informa **de inmediato** quién es competente (Ley 1755, art. 21, petición verbal).

**En este caso.** El auxiliar le indica la oficina de la Registraduría más cercana.

**Las trampas.** Radicar para remitir en 5 días aplica a peticiones escritas. La PGN no expide certificados de identidad ni recibe denuncias por pérdida.''',
'M03q20': '''**La regla.** La PGN defiende los intereses colectivos, en especial el ambiente (CP, art. 277, num. 4), **vigilando** a las autoridades. Los permisos y concesiones ambientales en la región los otorgan las **corporaciones autónomas regionales** (Ley 99 de 1993).

**Interpretación.** Vigilar no es administrar: la PGN puede advertir a la CAR si no cumple, pero no reemplaza su competencia.

**En este caso.** El auxiliar orienta al campesino a la CAR de su jurisdicción.

**Las trampas.** Creer que la PGN otorga permisos. Decir que el Ministerio otorga todas las concesiones. Confundir la acción popular con un trámite administrativo.''',
'M03q21': '''**La regla.** Los servidores públicos responden por infringir la Constitución y la ley y también **por omisión o extralimitación** en sus funciones (CP, art. 6). Ninguna autoridad puede ejercer funciones distintas de las que le atribuyen la Constitución y la ley (art. 121).

**Interpretación.** La buena intención no crea competencia. Una respuesta de fondo la firma el funcionario competente o quien lo reemplace legalmente.

**En este caso.** Lo correcto era proyectar la respuesta e informar a quien encarga el despacho, o al superior, para que la firmara a tiempo.

**Las trampas.** La celeridad no autoriza firmar. Las respuestas sencillas también requieren firma competente. Aquí la falla no es omisión sino extralimitación.''',
'M03q22': '''**La regla.** No hay empleo público sin funciones detalladas (CP, art. 122). El manual de la OPEC incluye, como función 10, **«las demás funciones asignadas acordes con el nivel, tipo, grado y propósito del cargo»**. El servidor debe cumplir las órdenes superiores **legítimas** (Ley 1952, art. 38, num. 1).

**Interpretación.** Es el caso contrastado de M03q01 y M03q08: allí la tarea era ajena (decidir un archivo o una competencia de otra entidad); aquí es apoyo documental, propio del nivel.

**En este caso.** El auxiliar cumple la orden.

**Las trampas.** Leer el manual de forma literal. Condicionar a horas extras. Pedir aval de la OCI para una orden legítima.''',
'M03q23': '''**La regla.** Son servidores públicos los miembros de las corporaciones públicas, los **empleados** y los **trabajadores** del Estado (CP, art. 123). Los contratistas de prestación de servicios son **particulares** vinculados por contrato: no son empleados ni pueden desempeñar funciones permanentes propias de la planta.

**Interpretación.** El contratista apoya, pero los actos que comprometen a la entidad (constancias, radicados oficiales) los firma el servidor competente. Los particulares que cumplen funciones públicas pueden responder disciplinariamente en los casos que la ley prevé.

**En este caso.** El auxiliar le aclara que no puede firmar las constancias.

**Las trampas.** El pago con recursos públicos, la duración o la vigencia del contrato no crean la calidad de servidor.''',
'M03q24': '''**La regla.** Los empleos del Estado son de **carrera** y el ingreso y el ascenso se hacen por **méritos**, mediante concurso (CP, art. 125). La PGN tiene un sistema especial de carrera regulado por la ley (art. 279; Decreto Ley 262 de 2000).

**Interpretación.** La antigüedad puede contar como experiencia en un concurso, pero no reemplaza la competencia abierta en la que todos los aspirantes demuestran su mérito.

**En este caso.** La vacante se provee por concurso (o, temporalmente, por los mecanismos que la ley permite), no por ascenso directo.

**Las trampas.** La aprobación del jefe no sustituye el concurso. Cumplir requisitos mínimos solo habilita para concursar.''',
'M03q25': '''**La regla.** Son **fines esenciales del Estado** servir a la comunidad, promover la prosperidad general y garantizar la efectividad de los principios, derechos y deberes de la Constitución, facilitar la participación, defender la independencia nacional, mantener la integridad territorial y asegurar la convivencia pacífica (CP, art. 2).

**Interpretación.** Los impuestos y la organización de las ramas son **medios** para cumplir esos fines. Por eso todo servidor está «al servicio del Estado y de la comunidad» (art. 123).

**En este caso.** La respuesta completa es la del art. 2.

**Las trampas.** Confundir medios (recaudar, organizar) con fines. Subordinar los derechos al orden.''',
'M03q26': '''**La regla.** El Código de Integridad del Servicio Público (política de integridad de MIPG) define la **honestidad** como actuar siempre con fundamento en la verdad, cumpliendo los deberes con transparencia y rectitud. El deber de custodiar la información y la documentación (Ley 1952, art. 38, num. 6) refuerza esa obligación.

**Interpretación.** Un error de fecha en el radicado cambia el conteo de términos y puede perjudicar al ciudadano o a la entidad. Reconocerlo y corregirlo con constancia deja trazabilidad.

**En este caso.** Informa al jefe, corrige y deja nota de la corrección.

**Las trampas.** Corregir en silencio altera el registro. Dejar el error a propósito no es una opción. La honestidad no espera a ser descubierta.''',
'M03q27': '''**La regla.** El valor del **respeto** en el Código de Integridad significa reconocer, valorar y tratar de manera digna a todas las personas, con sus virtudes y defectos, sin importar su labor, procedencia, título u otra condición. El Decreto 1166 de 2016 prevé además la atención de peticiones en lenguas nativas.

**Interpretación.** La diferencia de trato entre el abogado y la usuaria indígena es discriminación. Lo correcto era buscar apoyo para comunicarse con ella.

**En este caso.** La falla principal es de respeto.

**Las trampas.** Reducirlo a rapidez (diligencia) o a falta de conocimiento (compromiso). No hay engaño (honestidad).''',
'M03q28': '''**La regla.** El valor del **compromiso** en el Código de Integridad significa ser consciente de la importancia del rol como servidor y estar dispuesto a **comprender y resolver las necesidades** de las personas con las que se relaciona, poniéndose en su lugar.

**Interpretación.** Escuchar con calma, entender la urgencia y dar una orientación concreta (dónde ir, qué llevar) es compromiso en la práctica, que coincide con la competencia de orientación al usuario.

**En este caso.** El valor que más se destaca es el compromiso.

**Las trampas.** No hay decisión entre usuarios (justicia). No se trata de cumplir un horario (diligencia). El caso no habla de decir la verdad sobre un límite (honestidad).''',
'M03q29': '''**La regla.** El valor de la **diligencia** en el Código de Integridad significa cumplir con los deberes y responsabilidades **de la mejor manera posible, con atención, prontitud y eficiencia**, para optimizar el uso de los recursos del Estado.

**Interpretación.** Planear, verificar, revisar antes de entregar y cuidar los recursos (energía, papel) son las conductas típicas de la diligencia.

**En este caso.** Entrega a tiempo, con calidad y cuidando los recursos.

**Las trampas.** El respeto se refiere al trato; la justicia, a la imparcialidad; el compromiso, a ponerse en el lugar del usuario.''',
'M03q30': '''**La regla.** El valor de la **justicia** en el Código de Integridad significa actuar con imparcialidad, garantizando los derechos de las personas con equidad, igualdad y sin discriminación. Se relaciona con el principio de imparcialidad (CPACA, art. 3, num. 3).

**Interpretación.** Repartir el trabajo por orden de llegada y en partes iguales, aunque un amigo pida un trato distinto, es actuar sin favoritismos.

**En este caso.** El valor que se destaca es la justicia.

**Las trampas.** No hubo esfuerzo por complacer al amigo (compromiso). El caso no destaca la rapidez (diligencia). No dice que haya informado al jefe (honestidad).''',
}
