# -*- coding: utf-8 -*-
"""Módulos del paquete D (Sustanciador 4SU-11, Convocatoria 234-2026).
M18 Constitución Política: principios, derechos y Ministerio Público · M25 Bases de datos y sistemas de información del despacho.
Artículos leídos en el normograma de la Cancillería y de la Procuraduría (15 dic. 2026); textos y casos propios.
Las fechas se calcularon con Python, con los festivos de 2027."""
from _h import MOD, MQ, L, C, T

# ---------------------------------------------------------------- M18
M18 = MOD('M18', '4', 'Constitución Política: principios, derechos y Ministerio Público', 'Principios fundamentales, derechos que llegan al despacho, tutela, cumplimiento y acciones populares, deberes, estructura del Estado y Ministerio Público', '#F6DCDC', 'oficial', [1, 4, 6, 15],
 'Conocimiento esencial específico: Constitución Política', 3,
 [L('M18l1', 'Los principios fundamentales trabajando en el despacho', '''
Los artículos 1 a 10 no son un preámbulo decorativo: el sustanciador los usa para decidir cómo atiende, qué proyecta y qué norma aplica.

| Artículo | Qué dice | Cómo aparece en una procuraduría judicial |
|---|---|---|
| **1** | Estado social de derecho, república unitaria, descentralizada, democrática, participativa y pluralista, fundada en la dignidad humana | La dignidad de quien llega a la ventanilla no depende de su condición |
| **2** | Las autoridades están instituidas para proteger a **todas las personas residentes en Colombia** | Un extranjero residente se atiende igual que un nacional |
| **3** | La soberanía reside en el pueblo | Base de la participación y del control ciudadano |
| **4** | La Constitución es **norma de normas**: si una ley u otra norma es incompatible, se aplica la Constitución. Nacionales y extranjeros deben acatarla y respetar a las autoridades | **Excepción de inconstitucionalidad**: el procurador puede pedir al juez que la aplique; el sustanciador la propone en el proyecto, no la decide |
| **5** | Primacía de los derechos inalienables; la familia, institución básica | Prevalencia de la persona sobre la forma |
| **6** | Los particulares responden por infringir la Constitución y la ley; los servidores, además, por **omisión o extralimitación** | Hacer menos o más de lo que manda la función es falta |
| **7 y 8** | Diversidad étnica y cultural; obligación de proteger las riquezas culturales y naturales | Atención con enfoque diferencial |
| **10** | El castellano es el idioma oficial; las lenguas de los grupos étnicos **también son oficiales en sus territorios** | Intérprete para quien habla solo su lengua |

**La silla del sustanciador.** Proyecta, propone y alerta. Quien decide inaplicar una norma, intervenir o firmar es el procurador judicial; quien inaplica en un proceso es el juez.

> Para recordarlo: **la Constitución manda sobre todas las normas; el sustanciador la invoca en el proyecto y el que firma decide.**
''', rec='Art. 2: protege a todos los residentes. Art. 4: norma de normas y excepción de inconstitucionalidad. Art. 6: omisión o extralimitación. Art. 10: lenguas oficiales en sus territorios.', trampa='Creer que el sustanciador puede inaplicar por su cuenta una norma que considera inconstitucional.', fuentes=['CPDER', 'CP']),
  L('M18l2', 'Los derechos que más llegan a la procuraduría judicial', '''
| Derecho | Lo esencial | Error frecuente |
|---|---|---|
| **Igualdad (art. 13)** | Mismo trato y protección; el Estado promueve la igualdad **real** con medidas en favor de grupos discriminados y protege a quien está en **debilidad manifiesta** | Creer que igualdad es dar a todos exactamente lo mismo |
| **Intimidad y habeas data (art. 15)** | Derecho a **conocer, actualizar y rectificar** lo registrado en bancos de datos públicos y privados. La correspondencia es **inviolable** (solo orden judicial). Libros de contabilidad y documentos privados se pueden exigir para efectos tributarios, judiciales y de inspección, vigilancia e intervención del Estado | Borrar todo el registro cuando basta corregir el dato |
| **Petición (art. 23)** | Peticiones respetuosas a las autoridades y pronta resolución; la ley puede regular su ejercicio ante **organizaciones privadas** | Pensar que solo procede ante entidades públicas |
| **Debido proceso (art. 29)** | En **toda clase de actuaciones judiciales y administrativas**: ley preexistente, juez competente, formas propias, presunción de inocencia, defensa, proceso sin dilaciones, controvertir pruebas, impugnar la condena, **no ser juzgado dos veces por el mismo hecho**. Es **nula de pleno derecho** la prueba obtenida con violación del debido proceso | Anular todo el proceso por una prueba ilícita: se excluye esa prueba |
| **Acceso a la justicia (art. 229)** | Garantizado a toda persona; la **ley** dice cuándo se puede sin abogado | Decirle a un ciudadano que siempre necesita apoderado |
| **Documentos públicos (art. 74)** | Acceso salvo los casos que establezca la ley | Negar sin norma de reserva |

**Aplicación inmediata (art. 85).** No necesitan ley que los desarrolle para exigirse los derechos de los artículos **11 a 21, 23, 24, 26 a 31, 33, 34, 37 y 40**. Quedan por fuera, entre otros, el **22** (paz), el **25** (trabajo), el **32**, el **35**, el **36**, el **38** y el **39**. Que un derecho no esté en la lista no significa que no sea fundamental.

**Ambiente (arts. 79 y 80).** Derecho colectivo a un ambiente sano, participación de la comunidad en las decisiones que puedan afectarlo y deber del Estado de prevenir y controlar el deterioro, imponer sanciones y exigir la reparación de los daños.

> Para recordarlo: **85 = 11 a 21, 23, 24, 26 a 31, 33, 34, 37 y 40. El 25 no está. Prueba ilícita: se cae la prueba, no el proceso.**
''', rec='Habeas data: conocer, actualizar, rectificar. Art. 29 vale también en lo administrativo. Prueba ilícita: nula de pleno derecho. Art. 85 no incluye el 22 ni el 25.', trampa='Afirmar que todos los derechos del capítulo de derechos fundamentales son de aplicación inmediata.', fuentes=['CPDER']),
  L('M18l3', 'Mecanismos de protección y deberes, desde la silla del sustanciador', '''
El sustanciador no demanda por el ciudadano, pero lo **orienta** con precisión y **proyecta** los conceptos del procurador. Estas son las reglas finas que deciden casos.

| Mecanismo | Regla fina | Fuente |
|---|---|---|
| **Tutela (art. 86)** | Fallo en máximo **10 días**; impugnación dentro de los **3 días** siguientes a la notificación; el superior falla en **20 días** | CP, art. 86; Decreto 2591, arts. 29, 31 y 32 |
| | **No procede**: si hay otro medio eficaz (salvo transitoria), para **derechos colectivos** (salvo perjuicio irremediable del titular), por **daño consumado** (salvo que la violación continúe) y contra **actos generales** | Decreto 2591, art. 6 |
| | **Agente oficioso** solo si el titular **no está en condiciones** de defenderse, y debe decirlo. También la presentan el Defensor del Pueblo y los personeros | Art. 10 |
| | **Temeridad**: la misma tutela ante varios jueces sin motivo se rechaza o se niega toda | Art. 38 |
| | **Incumplimiento del fallo**: a las 48 horas el juez requiere al superior; **desacato**: arresto hasta 6 meses y multa hasta 20 salarios mínimos | Arts. 27 y 52 |
| **Cumplimiento (art. 87)** | Exige **renuencia** (pedir y esperar 10 días). **No procede** si el derecho se protege con tutela (el juez la tramita como tutela) ni para normas que establezcan **gastos** | Ley 393 de 1997, arts. 8 y 9 |
| **Acción popular (art. 88)** | Mientras **subsista la amenaza** (el plazo de cinco años fue declarado inexequible); sin abogado; al Ministerio Público se le **comunica** el auto admisorio; su intervención en el **pacto de cumplimiento** es **obligatoria** | Ley 472 de 1998, arts. 11, 13, 21 y 27 |
| **Acción de grupo** | Daño a un número plural: **al menos 20 personas** | Ley 472, art. 46 |
| **Otros (art. 89)** | La ley establece los demás recursos para defender el orden jurídico | CP, art. 89 |

**Responsabilidad del Estado (art. 90).** El Estado responde por el daño antijurídico de sus autoridades; si lo condenan por la conducta **dolosa o gravemente culposa** de un agente, debe **repetir** contra él.

**Quejas (art. 92).** Cualquier persona **natural o jurídica** puede pedir sanciones penales o disciplinarias por la conducta de las autoridades.

**Deberes (art. 95).** El ejercicio de los derechos implica responsabilidades: respetar los derechos ajenos y **no abusar de los propios**, **colaborar para el buen funcionamiento de la administración de justicia**, proteger los recursos naturales y velar por un ambiente sano, entre otros. El deber no suspende el derecho: frente a peticiones reiterativas ya resueltas, la autoridad se remite a la respuesta anterior (Ley 1755, art. 19), pero no deja de recibirlas.

> Para recordarlo: **tutela = fundamental, subsidiaria, no colectiva, no consumada; cumplimiento = renuencia, sin gastos y sin tutela posible; popular = mientras dure la amenaza; grupo = 20.**
''', rec='Tutela improcedente por daño consumado o derecho colectivo, salvo excepciones. Cumplimiento no procede para gastos ni cuando cabe tutela. Popular: mientras subsista la amenaza. Grupo: 20 personas. Repetición: dolo o culpa grave.', trampa='Aplicar a la acción popular el plazo de cinco años que la Corte declaró inexequible.', fuentes=['CPDER', 'D2591C', 'L393', 'L472', 'L1755']),
  L('M18l4', 'Estructura del Estado, control y Ministerio Público', '''
| Artículo | Regla | Pregunta típica |
|---|---|---|
| **113** | Ramas legislativa, ejecutiva y judicial, más órganos autónomos; funciones separadas, pero **colaboración armónica** | ¿Puede la procuraduría judicial ayudar a un juzgado? Sí, dentro de sus funciones, sin asumir las del juez |
| **116** | Particulares pueden ser investidos **transitoriamente** de la función de administrar justicia como jurados, **conciliadores** o árbitros | Un conciliador de un centro privado no se vuelve servidor público |
| **117 y 118** | Órganos de control: Ministerio Público y Contraloría. El Ministerio Público guarda y promueve los derechos humanos, protege el interés público y vigila la conducta oficial | — |
| **121** | Ninguna autoridad ejerce funciones distintas de las que le dan la Constitución y la ley | Colaborar no es asumir competencias ajenas |
| **122 y 123** | Ningún empleo sin funciones detalladas; juramento antes de ejercer; la ley fija el régimen de los **particulares que temporalmente desempeñen funciones públicas** | — |
| **209** | Principios de la función administrativa; las autoridades **coordinan** sus actuaciones; control interno | — |
| **275 a 277** | El Procurador dirige el Ministerio Público; lo elige el Senado; diez funciones, entre ellas **intervenir en procesos** ante autoridades judiciales o administrativas **cuando sea necesario en defensa del orden jurídico, del patrimonio público o de los derechos y garantías fundamentales** (num. 7) y exigir información a servidores y particulares (num. 9) | La intervención se motiva en una de esas tres causas |
| **278** | Funciones que el Procurador ejerce **directamente** | — |
| **280** | Los agentes del Ministerio Público tienen las calidades y la remuneración de los magistrados y jueces de mayor jerarquía ante quienes actúan | — |
| **281 a 283** | Defensor del Pueblo: autónomo; lo elige la Cámara de terna del Presidente; promueve los derechos humanos, invoca habeas corpus, interpone tutelas y acciones populares y **organiza y dirige la defensoría pública** | El abogado gratuito para un procesado penal lo asigna la Defensoría, no la Procuraduría |
| **284** | Procurador y Defensor pueden pedir información a las autoridades sin que se les oponga reserva, salvo las excepciones de la Constitución y la ley | — |

> Para recordarlo: **el procurador judicial interviene por orden jurídico, patrimonio público o derechos fundamentales; la defensoría pública es del Defensor; colaborar armónicamente no es asumir la función del otro.**
''', rec='277-7: interviene por orden jurídico, patrimonio público o derechos fundamentales. 282-4: defensoría pública. 113: colaboración armónica sin invadir (121). 116: conciliadores particulares, transitorios.', trampa='Confundir la colaboración armónica con asumir una función que es de otra autoridad.', fuentes=['CPDER', 'CP']),
 ],
 T('Constitución en el despacho', T('!Principios (1-10)', 'Art. 2: todos los residentes', 'Art. 4: norma de normas', 'Art. 6: omisión o extralimitación', 'Art. 10: lenguas oficiales en sus territorios'),
   T('!Derechos', '13 igualdad real y debilidad manifiesta', '15 conocer, actualizar, rectificar', '23 petición, también ante privados', '29 en toda actuación; prueba ilícita nula', '85: 11-21, 23, 24, 26-31, 33, 34, 37, 40', '229 sin abogado cuando la ley lo dice'),
   T('!Mecanismos', 'Tutela: improcedencias del art. 6', 'Agencia oficiosa y temeridad', 'Desacato', 'Cumplimiento: renuencia, sin gastos', 'Popular: mientras subsista la amenaza', 'Grupo: 20 personas'),
   T('Deberes y Estado', '95: no abusar, colaborar con la justicia', '90: repetición por dolo o culpa grave', '113 colaboración · 121 competencia'),
   T('!Ministerio Público', '277-7: tres causas de intervención', '282: defensoría pública del Defensor', '284: información sin reserva, salvo ley')),
 [
 MQ('M18q01', 'La sustanciadora de la Procuraduría Judicial II para Asuntos Administrativos de Bucaramanga proyecta el concepto que el procurador rendirá en un proceso de nulidad. Al estudiar el expediente advierte que el acuerdo municipal aplicado al demandante es abiertamente incompatible con un artículo de la Constitución. El procurador está de comisión hasta el jueves y el concepto debe radicarse el viernes; el juzgado queda en el tercer piso del mismo edificio.',
   'De acuerdo con el artículo 4 de la Constitución Política y con el papel de quien proyecta el concepto, la sustanciadora debe',
   ('proponer en el proyecto que se pida al juez aplicar la Constitución sobre el acuerdo, para que el procurador decida si lo acoge', 'Correcto. La Constitución es norma de normas (art. 4); la sustanciadora propone y el procurador decide qué pide al juez, que es quien inaplica.'),
   [('declarar en el proyecto que el acuerdo queda inaplicado, porque cualquier servidor que advierta la incompatibilidad puede dejar de aplicarlo', 'Quien proyecta no decide, y en el proceso quien inaplica es el juez.'),
    ('aplicar el acuerdo sin comentarios, porque mientras la Corte Constitucional no lo declare inexequible conserva toda su fuerza', 'Los acuerdos municipales no los juzga la Corte Constitucional, y el art. 4 obliga a preferir la Constitución.'),
    ('aplicar el acuerdo, porque una norma local y especial expedida después de 1991 prevalece sobre la regla general constitucional', 'Razón legal falsa: ninguna norma prevalece sobre la Constitución.')],
   'Constitución Política, art. 4', lib='CPDER', d=2, b=4, f='quien', r='Norma incompatible con la Constitución: el sustanciador lo propone; el procurador pide y el juez inaplica.'),
 MQ('M18q02', 'Un ciudadano venezolano que vive en Barrancabermeja hace cuatro años, con un permiso de permanencia vencido desde hace dos meses, se acerca a la Procuraduría Judicial I para Asuntos Civiles a pedir orientación porque su arrendador retuvo sus documentos. El sustanciador que atiende la ventanilla recibe el comentario de un compañero: «A los extranjeros sin papeles al día no les damos turno». En la sala esperan otras tres personas.',
   'De acuerdo con los artículos 2 y 4 de la Constitución Política, la actuación que corresponde al sustanciador es',
   ('atenderlo y orientarlo, porque las autoridades están instituidas para proteger a todas las personas residentes en Colombia', 'Correcto. Art. 2: protección a todas las personas residentes; art. 4: también los extranjeros deben acatar la Constitución y respetar a las autoridades.'),
   [('remitirlo a Migración Colombia antes de atenderlo, porque esa entidad debe resolver primero su situación migratoria para que pueda ser oído', 'Competencia ajena: su situación migratoria no condiciona la orientación que pide.'),
    ('atenderlo solo si llega con apoderado, porque un extranjero con permiso vencido no puede actuar directamente ante las autoridades del país', 'Requisito inventado: no se exige apoderado para recibir orientación.'),
    ('negarle el turno, porque el deber de acatar la Constitución recae en los nacionales y la protección de las autoridades se limita a ellos', 'Razón falsa: el art. 4 incluye a los extranjeros y el art. 2 protege a todos los residentes.')],
   'Constitución Política, arts. 2 y 4', lib='CPDER', d=1, b=3, f='mejor', r='Las autoridades protegen a todas las personas residentes en Colombia.'),
 MQ('M18q03', 'La Procuraduría Provincial de Riohacha programa una audiencia de conciliación extrajudicial. La convocante es una mujer wayuu que vive en un resguardo de la Alta Guajira y habla solo wayuunaiki. El convocado, un comerciante de Maicao, ofrece que su hijo, que habla la lengua, traduzca en la audiencia para «no perder tiempo». La sustanciadora está elaborando las citaciones y la sala tiene capacidad para doce personas.',
   'De acuerdo con los artículos 7, 10 y 13 de la Constitución Política, lo procedente es que la sustanciadora',
   ('gestione un intérprete independiente, porque la lengua de la convocante es oficial en su territorio y ella debe comprender la audiencia', 'Correcto. Diversidad étnica (art. 7), lenguas oficiales en sus territorios (art. 10) e igualdad real (art. 13).'),
   [('acepte que traduzca el hijo del convocado, porque conoce la lengua y así la audiencia se realiza en la fecha prevista sin demoras', 'Atajo que compromete la imparcialidad: el traductor es pariente de la contraparte.'),
    ('realice la audiencia en castellano, porque es el idioma oficial de Colombia y las demás lenguas solo se usan en la vida privada', 'Lee a medias el art. 10: las lenguas étnicas también son oficiales en sus territorios.'),
    ('aplace la audiencia hasta que la convocante asista con un abogado que hable castellano y la represente en todas las etapas', 'Traslada a la usuaria una carga que corresponde a la autoridad.')],
   'Constitución Política, arts. 7, 10 y 13', lib='CPDER', d=2, b=4, f='mejor', r='Lengua étnica: oficial en su territorio; la autoridad garantiza la comprensión con intérprete imparcial.'),
 MQ('M18q04', 'El sustanciador de la Procuraduría Judicial I para Asuntos Laborales de Cúcuta proyecta un concepto en una tutela. En el borrador escribió: «Según el artículo 85 de la Constitución, son de aplicación inmediata los derechos a la igualdad, al habeas data, de petición, al debido proceso y al trabajo». La procuradora le pide revisar la frase antes de firmar. El concepto ya tiene once páginas y cita tres sentencias.',
   'Al contrastar la frase con la lista del artículo 85 de la Constitución Política, el sustanciador debe',
   ('retirar el derecho al trabajo de esa enumeración, porque el artículo 25 no figura en la lista del 85, aunque eso no le quita su carácter fundamental', 'Correcto. El art. 85 enumera 11 a 21, 23, 24, 26 a 31, 33, 34, 37 y 40; el 25 no está.'),
   [('retirar el habeas data, porque la lista del artículo 85 empieza en el artículo 16 y deja por fuera la intimidad y el buen nombre', 'Falso: la lista comienza en el art. 11 e incluye el 15.'),
    ('retirar el derecho de petición, porque su ejercicio depende de la ley estatutaria que lo reglamenta y no se aplica de manera inmediata', 'Falso: el art. 23 está en la lista del 85.'),
    ('dejar la frase como está, porque todos los derechos del capítulo de los derechos fundamentales son de aplicación inmediata', 'La lista es cerrada: quedan por fuera, entre otros, el 22 y el 25.')],
   'Constitución Política, arts. 25 y 85', lib='CPDER', d=3, b=4, f='comprension', r='Art. 85: 11 a 21, 23, 24, 26 a 31, 33, 34, 37 y 40. El 25 no está.'),
 MQ('M18q05', 'Una ciudadana radicó en marzo una petición ante una gobernación para conocer el estado de un subsidio de vivienda. En junio, la oficina jurídica le contestó que «no puede tramitarse hasta que el Gobierno expida el decreto que reglamente el procedimiento interno de peticiones». Ella acude a la Procuraduría Judicial II para Asuntos Administrativos de Tunja con la respuesta impresa y la copia de su cédula.',
   'De acuerdo con los artículos 23 y 85 de la Constitución Política, la orientación que debe dar el sustanciador es que la respuesta de la gobernación',
   ('desconoce que el derecho de petición es de aplicación inmediata y no puede condicionarse a que se expida un reglamento interno', 'Correcto. El art. 23 está en la lista del art. 85 y se ejerce sin esperar desarrollo reglamentario.'),
   [('es válida, porque mientras no exista el decreto la entidad no tiene un procedimiento que le permita responder de fondo a la ciudadana', 'Razón falsa: un derecho de aplicación inmediata no espera reglamento.'),
    ('es válida, aunque la gobernación debió informarle una fecha aproximada en la que se expedirá el decreto que reglamente el trámite', 'Cierta a medias sobre informar, pero la negativa sigue siendo improcedente.'),
    ('debe ser anulada por la Procuraduría, que puede ordenar a la gobernación responder dentro de los cinco días siguientes a su decisión', 'Extralimitación: la Procuraduría no anula actos ni da órdenes de esa clase.')],
   'Constitución Política, arts. 23 y 85', lib='CPDER', d=2, b=3, f='quepasa', r='La petición es de aplicación inmediata: no espera reglamento.'),
 MQ('M18q06', 'A una audiencia de conciliación en la Procuraduría Judicial I para Asuntos Civiles de Ibagué está citada una convocante con discapacidad visual total. Ella llama dos días antes y pide que el día de la audiencia le lean en voz alta el acta y le entreguen copia en un formato que pueda leer con el lector de pantalla de su celular. El secretario contesta que «a todos se les entrega el acta impresa, sin excepciones». La audiencia es a las 9:00.',
   'De acuerdo con el artículo 13 de la Constitución Política y la Ley 1618 de 2013, la respuesta adecuada es',
   ('acceder a la lectura del acta y a la copia accesible, porque la igualdad real exige ajustes frente a una barrera de comunicación', 'Correcto. Art. 13: igualdad real y protección especial; Ley 1618: ajustes razonables frente a barreras comunicativas.'),
   [('entregarle el acta impresa como a los demás, porque la igualdad ante la ley significa dar exactamente el mismo trato a todas las personas', 'Confunde igualdad formal con igualdad real.'),
    ('exigirle que asista con un acompañante que le lea el acta, porque la Procuraduría no está obligada a cambiar el formato de sus documentos', 'Traslada la carga a la usuaria y desconoce los ajustes razonables.'),
    ('remitir la solicitud a la Defensoría del Pueblo, porque la protección de las personas con discapacidad es una función exclusiva de esa entidad', 'Competencia ajena: el ajuste lo hace la autoridad que atiende.')],
   'Constitución Política, art. 13; Ley 1618 de 2013, art. 2', lib='CPDER', d=2, b=3, f='mejor', r='Igualdad real: ajustes razonables para quien enfrenta una barrera.'),
 MQ('M18q07', 'Un comerciante de Duitama descubre, al pedir una constancia, que en el sistema de información de la Procuraduría Provincial figura como convocado en una conciliación de 2025 en la que nunca participó. El sustanciador revisa el expediente físico y confirma que el convocado real tiene una cédula que difiere en un dígito y que hubo un error al digitarla. El comerciante pide que se corrija y trae su cédula original.',
   'De acuerdo con el artículo 15 de la Constitución Política, lo que corresponde es',
   ('corregir la cédula en el registro con base en el expediente, dejar constancia del ajuste e informárselo al comerciante', 'Correcto. Habeas data: derecho a rectificar la información inexacta; la corrección se soporta en el expediente.'),
   [('eliminar del sistema el registro completo de esa conciliación, porque contiene un dato erróneo y no puede seguir publicado de ninguna forma', 'Borrar la actuación afecta a las partes reales; basta rectificar el dato.'),
    ('negar la corrección, porque solo un juez puede ordenar que se modifique la información que reposa en las bases de datos de una entidad pública', 'Razón falsa: la rectificación se pide directamente a quien administra el dato.'),
    ('indicarle que presente primero una acción de tutela, porque el habeas data solo se protege cuando un juez reconoce la vulneración del derecho', 'Inacción: la entidad puede y debe rectificar a solicitud del titular.')],
   'Constitución Política, art. 15', lib='CPDER', d=2, b=4, f='quesigue', r='Dato inexacto: se rectifica el dato, no se borra la actuación.'),
 MQ('M18q08', 'La Procuraduría Provincial de Vélez adelanta una actuación preventiva sobre los recursos públicos que una cooperativa privada administra para el programa de alimentación escolar. El procurador le pide al sustanciador proyectar un oficio que solicite los libros de contabilidad del programa. El gerente responde por anticipado que «los libros de una empresa privada están protegidos por la intimidad». La cooperativa tiene sede en Barbosa y doce empleados.',
   'De acuerdo con los artículos 15 y 277 de la Constitución Política, el sustanciador debe proyectar el oficio teniendo en cuenta que',
   ('el Procurador puede exigir información a los particulares, y la intimidad no impide pedir libros contables en los casos de inspección y vigilancia', 'Correcto. Art. 277, num. 9, y art. 15, que permite exigir libros y documentos para inspección, vigilancia o intervención del Estado.'),
   [('la información solo podrá pedirse con orden de un juez, porque los libros de contabilidad tienen la misma protección que la correspondencia privada', 'Confunde los dos incisos del art. 15: la orden judicial es para interceptar correspondencia.'),
    ('la cooperativa tiene razón, porque la Procuraduría solo puede pedir información a los servidores públicos y nunca a los particulares', 'Falso: el art. 277, num. 9, incluye a los particulares.'),
    ('la solicitud debe dirigirse a la Contraloría, porque solo ella puede revisar los libros de quienes manejan recursos públicos', 'Competencia ajena: la Procuraduría también puede exigir la información.')],
   'Constitución Política, arts. 15 y 277, num. 9', lib='CPDER', d=3, b=4, f='mejor', r='Libros contables: exigibles en inspección y vigilancia; correspondencia: solo con orden judicial.'),
 MQ('M18q09', 'Un padre de familia llega a la Procuraduría Judicial I para Asuntos de Familia de Neiva con la copia de una petición que radicó hace dos meses ante un colegio privado para obtener el certificado de notas de su hijo. El colegio no le ha contestado. Un compañero de la sala le dijo que «el derecho de petición solo sirve con entidades públicas». El padre viene acompañado de su hijo de nueve años.',
   'De acuerdo con el artículo 23 de la Constitución Política, la orientación correcta es que',
   ('el derecho de petición también puede ejercerse ante organizaciones privadas, en los términos en que la ley regula su ejercicio frente a ellas', 'Correcto. El art. 23 autoriza al legislador a reglamentar la petición ante organizaciones privadas.'),
   [('el derecho de petición solo procede ante autoridades, de modo que debe acudir primero al Ministerio de Educación para que ordene al colegio', 'Razón falsa: el art. 23 prevé la petición ante organizaciones privadas.'),
    ('la Procuraduría ordenará al colegio que responda dentro de los diez días siguientes, porque vigila a todas las instituciones educativas', 'Extralimitación: la Procuraduría no da esa orden a un particular.'),
    ('solo puede insistir con una nueva petición verbal en el colegio, porque las peticiones escritas ante particulares no generan ninguna obligación', 'Razón falsa sin base en la Constitución.')],
   'Constitución Política, art. 23', lib='CPDER', d=1, b=2, f='comprension', r='La petición también se ejerce ante organizaciones privadas, en los términos de la ley.'),
 MQ('M18q10', 'En un proceso disciplinario de la Procuraduría Provincial de Socorro contra un tesorero municipal, el quejoso aporta impresiones de correos del investigado y reconoce en su escrito que las obtuvo ingresando sin permiso a la cuenta institucional del tesorero. Hay además un informe de auditoría y dos testimonios practicados en legal forma. El sustanciador debe proyectar el auto que decide sobre las pruebas. El expediente tiene 240 folios.',
   'De acuerdo con el artículo 29 de la Constitución Política, el proyecto debe',
   ('excluir los correos, porque la prueba obtenida con violación del debido proceso es nula de pleno derecho, y seguir con las pruebas válidas', 'Correcto. Art. 29: la nulidad recae sobre la prueba ilícita; el resto de la actuación y las pruebas legales se conservan.'),
   [('declarar nula toda la actuación, porque una sola prueba ilícita contamina el proceso completo y obliga a empezar de nuevo desde la queja', 'Extralimita el efecto: la Constitución anula la prueba, no todo el proceso.'),
    ('admitir los correos, porque el interés público en la buena gestión del tesoro prevalece sobre la forma en que el quejoso obtuvo la información', 'Razón falsa: la nulidad de la prueba ilícita es de pleno derecho.'),
    ('admitir los correos si el quejoso ratifica su contenido bajo juramento, porque así la prueba queda convalidada y puede valorarse', 'Atajo: la ratificación no sana la forma ilícita de obtenerla.')],
   'Constitución Política, art. 29', lib='CPDER', d=3, b=4, f='quesigue', r='Prueba ilícita: nula de pleno derecho; se excluye y el proceso sigue con las demás.'),
 MQ('M18q11', 'Una personería municipal sancionó a un inspector de policía, con decisión en firme, por haber cobrado un trámite gratuito. Dos meses después llega a la Procuraduría Provincial de Zipaquirá una queja de otro ciudadano por el mismo cobro, en la misma fecha y al mismo usuario. El sustanciador verifica en el sistema que la sanción de la personería está ejecutoriada. El inspector sigue en el cargo.',
   'De acuerdo con el artículo 29 de la Constitución Política, el sustanciador debe proyectar una decisión que',
   ('se abstenga de abrir actuación, porque ese hecho ya fue juzgado en firme y nadie puede ser juzgado dos veces por el mismo hecho', 'Correcto. Prohibición de doble juzgamiento (art. 29); se deja constancia de la sanción ejecutoriada.'),
   [('abra investigación, porque la Procuraduría tiene poder preferente y puede revisar cualquier decisión de las personerías aunque esté en firme', 'El poder preferente permite asumir un asunto, no volver a juzgar lo ya decidido.'),
    ('abra investigación, porque la nueva queja la presentó un ciudadano distinto y eso convierte el cobro en un hecho diferente al ya sancionado', 'El hecho es el mismo; cambiar de quejoso no lo vuelve otro.'),
    ('suspenda el trámite hasta que la personería revoque su sanción, para que la Procuraduría pueda imponer la que le corresponde por la falta', 'Razón falsa: no hay revocación que habilite un segundo juzgamiento.')],
   'Constitución Política, art. 29', lib='CPDER', d=2, b=4, f='quesigue', r='Mismo hecho ya juzgado en firme: no hay segundo juzgamiento.'),
 MQ('M18q12', 'Un vendedor ambulante de Girardot cuenta en la Procuraduría Judicial II para Asuntos Administrativos que la alcaldía le impuso una multa por ocupar el espacio público sin dejarlo presentar descargos ni pruebas. Cuando reclamó, un funcionario le dijo que «el debido proceso es cosa de jueces y no de alcaldías». El vendedor trae la resolución de la multa y el recibo de un pago parcial de otra obligación.',
   'De acuerdo con el artículo 29 de la Constitución Política, la orientación correcta es que',
   ('el debido proceso rige en toda clase de actuaciones judiciales y administrativas, y la alcaldía debió oírlo antes de multarlo', 'Correcto. El art. 29 abarca expresamente las actuaciones administrativas.'),
   [('el debido proceso solo rige ante los jueces, y en la vía administrativa basta con que la multa se le notifique por escrito al sancionado', 'Razón falsa: contradice el texto del art. 29.'),
    ('el debido proceso solo obliga a la alcaldía cuando la multa supera el valor que fija la ley para las sanciones de mayor cuantía', 'Inventa un umbral que no existe.'),
    ('la Procuraduría puede dejar sin efectos la multa de inmediato, porque la falta de descargos la vuelve inexistente desde su expedición', 'Extralimitación: la Procuraduría no anula los actos de la alcaldía.')],
   'Constitución Política, art. 29', lib='CPDER', d=1, b=2, f='comprension', r='Debido proceso: en toda actuación judicial y administrativa.'),
 MQ('M18q13', 'Un líder comunal de San Gil cuenta que el parque del barrio se volvió un depósito de escombros de una obra pública y que ya hubo dos accidentes con niños. Quiere ir al juez, pero cree que no puede porque «sin abogado no se puede demandar» y la junta no tiene dinero para contratarlo. Acude a la Procuraduría Judicial para Asuntos Ambientales y Agrarios con fotos y un listado de firmas de 40 vecinos.',
   'De acuerdo con el artículo 229 de la Constitución Política y la Ley 472 de 1998, la orientación adecuada es que',
   ('puede presentar por sí mismo la acción popular, sin apoderado, y si lo hace así la Defensoría del Pueblo puede intervenir en el proceso', 'Correcto. Art. 229: la ley define cuándo no se necesita abogado; Ley 472, art. 13: se puede actuar por sí mismo.'),
   [('necesita abogado, porque toda demanda ante un juez exige derecho de postulación y la Constitución no admite excepciones a esa regla', 'Falso: el art. 229 remite a la ley, que sí permite actuar sin abogado.'),
    ('la Procuraduría presentará la demanda en su nombre, porque es obligación del Ministerio Público asumir toda acción que pida una comunidad', 'Extralimitación: el Procurador es titular, pero no está obligado a asumir toda acción.'),
    ('solo el personero municipal puede presentarla, porque la defensa del espacio público corresponde exclusivamente a las personerías', 'Competencia exclusiva inventada: cualquier persona es titular.')],
   'Constitución Política, art. 229; Ley 472 de 1998, arts. 12 y 13', lib='L472', d=2, b=3, f='mejor', r='Acción popular: cualquier persona, sin abogado.'),
 MQ('M18q14', 'Un aspirante a un empleo de una gobernación no pudo presentar la prueba escrita del concurso, que se aplicó el domingo pasado, porque la entidad nunca le envió la citación aunque estaba admitido. La gobernación no prevé repetir la prueba y la lista de resultados ya se publicó. Él acude a la Procuraduría Judicial II para Asuntos Administrativos de Pasto y pide ayuda para presentar una tutela «para que le hagan el examen». Trae el pantallazo de su inscripción.',
   'De acuerdo con el artículo 86 de la Constitución Política y el artículo 6 del Decreto 2591 de 1991, la orientación más ajustada es que',
   ('la tutela puede resultar improcedente si el daño ya se consumó, salvo que la vulneración continúe, y conserva las vías ordinarias para su perjuicio', 'Correcto. Decreto 2591, art. 6, num. 4: improcedencia por daño consumado, salvo que continúe la acción u omisión.'),
   [('la tutela procede siempre que se presente dentro de los diez días siguientes al hecho, plazo que la Constitución fija para interponerla', 'Los diez días son para fallar, no para presentar la tutela.'),
    ('debe pedir una medida provisional para que se repita la prueba, porque el juez puede ordenar cualquier actuación antes de decidir el fondo', 'La medida provisional protege un derecho mientras se decide; no resuelve un daño ya consumado.'),
    ('debe presentar una acción de cumplimiento, porque la gobernación incumplió el deber de citarlo que le impone la convocatoria del concurso', 'Medio equivocado para un daño que ya ocurrió y que reclama un derecho fundamental.')],
   'Constitución Política, art. 86; Decreto 2591 de 1991, arts. 6 y 7', lib='D2591C', d=3, b=4, f='quesigue', r='Daño consumado: la tutela no procede, salvo que la vulneración continúe.'),
 MQ('M18q15', 'Llegan el mismo día a la Procuraduría Judicial para Asuntos Ambientales y Agrarios de Bucaramanga dos personas de una vereda de Lebrija. El presidente de la junta pide orientación para que se detenga el vertimiento de una porcícola a la quebrada que surte a toda la vereda. Una madre cuenta que su hijo de cuatro años está hospitalizado por una infección que el médico atribuye al agua. Ambos traen fotos y una muestra en una botella.',
   'De acuerdo con el artículo 88 de la Constitución Política y el artículo 6 del Decreto 2591 de 1991, al presidente de la junta se le orienta hacia la acción popular, y a la madre, que',
   ('puede pedir tutela para su hijo, porque aunque el caso toque un interés colectivo, ella busca impedir un perjuicio irremediable', 'Correcto. Art. 6, num. 3: la tutela no protege derechos colectivos, pero el titular puede pedirla para impedir un perjuicio irremediable a sus derechos.'),
   [('debe sumarse a la acción popular del presidente, porque cuando un daño afecta a toda una vereda la tutela queda excluida para cualquier persona', 'Ignora la salvedad del art. 6, num. 3, para el titular que sufre un perjuicio irremediable.'),
    ('debe presentar una acción de grupo, porque su hijo y los demás habitantes de la vereda sufrieron un daño que se debe indemnizar a todos', 'La acción de grupo indemniza; no detiene la amenaza actual a la salud del niño.'),
    ('debe esperar el resultado de la acción popular, porque la tutela solo procede cuando el juez de esa acción ya decidió sobre el vertimiento', 'La tutela no espera a la acción popular cuando hay perjuicio irremediable.')],
   'Constitución Política, arts. 86 y 88; Decreto 2591 de 1991, art. 6, num. 3', lib='D2591C', d=3, b=5, f='contrastado', r='Derecho colectivo: acción popular. Si hay perjuicio irremediable a un derecho fundamental del titular, tutela.'),
 MQ('M18q16', 'Un adulto mayor de Sogamoso, sin familia conocida, está inconsciente en una UCI desde hace cinco días y la EPS se niega a autorizar un procedimiento que el médico tratante ordenó con urgencia. Su vecina de toda la vida acude a la Procuraduría Judicial I para Asuntos Laborales y pregunta si ella puede presentar la tutela. Trae la orden médica y una carta del hospital. No tiene ningún poder firmado por él.',
   'De acuerdo con el artículo 10 del Decreto 2591 de 1991, la orientación correcta es que la vecina',
   ('puede actuar como agente oficiosa y debe manifestar en la solicitud que el titular no está en condiciones de defenderse', 'Correcto. Art. 10: se agencian derechos ajenos cuando el titular no puede defenderse, y así debe decirse.'),
   [('no puede presentarla, porque solo el titular del derecho o un abogado con poder especial pueden ejercer la acción de tutela en su nombre', 'Desconoce la agencia oficiosa del art. 10.'),
    ('puede presentarla solo si demuestra con un documento que es pariente del paciente hasta el cuarto grado de consanguinidad', 'Requisito inventado: la agencia oficiosa no exige parentesco.'),
    ('debe pedir primero que un juez la designe curadora del paciente, porque sin ese nombramiento cualquier tutela será rechazada', 'Trámite innecesario que retrasa una protección urgente.')],
   'Decreto 2591 de 1991, art. 10', lib='D2591C', d=2, b=3, f='quien', r='Agencia oficiosa: el titular no puede defenderse y así se manifiesta.'),
 MQ('M18q17', 'El hijo de un pensionado de Paipa quiere presentar una tutela porque a su padre le suspendieron la mesada. El padre tiene 66 años, está sano, trabaja medio tiempo en su finca y vive en el mismo municipio, pero le dijo a su hijo que «no tiene tiempo para trámites». El hijo no tiene poder. Acude a la Procuraduría Judicial I para Asuntos Laborales con copia de la cédula del padre y de la última colilla de pago.',
   'De acuerdo con el artículo 10 del Decreto 2591 de 1991, a diferencia de lo que ocurre cuando el titular está inconsciente, en este caso el hijo',
   ('no reúne la condición de la agencia oficiosa, porque el padre sí está en condiciones de defenderse; puede presentarla el padre o un apoderado suyo', 'Correcto. La falta de tiempo no equivale a no estar en condiciones de promover la propia defensa.'),
   [('puede agenciar los derechos del padre, porque ser hijo del titular basta para presentar la tutela en su nombre sin otra exigencia legal', 'El parentesco no reemplaza la condición del art. 10.'),
    ('puede agenciar los derechos del padre, porque las personas mayores de 60 años se presumen siempre en estado de indefensión ante la entidad', 'Presunción inventada para este caso.'),
    ('debe esperar a que el padre otorgue poder ante notario, porque la tutela solo se presenta por medio de abogado con poder especial', 'El titular puede presentarla por sí mismo, sin abogado.')],
   'Decreto 2591 de 1991, art. 10', lib='D2591C', d=3, b=4, f='contrastado', r='Si el titular puede defenderse, no hay agencia oficiosa: actúa él o su apoderado.'),
 MQ('M18q18', 'Un usuario de la Procuraduría Judicial I para Asuntos Civiles de Montería cuenta que piensa presentar la misma tutela contra su EPS en tres juzgados distintos de la ciudad «para ver cuál falla primero». Pide que le ayuden a sacar tres copias del escrito. Trae el escrito ya firmado y la historia clínica de su esposa, que lleva un mes esperando una cita con un especialista.',
   'De acuerdo con los artículos 37 y 38 del Decreto 2591 de 1991, la orientación que debe darle el sustanciador es que',
   ('presentar la misma tutela ante varios jueces sin motivo es temerario, y todas las solicitudes se rechazan o se niegan', 'Correcto. Art. 38: actuación temeraria; art. 37: se declara bajo juramento no haber presentado otra por los mismos hechos.'),
   [('puede hacerlo, porque cada juez decide en forma independiente y la Constitución garantiza el acceso a la justicia sin límite de solicitudes', 'Desconoce la regla de temeridad del art. 38.'),
    ('puede hacerlo si en cada escrito cambia el orden de los hechos, porque así los jueces los tramitarán como tutelas diferentes', 'Atajo que no cambia la identidad de la acción.'),
    ('solo puede presentar dos tutelas, una ante el juez del lugar de la EPS y otra ante el juez de su domicilio, para asegurar la competencia', 'Regla inventada.')],
   'Decreto 2591 de 1991, arts. 37 y 38', lib='D2591C', d=1, b=2, f='quepasa', r='La misma tutela ante varios jueces es temeraria.'),
 MQ('M18q19', 'Un juez concedió una tutela y ordenó a una EPS entregar en 48 horas un medicamento a una paciente de Valledupar. Pasaron seis días hábiles y la EPS no lo ha entregado ni ha explicado por qué. La hija de la paciente acude a la Procuraduría Judicial I para Asuntos de Familia con el fallo y pregunta qué hacer. Ya llamó dos veces a la línea de atención de la EPS.',
   'De acuerdo con los artículos 27 y 52 del Decreto 2591 de 1991, la orientación más ajustada es que',
   ('informe al juez el incumplimiento, para que requiera al superior de la EPS y adelante el desacato, que puede llevar a arresto y multa', 'Correcto. Art. 27: el juez requiere al superior; art. 52: desacato con arresto hasta seis meses y multa hasta 20 salarios mínimos.'),
   [('presente una nueva tutela con los mismos hechos, porque el incumplimiento de la primera orden es una vulneración distinta del derecho a la salud', 'Duplicaría la acción; el cumplimiento se exige en el mismo proceso.'),
    ('presente una acción de cumplimiento contra la EPS, porque ese es el mecanismo que la Constitución prevé para hacer cumplir las sentencias', 'La acción de cumplimiento es para leyes y actos administrativos, no para fallos de tutela.'),
    ('espere la revisión de la Corte Constitucional, porque el fallo solo se vuelve obligatorio cuando esa corporación lo confirma', 'Falso: el fallo de tutela es de cumplimiento inmediato.')],
   'Decreto 2591 de 1991, arts. 27 y 52', lib='D2591C', d=3, b=4, f='quesigue', r='Fallo de tutela incumplido: se informa al juez; superior requerido y desacato.'),
 MQ('M18q20', 'Una madre de Facatativá quiere presentar una acción de cumplimiento para que la alcaldía cumpla un decreto municipal que obliga a prestar transporte escolar adaptado a su hijo con discapacidad, que lleva dos meses sin poder ir al colegio. Ya pidió el cumplimiento por escrito y la alcaldía no contestó. Acude a la Procuraduría Judicial II para Asuntos Administrativos con la petición radicada y el certificado de matrícula.',
   'De acuerdo con el artículo 9 de la Ley 393 de 1997, la orientación correcta es que',
   ('la acción de cumplimiento es improcedente si el derecho puede protegerse con tutela, y en ese caso el juez le dará el trámite de una tutela', 'Correcto. Ley 393, art. 9: improcedencia cuando cabe tutela; el juez la tramita como tal.'),
   [('la acción de cumplimiento procede sin ninguna limitación, porque ya constituyó en renuencia a la alcaldía con su petición escrita', 'La renuencia es necesaria, pero no supera la improcedencia del art. 9.'),
    ('la acción de cumplimiento no procede, porque solo se usa para exigir el cumplimiento de leyes de la República y nunca de decretos municipales', 'Falso: también procede para actos administrativos.'),
    ('debe presentar al mismo tiempo la tutela y la acción de cumplimiento, para que el juez escoja después cuál de las dos decide primero', 'Duplicar acciones por los mismos hechos no es la orientación adecuada.')],
   'Ley 393 de 1997, arts. 8 y 9; Constitución Política, art. 87', lib='L393', d=2, b=4, f='quepasa', r='Si el derecho se protege con tutela, la acción de cumplimiento no procede.'),
 MQ('M18q21', 'Un veedor de Chiquinquirá constituyó en renuencia a la gobernación para que cumpla una ordenanza que dispone construir un coliseo con cargo al presupuesto departamental. Pasaron más de diez días sin respuesta. Antes de demandar, pide a la Procuraduría Judicial II para Asuntos Administrativos de Tunja que le revisen el escrito. El borrador tiene seis páginas y anexa fotos del lote.',
   'De acuerdo con el artículo 9 de la Ley 393 de 1997, la orientación que debe darle el sustanciador es que la acción',
   ('no procede para exigir el cumplimiento de normas que establezcan gastos, aunque se haya constituido en renuencia a la gobernación', 'Correcto. Parágrafo del art. 9 de la Ley 393.'),
   [('procede, porque se cumplió la renuencia y pasaron los diez días que la ley concede a la autoridad para contestar la solicitud del veedor', 'La renuencia es un requisito, pero no salva la improcedencia por gastos.'),
    ('procede solo si el veedor demuestra que existe disponibilidad presupuestal para el coliseo en la vigencia en curso', 'Condición inventada: la ley excluye estas normas.'),
    ('no procede, porque los veedores ciudadanos no figuran entre los titulares que la ley autoriza para ejercer la acción de cumplimiento', 'Falso: cualquier persona puede ejercerla.')],
   'Ley 393 de 1997, arts. 4, 8 y 9', lib='L393', d=2, b=3, f='quepasa', r='Acción de cumplimiento: no procede para normas que establezcan gastos.'),
 MQ('M18q22', 'El Juzgado Segundo Administrativo de Neiva citó a la audiencia especial de pacto de cumplimiento en una acción popular por el riesgo de colapso de un puente peatonal. La procuradora judicial ambiental tiene a la misma hora una diligencia de seguimiento a un acuerdo de conciliación. Un compañero le dice al sustanciador que no hace falta reprogramar nada, porque a la Procuraduría ya le comunicaron el auto admisorio.',
   'De acuerdo con los artículos 21 y 27 de la Ley 472 de 1998, al llevar el control de la agenda el sustanciador debe',
   ('advertir a la procuradora que su intervención en el pacto de cumplimiento es obligatoria y proponer reprogramar la otra diligencia', 'Correcto. Art. 27: la intervención del Ministerio Público en esa audiencia es obligatoria.'),
   [('dejar la agenda como está, porque con la comunicación del auto admisorio quedó cumplida toda la participación del Ministerio Público en el proceso', 'Confunde la comunicación del art. 21 con la intervención obligatoria del art. 27.'),
    ('enviar al juzgado un concepto escrito en lugar de asistir, porque en las acciones populares el Ministerio Público solo actúa por escrito', 'Regla inventada.'),
    ('pedir al juez que suspenda el proceso hasta que la procuradora tenga la agenda libre, porque la audiencia no puede hacerse sin ella', 'Desplaza al juez una carga de la propia agenda del despacho.')],
   'Ley 472 de 1998, arts. 21 y 27', lib='L472', d=3, b=4, f='mejor', r='Pacto de cumplimiento: intervención obligatoria del Ministerio Público.'),
 MQ('M18q23', 'El cierre de una vía nacional durante seis meses por una obra mal planeada causó pérdidas a doce comerciantes de un corregimiento de Puerto Boyacá, cada uno con facturas que muestran la caída de sus ventas. Quieren presentar una acción de grupo. Su vocero pide orientación a la Procuraduría Judicial II para Asuntos Administrativos. En el mismo corregimiento hay unos 300 habitantes.',
   'De acuerdo con el artículo 88 de la Constitución Política y el artículo 46 de la Ley 472 de 1998, la orientación que debe darse al vocero es que',
   ('con doce afectados no se integra el grupo mínimo de veinte personas, y cada uno conserva su propia acción para reclamar la indemnización', 'Correcto. Ley 472, art. 46: el grupo lo integran al menos 20 personas; el art. 88 deja a salvo las acciones particulares.'),
   [('procede la acción de grupo, porque basta que el daño afecte a un número plural de personas, sin importar cuántas sean en total', 'Desconoce el mínimo de 20 que fija la ley.'),
    ('procede la acción de grupo, porque se cuentan todos los habitantes del corregimiento aunque solo doce hayan sufrido el perjuicio', 'Cuenta personas que no sufrieron el daño.'),
    ('deben presentar una acción popular, porque las pérdidas de los comerciantes afectan el derecho colectivo a la libre competencia económica', 'La acción popular no indemniza perjuicios individuales.')],
   'Constitución Política, art. 88; Ley 472 de 1998, art. 46', lib='L472', d=2, b=4, f='contrastado', r='Acción de grupo: al menos 20 personas afectadas.'),
 MQ('M18q24', 'La comunidad de una vereda de Landázuri cuenta que una explotación sin título vierte lodos a un caño desde hace siete años y que el daño continúa. Un abogado que visitó la vereda les dijo que «la acción popular caduca a los cinco años» y que ya es tarde. Acuden a la Procuraduría Judicial para Asuntos Ambientales y Agrarios con un video reciente y un mapa dibujado a mano.',
   'De acuerdo con el artículo 11 de la Ley 472 de 1998, la orientación correcta es que la acción popular',
   ('puede promoverse mientras subsista la amenaza o el peligro al derecho colectivo, porque el término de cinco años fue declarado inexequible', 'Correcto. Ley 472, art. 11, sin la expresión declarada inexequible.'),
   [('caducó, porque pasaron más de cinco años desde que empezó el vertimiento y ese es el plazo fijo para acudir al juez en defensa del ambiente', 'Norma vieja: el plazo de cinco años salió del ordenamiento.'),
    ('caducó, pero la comunidad puede presentar una acción de tutela para proteger el caño, porque la tutela no tiene término de caducidad', 'La tutela no protege, por regla general, derechos colectivos.'),
    ('solo puede promoverse si la comunidad demuestra que conoció el vertimiento hace menos de dos años, como en la reparación directa', 'Traslada un término de otro medio de control.')],
   'Ley 472 de 1998, art. 11', lib='L472', d=2, b=3, f='cuando', r='Acción popular: mientras subsista la amenaza.'),
 MQ('M18q25', 'Una entidad departamental fue condenada a indemnizar a un motociclista que atropelló un conductor oficial. Según el expediente, el conductor iba dentro del límite de velocidad, con el vehículo en regla, y se distrajo un instante al mirar el espejo; no hubo alcohol ni exceso. El comité de conciliación estudia si demanda en repetición, y el procurador judicial le pide al sustanciador un proyecto de concepto.',
   'De acuerdo con el artículo 90 de la Constitución Política, el proyecto debe señalar que la repetición',
   ('no tiene sustento con esos hechos, porque solo procede cuando el daño se debió a la conducta dolosa o gravemente culposa del agente', 'Correcto. El art. 90 limita la repetición al dolo o la culpa grave del agente.'),
   [('procede siempre que el Estado sea condenado, porque el servidor debe devolver lo pagado cualquiera que haya sido el grado de su culpa', 'Ignora el requisito de dolo o culpa grave.'),
    ('procede, porque el conductor causó el accidente y cualquier descuido de un servidor público se considera culpa grave por su investidura', 'Equipara toda culpa con culpa grave sin fundamento.'),
    ('no procede, porque la repetición contra los servidores públicos está prohibida cuando el daño se causó en ejercicio de sus funciones', 'Razón falsa: la Constitución la ordena en los casos de dolo o culpa grave.')],
   'Constitución Política, art. 90', lib='CPDER', d=3, b=5, f='mejor', r='Repetición: solo por dolo o culpa grave del agente.'),
 MQ('M18q26', 'Una asociación de usuarios de servicios públicos de Pamplona, constituida como persona jurídica, quiere presentar una queja disciplinaria contra el gerente de la empresa municipal de acueducto por presuntas irregularidades en la facturación. Un compañero le dice al sustanciador que las quejas solo pueden firmarlas personas naturales con cédula. La asociación tiene 150 afiliados y un representante legal.',
   'De acuerdo con el artículo 92 de la Constitución Política, la orientación correcta es que',
   ('cualquier persona natural o jurídica puede pedir que se apliquen sanciones disciplinarias por la conducta de las autoridades públicas', 'Correcto. Art. 92: persona natural o jurídica.'),
   [('la queja debe firmarla cada uno de los afiliados en nombre propio, porque una persona jurídica no puede actuar ante la Procuraduría', 'Contradice el texto del art. 92.'),
    ('la asociación solo puede presentar una petición de información, porque las quejas disciplinarias se reservan a quienes resultaron afectados', 'Restricción inventada.'),
    ('la queja debe presentarla el personero municipal en representación de la asociación, porque así lo exige la ley disciplinaria', 'Competencia ajena e intermediación innecesaria.')],
   'Constitución Política, art. 92', lib='CPDER', d=1, b=2, f='quien', r='Cualquier persona natural o jurídica puede pedir sanciones disciplinarias.'),
 MQ('M18q27', 'Un usuario de la Procuraduría Provincial de Ocaña ha radicado en dos meses 38 escritos casi idénticos en los que pide lo mismo que ya se le respondió de fondo en marzo. El coordinador propone «no recibirle nada más» y cita el artículo 95 de la Constitución, que impone el deber de no abusar de los propios derechos. El usuario sigue llegando cada semana y pide constancia de cada radicado.',
   'De acuerdo con los artículos 23 y 95 de la Constitución Política y el artículo 19 de la Ley 1755 de 2015, el sustanciador debe proponer que',
   ('se sigan recibiendo y radicando, y frente a las peticiones reiterativas ya resueltas se remita al usuario a la respuesta que se le dio en marzo', 'Correcto. El deber del art. 95 no suspende el derecho del art. 23; la Ley 1755 permite remitirse a la respuesta anterior.'),
   [('se deje de recibir sus escritos, porque el abuso del derecho previsto en el artículo 95 autoriza a la entidad a suspender el derecho de petición', 'El art. 95 no suspende el derecho de petición; negarse a recibir está prohibido.'),
    ('se responda de fondo y por separado cada uno de los 38 escritos, porque el derecho de petición no admite ninguna excepción frente a reiteraciones', 'Desconoce la remisión a respuestas anteriores del art. 19.'),
    ('se compulsen copias a la Fiscalía por cada escrito, porque radicar peticiones repetidas constituye un delito contra la administración pública', 'Extralimitación sin base legal.')],
   'Constitución Política, arts. 23 y 95; Ley 1755 de 2015, art. 19', lib='L1755', d=3, b=5, f='mejor', r='Peticiones reiterativas ya resueltas: se reciben y se remite a la respuesta anterior.'),
 MQ('M18q28', 'El secretario de un juzgado civil de Cartagena llama a la Procuraduría Judicial I para Asuntos Civiles y pide que, por la congestión del despacho, el sustanciador notifique personalmente a las partes una sentencia del juzgado, porque «todos somos Estado y debemos colaborar». La procuraduría tiene en su expediente las direcciones actualizadas de las partes. El juzgado está a dos cuadras.',
   'De acuerdo con los artículos 113 y 121 de la Constitución Política, la respuesta adecuada es',
   ('colaborar dentro de sus funciones, por ejemplo informando las direcciones que tenga, sin asumir la notificación, que es una función del juzgado', 'Correcto. Colaboración armónica (art. 113) dentro de las propias funciones; ninguna autoridad ejerce funciones ajenas (art. 121).'),
   [('notificar la sentencia, porque el deber de colaboración armónica obliga a la Procuraduría a asumir las tareas que el juzgado no alcance a cumplir', 'Confunde colaborar con asumir una función ajena.'),
    ('negarse a cualquier apoyo, porque la separación de funciones prohíbe que el Ministerio Público entregue información a la rama judicial', 'La separación no excluye la colaboración armónica.'),
    ('notificar la sentencia solo si el juez lo pide por escrito, porque con esa solicitud la función queda delegada en el sustanciador', 'Un juez no delega en otra entidad sus funciones por oficio.')],
   'Constitución Política, arts. 113 y 121', lib='CPDER', d=2, b=4, f='mejor', r='Colaboración armónica sí; asumir funciones ajenas no.'),
 MQ('M18q29', 'Un usuario se queja ante la Procuraduría Judicial I para Asuntos Civiles de Tunja de la conciliadora de un centro de conciliación privado, que según él la trató con desdén. Exige que la Procuraduría la investigue «como a cualquier servidor público, porque administró justicia». El centro funciona en una universidad y la audiencia terminó sin acuerdo. El usuario trae la constancia de no acuerdo.',
   'De acuerdo con los artículos 116 y 123 de la Constitución Política, la orientación debe partir de que la conciliadora',
   ('es una particular investida transitoriamente de la función de administrar justicia, con el régimen que la ley le fija', 'Correcto. Art. 116: conciliadores particulares, de forma transitoria; art. 123: la ley determina su régimen.'),
   [('es una servidora pública, porque toda persona que administra justicia adquiere esa calidad mientras actúe como conciliadora', 'El ejercicio transitorio no la convierte en servidora pública.'),
    ('no está sujeta a ningún control, porque los particulares que concilian actúan en un ámbito privado ajeno a las normas de la función pública', 'El art. 123 remite a la ley el régimen aplicable a esos particulares.'),
    ('debe ser investigada por el juez civil del circuito, porque los centros de conciliación son dependencias de la rama judicial', 'Los centros privados no son dependencias de la rama judicial.')],
   'Constitución Política, arts. 116 y 123', lib='CPDER', d=2, b=3, f='comprension', r='Conciliador de centro privado: particular con función transitoria, no servidor público.'),
 MQ('M18q30', 'Un procesado de un juicio penal en Florencia, sin recursos para pagar un abogado, llega a la Procuraduría Judicial II Penal y pide que «el procurador que interviene en su juicio» le asigne un defensor gratuito. El procurador judicial actúa en ese proceso como agente del Ministerio Público. El procesado trae la boleta de citación a la audiencia y el número del proceso.',
   'De acuerdo con los artículos 277 y 282 de la Constitución Política, el sustanciador debe orientarlo a',
   ('acudir a la Defensoría del Pueblo, que organiza y dirige la defensoría pública, porque el procurador interviene como Ministerio Público', 'Correcto. Art. 282, num. 4: la defensoría pública es del Defensor; el procurador interviene en defensa del orden jurídico y los derechos (art. 277, num. 7).'),
   [('esperar a que el procurador judicial asuma su defensa en la audiencia, porque el Ministerio Público representa a los procesados sin recursos', 'Silla equivocada: el agente del Ministerio Público no es defensor del procesado.'),
    ('pedir al juez penal que le designe al procurador como defensor de oficio, porque los agentes tienen las calidades de los jueces', 'El art. 280 iguala calidades, no convierte al procurador en defensor.'),
    ('presentar una tutela para que el Estado le pague un abogado privado, porque la Procuraduría no puede orientarlo sobre la defensa penal', 'Desconoce que la defensoría pública existe para su caso.')],
   'Constitución Política, arts. 277, num. 7, 280 y 282, num. 4', lib='CPDER', d=2, b=3, f='quien', r='Defensor gratuito: Defensoría del Pueblo (defensoría pública).'),
 ],
 [C('Art. 4 de la Constitución', 'Norma de normas: ante incompatibilidad se aplica la Constitución. Nacionales y extranjeros deben acatarla y respetar a las autoridades.', 'CP, art. 4'),
  C('Art. 6', 'Particulares: responden por infringir la Constitución y las leyes. Servidores: además, por omisión o extralimitación.', 'CP, art. 6'),
  C('Art. 10', 'Castellano, idioma oficial; las lenguas de los grupos étnicos también son oficiales en sus territorios.', 'CP, art. 10'),
  C('Habeas data (art. 15)', 'Conocer, actualizar y rectificar la información en bancos de datos públicos y privados. Correspondencia: solo con orden judicial.', 'CP, art. 15'),
  C('Debido proceso (art. 29)', 'En toda actuación judicial y administrativa. Prueba obtenida con violación: nula de pleno derecho. Nadie es juzgado dos veces por el mismo hecho.', 'CP, art. 29'),
  C('Aplicación inmediata (art. 85)', 'Arts. 11 a 21, 23, 24, 26 a 31, 33, 34, 37 y 40. No están el 22 ni el 25.', 'CP, art. 85'),
  C('Tutela improcedente', 'Otro medio eficaz (salvo transitoria), derechos colectivos, daño consumado, actos generales, habeas corpus.', 'Decreto 2591, art. 6'),
  C('Acción de cumplimiento', 'Renuencia previa (10 días). No procede si cabe tutela ni para normas que establezcan gastos.', 'Ley 393 de 1997, arts. 8 y 9'),
  C('Acción popular y de grupo', 'Popular: mientras subsista la amenaza; sin abogado; pacto de cumplimiento con Ministerio Público obligatorio. Grupo: al menos 20 personas.', 'Ley 472 de 1998, arts. 11, 13, 27 y 46'),
  C('Repetición (art. 90)', 'Si el Estado es condenado por conducta dolosa o gravemente culposa de un agente, repite contra él.', 'CP, art. 90'),
  C('Art. 277, num. 7', 'El Ministerio Público interviene en procesos cuando sea necesario en defensa del orden jurídico, del patrimonio público o de los derechos fundamentales.', 'CP, art. 277'),
 ])

# ---------------------------------------------------------------- M25
M25 = MOD('M25', '22', 'Bases de datos y sistemas de información del despacho', 'Conceptos de bases de datos, calidad del dato, Excel como base de datos, nociones de Access y SQL, respaldo y protección de datos personales', '#DDEFE6', 'oficial', [3, 8, 13],
 'Conocimiento esencial específico: bases de datos', 3,
 [L('M25l1', 'Qué es una base de datos y por qué se daña', '''
| Concepto | Qué es | Ejemplo en el despacho |
|---|---|---|
| **Dato** | Un valor suelto | «2027-0412» |
| **Campo** | Una característica que se registra para todos (una **columna**) | Radicado, fecha de solicitud, convocante, estado |
| **Registro** | Todos los campos de un mismo caso (una **fila**) | La solicitud de conciliación 2027-0412 completa |
| **Tabla** | Conjunto de registros del mismo tipo | Tabla Solicitudes; tabla Audiencias |
| **Llave primaria** | Campo que identifica **un solo** registro y nunca se repite ni queda vacío | El número de radicado, no el nombre del convocante |
| **Llave foránea** | Campo de una tabla que apunta a la llave primaria de otra | En Audiencias, el radicado de la solicitud a la que pertenece |
| **Relación** | El vínculo entre tablas por esas llaves | Una solicitud tiene **varias** audiencias (uno a varios) |
| **Integridad referencial** | Regla que impide registrar en la tabla hija algo que no existe en la madre | No se puede crear una audiencia de un radicado inexistente |
| **Consulta** | Pregunta que se le hace a la base | ¿Cuántas audiencias fallidas hubo en marzo? |

**Normalización, en lo básico.** Cada dato se guarda **una sola vez** y en su tabla: los datos de una entidad convocada van en una tabla de Entidades y en Solicitudes solo se anota su código. Si el nombre de la alcaldía está escrito en 300 filas de cuatro formas distintas, la estadística sale mal.

**Calidad del dato.** Un campo, un tipo de dato (fechas como fechas, no como texto); listas cerradas para los estados; sin espacios sobrantes ni abreviaturas libres; nada de celdas combinadas en una tabla de datos.

**Access y SQL, a nivel técnico.**
| Instrucción | Para qué |
|---|---|
| `SELECT campo FROM tabla` | Traer columnas |
| `WHERE estado = 'Fallida'` | Filtrar filas antes de contar |
| `COUNT(*)` | Contar registros |
| `GROUP BY procuraduria` | Agrupar para contar por categoría |
| `ORDER BY` | Ordenar el resultado |

En Access, la **clave principal** se fija en la vista Diseño de la tabla, y las relaciones se crean en **Herramientas de base de datos → Relaciones**, con la casilla **Exigir integridad referencial**.

> Para recordarlo: **columna = campo, fila = registro; la llave primaria no se repite; cada dato una sola vez.**
''', rec='Campo = columna; registro = fila; llave primaria única y no vacía; foránea apunta a la primaria; integridad referencial impide huérfanos; COUNT con GROUP BY cuenta por categoría.', trampa='Usar el nombre del convocante como identificador único, cuando puede repetirse o escribirse distinto.', fuentes=[], tipo='inferido'),
  L('M25l2', 'Excel como base de datos del despacho', '''
| Necesidad | Herramienta | Ruta en Excel en español |
|---|---|---|
| Que el rango crezca solo y las fórmulas lo sigan | **Tabla con formato** | Insertar → Tabla (o Inicio → Dar formato como tabla), marcar «La tabla tiene encabezados» |
| Ver solo los casos de un procurador | **Filtro** | Datos → Ordenar y filtrar → Filtro |
| Ordenar sin desarmar los registros | **Ordenar** con todo el rango | Datos → Ordenar → «Ampliar la selección» |
| Obligar a escoger el estado de una lista | **Validación de datos** | Datos → Herramientas de datos → Validación de datos → Permitir: Lista |
| Impedir fechas imposibles | Validación de tipo **Fecha** | Permitir: Fecha → entre 01/01/2027 y 31/12/2027 |
| Ver duplicados antes de borrar | **Formato condicional** | Inicio → Formato condicional → Reglas para resaltar celdas → Valores duplicados |
| Borrar filas repetidas | **Quitar duplicados** | Datos → Herramientas de datos → Quitar duplicados (marcar las columnas que definen el duplicado) |
| Traer un dato de otra tabla | `=BUSCARX(valor; matriz_buscada; matriz_devuelta; [si_no_se_encuentra]; [modo_coincidencia]; [modo_búsqueda])` | Con modo_búsqueda **-1** busca de abajo hacia arriba: trae la **última** coincidencia |
| Contar con varias condiciones | `=CONTAR.SI.CONJUNTO(rango1; criterio1; rango2; criterio2)` | Audiencias con acuerdo en asuntos administrativos |
| Quitar espacios sobrantes | `=ESPACIOS(A2)` | «Alcaldía  de Tunja » → «Alcaldía de Tunja» |
| Estadística mensual | **Tabla dinámica** | Insertar → Tabla dinámica; fecha en Filas (clic derecho → Agrupar → Meses), resultado en Columnas, radicado en Valores como **Cuenta** |

**Respaldo y versiones.** Antes de un cambio masivo se guarda una copia con fecha en el nombre (Archivo → Guardar como, «Control_conciliaciones_2027-05-14»). En OneDrive o SharePoint, **Archivo → Información → Historial de versiones** permite volver a una versión anterior. La copia se guarda en el repositorio institucional, no en una USB personal.

> Para recordarlo: **tabla con formato, listas de validación, ver antes de quitar duplicados, BUSCARX con -1 para la última, tabla dinámica con Cuenta.**
''', rec='Tabla con formato crece sola. Ordenar: ampliar la selección. Quitar duplicados: elegir bien las columnas. BUSCARX modo -1: última coincidencia. Tabla dinámica: Cuenta, no Suma, para radicados.', trampa='Ordenar una sola columna con «Continuar con la selección actual»: los datos de cada fila quedan mezclados.', fuentes=[], tipo='inferido'),
  L('M25l3', 'Datos personales en las bases del despacho', '''
La base de datos de solicitudes, audiencias y peticiones guarda nombres, cédulas, teléfonos, direcciones y, a veces, datos de salud o de menores. La **Ley Estatutaria 1581 de 2012** regula su tratamiento.

| Concepto | Regla | Artículo |
|---|---|---|
| **Responsable** | Decide sobre la base de datos y su tratamiento | Art. 3, lit. e |
| **Encargado** | Trata los datos por cuenta del responsable | Art. 3, lit. d |
| **Finalidad** | Los datos se usan para el fin legítimo que se informó, no para otro | Art. 4, lit. b |
| **Veracidad o calidad** | Información veraz, completa, exacta y actualizada | Art. 4, lit. d |
| **Acceso y circulación restringida** | Solo las personas autorizadas; los datos no públicos no se publican en internet sin control de acceso | Art. 4, lit. f |
| **Seguridad y confidencialidad** | Medidas técnicas, humanas y administrativas; reserva aun después de terminar el vínculo | Art. 4, lits. g y h |
| **Datos sensibles** | Origen étnico, orientación política, convicciones religiosas, pertenencia a sindicatos, **salud**, vida sexual, **biométricos**. Su tratamiento está prohibido salvo excepciones (autorización explícita, proceso judicial, entre otras) | Arts. 5 y 6 |
| **Niños, niñas y adolescentes** | Prohibido tratar sus datos salvo los de naturaleza pública; prevalencia de sus derechos | Art. 7 |
| **Sin autorización** | Entre otros, cuando la información la pide una **entidad pública en ejercicio de sus funciones legales** o por orden judicial | Art. 10, lit. a |
| **Consultas** | Máximo **10 días hábiles**; prorrogables hasta **5** más, informando el motivo | Art. 14 |
| **Reclamos** | **15 días hábiles** desde el día siguiente al recibo; prórroga hasta **8** más con aviso. Si está incompleto, se requiere subsanar en **5 días**; a los **2 meses** sin respuesta se entiende desistido | Art. 15 |
| **Queja ante la SIC** | Solo después de agotar la consulta o el reclamo ante el responsable | Art. 16 |

**Con la Ley 1712 de 2014.** Si un ciudadano pide copia de una base con datos de terceros, la información personal es **clasificada** (art. 18) y se entrega una versión que reserve solo lo indispensable (art. 21): por ejemplo, la estadística o la tabla sin nombres, cédulas ni teléfonos.

> Para recordarlo: **finalidad informada, circulación restringida, sensibles prohibidos salvo excepción; consulta 10 + 5; reclamo 15 + 8; versión pública sin datos de terceros.**
''', rec='Responsable decide; encargado trata por cuenta del responsable. Salud y biométricos: sensibles. Entidad pública en sus funciones: no necesita autorización. Consulta 10+5; reclamo 15+8 días hábiles.', trampa='Usar los teléfonos de la base de conciliaciones para un fin distinto del informado.', fuentes=['L1581', 'L1712']),
 ],
 T('Bases de datos', T('!Conceptos', 'Campo = columna · registro = fila', 'Llave primaria única', 'Llave foránea y relación', 'Integridad referencial', 'Cada dato una sola vez'),
   T('!Excel', 'Tabla con formato', 'Filtro y ordenar ampliando', 'Validación de datos', 'Ver y quitar duplicados', 'BUSCARX (-1 = última)', 'CONTAR.SI.CONJUNTO', 'Tabla dinámica con Cuenta'),
   T('Access y SQL', 'Clave principal', 'SELECT · WHERE · COUNT · GROUP BY'),
   T('Respaldo', 'Copia con fecha antes de cambios', 'Historial de versiones'),
   T('!Datos personales', 'Finalidad y circulación restringida', 'Sensibles: salud, biométricos', 'Entidad pública: sin autorización', 'Consulta 10+5 · reclamo 15+8')),
 [
 MQ('M25q01', 'La sustanciadora de la Procuraduría Judicial II para Asuntos Administrativos de Tunja diseña una hoja de Excel para registrar las solicitudes de conciliación. Tiene columnas para el radicado, la fecha, el nombre del convocante, la entidad convocada y el estado. Dos convocantes distintos se llaman «Luis Alberto Pérez» y una entidad aparece en varias solicitudes. El procurador le pide definir el campo que identificará cada solicitud.',
   'De acuerdo con el concepto de llave primaria en una base de datos, el campo más adecuado para identificar cada solicitud es',
   ('el número de radicado, porque es único para cada solicitud, no se repite y siempre se diligencia desde la recepción', 'Correcto. La llave primaria debe ser única y no vacía.'),
   [('el nombre del convocante, porque es el dato que el usuario recuerda y el que se usa con más frecuencia para buscar en la ventanilla', 'Puede repetirse, como muestra el caso de los dos «Luis Alberto Pérez».'),
    ('la entidad convocada, porque permite agrupar las solicitudes y facilita la estadística mensual que pide el procurador del despacho', 'Una entidad aparece en varias solicitudes: no identifica una sola.'),
    ('la fecha de la solicitud, porque cada día se recibe un número pequeño de solicitudes y eso evita en la práctica cualquier repetición', 'Varias solicitudes pueden llegar el mismo día.')],
   'Conceptos de bases de datos: llave primaria', d=1, b=2, f='comprension', r='Llave primaria: única y nunca vacía (el radicado).'),
 MQ('M25q02', 'En la base del despacho de la Procuraduría Judicial I para Asuntos Civiles de Pereira hay dos tablas: Solicitudes, con el radicado como llave primaria, y Audiencias, donde se anota cada audiencia con su fecha, hora y resultado. Una misma solicitud puede tener una audiencia inicial y una o dos de continuación. El técnico de sistemas pregunta qué campo de Audiencias debe enlazarse con Solicitudes.',
   'En términos de diseño de bases de datos, el campo que debe tener la tabla Audiencias para relacionarse con Solicitudes es',
   ('el radicado de la solicitud como llave foránea, que apunta a la llave primaria y admite varias audiencias por radicado', 'Correcto. Relación uno a varios mediante la llave foránea.'),
   [('el nombre del procurador, porque las dos tablas comparten el mismo funcionario y así se pueden cruzar las audiencias de cada despacho', 'No identifica de qué solicitud es cada audiencia.'),
    ('la fecha de la audiencia como llave primaria de Solicitudes, porque cada solicitud debe quedar vinculada solo a su audiencia inicial', 'Invierte las llaves e impide registrar las continuaciones.'),
    ('el resultado de la audiencia, porque con él se elabora la estadística y basta para saber a qué solicitud corresponde cada registro', 'El resultado se repite en muchas audiencias.')],
   'Conceptos de bases de datos: llave foránea y relación uno a varios', d=2, b=3, f='comprension', r='Llave foránea: en la tabla hija, apunta a la primaria de la madre.'),
 MQ('M25q03', 'Un sustanciador nuevo de la Procuraduría Provincial de Honda recibe la hoja de control de peticiones. La jefe le explica que cada columna es un dato que se pide para todas las peticiones y que cada fila corresponde a una petición distinta. Él toma apuntes para la capacitación que dará la semana siguiente a los practicantes. La hoja tiene 14 columnas y 812 filas.',
   'En el lenguaje de las bases de datos, cada fila de esa hoja corresponde a',
   ('un registro, porque agrupa todos los campos de una misma petición, desde el radicado hasta el estado en que se encuentra', 'Correcto. Fila = registro; columna = campo.'),
   [('un campo, porque cada fila guarda el conjunto de datos de un tema y por eso los campos se leen de izquierda a derecha en la hoja', 'Campo es la columna, no la fila.'),
    ('una tabla, porque cada fila constituye una unidad independiente de información que podría consultarse por separado en otra hoja', 'La tabla es el conjunto de todas las filas del mismo tipo.'),
    ('una llave primaria, porque cada fila se distingue de las demás y eso basta para identificar una petición dentro de la base de datos', 'La llave es un campo que identifica la fila, no la fila misma.')],
   'Conceptos de bases de datos: campo y registro', d=1, b=2, f='comprension', r='Fila = registro; columna = campo.'),
 MQ('M25q04', 'En la base de Access de la Procuraduría Judicial II para Asuntos Administrativos de Neiva, un practicante registró en la tabla Audiencias tres audiencias con el radicado 2027-0999, que no existe en la tabla Solicitudes porque se equivocó al digitar. El procurador quiere que el sistema impida esos errores en adelante. La base tiene relación entre las dos tablas por el radicado.',
   'De acuerdo con los conceptos de integridad de una base de datos, la medida que impide ese error es',
   ('exigir integridad referencial en la relación, para que no pueda registrarse una audiencia cuyo radicado no exista en Solicitudes', 'Correcto. La integridad referencial impide registros huérfanos.'),
   [('ordenar la tabla Audiencias por radicado, para que los números que no existen en Solicitudes queden al final y sean fáciles de ver', 'Ordenar no impide el error; solo lo reubica.'),
    ('convertir el campo radicado en texto libre, para que el practicante pueda escribirlo con el formato que considere más cómodo', 'Empeora la calidad del dato.'),
    ('crear una copia de seguridad diaria de la base, para recuperar la versión anterior cada vez que se registre una audiencia errada', 'El respaldo recupera, pero no previene el error.')],
   'Conceptos de bases de datos: integridad referencial', d=2, b=3, f='mejor', r='Integridad referencial: nada en la tabla hija sin su registro en la madre.'),
 MQ('M25q05', 'En la hoja de control de la Procuraduría Judicial I para Asuntos Civiles de Armenia, cada solicitud repite en su fila el nombre, el NIT, la dirección y el teléfono de la entidad convocada. Una misma alcaldía aparece en 230 filas con cuatro escrituras distintas de su nombre, y su teléfono cambió en enero. La estadística por entidad sale dividida. El sustanciador propone un rediseño.',
   'De acuerdo con los principios básicos de normalización, el rediseño más adecuado es',
   ('crear una tabla de entidades con código único y anotar en cada solicitud solo ese código, para guardar cada dato una vez', 'Correcto. Normalización: cada dato una sola vez, en su tabla, enlazado por llave.'),
   [('aplicar formato condicional a la columna del nombre, para que las cuatro escrituras distintas de la alcaldía se vean del mismo color', 'Resalta el problema, pero no lo resuelve.'),
    ('pedir a cada usuario que actualice el teléfono en todas las filas en que aparezca la alcaldía, cada vez que la entidad informe un cambio', 'Mantiene la repetición y multiplica el trabajo y el error.'),
    ('ocultar las columnas de dirección y teléfono, para que la hoja sea más corta y los errores de digitación dejen de afectar las consultas', 'Ocultar no elimina la duplicación.')],
   'Conceptos de bases de datos: normalización', d=2, b=4, f='mejor', r='Normalizar: cada dato una sola vez, en su tabla.'),
 MQ('M25q06', 'Al preparar la estadística mensual en la Procuraduría Provincial de Barbosa, el sustanciador descubre que el filtro por fechas no funciona bien: algunas celdas de la columna «Fecha de radicación» dicen «15 marzo», otras «15/03/2027» y otras «marzo 15». Las de texto quedan fuera del filtro de marzo. La columna tiene 600 filas y dos practicantes la diligencian.',
   'Para prevenir que el problema se repita en los registros nuevos, la medida más adecuada es',
   ('aplicar a la columna una validación de datos de tipo Fecha con un rango permitido, para aceptar solo fechas reales', 'Correcto. La validación impide capturar fechas como texto.'),
   [('cambiar el formato de toda la columna a General, para que Excel deje de interpretar las fechas y las trate todas como texto igual', 'Las fechas como texto no se filtran ni se calculan.'),
    ('ordenar la columna de la A a la Z cada semana, para que las fechas mal escritas queden juntas y los practicantes las corrijan', 'Corrige después; no previene.'),
    ('agregar una columna de observaciones, para que el practicante escriba allí la fecha en el formato que considere más claro', 'Duplica el dato y no garantiza su calidad.')],
   'Calidad del dato: validación de datos en Excel', d=2, b=3, f='mejor', r='Fechas: validación de tipo Fecha; nunca como texto libre.'),
 MQ('M25q07', 'En la hoja de audiencias de la Procuraduría Judicial II para Asuntos Administrativos de Cali, la columna «Resultado» tiene 27 variantes escritas a mano: «acuerdo», «Acuerdo total», «AC. TOTAL», «no acuerdo», «sin acuerdo», «fallida» y otras. La estadística mensual no cuadra. La procuradora define cuatro valores posibles y pide que, desde hoy, solo se puedan escoger esos.',
   'Para que la columna solo admita los cuatro valores definidos, la herramienta indicada en Excel es',
   ('Datos, Validación de datos, con Permitir: Lista y los cuatro valores en Origen, para que la celda ofrezca solo esas opciones', 'Correcto. La lista desplegable impide escribir variantes.'),
   [('Inicio, luego Formato condicional, con una regla que pinte de rojo las celdas que no coincidan con alguno de los cuatro valores', 'Señala el error, pero permite seguir escribiendo variantes.'),
    ('Datos, luego Quitar duplicados, para que las variantes repetidas desaparezcan y queden solo los cuatro valores que se necesitan', 'Quitar duplicados borra filas completas, no unifica valores.'),
    ('Revisar, luego Proteger hoja, para que nadie pueda modificar la columna y los valores escritos hasta hoy queden fijos en la base', 'Bloquea la captura en lugar de guiarla.')],
   'Excel: validación de datos con lista', d=2, b=3, f='mejor', r='Valores cerrados: Validación de datos, Permitir: Lista.'),
 MQ('M25q08', 'La hoja de audiencias de la Procuraduría Judicial I para Asuntos de Familia de Sincelejo tiene columnas Radicado, Fecha de audiencia, Tipo (inicial o continuación) y Resultado. Un radicado puede tener varias audiencias legítimas en fechas distintas, y además hay filas copiadas dos veces por error al pegar. El sustanciador va a usar Quitar duplicados y debe elegir las columnas que se comparan.',
   'Para eliminar solo las filas copiadas por error sin perder audiencias legítimas, en Quitar duplicados debe marcar',
   ('las columnas Radicado, Fecha de audiencia y Tipo, porque una fila repetida coincide en las tres, mientras que una continuación cambia la fecha', 'Correcto. El duplicado se define por la combinación que identifica cada audiencia.'),
   [('solo la columna Radicado, porque es la llave primaria de la solicitud y cualquier repetición de ese número es una fila sobrante en la tabla', 'Borraría las continuaciones legítimas del mismo radicado.'),
    ('solo la columna Resultado, porque las filas copiadas por error siempre tienen el mismo resultado y así se detectan con más facilidad', 'Borraría casi toda la tabla: los resultados se repiten mucho.'),
    ('ninguna columna, porque Excel identifica por sí mismo las filas pegadas por error a partir del orden en que se fueron registrando', 'Excel no adivina el criterio; hay que definirlo.')],
   'Excel: Quitar duplicados (Datos → Herramientas de datos)', d=3, b=4, f='mejor', r='Quitar duplicados: marcar la combinación de columnas que identifica cada registro.'),
 MQ('M25q09', 'Antes de depurar la hoja de peticiones de la Procuraduría Provincial de Málaga, la jefe pide al sustanciador que no borre nada todavía, sino que le muestre cuáles radicados aparecen más de una vez para revisarlos con los expedientes físicos. La hoja tiene 1.150 filas y el radicado está en la columna A. La revisión será el viernes.',
   'Para señalar los radicados repetidos sin borrar ninguna fila, el sustanciador debe usar',
   ('Inicio, Formato condicional, Reglas para resaltar celdas y Valores duplicados, aplicado a la columna A de radicados', 'Correcto. Resalta los repetidos y no elimina nada.'),
   [('Datos, luego Quitar duplicados sobre la columna A, porque Excel muestra un mensaje con el número de filas que se eliminaron', 'Borra las filas, que es lo que la jefe pidió no hacer.'),
    ('Datos, luego Ordenar de mayor a menor la columna A, porque así los radicados repetidos se eliminan de la vista principal', 'Ordenar agrupa, pero no señala ni elimina nada.'),
    ('la pestaña Fórmulas y Mostrar fórmulas, porque así aparecen en pantalla los radicados que se escribieron dos veces', 'Mostrar fórmulas no detecta repeticiones.')],
   'Excel: formato condicional de valores duplicados', d=2, b=3, f='mejor', r='Ver antes de borrar: formato condicional de valores duplicados.'),
 MQ('M25q10', 'En la hoja Audiencias de la Procuraduría Judicial II para Asuntos Administrativos de Villavicencio, las audiencias se registran en orden cronológico, de modo que un mismo radicado aparece varias veces. En la hoja Solicitudes, el sustanciador quiere traer el resultado de la audiencia más reciente de cada radicado. Un compañero le propone =BUSCARX(A2;Audiencias!A:A;Audiencias!D:D).',
   'Para traer la última audiencia registrada de cada radicado, la fórmula debe ajustarse así',
   ('=BUSCARX(A2;Audiencias!A:A;Audiencias!D:D;"Sin audiencia";0;-1), porque el modo de búsqueda -1 recorre de abajo hacia arriba', 'Correcto. Modo de búsqueda -1: de la última a la primera; trae la más reciente si el orden es cronológico.'),
   [('=BUSCARX(A2;Audiencias!A:A;Audiencias!D:D;"Sin audiencia";0;1), porque el modo 1 indica que se quiere la última coincidencia', 'El modo 1 busca de la primera a la última: trae la audiencia más antigua.'),
    ('=BUSCARX(A2;Audiencias!D:D;Audiencias!A:A;"Sin audiencia";0;-1), porque así la fórmula busca primero en la columna de resultados', 'Invierte la matriz buscada y la devuelta.'),
    ('=BUSCARX(A2;Audiencias!A:A;Audiencias!D:D;"Sin audiencia";-1), porque la coincidencia -1 trae siempre el último valor de la lista', 'El quinto argumento es el modo de coincidencia, no el de búsqueda.')],
   'Excel: función BUSCARX (modo de búsqueda)', d=3, b=4, f='calculo', r='BUSCARX con modo de búsqueda -1: última coincidencia.'),
 MQ('M25q11', 'El procurador de la Procuraduría Judicial I para Asuntos Civiles de Popayán pide saber cuántas audiencias de marzo terminaron con «Acuerdo total» en la tabla del despacho. La columna C tiene el resultado, ya normalizado con lista desplegable, y la columna F tiene el mes en texto («Marzo»), calculado a partir de la fecha. La tabla tiene 900 filas y no hay celdas vacías en esas columnas.',
   'Para responder la pregunta del procurador con una sola fórmula de Excel que cuente con las dos condiciones a la vez, debe escribirse',
   ('=CONTAR.SI.CONJUNTO(C2:C901;"Acuerdo total";F2:F901;"Marzo"), porque cuenta las filas que cumplen a la vez las dos condiciones', 'Correcto. CONTAR.SI.CONJUNTO exige que se cumplan todas las condiciones.'),
   [('=CONTAR.SI(C2:C901;"Acuerdo total")+CONTAR.SI(F2:F901;"Marzo"), porque suma las audiencias con acuerdo y las que son de marzo', 'Suma dos conteos separados: cuenta de más.'),
    ('=SUMAR.SI(C2:C901;"Acuerdo total";F2:F901), porque suma los meses de las audiencias que tuvieron como resultado un acuerdo total', 'SUMAR.SI suma números; aquí hay que contar filas.'),
    ('=CONTAR.SI.CONJUNTO(C2:C901;"Acuerdo total";"Marzo"), porque el segundo criterio se aplica sobre el mismo rango del primero', 'Falta el rango del segundo criterio: cada criterio va con su rango.')],
   'Excel: función CONTAR.SI.CONJUNTO', d=2, b=3, f='calculo', r='Varias condiciones a la vez: CONTAR.SI.CONJUNTO, cada criterio con su rango.'),
 MQ('M25q12', 'Para la estadística mensual, el sustanciador de la Procuraduría Judicial II para Asuntos Administrativos de Ibagué crea una tabla dinámica: fecha en Filas agrupada por meses, resultado en Columnas y el campo Radicado en Valores. El informe muestra cifras como 81.546.233 en una celda donde esperaba ver «14». Los radicados son números como 20270412.',
   'Para que la tabla dinámica muestre el número de audiencias de cada mes y no una cifra sin sentido, el ajuste que corrige el informe es',
   ('cambiar la configuración del campo Radicado de Suma a Cuenta, porque hay que contar audiencias y no sumar números', 'Correcto. Con campos numéricos, la tabla dinámica suma por defecto; hay que pedir Cuenta.'),
   [('mover el campo Radicado de Valores a Filas, porque los radicados deben aparecer uno por uno para que la tabla los cuente bien', 'Mostraría la lista de radicados, no el conteo por mes.'),
    ('convertir los radicados a porcentaje en Mostrar valores como, porque así cada celda refleja la proporción de audiencias del mes', 'Seguiría partiendo de una suma de radicados sin sentido.'),
    ('agrupar el campo Radicado por rangos de mil, porque la tabla dinámica solo cuenta bien cuando los valores numéricos están agrupados', 'Agrupar radicados no convierte la suma en conteo.')],
   'Excel: tabla dinámica (configuración de campo de valor)', d=3, b=4, f='quepasa', r='Tabla dinámica de radicados: Cuenta, no Suma.'),
 MQ('M25q13', 'El lunes, la sustanciadora de la Procuraduría Provincial de Duitama actualizó la estadística en una tabla dinámica construida sobre una tabla con formato. El martes registró 35 audiencias nuevas en la tabla de origen, que se amplió sola. Al abrir la hoja de la estadística, la tabla dinámica sigue mostrando los totales del lunes. El informe se envía hoy.',
   'Para que la tabla dinámica incluya las audiencias del martes, la sustanciadora debe',
   ('actualizar la tabla dinámica, con clic derecho y Actualizar, porque los cambios del origen no se reflejan solos hasta refrescarla', 'Correcto. Como el origen es una tabla con formato, basta actualizar.'),
   [('crear una tabla dinámica nueva, porque las tablas dinámicas no admiten que se agreguen filas al origen después de creadas', 'Innecesario: basta actualizar.'),
    ('copiar las 35 filas nuevas dentro del área de la tabla dinámica, para que se sumen a los totales que ya están calculados', 'La tabla dinámica no se alimenta pegando datos sobre ella.'),
    ('cambiar el origen de datos a un rango fijo que termine en la última fila del martes, para que la tabla dinámica lea esas audiencias', 'El rango fijo es peor: el origen con formato ya crece solo.')],
   'Excel: actualizar tabla dinámica', d=2, b=3, f='quesigue', r='Tabla dinámica: después de cambiar el origen, Actualizar.'),
 MQ('M25q14', 'En la Procuraduría Judicial I para Asuntos Civiles de Montería, cada mes el sustanciador agrega filas al final del rango de control y debe corregir a mano todas las fórmulas de totales y el rango del filtro, porque no incluyen los registros nuevos. Pierde una hora cada vez. La hoja tiene encabezados en la fila 1 y no hay celdas combinadas.',
   'Para que las fórmulas y el filtro incluyan solos los registros que se agregan cada mes, la herramienta de Excel indicada es',
   ('convertir el rango en tabla con formato desde Insertar y Tabla, porque se amplía sola y las fórmulas y el filtro la siguen', 'Correcto. La tabla con formato crece con los registros nuevos.'),
   [('inmovilizar la primera fila desde Vista, porque así los encabezados se ven siempre y las fórmulas reconocen los registros nuevos', 'Inmovilizar solo afecta la vista.'),
    ('aplicar formato condicional a toda la hoja, porque así las filas nuevas toman el mismo formato y se incluyen en los cálculos', 'El formato no cambia los rangos de las fórmulas.'),
    ('proteger la hoja desde Revisar, porque así nadie puede insertar filas fuera del rango que reconocen las fórmulas de totales', 'Impide trabajar en lugar de resolver.')],
   'Excel: tabla con formato', d=1, b=2, f='mejor', r='Rango que crece cada mes: conviértalo en tabla con formato.'),
 MQ('M25q15', 'El sustanciador de la Procuraduría Provincial de Socorro necesita ordenar por fecha de audiencia la hoja de control, de 700 filas y siete columnas. Selecciona solo la columna D (fecha), va a Datos y Ordenar, y Excel le pregunta si desea «Ampliar la selección» o «Continuar con la selección actual». Tiene prisa porque la procuradora espera el listado.',
   'Para que cada registro conserve sus datos después de ordenar, el sustanciador debe',
   ('elegir Ampliar la selección, para que se ordenen todas las columnas y cada fecha siga en la fila de su propio registro', 'Correcto. Ordenar solo una columna separa los datos de cada registro.'),
   [('elegir Continuar con la selección actual, porque así solo cambia de lugar la fecha y el resto de la hoja queda intacto como estaba', 'Desalinea los registros: cada fecha queda en la fila de otro caso.'),
    ('elegir cualquiera de las dos opciones, porque Excel mantiene siempre unidos los datos de una fila aunque se ordene una sola columna', 'Falso: con la selección actual, solo se mueve esa columna.'),
    ('cancelar y copiar la columna D en otra hoja para ordenarla allí, y luego pegarla de nuevo en su lugar original en la hoja de control', 'Produce el mismo desorden que ordenar solo la columna.')],
   'Excel: Ordenar (Datos → Ordenar)', d=3, b=4, f='quepasa', r='Ordenar: ampliar la selección, o los registros se mezclan.'),
 MQ('M25q16', 'El área de sistemas de la sede pide a las procuradurías judiciales una consulta SQL sobre la tabla Solicitudes (campos radicado, procuraduria, fecha, estado) que devuelva cuántas solicitudes tiene cada procuraduría. El técnico de la Procuraduría Judicial II para Asuntos Administrativos de Manizales le pide al sustanciador que revise cuatro borradores. La tabla tiene 4.300 registros.',
   'Entre los cuatro borradores, el que devuelve el número de solicitudes que tiene cada procuraduría en la tabla es',
   ('la consulta SELECT procuraduria, COUNT(*) FROM Solicitudes GROUP BY procuraduria, que agrupa por despacho y los cuenta', 'Correcto. COUNT con GROUP BY cuenta por categoría.'),
   [('la consulta SELECT COUNT(*) FROM Solicitudes, que cuenta los registros y luego se reparte entre las procuradurías del país', 'Devuelve un solo total para toda la tabla.'),
    ('la consulta SELECT procuraduria FROM Solicitudes ORDER BY procuraduria, que deja juntas las solicitudes de cada despacho', 'Lista las filas ordenadas, pero no las cuenta.'),
    ('la consulta SELECT procuraduria, estado FROM Solicitudes WHERE estado, que separa por estado las solicitudes de cada despacho', 'WHERE incompleto y sin conteo ni agrupación.')],
   'Nociones de SQL: SELECT, COUNT y GROUP BY', d=2, b=3, f='comprension', r='Contar por categoría: COUNT(*) con GROUP BY.'),
 MQ('M25q17', 'Sobre la tabla Audiencias (campos radicado, fecha, resultado, procuraduria), el procurador pide saber cuántas audiencias fallidas tuvo cada procuraduría. Los resultados posibles son «Acuerdo total», «Acuerdo parcial», «No acuerdo» y «Fallida». El sustanciador de la Procuraduría Judicial I para Asuntos Civiles de Pasto escribe cuatro versiones de la consulta y debe escoger la que cumple.',
   'Entre las cuatro versiones, la que devuelve el número de audiencias fallidas de cada procuraduría en la tabla Audiencias es',
   ('la consulta SELECT procuraduria, COUNT(*) FROM Audiencias WHERE resultado = \'Fallida\' GROUP BY procuraduria, que filtra y cuenta', 'Correcto. WHERE filtra las filas; GROUP BY agrupa; COUNT cuenta.'),
   [('la consulta SELECT procuraduria, COUNT(*) FROM Audiencias GROUP BY procuraduria, que ya incluye en el total las fallidas', 'Cuenta todas las audiencias, no solo las fallidas.'),
    ('la consulta SELECT COUNT(*) FROM Audiencias WHERE resultado = \'Fallida\', que da el total de fallidas de cada despacho', 'Da un solo total, sin separar por procuraduría.'),
    ('la consulta SELECT procuraduria, resultado FROM Audiencias GROUP BY resultado, que separa las audiencias fallidas de las demás', 'Agrupa por el campo equivocado y no cuenta.')],
   'Nociones de SQL: WHERE, COUNT y GROUP BY', d=3, b=4, f='contrastado', r='Primero se filtra (WHERE) y luego se agrupa y cuenta (GROUP BY, COUNT).'),
 MQ('M25q18', 'En la Procuraduría Judicial II para Asuntos Administrativos de Valledupar, cuatro personas registran al mismo tiempo solicitudes, audiencias y comunicaciones en un único archivo de Excel enviado por correo, y cada semana hay versiones distintas que nadie logra unir. Los datos de una solicitud se relacionan con varias audiencias y varias comunicaciones. El procurador pregunta qué herramienta sería más adecuada.',
   'Para ese volumen de datos relacionados y trabajo simultáneo, lo más adecuado es',
   ('una base de datos relacional, como Access o el sistema institucional, con tablas relacionadas y acceso concurrente controlado', 'Correcto. Varias tablas relacionadas y varios usuarios a la vez: base relacional.'),
   [('seguir con el Excel por correo y nombrar a una persona que cada viernes copie a mano los cambios de todas las versiones en una sola', 'Mantiene el riesgo de error y de pérdida de datos.'),
    ('dividir el archivo en cuatro libros de Excel, uno por persona, y unirlos al final del año para elaborar el informe de gestión', 'Retrasa el problema y rompe las relaciones entre los datos.'),
    ('pasar la información a un documento de Word con una tabla por mes, porque así se puede imprimir y archivar con más facilidad', 'Word no es una herramienta de bases de datos.')],
   'Conceptos de bases de datos: bases relacionales y acceso concurrente', d=2, b=4, f='mejor', r='Datos relacionados y varios usuarios a la vez: base de datos relacional.'),
 MQ('M25q19', 'El sustanciador de la Procuraduría Provincial de Vélez va a reemplazar en toda la hoja de control el nombre antiguo de una dependencia por el nuevo, con la herramienta Buscar y reemplazar, en 2.400 filas. El archivo está en OneDrive institucional. La semana pasada un compañero hizo un cambio masivo equivocado en otro libro y tardaron dos días en reconstruirlo.',
   'Como buena práctica de respaldo antes del cambio masivo, el sustanciador debe',
   ('guardar una copia con la fecha en el nombre en el repositorio institucional y tener a mano el Historial de versiones', 'Correcto. Copia fechada en el repositorio institucional e historial de versiones como respaldo.'),
   [('guardar una copia en su memoria USB personal, porque así el respaldo queda fuera de la red y no se afecta si OneDrive falla', 'La información institucional no se guarda en medios personales.'),
    ('hacer el reemplazo sin copia, porque Ctrl+Z permite deshacer el cambio aunque el archivo se cierre y se abra al día siguiente', 'Deshacer no sobrevive al cierre del archivo.'),
    ('enviar el archivo por correo a su cuenta personal, para tener una versión anterior disponible desde cualquier computador', 'Saca información del despacho por un canal no institucional.')],
   'Buenas prácticas de respaldo y control de versiones', d=2, b=3, f='mejor', r='Antes de un cambio masivo: copia fechada en el repositorio institucional.'),
 MQ('M25q20', 'Un procurador judicial de Bucaramanga quiere invitar a un evento académico privado de una universidad en la que dicta clases. Le pide a la sustanciadora que use los correos y teléfonos de los 900 convocantes registrados en la base de conciliaciones del despacho para enviarles la invitación. Esos datos se recogieron para citar a las audiencias. El evento es gratuito.',
   'De acuerdo con el artículo 4 de la Ley Estatutaria 1581 de 2012, la sustanciadora debe advertir que el envío',
   ('no es procedente, porque los datos se recogieron para citar a las audiencias y usarlos para otro fin desconoce el principio de finalidad', 'Correcto. Principio de finalidad: el tratamiento obedece al fin legítimo informado al titular.'),
   [('es procedente, porque el evento es gratuito y los datos ya están en poder de la Procuraduría, que es responsable de la base de datos', 'Ser responsable no autoriza usos distintos del fin informado.'),
    ('es procedente, siempre que el correo se envíe con copia oculta para que los convocantes no vean las direcciones de los demás', 'Cuidar la circulación no salva el uso para otro fin.'),
    ('no es procedente, porque la ley prohíbe que una entidad pública envíe correos electrónicos a los ciudadanos registrados en sus bases', 'Razón falsa: el problema es la finalidad, no el medio.')],
   'Ley Estatutaria 1581 de 2012, art. 4, lit. b', lib='L1581', d=2, b=4, f='mejor', r='Principio de finalidad: los datos se usan solo para el fin informado.'),
 MQ('M25q21', 'En la hoja de control de la Procuraduría Judicial I para Asuntos de Familia de Tunja, una columna registra el diagnóstico de salud mental de algunos convocados, tomado de los anexos de las solicitudes. Un practicante comparte el archivo completo por un grupo de mensajería con compañeros de la universidad para «pedir ayuda con unas fórmulas». La hoja tiene 300 filas.',
   'De acuerdo con los artículos 4 y 5 de la Ley Estatutaria 1581 de 2012, la situación es',
   ('grave, porque los datos de salud son sensibles y su circulación se restringe a personas autorizadas, lo que no ocurrió', 'Correcto. Datos de salud: sensibles (art. 5); acceso y circulación restringida y confidencialidad (art. 4).'),
   [('aceptable, porque el practicante no tenía la intención de divulgar la información y solo buscaba resolver un problema técnico de la hoja', 'La intención no cambia la circulación indebida del dato sensible.'),
    ('aceptable, porque los datos que reposan en una entidad pública son públicos y cualquier persona puede conocerlos sin restricción', 'Razón falsa: el dato personal sensible no se vuelve público por estar en una entidad.'),
    ('grave solo si alguno de los convocados presenta una queja, porque antes de eso no existe ninguna vulneración que deba atenderse', 'La vulneración ocurre con la circulación indebida, haya o no queja.')],
   'Ley Estatutaria 1581 de 2012, arts. 4 y 5', lib='L1581', d=2, b=4, f='quepasa', r='Salud = dato sensible; circulación restringida a personas autorizadas.'),
 MQ('M25q22', 'En una actuación de la Procuraduría Judicial II para Asuntos Administrativos de Neiva, el procurador pide a una EPS la lista de afiliados a los que se les negó un servicio en 2026, para verificar el cumplimiento de órdenes judiciales. La EPS contesta que no puede entregarla sin la autorización previa de cada uno de los 140 afiliados. El sustanciador debe proyectar la respuesta.',
   'De acuerdo con el artículo 10 de la Ley Estatutaria 1581 de 2012, el proyecto debe señalar que',
   ('no se requiere la autorización del titular cuando la información la pide una entidad pública en ejercicio de sus funciones legales', 'Correcto. Art. 10, lit. a; quien recibe los datos sigue obligado a protegerlos.'),
   [('la EPS tiene razón, porque los datos de salud son sensibles y su entrega exige en todos los casos la autorización explícita de cada afiliado', 'El art. 10 exceptúa la información pedida por entidad pública en sus funciones.'),
    ('la EPS tiene razón, pero puede entregar la lista si la Procuraduría consigue primero una orden judicial que autorice el acceso', 'La orden judicial es otra causal; aquí basta la función legal.'),
    ('la Procuraduría puede publicar la lista en su página web una vez la reciba, porque la información entregada a una autoridad se vuelve pública', 'Quien accede a los datos debe cumplir la ley: no puede publicarlos.')],
   'Ley Estatutaria 1581 de 2012, arts. 10 y 13', lib='L1581', d=3, b=4, f='quien', r='Entidad pública en sus funciones legales: no requiere autorización del titular.'),
 MQ('M25q23', 'Un ciudadano presentó ante la Procuraduría Provincial de Sogamoso, como responsable de su base de datos de usuarios, un reclamo completo para que se corrija su dirección y su teléfono. El reclamo se recibió el jueves 29 de abril de 2027. El sustanciador debe anotar en el tablero el último día para responder, sin que el despacho haya informado ninguna prórroga.',
   'De acuerdo con el artículo 15 de la Ley Estatutaria 1581 de 2012 y con los festivos de 2027, el término para atender el reclamo vence el',
   ('viernes 21 de mayo, porque los quince días hábiles corren desde el día siguiente al recibo y el lunes 10 de mayo es festivo en 2027', 'Correcto. Desde el 30 de abril, quince días hábiles sin el festivo del 10 de mayo.'),
   [('viernes 14 de mayo, porque los quince días se cuentan en días calendario desde el día siguiente a la fecha en que se recibió el reclamo', 'Los términos del art. 15 son en días hábiles.'),
    ('jueves 20 de mayo, porque los quince días hábiles corren desde el día siguiente al recibo, sin descontar ningún día festivo de mayo', 'Olvida el festivo del lunes 10 de mayo de 2027.'),
    ('jueves 3 de junio, porque al plazo de quince días hábiles se le suman siempre los ocho días de prórroga que concede la ley', 'La prórroga solo opera si se informa al interesado antes del vencimiento.')],
   'Ley Estatutaria 1581 de 2012, art. 15', lib='L1581', d=3, b=4, f='calculo', r='Reclamo: 15 días hábiles desde el día siguiente al recibo; prórroga de 8 solo con aviso.'),
 MQ('M25q24', 'Una ciudadana presentó directamente una queja ante la Superintendencia de Industria y Comercio porque la Procuraduría Judicial I para Asuntos Civiles de Cartagena tiene mal escrito su nombre en su base de usuarios. Nunca presentó una consulta ni un reclamo ante la Procuraduría. Días después llama al despacho a preguntar por qué la Superintendencia no ha decidido su queja. El sustanciador revisa el sistema.',
   'De acuerdo con el artículo 16 de la Ley Estatutaria 1581 de 2012, la orientación correcta es que',
   ('la queja ante la Superintendencia requiere agotar antes la consulta o el reclamo ante el responsable, y puede presentar ese reclamo ahora', 'Correcto. Art. 16: requisito de procedibilidad; el despacho le recibe el reclamo.'),
   [('la Superintendencia debe decidir de inmediato, porque cualquier titular puede acudir a ella sin pasar primero por el responsable de la base', 'Desconoce el requisito de procedibilidad del art. 16.'),
    ('debe presentar una acción de tutela, porque es el único mecanismo que permite corregir un dato personal en una entidad pública', 'Existe el reclamo directo ante el responsable.'),
    ('la Procuraduría no puede corregir el nombre mientras la Superintendencia no decida, porque perdió la competencia sobre su base de datos', 'Razón falsa: el responsable puede y debe rectificar.')],
   'Ley Estatutaria 1581 de 2012, arts. 8, 15 y 16', lib='L1581', d=2, b=3, f='quesigue', r='Antes de quejarse ante la SIC: consulta o reclamo ante el responsable.'),
 MQ('M25q25', 'Un periodista pide a la Procuraduría Judicial II para Asuntos Administrativos de Medellín copia de la base de datos completa de las solicitudes de conciliación de 2026, con nombres, cédulas, teléfonos y direcciones de los convocantes, para un reportaje sobre la demanda contra el Estado. El despacho tiene esa información en una tabla de Excel de 3.800 filas y la estadística mensual ya consolidada.',
   'De acuerdo con los artículos 18 y 21 de la Ley 1712 de 2014 y con la Ley Estatutaria 1581 de 2012, lo procedente es',
   ('entregar la información sin los datos personales de los convocantes, por ejemplo la estadística o la tabla anonimizada, y motivar la reserva parcial', 'Correcto. Datos personales: información clasificada (art. 18); divulgación parcial de lo no protegido (art. 21).'),
   [('entregar la base completa, porque toda información en poder de una entidad pública es pública y el periodista ejerce la libertad de prensa', 'Desconoce la información clasificada por datos personales.'),
    ('negar toda la solicitud, porque la presencia de datos personales en la base impide entregar cualquier parte de la información pedida', 'La ley ordena entregar la parte no protegida.'),
    ('entregar la base completa si el periodista firma un compromiso de no publicar los nombres, porque así se garantiza la confidencialidad', 'Un compromiso del solicitante no reemplaza la reserva de los datos de terceros.')],
   'Ley 1712 de 2014, arts. 18 y 21; Ley Estatutaria 1581 de 2012, art. 4', lib='L1712', d=3, b=5, f='mejor', r='Base con datos de terceros: versión pública sin datos personales.'),
 ],
 [C('Campo y registro', 'Campo = columna (un dato para todos). Registro = fila (todos los datos de un caso).', 'Conceptos de bases de datos'),
  C('Llave primaria', 'Identifica un solo registro: única y nunca vacía. En el despacho, el radicado.', 'Conceptos de bases de datos'),
  C('Llave foránea', 'Campo de la tabla hija que apunta a la llave primaria de la tabla madre (relación uno a varios).', 'Conceptos de bases de datos'),
  C('Integridad referencial', 'Impide registrar en la tabla hija un valor que no existe en la madre (registros huérfanos).', 'Access: Relaciones → Exigir integridad referencial'),
  C('Validación de datos', 'Datos → Herramientas de datos → Validación de datos → Permitir: Lista o Fecha.', 'Excel'),
  C('Quitar duplicados', 'Datos → Quitar duplicados, marcando la combinación de columnas que define el duplicado. Antes, revisar con Formato condicional → Valores duplicados.', 'Excel'),
  C('BUSCARX', '=BUSCARX(valor; matriz_buscada; matriz_devuelta; [si_no_se_encuentra]; [modo_coincidencia]; [modo_búsqueda]). Modo de búsqueda -1: la última coincidencia.', 'Excel'),
  C('Tabla dinámica', 'Insertar → Tabla dinámica. Fecha en Filas agrupada por meses; radicado en Valores como Cuenta; Actualizar al cambiar el origen.', 'Excel'),
  C('SQL básico', 'SELECT campos FROM tabla WHERE condición GROUP BY campo; COUNT(*) cuenta.', 'Nociones de SQL'),
  C('Ley 1581: plazos', 'Consulta: 10 días hábiles + 5. Reclamo: 15 días hábiles desde el día siguiente + 8 con aviso. Queja ante la SIC: después de consulta o reclamo.', 'Ley 1581 de 2012, arts. 14 a 16'),
  C('Datos sensibles', 'Origen étnico, política, religión, sindicato, salud, vida sexual y biométricos. Tratamiento prohibido salvo excepciones.', 'Ley 1581 de 2012, arts. 5 y 6'),
 ])

MODS = [M18, M25]
