# -*- coding: utf-8 -*-
"""Módulo M39 · Minas, energía y petróleos. Fuentes leídas el 15 dic. 2026:
https://cancilleria.gov.co/sites/default/files/Normograma/docs/constitucion_politica_1991_pr011.htm y _pr012.htm (arts. 330, 332, 334, 360 y 361);
https://normograma.dian.gov.co/dian/compilacion/docs/ley_0685_2001.htm y https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/ley_0685_2001_pr002.htm a _pr007.htm (Código de Minas);
https://www.corteconstitucional.gov.co/relatoria/2002/C-339-02.htm; https://www.corteconstitucional.gov.co/relatoria/2016/C-273-16.htm;
https://www.corteconstitucional.gov.co/relatoria/2018/SU095-18.htm; https://www.corteconstitucional.gov.co/relatoria/2018/SU123-18.htm;
https://apps.procuraduria.gov.co/Normograma/compilacion/docs/ley_0021_1991.htm (Convenio 169 de la OIT);
https://apps.procuraduria.gov.co/Normograma/compilacion/docs/ley_2250_2022.htm; https://apps.procuraduria.gov.co/Normograma/compilacion/docs/ley_1930_2018.htm;
https://apps.procuraduria.gov.co/normograma/compilacion/docs/ley_2111_2021.htm (arts. 332, 334A y 338 del Código Penal);
https://normograma.mintic.gov.co/mintic/docs/pdf/ley_2056_2020.pdf (Ley 2056 de 2020); Decreto 2041 de 2014 y Ley 1333 de 2009 en el Normograma de la PGN.
Nota: la página de la Cancillería con el Código de Minas está actualizada a septiembre de 2017; el art. 361 de la Constitución se leyó con la reforma del A. L. 5 de 2011 y no se verificó su texto con el A. L. 5 de 2019.
Casos y textos propios. Fechas calculadas con tools/festivos.py."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

PGN = "https://apps.procuraduria.gov.co/Normograma/compilacion/docs/"
CAN = "https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/"

LIB = [
 LB("CPECO", "Constitución Política de 1991: régimen de los recursos naturales no renovables", "Subsuelo, intervención económica, territorios indígenas y regalías", "Cancillería · Normograma", CAN + "constitucion_politica_1991_pr012.htm",
  [("Art. 330, par.", "La explotación de los recursos naturales en los territorios indígenas se hará sin desmedro de la integridad cultural, social y económica de las comunidades; en las decisiones sobre esa explotación el Gobierno propiciará la participación de sus representantes."),
   ("Art. 332", "El Estado es propietario del subsuelo y de los recursos naturales no renovables, sin perjuicio de los derechos adquiridos y perfeccionados con arreglo a las leyes preexistentes."),
   ("Art. 334, inc. 1", "La dirección general de la economía está a cargo del Estado, que interviene por mandato de la ley en la explotación de los recursos naturales y en el uso del suelo, entre otros, para el mejoramiento de la calidad de vida y la preservación de un ambiente sano (texto modificado por el A. L. 3 de 2011)."),
   ("Art. 360", "La explotación de un recurso natural no renovable causa a favor del Estado una contraprestación económica a título de regalía, sin perjuicio de cualquier otra compensación que se pacte; la ley determina las condiciones de la explotación y el régimen de regalías (texto del A. L. 5 de 2011)."),
   ("Art. 361", "Los ingresos del Sistema General de Regalías financian proyectos para el desarrollo de las entidades territoriales; los departamentos, municipios y distritos en cuyo territorio se exploten recursos no renovables, y los municipios con puertos marítimos y fluviales por donde se transporten, tienen derecho a asignaciones directas.")],
  nota="El art. 361 se leyó en la versión del A. L. 5 de 2011; no se verificó la redacción posterior del A. L. 5 de 2019, por lo que aquí solo se usa su núcleo."),
 LB("L685", "Ley 685 de 2001 (Código de Minas)", "Propiedad estatal, zonas excluidas y restringidas, caducidad, minería ilícita y amparo administrativo", "Cancillería y DIAN · Normogramas", CAN + "ley_0685_2001.htm",
  [("Art. 5", "Los minerales del suelo y del subsuelo son de exclusiva propiedad del Estado, sin consideración a que la propiedad, posesión o tenencia de los terrenos sea de otras entidades públicas, de particulares o de comunidades, quedando a salvo las situaciones jurídicas individuales, subjetivas y concretas provenientes de títulos de propiedad privada de minas perfeccionados con arreglo a las leyes preexistentes."),
   ("Art. 14", "Desde la vigencia del Código, el derecho a explorar y explotar minas de propiedad estatal solo puede constituirse, declararse y probarse mediante contrato de concesión minera otorgado e inscrito en el Registro Minero Nacional."),
   ("Art. 34", "No pueden ejecutarse trabajos de exploración y explotación mineras en zonas declaradas de protección y desarrollo de los recursos naturales renovables o del ambiente que, de acuerdo con las normas, excluyan la minería: parques nacionales naturales, parques naturales de carácter regional y zonas de reserva forestal. La autoridad ambiental las delimita. Previa sustracción decretada por acto fundamentado de la autoridad ambiental, la autoridad minera puede autorizar minería restringida en esas zonas, con excepción de los parques."),
   ("Art. 35", "Zonas de minería restringida: entre otras, dentro del perímetro urbano, en áreas ocupadas por construcciones rurales con sus huertas, jardines y solares, si se cuenta con el consentimiento del dueño o poseedor y no hay peligro para los moradores, y en zonas de comunidades étnicas, con las condiciones de ley."),
   ("Art. 36", "En los contratos de concesión se entienden excluidas o restringidas de pleno derecho las zonas, terrenos y trayectos en los que está prohibida o restringida la minería; si de hecho se superponen, serán retiradas de inmediato del área contratada, sin pago de indemnización."),
   ("Art. 112", "Causales de caducidad del contrato, entre otras: c) no realizar los trabajos o suspenderlos sin autorización por más de seis meses continuos; d) no pagar oportuna y completamente las contraprestaciones económicas; g) el incumplimiento grave y reiterado de las normas técnicas, de higiene, seguridad y laborales, o la revocación de las autorizaciones ambientales necesarias para los trabajos; h) violar las normas sobre zonas excluidas y restringidas; j) dar falsa procedencia a minerales de otro origen."),
   ("Art. 159", "La exploración y explotación ilícita de yacimientos mineros, constitutiva del delito del Código Penal, se configura cuando se realizan trabajos de exploración, extracción o captación de minerales de propiedad nacional o privada sin título minero vigente o sin autorización del titular."),
   ("Art. 160", "Aprovechamiento ilícito: el beneficio, comercio o adquisición, a cualquier título, de minerales extraídos de áreas no amparadas por un título minero."),
   ("Art. 161", "Los alcaldes efectúan el decomiso provisional de los minerales que se transporten o comercien sin constancia de la mina de donde provienen; si se comprueba su procedencia ilícita, los ponen a disposición de la autoridad penal."),
   ("Arts. 204 y 205", "La licencia ambiental para las obras y trabajos de explotación se otorga con base en el estudio de impacto ambiental; sin licencia no pueden iniciarse los trabajos de construcción, montaje y explotación."),
   ("Art. 288", "Caducidad: la autoridad minera expide una resolución de trámite con las causales y concede al concesionario un plazo no mayor de treinta días para subsanar las faltas o formular su defensa; vencido, decide dentro de los diez días siguientes."),
   ("Art. 306", "Los alcaldes suspenden, en cualquier tiempo, de oficio o por aviso o queja de cualquier persona, la explotación de minerales sin título inscrito en el Registro Minero Nacional; la suspensión es indefinida y solo se revoca si los explotadores presentan el título. La omisión del alcalde, recibido el aviso o la queja, es falta disciplinaria grave."),
   ("Art. 307", "Amparo administrativo: el titular puede pedir al alcalde amparo provisional para que se suspendan de inmediato la ocupación, perturbación o despojo de terceros en el área de su título; alternativamente, puede pedirlo directamente ante la autoridad minera nacional."),
   ("Art. 309", "Recibida la solicitud, el alcalde fija dentro de las 48 horas siguientes fecha y hora para verificar los hechos en el terreno; la diligencia se practica dentro de los veinte días siguientes. La única defensa admisible del perturbador es presentar un título minero vigente e inscrito. Con base en el dictamen del perito, el alcalde ordena el desalojo, suspende los trabajos, decomisa los elementos, entrega los minerales al titular y da aviso a las autoridades penales."),
   ("Art. 311", "Si el perturbador presenta un título inscrito y el perito encuentra superposición de áreas, con trabajos en la zona superpuesta, se suspende el desalojo y el expediente se remite a la autoridad minera nacional para que resuelva."),
   ("Art. 313", "La orden de desalojo y suspensión es apelable ante el gobernador en el efecto devolutivo; el gobernador decide dentro de los veinte días."),
   ("Art. 314", "Los plazos para fijar y practicar la diligencia y para resolver la apelación son perentorios e improrrogables; su incumplimiento es falta disciplinaria grave y la delegación no exime de responsabilidad."),
   ("Art. 315", "Cuando la perturbación proviene de una autoridad que ordena o ejecuta trabajos mineros sin fundamento legal, el titular puede pedir amparo: solo se ordena la cesación de los actos perturbatorios, sin decomiso de equipos ni de minerales, sin perjuicio de las acciones contencioso administrativas. Conoce de forma exclusiva e indelegable la autoridad minera nacional."),
   ("Art. 316", "La acción de amparo prescribe en seis meses, contados desde la ocurrencia de los actos o hechos perturbatorios.")],
  vig="Vigente desde su publicación (D. O. 44.545 de 8 de septiembre de 2001); el art. 37 fue declarado inexequible por la Sentencia C-273 de 2016.",
  nota="La Sentencia C-339 de 2002 declaró exequibles los incisos del art. 34 con la precisión de que la autoridad ambiental debe aplicar el principio de precaución y que las zonas enumeradas no son las únicas excluibles. Página de la Cancillería actualizada a septiembre de 2017."),
 LB("C273", "Sentencia C-273 de 2016 de la Corte Constitucional", "Inexequibilidad del art. 37 del Código de Minas", "Corte Constitucional · Relatoría", "https://www.corteconstitucional.gov.co/relatoria/2016/C-273-16.htm",
  [("Decisión", "25 de mayo de 2016, M. P. Gloria Stella Ortiz Delgado: declara inexequible el art. 37 de la Ley 685 de 2001, que prohibía a las autoridades regionales y locales excluir zonas de la minería en sus planes de ordenamiento, porque regulaba competencias de las entidades territoriales sobre el uso del suelo, materia reservada a la ley orgánica.")]),
 LB("SU095", "Sentencia SU-095 de 2018 de la Corte Constitucional", "Consultas populares y explotación del subsuelo", "Corte Constitucional · Relatoría", "https://www.corteconstitucional.gov.co/relatoria/2018/SU095-18.htm",
  [("Datos y regla", "11 de octubre de 2018, M. P. Cristina Pardo Schlesinger; tutela de una empresa petrolera contra la decisión del Tribunal Administrativo del Meta que avaló una consulta popular municipal sobre hidrocarburos. Regla: por los límites competenciales, una entidad territorial no puede someter a consulta popular la decisión de explotar o no los recursos naturales no renovables del subsuelo, que corresponde al Estado; la relación entre Nación y territorio se rige por la coordinación, la concurrencia y la subsidiariedad, y se exhortó al Congreso a crear mecanismos de participación y coordinación.")],
  nota="Se leyeron los datos y las consideraciones; la parte resolutiva completa quedó fuera de la página leída."),
 LB("SU123", "Sentencia SU-123 de 2018 de la Corte Constitucional", "Consulta previa en proyectos extractivos", "Corte Constitucional · Relatoría", "https://www.corteconstitucional.gov.co/relatoria/2018/SU123-18.htm",
  [("Datos", "15 de noviembre de 2018; ponentes Alberto Rojas Ríos y Rodrigo Uprimny Yepes (conjuez); comunidad awá de Puerto Asís frente a un proyecto de hidrocarburos; vinculados el Ministerio del Interior, la ANLA y la empresa operadora."),
   ("Reglas", "La consulta procede ante la afectación directa de la comunidad, que la sentencia define y desarrolla con indicadores; la falta de reconocimiento oficial no basta para negarla, porque la propiedad colectiva se funda en la posesión ancestral; la consulta no da derecho de veto: si no hay acuerdo, la autoridad decide de forma motivada, razonable y proporcionada; el consentimiento previo, libre e informado se exige, en principio, cuando la medida amenaza la subsistencia de la comunidad.")],
  nota="La página de la relatoría se leyó hasta el carácter 100.000; el apartado sobre el alcance de las certificaciones del Ministerio del Interior no se alcanzó a leer."),
 LB("L21", "Ley 21 de 1991 (aprueba el Convenio 169 de la OIT)", "Pueblos indígenas y tribales: consulta y territorio", "Procuraduría · Normograma", PGN + "ley_0021_1991.htm",
  [("Convenio 169, art. 6", "Los gobiernos consultan a los pueblos interesados, mediante procedimientos apropiados y por medio de sus instituciones representativas, cada vez que se prevean medidas susceptibles de afectarles directamente; la consulta se hace de buena fe y con la finalidad de llegar a un acuerdo o lograr el consentimiento."),
   ("Convenio 169, art. 7", "Los pueblos tienen derecho a decidir sus prioridades de desarrollo y a participar en los planes y programas que puedan afectarles."),
   ("Convenio 169, art. 15", "Cuando el Estado es propietario del subsuelo, debe consultar a los pueblos antes de emprender o autorizar programas de prospección o explotación en sus tierras; los pueblos participan, siempre que sea posible, en los beneficios y reciben indemnización equitativa por los daños."),
   ("Convenio 169, art. 16", "Los pueblos no deben ser trasladados de sus tierras; excepcionalmente, el traslado solo se hace con su consentimiento libre y con pleno conocimiento de causa y, si no se obtiene, solo al término de procedimientos adecuados de la legislación nacional, con derecho a regresar cuando cese la causa.")],
  vig="Ley de 4 de marzo de 1991 (D. O. 39.720)."),
 LB("L2250", "Ley 2250 de 2022 (legalización y formalización minera)", "Ruta de formalización de la minería tradicional", "Procuraduría · Normograma", PGN + "ley_2250_2022.htm",
  [("Art. 2", "Define la minería tradicional, que exige, entre otros requisitos, haber ejercido la actividad de forma continua o discontinua durante al menos diez años."),
   ("Art. 4", "Los mineros tradicionales sin título radican una sola vez la solicitud en área libre; la autoridad puede requerirlos y tienen noventa días calendario para radicar; la autoridad define la condición y el área dentro de los 45 días siguientes. Vencidos esos 45 días o en firme el acto, no proceden contra los interesados las medidas de los arts. 161 y 306 del Código de Minas, ni las acciones penales de los arts. 159 y 160 si no superan los volúmenes de pequeña minería; dentro del año siguiente a la ejecutoria deben presentar el programa de trabajos y obras diferencial y los instrumentos ambientales, o pierden esa protección."),
   ("Art. 4, par. 3", "No se autoriza exploración ni explotación en el Sistema de Parques Nacionales Naturales, parques naturales regionales, reservas forestales protectoras, páramos ni humedales Ramsar."),
   ("Art. 27", "Quienes estén en una figura de formalización sujeta a licencia ambiental temporal solo pueden usar equipos mecanizados una vez aprobada esa licencia, sin superar los volúmenes de pequeña minería."),
   ("Art. 29", "Licencia ambiental temporal: la autoridad ambiental decide en cuatro meses, o hasta cinco si pide información; quien no tenga el acto de certificación y la licencia no puede realizar actividades mineras y, si lo hace, se aplica la Ley 1333 de 2009.")],
  vig="Vigente desde el 11 de julio de 2022 (D. O. 52.092)."),
 LB("L1930", "Ley 1930 de 2018 (gestión integral de los páramos)", "Prohibición de minería e hidrocarburos en páramos", "Procuraduría · Normograma", PGN + "ley_1930_2018.htm",
  [("Art. 5", "Prohíbe en los páramos la exploración y explotación minera y de hidrocarburos, entre otras actividades; para los pequeños mineros tradicionales con título y autorización ambiental se prevén programas de reconversión o reubicación; el parágrafo 3 ordena a las autoridades ambientales aplicar las medidas de la Ley 1333 de 2009 cuando se adelanten actividades prohibidas."),
   ("Art. 10", "Programas de sustitución y reconversión para los mineros tradicionales que realizaban actividades en el páramo antes del 16 de junio de 2011.")],
  vig="Ley de 27 de julio de 2018."),
 LB("L2056", "Ley 2056 de 2020 (Sistema General de Regalías)", "Distribución de los recursos de regalías", "MinTIC · texto publicado de la ley", "https://normograma.mintic.gov.co/mintic/docs/pdf/ley_2056_2020.pdf",
  [("Art. 22", "Distribución: 20 % para asignaciones directas de los departamentos y municipios productores y de los municipios portuarios, más un 5 % adicional para los municipios productores; 15 % inversión local; 34 % inversión regional; 1 % para conservación ambiental; 10 % ciencia, tecnología e innovación; 0,5 % municipios ribereños del Magdalena; 2 % funcionamiento y fiscalización; 1 % sistema de seguimiento, evaluación y control; el remanente va al ahorro.")],
  vig="Ley de 30 de septiembre de 2020 (D. O. 51.453)."),
 LB("L2111", "Ley 2111 de 2021 (sustituye el título XI del Código Penal: delitos contra los recursos naturales y el medio ambiente)", "Delitos ambientales", "Procuraduría · Normograma", "https://apps.procuraduria.gov.co/normograma/compilacion/docs/ley_2111_2021.htm",
  [("Art. 332 CP", "Explotación ilícita de yacimiento minero y otros materiales: quien sin permiso de autoridad competente o con incumplimiento de la normatividad explore, explote o extraiga yacimiento minero, o arena, material pétreo o de arrastre de los cauces y orillas de los ríos, por medios capaces de causar graves daños a los recursos naturales o al ambiente; prisión de 32 a 144 meses y multa de 133,33 a 50.000 SMMLV."),
   ("Art. 334A CP", "Contaminación ambiental por explotación de yacimiento minero o hidrocarburo: prisión de cinco a diez años y multa de 30.000 a 50.000 SMMLV."),
   ("Art. 338 CP, lit. a)", "Agravante (de una tercera parte a la mitad): la conducta se comete en ecosistemas naturales del sistema de áreas protegidas, en ecosistemas estratégicos o en territorios de comunidades étnicas.")]),
 LB("D2041", "Decreto 2041 de 2014 (licencias ambientales), compilado en el Decreto 1076 de 2015", "Competencia de la ANLA y de las CAR", "Procuraduría · Normograma", PGN + "decreto_2041_2014.htm",
  [("Art. 4 (licencia global)", "Para la explotación minera y de hidrocarburos la licencia ambiental es global y comprende todas las obras y actividades del proyecto."),
   ("Art. 8, num. 1 (hidrocarburos)", "La ANLA licencia en el sector hidrocarburos, entre otros, la explotación, la perforación exploratoria por fuera de campos de producción, la sísmica que requiera vías, las líneas de conducción de seis pulgadas o más y las refinerías.")]),
 LB("L1333", "Ley 1333 de 2009 (procedimiento sancionatorio ambiental), modificada por la Ley 2387 de 2024", "Medidas y sanciones ambientales en la minería y los hidrocarburos", "Procuraduría · Normograma", PGN + "ley_1333_2009.htm",
  [("Art. 2, par. 1 (quién sanciona)", "Las sanciones las impone la autoridad competente para otorgar el instrumento ambiental del proyecto o, si no lo tiene, la autoridad del lugar de la infracción; la que impuso la medida a prevención traslada lo actuado."),
   ("Art. 36 (suspensión sin licencia)", "Entre las medidas preventivas está la suspensión de obra, proyecto o actividad iniciada sin el permiso, concesión, autorización o licencia ambiental, o con incumplimiento de sus términos."),
   ("Art. 40 (revocatoria o caducidad)", "Entre las sanciones está la revocatoria o caducidad de la licencia ambiental, autorización, concesión, permiso o registro.")]),
]

LECC = [
 L('M39l1', 'El Estado dueño del subsuelo: título minero, zonas excluidas y caducidad', '''
**El punto de partida.** El Estado es **propietario del subsuelo y de los recursos naturales no renovables**, sin perjuicio de los derechos adquiridos y perfeccionados con arreglo a leyes anteriores (CP, art. 332). El Código de Minas lo repite: los minerales son del Estado **aunque el suelo sea de un particular** (Ley 685, art. 5). Y el único título que da derecho a explorar y explotar es el **contrato de concesión inscrito en el Registro Minero Nacional** (art. 14).

| Pregunta del examen | Respuesta |
|---|---|
| ¿El dueño de la finca es dueño del carbón que hay debajo? | No, salvo propiedad privada de minas perfeccionada con leyes anteriores (CP, art. 332; Ley 685, art. 5) |
| ¿Qué prueba el derecho a explotar? | El contrato de concesión inscrito en el Registro Minero (art. 14) |
| ¿Dónde no puede haber minería? | Parques nacionales y regionales y reservas forestales, entre otras zonas excluibles (art. 34) |
| ¿Se puede minar en una reserva forestal? | Solo con sustracción previa decretada por la autoridad ambiental y en forma restringida; **nunca en parques** (art. 34) |
| ¿Hay que declarar la exclusión en el contrato? | No: las zonas excluidas se entienden retiradas de pleno derecho, sin indemnización (art. 36) |

**Precaución.** La Corte declaró exequible el art. 34 precisando que la autoridad ambiental debe aplicar el **principio de precaución** al declarar zonas excluidas y que las enumeradas no son las únicas (C-339 de 2002).

**Zonas restringidas (art. 35).** No prohíben, condicionan: en áreas con construcciones rurales, por ejemplo, se requiere el consentimiento del dueño o poseedor y que no haya peligro para los moradores.

**Caducidad (arts. 112 y 288).** La declara la **autoridad minera** por causales tasadas, entre ellas: no ejecutar los trabajos o suspenderlos más de seis meses sin autorización (c), no pagar las contraprestaciones (d), el incumplimiento grave y reiterado de normas técnicas, de seguridad o laborales o **la revocación de las autorizaciones ambientales** (g), **violar las zonas excluidas o restringidas** (h) y dar falsa procedencia a minerales (j). El trámite: resolución de trámite, **hasta treinta días** para subsanar o defenderse, y decisión dentro de los **diez días** siguientes.

> Para recordarlo: **suelo privado, subsuelo del Estado; en parque no hay minería ni con sustracción; la caducidad la declara la autoridad minera.**
''', rec='CP 332: Estado dueño del subsuelo. Ley 685: art. 14 (solo concesión inscrita), 34-36 (excluidas y restringidas), 112 y 288 (caducidad).', trampa='Creer que el título minero da un derecho adquirido a minar en un parque, o que la CAR puede declarar la caducidad del contrato de concesión.', fuentes=['CPECO', 'L685']),
 L('M39l2', 'La minería sin título: alcalde, amparo administrativo y delito', '''
**Tres herramientas distintas que el examen mezcla.**

| Herramienta | Quién la usa | Contra quién | Regla clave |
|---|---|---|---|
| Suspensión de la explotación sin título (art. 306) | El **alcalde**, de oficio o por queja | Cualquiera que explote sin título inscrito | Indefinida hasta que presenten título; **no actuar es falta grave** |
| Decomiso de minerales sin constancia de origen (art. 161) | El **alcalde** | Quien transporta o comercia el mineral | Si se prueba el origen ilícito, a la autoridad penal |
| Amparo administrativo (arts. 307 a 316) | El **titular** lo pide al alcalde o a la autoridad minera nacional | El tercero que ocupa, perturba o despoja | **48 horas** para fijar la diligencia, **20 días** para practicarla; la **única defensa** es un título vigente e inscrito |

**Detalles del amparo que deciden casos.**
- Si el perturbador muestra un título inscrito y el perito encuentra **superposición**, se suspende el desalojo y el expediente va a la autoridad minera nacional (art. 311).
- La apelación va al **gobernador**, en el efecto devolutivo, que decide en veinte días (art. 313).
- Los plazos son **perentorios**: incumplirlos es **falta disciplinaria grave**, y delegar no exime (art. 314).
- Si quien perturba es **una autoridad**, solo se ordena la cesación, sin decomiso, y conoce **solo la autoridad minera nacional** (art. 315).
- La acción **prescribe en seis meses** desde los hechos perturbatorios (art. 316).

**El delito.** El art. 332 del Código Penal (Ley 2111 de 2021) castiga a quien sin permiso o con incumplimiento de la normatividad explore, explote o extraiga yacimiento minero, arena, material pétreo o de arrastre **por medios capaces de causar graves daños** a los recursos naturales o al ambiente. Si ocurre en áreas protegidas, ecosistemas estratégicos o **territorios étnicos**, se agrava (art. 338, lit. a). El art. 334A sanciona la contaminación por explotación minera o de hidrocarburos. Ojo con la numeración vieja: antes de 2021 la explotación ilícita era el art. 338; hoy ese número es el de las agravantes.

**Qué hace el procurador judicial.** Requiere al alcalde que suspenda o practique la diligencia en término; da traslado disciplinario si no lo hace; pide a la autoridad ambiental medidas preventivas; y pone en conocimiento de la Fiscalía la conducta del art. 332.

> Para recordarlo: **sin título, el alcalde suspende; con título perturbado, amparo en 48 horas y 20 días; con dragas en territorio étnico, art. 332 agravado.**
''', rec='Art. 306: alcalde suspende la minería sin título. Amparo: 48 h, 20 días, única defensa el título inscrito, prescribe en 6 meses. Delito: art. 332 CP.', trampa='Citar el art. 338 como el delito de explotación ilícita (hoy es la norma de agravantes) o aceptar la propiedad del predio como defensa en el amparo.', fuentes=['L685', 'L2111']),
 L('M39l3', 'Licencia ambiental minera, formalización y páramos', '''
**Sin licencia no se explota.** El título minero no basta: para construir, montar y explotar se necesita **licencia ambiental**, otorgada con base en el estudio de impacto ambiental (Ley 685, arts. 204 y 205). En minería e hidrocarburos la licencia es **global** (Decreto 2041 de 2014, art. 4). Si la explotación empieza sin licencia, la autoridad ambiental impone la **suspensión** como medida preventiva (Ley 1333, art. 36). Y si la autoridad ambiental **revoca** la licencia como sanción (Ley 1333, art. 40), eso no termina por sí solo el contrato: es causal de **caducidad** (Ley 685, art. 112, lit. g) que declara la autoridad minera con el trámite del art. 288.

**Quién licencia.** La ANLA licencia la explotación de hidrocarburos (Decreto 2041, art. 8, num. 1) y la gran minería; las CAR, la que está por debajo de los umbrales. Quien otorgó el instrumento es quien **sanciona**; otra autoridad puede imponer medidas preventivas **a prevención** y debe trasladar lo actuado (Ley 1333, art. 2).

**Formalización de la minería tradicional (Ley 2250 de 2022).**
- Minero tradicional: entre otros requisitos, **diez años** de actividad (art. 2).
- Radica **una sola vez** la solicitud en área libre; si lo requieren, tiene **noventa días calendario**; la autoridad define su condición en **45 días** (art. 4).
- Vencidos los 45 días o en firme el acto, **no proceden** contra él las medidas de los arts. 161 y 306 del Código de Minas, ni las acciones penales de los arts. 159 y 160 si no supera los volúmenes de pequeña minería. Debe presentar en un año el programa de trabajos y obras diferencial y los instrumentos ambientales, o pierde esa protección.
- **Nunca** en parques nacionales o regionales, reservas forestales protectoras, páramos ni humedales Ramsar (art. 4, par. 3).
- Equipos mecanizados: solo **aprobada la licencia ambiental temporal** (art. 27); sin acto de certificación y licencia no se puede minar, y se aplica la Ley 1333 (art. 29).

**Páramos (Ley 1930 de 2018, art. 5).** Prohibición de exploración y explotación minera y de hidrocarburos. Para los pequeños mineros tradicionales con título y autorización ambiental hay programas de **reconversión o reubicación**, no una licencia para seguir; las autoridades ambientales aplican la Ley 1333 a las actividades prohibidas.

> Para recordarlo: **título + licencia; formalizar protege del alcalde pero no en parques, páramos ni reservas protectoras; en el páramo no hay minería.**
''', rec='Ley 685, arts. 204-205: sin licencia no se explota. Ley 2250: 45 días, sin medidas del 306; nunca en parques, páramos, reservas protectoras ni Ramsar. Ley 1930: no minería en páramos.', trampa='Creer que la solicitud de formalización ampara la minería en una reserva forestal protectora o que la CAR, al revocar la licencia, extingue el contrato de concesión.', fuentes=['L685', 'L2250', 'L1930', 'D2041', 'L1333']),
 L('M39l4', 'Comunidades, territorio y regalías: consulta previa, consultas populares y distribución', '''
**Consulta previa.** El Convenio 169 de la OIT (Ley 21 de 1991) obliga a consultar a los pueblos, de buena fe y por sus instituciones representativas, **cada vez que se prevean medidas susceptibles de afectarlos directamente** (art. 6), y en particular **antes de autorizar** la prospección o explotación de recursos del subsuelo en sus tierras (art. 15). El traslado de sus tierras solo procede, como regla, con su **consentimiento libre y con pleno conocimiento de causa** (art. 16). La Constitución exige que la explotación en territorios indígenas no afecte su integridad cultural, social y económica (art. 330, par.).

**SU-123 de 2018: cuatro reglas para decidir casos.**
1. El criterio es la **afectación directa**, no la ubicación formal de la comunidad.
2. La **falta de reconocimiento oficial no basta** para negar la consulta: la propiedad colectiva se funda en la posesión ancestral.
3. La consulta **no es un veto**: sin acuerdo, la autoridad decide motivadamente, con razonabilidad y proporcionalidad.
4. Cuando la medida **amenaza la subsistencia** de la comunidad, se exige, en principio, su **consentimiento**.

**Consultas populares y minería (SU-095 de 2018).** Un municipio **no puede someter a consulta popular** si se explota o no el subsuelo: los límites competenciales lo impiden, porque esa decisión es del Estado. La relación entre Nación y territorio se rige por la **coordinación, concurrencia y subsidiariedad**, y la Corte exhortó al Congreso a crear mecanismos de participación. Trampa: el art. 37 del Código de Minas, que prohibía a los municipios excluir zonas de la minería, fue declarado **inexequible** (C-273 de 2016) por invadir materia de ley orgánica; no sirve como fundamento.

**Regalías.** La explotación de un recurso no renovable causa una **regalía** a favor del Estado (CP, art. 360); las entidades productoras y los municipios portuarios tienen **asignaciones directas** (art. 361). La Ley 2056 de 2020 (art. 22) reparte: **20 %** de asignaciones directas más **5 %** adicional para municipios productores, 15 % inversión local, 34 % inversión regional, 10 % ciencia y tecnología, 1 % ambiental, entre otros.

**El procurador judicial.** Pide verificar la afectación directa y suspender la decisión hasta la consulta; conceptúa contra consultas populares que pretendan decidir sobre el subsuelo; y vigila que la autoridad que decide sin acuerdo motive la razonabilidad de su decisión.

> Para recordarlo: **afectación directa = consulta; consulta no es veto; traslado = consentimiento; el municipio no decide el subsuelo por consulta popular.**
''', rec='Convenio 169, arts. 6, 15 y 16; SU-123: afectación directa, no veto, consentimiento si peligra la subsistencia; SU-095: no consulta popular sobre el subsuelo; art. 37 inexequible.', trampa='Negar la consulta porque la certificación oficial no registra la comunidad, o fundar la improcedencia de la consulta popular en el art. 37 del Código de Minas.', fuentes=['L21', 'SU123', 'SU095', 'C273', 'CPECO', 'L2056']),
]

MAPA = T('Minas, energía y petróleos',
  T('!El Estado y el subsuelo', 'CP 332: Estado propietario', 'Ley 685, art. 14: solo concesión inscrita', 'Zonas excluidas y restringidas (arts. 34-36)', 'Caducidad (arts. 112 y 288)'),
  T('!Minería sin título', 'Alcalde suspende (art. 306)', 'Amparo: 48 h y 20 días', 'Decomiso sin constancia (art. 161)', 'Delito: art. 332 CP'),
  T('!Ambiente y formalización', 'Licencia ambiental global', 'Ley 2250: ruta de formalización', 'Ley 1930: no minería en páramos', 'Ley 1333: medidas y sanciones'),
  T('!Comunidades y territorio', 'Consulta previa (Convenio 169)', 'SU-123: no veto', 'SU-095: no consulta popular sobre el subsuelo', 'Regalías (Ley 2056)'))

CARDS = [
 C('¿Quién es el propietario del subsuelo y de los recursos no renovables?', 'El Estado, sin perjuicio de los derechos adquiridos y perfeccionados con leyes anteriores.', 'CP, art. 332'),
 C('¿Qué título da derecho a explorar y explotar minas del Estado?', 'El contrato de concesión minera inscrito en el Registro Minero Nacional.', 'Ley 685, art. 14'),
 C('¿Puede haber minería en un parque nacional natural si se sustrae el área?', 'No: la sustracción permite minería restringida en otras zonas excluibles, nunca en parques.', 'Ley 685, art. 34'),
 C('¿Qué pasa con el área de una concesión superpuesta con una zona excluida?', 'Se entiende retirada de pleno derecho, de inmediato y sin indemnización.', 'Ley 685, art. 36'),
 C('¿Quién declara la caducidad del contrato de concesión y con qué trámite?', 'La autoridad minera: resolución de trámite, hasta 30 días para subsanar o defenderse, decisión en 10 días.', 'Ley 685, arts. 112 y 288'),
 C('¿Qué debe hacer el alcalde ante una explotación sin título?', 'Suspenderla de oficio o por queja; si omite hacerlo, comete falta grave.', 'Ley 685, art. 306'),
 C('¿En qué términos se tramita el amparo administrativo?', 'Fecha de diligencia dentro de 48 horas; práctica dentro de los 20 días siguientes; términos perentorios.', 'Ley 685, arts. 309 y 314'),
 C('¿Cuál es la única defensa del perturbador en el amparo?', 'Presentar un título minero vigente e inscrito.', 'Ley 685, art. 309'),
 C('¿En cuánto prescribe la acción de amparo administrativo?', 'En seis meses desde los actos perturbatorios.', 'Ley 685, art. 316'),
 C('¿Qué artículo del Código Penal tipifica hoy la explotación ilícita de yacimiento minero?', 'El art. 332 (Ley 2111 de 2021); el art. 338 contiene las agravantes.', 'Ley 2111 de 2021'),
 C('¿Dónde no cabe la formalización minera de la Ley 2250?', 'Parques nacionales y regionales, reservas forestales protectoras, páramos y humedales Ramsar.', 'Ley 2250, art. 4, par. 3'),
 C('¿La consulta previa da derecho de veto?', 'No: sin acuerdo, la autoridad decide con razonabilidad y proporcionalidad; el consentimiento se exige si peligra la subsistencia.', 'SU-123 de 2018'),
 C('¿Puede un municipio decidir por consulta popular si se explota el subsuelo?', 'No, por los límites competenciales; rigen la coordinación y la concurrencia.', 'SU-095 de 2018'),
 C('¿Qué porcentaje de regalías va a asignaciones directas?', 'El 20 %, más un 5 % adicional para los municipios productores.', 'Ley 2056, art. 22'),
]

QS = [
 MQ('M39q01', 'Una sociedad tiene desde 2015 un contrato de concesión para oro inscrito en el Registro Minero, cuya área, según un informe de Parques Nacionales Naturales, se superpone en 300 hectáreas con un parque nacional natural del Putumayo. La sociedad ya abrió dos frentes de explotación dentro del parque. Pide a la autoridad minera que le reconozca su «derecho adquirido» o, en subsidio, una indemnización. El procurador judicial ambiental y agrario de Mocoa interviene.',
   'De acuerdo con los artículos 34, 36 y 112 de la Ley 685 de 2001, el procurador judicial debe sostener que',
  ('el área del parque está excluida de pleno derecho y se retira sin indemnización, y la explotación allí es causal de caducidad del contrato', 'Correcto. Art. 36: retiro inmediato sin indemnización; art. 112, lit. h): violar las zonas excluidas es causal de caducidad.'),
  [('la sociedad tiene un derecho adquirido a explotar el área del parque, porque su contrato fue inscrito antes de que se conociera la superposición', 'El título no confiere derecho sobre zonas excluidas: se entienden retiradas de pleno derecho.'),
   ('la explotación puede seguir si la autoridad ambiental sustrae el área, porque la sustracción permite la minería restringida en todas las zonas excluibles', 'La sustracción no procede en parques.'),
   ('el área del parque debe retirarse del contrato, pero la Nación debe indemnizar a la sociedad, porque el retiro afecta un título vigente', 'La ley excluye expresamente la indemnización.')],
  'Ley 685 de 2001, arts. 34, 36 y 112, lit. h)', lib='L685', d=3, b=5, f='mejor', r='Zona excluida: retiro de pleno derecho, sin indemnización, y causal de caducidad.'),

 MQ('M39q02', 'En Florencia, un concesionario de materiales de construcción tiene parte de su área dentro de una zona de reserva forestal. Antes de empezar, obtuvo de la autoridad ambiental un acto fundamentado que sustrajo el área requerida, y la autoridad minera le autorizó explotar solo por métodos específicos. Una veeduría le pide al procurador judicial ambiental y agrario que exija suspender todo, porque «en reservas no puede haber minería».',
   'De acuerdo con el artículo 34 de la Ley 685 de 2001, que regula las zonas excluibles de la minería, el procurador judicial debe responder que',
  ('la minería restringida puede autorizarse allí, porque hubo sustracción previa decretada por la autoridad ambiental y la zona no es un parque', 'Correcto. El inciso final del art. 34 admite minería restringida en zonas excluibles, salvo parques, previa sustracción.'),
  [('la minería está prohibida en toda zona de reserva forestal, porque la ley no permite ninguna excepción a la exclusión de esas áreas', 'Olvida la excepción con sustracción.'),
   ('la minería puede autorizarse allí, porque basta el título minero inscrito para explotar cualquier zona de reserva forestal sin más requisitos', 'Sin sustracción la minería en reservas está excluida.'),
   ('la minería puede autorizarse, porque la sustracción la decide la autoridad minera al otorgar la concesión en las zonas de reserva', 'La sustracción es un acto de la autoridad ambiental, no de la minera.')],
  'Ley 685 de 2001, art. 34', lib='L685', d=3, b=4, f='contrastado', r='Reserva forestal: minería restringida solo con sustracción previa; en parques, nunca.'),

 MQ('M39q03', 'En Melgar, un concesionario de arenas quiere abrir un frente de explotación junto a la casa, la huerta y el solar de una familia campesina que vive en el área de su título. La familia no ha dado su consentimiento y el perito advierte riesgo de deslizamiento sobre la vivienda. El concesionario sostiene que su título inscrito le da derecho a explotar toda el área.',
   'De acuerdo con el artículo 35 de la Ley 685 de 2001, el procurador judicial ambiental y agrario debe conceptuar que',
  ('no puede explotar ese sector, porque es zona de minería restringida que exige el consentimiento del dueño o poseedor y que no haya peligro', 'Correcto. El art. 35 condiciona la minería en áreas de construcciones rurales con sus huertas y solares.'),
  [('puede explotar ese sector, porque el título inscrito le da derecho a explotar toda el área contratada sin restricción alguna', 'Las zonas restringidas operan dentro del área del título.'),
   ('puede explotar ese sector si indemniza a la familia, porque la compensación económica que pague reemplaza el consentimiento del dueño o poseedor', 'La ley exige el consentimiento, no una indemnización que lo sustituya.'),
   ('no puede explotar en ninguna parte del título, porque la presencia de una familia campesina convierte toda el área en zona excluida', 'Exagera: la restricción recae sobre el sector de las construcciones, no sobre todo el título.')],
  'Ley 685 de 2001, art. 35', lib='L685', d=2, b=3, f='quepasa', r='Construcciones rurales: minería restringida; consentimiento y sin peligro.'),

 MQ('M39q04', 'El titular de una concesión de oro en Antioquia radicó ante un alcalde una solicitud de amparo administrativo el lunes 1 de febrero de 2027, con el certificado de Registro Minero, porque un grupo ocupó un socavón de su área. El alcalde fijó la diligencia para el 15 de marzo, alegando la carga de trabajo de la Secretaría de Gobierno, en la que delegó el trámite. El titular acude al procurador judicial ambiental y agrario de Medellín.',
   'De acuerdo con los artículos 309 y 314 de la Ley 685 de 2001, el procurador judicial debe advertir que',
  ('el alcalde debía fijar la diligencia en 48 horas y practicarla en 20 días; esos plazos son perentorios y su incumplimiento es falta grave', 'Correcto. Los términos del amparo son improrrogables y la delegación no exime de responsabilidad.'),
  [('los plazos del amparo son orientadores, porque el alcalde puede ajustar la fecha de la diligencia según la carga de trabajo de la administración', 'La ley los declara perentorios e improrrogables.'),
   ('el alcalde no responde por la demora, porque delegó el trámite en la Secretaría de Gobierno y la responsabilidad pasó al delegatario', 'El art. 314 dice expresamente que la delegación no exime.'),
   ('el procurador debe practicar él mismo la diligencia, porque ante la mora del alcalde el amparo pasa a conocimiento del Ministerio Público', 'Silla equivocada: el procurador requiere y compulsa; no practica el amparo.')],
  'Ley 685 de 2001, arts. 309 y 314', lib='L685', d=3, b=4, f='mejor', r='Amparo: 48 horas, 20 días; plazos perentorios; delegar no exime.'),

 MQ('M39q05', 'En la diligencia de amparo administrativo que se practica en Zipaquirá, el perturbador, que extrae carbón dentro del área de un título inscrito, presenta la escritura pública registrada de la finca y una declaración de veinte vecinos según la cual su familia explota allí desde hace treinta años. No tiene título minero. Pide que se suspenda el amparo hasta que un juez civil decida sobre la propiedad.',
   'De acuerdo con los artículos 5 y 309 de la Ley 685 de 2001, el procurador judicial ambiental y agrario debe sostener que',
  ('el amparo procede, porque la única defensa admisible es un título minero vigente e inscrito y la propiedad del suelo no da derecho al mineral', 'Correcto. Art. 309: única defensa, el título inscrito; art. 5: los minerales son del Estado aunque el suelo sea privado.'),
  [('el amparo debe negarse, porque el propietario inscrito del predio tiene derecho a aprovechar los minerales que se encuentran en el subsuelo de su finca', 'Confunde propiedad del suelo y del subsuelo.'),
   ('el amparo debe suspenderse hasta que decida el juez civil, porque existe una controversia sobre la propiedad del terreno donde está la mina', 'El amparo no depende de la controversia sobre el suelo.'),
   ('el amparo debe negarse, porque treinta años de explotación probados con testigos configuran un derecho adquirido frente al titular', 'La antigüedad no reemplaza el título; la formalización tiene su propia ruta legal.')],
  'Ley 685 de 2001, arts. 5 y 309', lib='L685', d=3, b=4, f='quepasa', r='En el amparo solo vale como defensa el título minero inscrito.'),

 MQ('M39q06', 'En una diligencia de amparo administrativo cerca de Valledupar, el presunto perturbador presenta un contrato de concesión vigente e inscrito en el Registro Minero. El perito designado por el alcalde concluye que las áreas de los dos títulos se superponen y que los trabajos del perturbador están en la franja superpuesta. El solicitante exige que de todas maneras se ordene el desalojo.',
   'De acuerdo con el artículo 311 de la Ley 685 de 2001, que regula la superposición de áreas en el amparo administrativo, el alcalde debe',
  ('suspender el desalojo y remitir el expediente a la autoridad minera nacional, porque hay títulos superpuestos y trabajos en la zona común', 'Correcto. El art. 311 ordena suspender el desalojo y remitir a la autoridad minera nacional para que resuelva.'),
  [('ordenar el desalojo, porque el título que se inscribió primero prevalece y el alcalde debe proteger siempre a quien solicitó el amparo', 'El alcalde no define la prelación entre títulos.'),
   ('negar el amparo y archivar, porque la presentación de cualquier título minero inscrito extingue la competencia sobre los dos títulos', 'El expediente se remite; no se archiva.'),
   ('decidir él mismo cuál de los dos títulos es válido, porque el amparo administrativo le da competencia para definir la situación de las áreas', 'Esa competencia es de la autoridad minera nacional.')],
  'Ley 685 de 2001, art. 311', lib='L685', d=3, b=4, f='contrastado', r='Superposición de títulos en el amparo: se suspende el desalojo y decide la autoridad minera.'),

 MQ('M39q07', 'La alcaldía de un municipio de Risaralda extrae material de una cantera para arreglar vías veredales, sin ningún título ni autorización, dentro del área de un contrato de concesión inscrito. El titular pide amparo al propio alcalde y solicita que se decomise la maquinaria municipal. El alcalde consulta al procurador judicial ambiental y agrario de Pereira.',
   'De acuerdo con el artículo 315 de la Ley 685 de 2001, que regula el amparo frente a actos de autoridad, el procurador judicial debe responder que',
  ('el amparo lo conoce solo la autoridad minera nacional y se limita a ordenar la cesación, sin decomiso, porque la perturbación proviene de una autoridad', 'Correcto. Art. 315: competencia exclusiva e indelegable de la autoridad minera nacional; solo cesación; sin decomiso.'),
  [('el alcalde debe tramitar el amparo y decomisar la maquinaria, porque el procedimiento de amparo se aplica por igual a los particulares y a las autoridades públicas', 'Ignora el régimen especial del art. 315.'),
   ('el titular solo puede acudir a la jurisdicción contenciosa, porque contra los actos de una autoridad no procede el amparo administrativo', 'El amparo sí procede, sin perjuicio de la vía contenciosa.'),
   ('el gobernador debe resolver el amparo en única instancia, porque cuando el perturbador es un municipio la competencia pasa al departamento', 'No existe esa regla; el gobernador solo resuelve apelaciones del amparo ordinario.')],
  'Ley 685 de 2001, art. 315', lib='L685', d=3, b=4, f='quien', r='Perturbación por una autoridad: autoridad minera nacional, solo cesación, sin decomiso.'),

 MQ('M39q08', 'La Personería informa al alcalde de un municipio del sur de Bolívar que cuatro retroexcavadoras extraen oro sin título en una quebrada, con fotos y coordenadas. El alcalde responde por escrito que «la minería es asunto de la Agencia Nacional de Minería» y no actúa. Dos meses después, la Personería acude al procurador judicial ambiental y agrario de Magangué.',
   'De acuerdo con el artículo 306 de la Ley 685 de 2001, que regula la suspensión de la explotación sin título, el procurador judicial debe',
  ('requerir al alcalde que suspenda la explotación y dar traslado disciplinario, porque debía suspenderla al recibir el aviso y omitirlo es falta grave', 'Correcto. El art. 306 asigna al alcalde suspender la explotación sin título; su omisión es falta grave.'),
  [('pedir a la Agencia Nacional de Minería que suspenda la explotación, porque el alcalde no tiene ninguna competencia sobre la minería que se hace sin título minero', 'El art. 306 da al alcalde esa competencia directa.'),
   ('archivar la queja, porque el alcalde solo puede suspender una explotación sin título cuando el titular de un área le pide amparo', 'La suspensión procede de oficio o por aviso de cualquier persona.'),
   ('ordenar él mismo la suspensión de la explotación, porque la Procuraduría reemplaza al alcalde cuando este omite su deber legal', 'Silla equivocada: el procurador requiere y compulsa.')],
  'Ley 685 de 2001, art. 306', lib='L685', d=3, b=5, f='mejor', r='Sin título: el alcalde suspende; si no lo hace, falta grave.'),

 MQ('M39q09', 'Un grupo de mineros tradicionales de oro de Santander de Quilichao radicó en área libre su solicitud de formalización, con prueba de más de diez años de actividad. Han pasado cincuenta días sin que la autoridad minera expida el acto que define su condición. El alcalde, enterado de que no tienen título, anuncia que suspenderá la explotación con base en el art. 306. Los mineros acuden al procurador judicial.',
   'De acuerdo con el artículo 4 de la Ley 2250 de 2022, que fija la ruta de legalización y formalización minera, el procurador judicial debe advertir que',
  ('la suspensión del art. 306 no procede, porque vencidos los 45 días desde la radicación esa medida no se aplica a quien pidió la formalización', 'Correcto. Vencidos los 45 días o en firme el acto, no proceden contra los interesados las medidas de los arts. 161 y 306.'),
  [('la suspensión procede, porque mientras no tengan un contrato de concesión inscrito el alcalde debe suspender cualquier explotación minera', 'Ignora la protección especial de la Ley 2250.'),
   ('la suspensión no procede, porque la sola radicación de la solicitud equivale a un título minero inscrito en el Registro Minero Nacional', 'La solicitud no es título; la protección viene del art. 4 y tiene condiciones.'),
   ('la suspensión procede, porque la protección de la Ley 2250 solo comienza cuando la autoridad aprueba el programa de trabajos y obras diferencial', 'La protección empieza a los 45 días o con el acto en firme.')],
  'Ley 2250 de 2022, art. 4; Ley 685 de 2001, art. 306', lib='L2250', d=3, b=4, f='quepasa', r='Formalización: a los 45 días no proceden los arts. 161 y 306.'),

 MQ('M39q10', 'En el río Nechí, cerca de Caucasia, la Fuerza Pública encuentra tres dragas que extraen oro sin título ni licencia dentro del territorio colectivo de un consejo comunitario. Un informe técnico documenta sedimentación grave y pérdida del cauce. El procurador judicial ambiental y agrario prepara el escrito con el que pone los hechos en conocimiento de la Fiscalía.',
   'De acuerdo con los artículos 332 y 338 del Código Penal, en la redacción de la Ley 2111 de 2021, la calificación jurídica correcta es',
  ('explotación ilícita de yacimiento minero, agravada porque ocurrió en territorio de una comunidad étnica, con medios capaces de causar grave daño', 'Correcto. Art. 332 (tipo) más art. 338, lit. a) (territorio étnico).'),
  [('explotación ilícita de yacimiento minero del art. 338, porque ese es el artículo del Código Penal que tipifica hoy la minería sin título ni licencia', 'Numeración anterior a 2021: hoy el art. 338 contiene las agravantes.'),
   ('ecocidio, porque toda explotación ilícita con dragas en un río produce la destrucción generalizada y sistémica de los ecosistemas', 'El ecocidio exige daño masivo y generalizado, que aquí no se acredita; el tipo propio es el art. 332.'),
   ('ninguna conducta penal, porque la minería sin título es solo una infracción administrativa que se sanciona con la suspensión del alcalde', 'La ley penal sí la tipifica (art. 332; Ley 685, art. 159).')],
  'Código Penal, arts. 332 y 338, lit. a) (Ley 2111 de 2021); Ley 685 de 2001, art. 159', lib='L2111', d=3, b=4, f='comprension', r='Explotación ilícita: art. 332; agravantes: art. 338.'),

 MQ('M39q11', 'En el río Atrato, cerca de Quibdó, la Policía encuentra a una mujer que lava arenas con una batea de madera, sin herramientas mecánicas, para obtener unos gramos de oro. No tiene título ni inscripción alguna. Un funcionario propone denunciarla por explotación ilícita de yacimiento minero. El informe técnico no registra afectación ambiental medible.',
   'De acuerdo con el artículo 332 del Código Penal, modificado por la Ley 2111 de 2021, el procurador judicial ambiental y agrario debe advertir que',
  ('la conducta no se ajusta al tipo penal, porque este exige explotar por medios capaces de causar graves daños al ambiente o a los recursos naturales', 'Correcto. El art. 332 exige medios capaces de causar graves daños; la batea manual sin afectación medible no los reúne.'),
  [('la conducta es delito, porque basta extraer cualquier cantidad de mineral sin título minero para configurar la explotación ilícita prevista en el Código Penal', 'Omite el elemento de los medios capaces de causar graves daños.'),
   ('la conducta es delito agravado, porque toda extracción en el río Atrato se considera cometida en un área del sistema de parques nacionales', 'Inventa un hecho: el río no es, por eso, un parque nacional.'),
   ('la conducta no es delito, porque la Sentencia T-622 de 2016 autorizó cualquier minería artesanal en el río Atrato sin necesidad de requisitos', 'La sentencia no autorizó minería sin requisitos.')],
  'Código Penal, art. 332 (Ley 2111 de 2021)', lib='L2111', d=3, b=4, f='comprension', r='Art. 332: exige medios capaces de causar graves daños.'),

 MQ('M39q12', 'Una sociedad de Funza tiene contrato de concesión inscrito y programa de trabajos aprobado por la autoridad minera para explotar arcillas, pero su solicitud de licencia ambiental sigue en evaluación ante la CAR. Aun así, inició la explotación «porque ya tiene título». Los vecinos se quejan del polvo ante el procurador judicial ambiental y agrario.',
   'De acuerdo con los artículos 204 y 205 de la Ley 685 de 2001 y con el artículo 36 de la Ley 1333 de 2009, el procurador judicial debe pedir a la CAR que',
  ('suspenda la explotación como medida preventiva, porque sin licencia ambiental no pueden iniciarse los trabajos aunque exista título minero', 'Correcto. El título no reemplaza la licencia; la explotación sin licencia da lugar a la suspensión (art. 36 Ley 1333).'),
  [('se abstenga de intervenir, porque el título minero inscrito y el programa de trabajos aprobado habilitan la explotación mientras se decide la licencia', 'Sin licencia no se explota.'),
   ('declare la caducidad del contrato de concesión, porque explotar sin licencia es causal de caducidad que debe decidir la autoridad ambiental', 'La caducidad del contrato la declara la autoridad minera, no la CAR.'),
   ('otorgue la licencia de inmediato, porque cuando la autoridad minera aprueba el programa de trabajos la licencia ambiental es un trámite reglado', 'La licencia exige evaluación del estudio de impacto ambiental.')],
  'Ley 685 de 2001, arts. 204 y 205; Ley 1333 de 2009, art. 36', lib='L685', d=3, b=4, f='mejor', r='Título sin licencia: no se explota; la CAR suspende.'),

 MQ('M39q13', 'La autoridad minera inició la caducidad de un contrato de concesión por no pago de regalías. La resolución de trámite, que concedió el plazo máximo legal para subsanar o defenderse, se notificó al concesionario el lunes 5 de abril de 2027. La procuradora judicial ambiental y agrario de Bogotá controla los términos para el concepto.',
   'De acuerdo con el artículo 288 de la Ley 685 de 2001, con el artículo 62 de la Ley 4 de 1913 y con los festivos de 2027, el plazo para subsanar y la decisión vencen, respectivamente, el',
  ('martes 18 de mayo y el miércoles 2 de junio de 2027, porque se cuentan treinta y luego diez días hábiles sin festivos', 'Correcto. 30 días hábiles desde el 6 de abril, sin el festivo del 10 de mayo, vencen el 18 de mayo; 10 hábiles más, sin el festivo del 31 de mayo, vencen el 2 de junio.'),
  [('miércoles 5 de mayo y el sábado 15 de mayo de 2027, porque los plazos del Código de Minas se cuentan en días calendario', 'Los plazos de días de la ley son hábiles.'),
   ('lunes 17 de mayo y el lunes 31 de mayo de 2027, porque el término empieza a correr el mismo día en que se notifica la resolución', 'Empieza el día siguiente; además el 31 de mayo es festivo.'),
   ('martes 18 de mayo y el viernes 18 de junio de 2027, porque la autoridad minera tiene un mes para decidir después del plazo', 'La ley da diez días para decidir, no un mes.')],
  'Ley 685 de 2001, art. 288; Ley 4 de 1913, art. 62', lib='L685', d=3, b=3, f='calculo', r='Caducidad minera: 30 días para subsanar; decisión en 10.'),

 MQ('M39q14', 'Una investigación de la autoridad minera muestra que el titular de una concesión de esmeraldas cerca de Sogamoso ha declarado como propia de su mina, para venderla y liquidar regalías, una producción que en realidad proviene de socavones ilegales vecinos. El titular sostiene que, como pagó las regalías de todo lo declarado, no hay causal alguna en su contra.',
   'De acuerdo con los artículos 112 y 288 de la Ley 685 de 2001 y con el artículo 160 de esa ley, el procurador judicial ambiental y agrario debe pedir que',
  ('se inicie la caducidad por dar falsa procedencia a minerales y se informe a la Fiscalía el aprovechamiento ilícito, aunque haya pagado regalías', 'Correcto. La falsa procedencia es causal de caducidad (lit. j) y el aprovechamiento de minerales sin título es conducta ilícita (art. 160).'),
  [('se archive la actuación, porque el pago completo de las regalías sobre lo declarado sanea cualquier irregularidad sobre el origen del mineral vendido', 'El pago no sanea el origen ilícito.'),
   ('se imponga solo una multa, porque la falsa procedencia de minerales es una falta leve que no está prevista entre las causales de caducidad', 'Sí está prevista como causal de caducidad.'),
   ('se declare la caducidad de inmediato, porque cuando hay prueba de la causal la autoridad puede omitir la resolución de trámite y la defensa', 'El art. 288 exige el trámite y el plazo de defensa.')],
  'Ley 685 de 2001, arts. 112, lit. j), 160 y 288', lib='L685', d=3, b=4, f='mejor', r='Falsa procedencia de minerales: causal de caducidad con trámite.'),
]

QS += [
 MQ('M39q15', 'En marzo de 2026, un grupo entró al área de un título minero de oro cerca de Aguachica, extrajo material durante dos semanas y se retiró. El titular no hizo nada hasta diciembre de 2026, cuando pidió amparo administrativo al alcalde para que se decomisaran los equipos y se le entregaran los minerales extraídos. El alcalde consulta al procurador judicial ambiental y agrario.',
   'De acuerdo con el artículo 316 de la Ley 685 de 2001 y con las normas penales sobre minería ilícita, el procurador judicial debe responder que',
  ('el amparo prescribió a los seis meses de los hechos perturbatorios, sin perjuicio de que se pongan en conocimiento de la Fiscalía', 'Correcto. Art. 316: la acción de amparo prescribe en seis meses desde los actos perturbatorios; la vía penal es independiente.'),
  [('el amparo procede, porque mientras el título esté vigente el titular puede pedirlo en cualquier tiempo, sin importar la fecha de los hechos', 'La ley fija un término de prescripción de seis meses.'),
   ('el amparo procede, porque la acción prescribe a los tres años, que es el término general de caducidad de las actuaciones administrativas', 'Aplica el término general donde rige el especial.'),
   ('el amparo prescribió y por eso los hechos quedaron sin consecuencia alguna, porque la prescripción extingue también la acción penal', 'La prescripción del amparo no afecta la acción penal.')],
  'Ley 685 de 2001, art. 316; Código Penal, art. 332', lib='L685', d=3, b=4, f='cuando', r='Amparo: prescribe en seis meses desde los hechos.'),

 MQ('M39q16', 'Para ampliar una mina de carbón cerca de Riohacha, la empresa obtuvo una certificación del Ministerio del Interior según la cual no hay comunidades étnicas en el área. Un informe antropológico y testimonios muestran que una comunidad wayuu sin resguardo constituido pastorea allí desde siempre, tiene un cementerio ancestral en el área y se abastece de un jagüey que el proyecto secaría. La ANLA propone continuar sin consulta.',
   'De acuerdo con los artículos 6 y 15 del Convenio 169 de la OIT y con la Sentencia SU-123 de 2018, el procurador judicial ambiental y agrario debe pedir que',
  ('se verifique la afectación directa y se haga la consulta, porque el derecho depende de esa afectación y la falta de reconocimiento oficial no basta para negarla', 'Correcto. El criterio es la afectación directa; la propiedad colectiva se funda en la posesión ancestral, no en el reconocimiento oficial.'),
  [('se continúe sin consulta, porque la certificación del Ministerio del Interior es prueba definitiva e incontrovertible de que no hay comunidades étnicas en el área', 'La certificación no prevalece sobre la prueba de presencia y afectación directa.'),
   ('se continúe sin consulta, porque solo deben consultarse las comunidades que tengan un resguardo constituido mediante un acto administrativo', 'La falta de reconocimiento formal no basta para negar la consulta.'),
   ('se suspenda el proyecto de forma definitiva, porque la presencia de una comunidad étnica en el área impide toda explotación de recursos del subsuelo', 'La consulta no es veto ni prohíbe por sí la explotación.')],
  'Ley 21 de 1991 (Convenio 169), arts. 6 y 15; Sentencia SU-123 de 2018', lib='SU123', d=3, b=5, f='mejor', r='Consulta: manda la afectación directa, no el certificado ni el resguardo.'),

 MQ('M39q17', 'En zona rural de Buenaventura, la consulta previa con un consejo comunitario sobre un gasoducto se adelantó de buena fe durante ocho meses, con información completa y propuestas de ajuste del trazado. No hubo acuerdo. El impacto identificado es moderado y no amenaza la subsistencia de la comunidad. El consejo sostiene ante el procurador judicial ambiental y agrario que sin su aprobación el proyecto no puede seguir.',
   'De acuerdo con el artículo 6 del Convenio 169 de la OIT y con la Sentencia SU-123 de 2018, el procurador judicial debe sostener que',
  ('la autoridad puede decidir de forma motivada, razonable y proporcionada, porque la consulta no da veto y la afectación no amenaza la subsistencia', 'Correcto. Sin acuerdo, la autoridad decide con razonabilidad y proporcionalidad; el consentimiento se exige cuando peligra la subsistencia.'),
  [('el proyecto no puede seguir, porque la consulta previa otorga a la comunidad un derecho de veto sobre cualquier medida administrativa que la afecte', 'La consulta no es veto.'),
   ('el proyecto podía seguir sin consulta, porque el Convenio 169 solo protege a los pueblos indígenas y no a las comunidades negras', 'El Convenio cubre también a los pueblos tribales.'),
   ('el proyecto debe repetir la consulta indefinidamente, porque la autoridad solo puede decidir cuando la comunidad acepta la propuesta final', 'Eso equivale a un veto por otra vía.')],
  'Ley 21 de 1991 (Convenio 169), art. 6; Sentencia SU-123 de 2018', lib='SU123', d=3, b=4, f='quepasa', r='Sin acuerdo, la autoridad decide motivadamente: la consulta no es veto.'),

 MQ('M39q18', 'Un proyecto minero en la Sierra Nevada, cerca de Santa Marta, exige trasladar a una comunidad indígena de las tierras donde vive para abrir el tajo. La consulta terminó sin acuerdo y la comunidad rechaza expresamente el traslado. La empresa sostiene que, como en otros casos, la autoridad puede decidir sin acuerdo de forma razonable y proporcionada.',
   'De acuerdo con el artículo 16 del Convenio 169 de la OIT y con la Sentencia SU-123 de 2018, el procurador judicial ambiental y agrario debe sostener que',
  ('aquí no basta la consulta sin acuerdo, porque el traslado de la comunidad exige como regla su consentimiento libre y con pleno conocimiento de causa', 'Correcto. El art. 16 exige el consentimiento para el traslado; la SU-123 lo exige cuando peligra la subsistencia.'),
  [('la autoridad puede decidir sin acuerdo, porque la consulta nunca da derecho de veto, cualquiera que sea la intensidad de la afectación', 'Regla general que cede cuando hay traslado o amenaza a la subsistencia.'),
   ('el traslado procede si la empresa paga una indemnización, porque la compensación económica que pague reemplaza el consentimiento de la comunidad', 'El Convenio no permite sustituir el consentimiento por dinero.'),
   ('el traslado procede sin consulta, porque la propiedad estatal del subsuelo prevalece sobre los derechos territoriales de las comunidades', 'El art. 15 del Convenio exige consultar justamente cuando el Estado es dueño del subsuelo.')],
  'Ley 21 de 1991 (Convenio 169), arts. 15 y 16; Sentencia SU-123 de 2018', lib='L21', d=3, b=4, f='contrastado', r='Traslado de la comunidad: se exige su consentimiento.'),

 MQ('M39q19', 'El alcalde de un municipio de Arauca, con aval del concejo, envió al Tribunal Administrativo, para el control previo, una consulta popular con esta pregunta: «¿Está usted de acuerdo con que se prohíba la exploración y explotación de hidrocarburos en el municipio?». El procurador judicial ante el Tribunal debe rendir concepto. Un concejal invoca el art. 37 del Código de Minas para sostener que la consulta es improcedente.',
   'De acuerdo con la Sentencia SU-095 de 2018 y con la Sentencia C-273 de 2016, el concepto debe sostener que la consulta',
  ('no puede decidir sobre la explotación del subsuelo, por los límites competenciales de las entidades territoriales frente a un recurso del Estado', 'Correcto. Regla de la SU-095: el municipio no puede someter a consulta popular la explotación del subsuelo; rigen la coordinación y la concurrencia.'),
  [('es improcedente, porque el art. 37 del Código de Minas prohíbe a las autoridades municipales excluir zonas de la exploración y explotación', 'Conclusión correcta, razón falsa: el art. 37 fue declarado inexequible en la C-273 de 2016.'),
   ('procede, porque la autonomía territorial permite a los municipios prohibir por consulta popular cualquier actividad que se desarrolle en su territorio', 'Desconoce la propiedad estatal del subsuelo y los límites competenciales.'),
   ('procede, porque la decisión de explotar hidrocarburos depende exclusivamente del uso del suelo, que es competencia de los concejos municipales', 'Reduce el problema al uso del suelo; el subsuelo es del Estado.')],
  'Sentencias SU-095 de 2018 y C-273 de 2016; CP, art. 332', lib='SU095', d=3, b=5, f='contrastado', r='Consulta popular: no decide el subsuelo; el art. 37 ya no existe.'),

 MQ('M39q20', 'Barrancabermeja es municipio productor de hidrocarburos y tiene puerto fluvial sobre el río Magdalena. El concejo pregunta al procurador judicial qué parte de los ingresos del Sistema General de Regalías corresponde a las asignaciones directas de las entidades productoras y portuarias, porque piensa que la ley les da la mitad.',
   'De acuerdo con el artículo 361 de la Constitución y con el artículo 22 de la Ley 2056 de 2020, a las asignaciones directas corresponde',
  ('el 20 % de los ingresos, más un 5 % adicional para los municipios productores, porque así lo distribuye la ley del Sistema General de Regalías', 'Correcto. Art. 22: 20 % de asignaciones directas y 5 % adicional para municipios productores.'),
  [('el 50 % de los ingresos, porque la Constitución reserva la mitad de las regalías a las entidades territoriales donde se explotan los recursos naturales', 'Cifra inventada.'),
   ('el 34 % de los ingresos, porque ese porcentaje de las regalías se reparte directamente entre los municipios productores y los portuarios', 'El 34 % es la asignación para la inversión regional.'),
   ('el 10 % de los ingresos, porque las asignaciones directas comparten con la ciencia y la tecnología la misma bolsa de la distribución', 'El 10 % es para ciencia, tecnología e innovación.')],
  'CP, art. 361; Ley 2056 de 2020, art. 22', lib='L2056', d=2, b=3, f='calculo', r='Asignaciones directas: 20 % + 5 % para municipios productores.'),

 MQ('M39q21', 'En una vereda de Tunja, el propietario de una finca descubrió un manto de carbón y se opone a la concesión que la autoridad minera otorgó a un tercero sobre esa área. Presenta su escritura de 1980, que le vendió el predio «con todo lo que contenga el suelo y el subsuelo», y afirma que el carbón es suyo. No tiene reconocimiento de propiedad privada de minas.',
   'De acuerdo con el artículo 332 de la Constitución y con el artículo 5 de la Ley 685 de 2001, el procurador judicial ambiental y agrario debe sostener que',
  ('el carbón es del Estado, porque la escritura del predio no es un título de propiedad privada de minas perfeccionado conforme a las leyes anteriores', 'Correcto. Los minerales son del Estado aunque el suelo sea privado; solo se salvan los títulos de propiedad privada de minas perfeccionados.'),
  [('el carbón es del propietario, porque la escritura le transfirió de forma expresa todo lo que contiene el subsuelo del predio que compró en 1980', 'Una cláusula de compraventa entre particulares no crea propiedad privada del subsuelo.'),
   ('el carbón es del propietario, porque toda escritura registrada antes de la Constitución de 1991 constituye un derecho adquirido sobre el subsuelo', 'El derecho adquirido exige un título de propiedad de minas perfeccionado, no una escritura del suelo.'),
   ('el carbón es del municipio, porque los recursos del subsuelo pertenecen a la entidad territorial en cuya jurisdicción se encuentran', 'Son del Estado; las entidades territoriales reciben regalías.')],
  'CP, art. 332; Ley 685 de 2001, art. 5', lib='CPECO', d=3, b=4, f='quien', r='Suelo privado, subsuelo del Estado, salvo propiedad de minas perfeccionada.'),

 MQ('M39q22', 'Una sociedad del Cauca acredita, con actos oficiales, el reconocimiento de propiedad privada de una mina perfeccionado conforme a las leyes vigentes antes del Código de Minas de 2001, y lo mantiene vigente. Un funcionario propone tratar esa mina como cualquier área libre y ofrecerla en concesión a un tercero. La sociedad acude al procurador judicial de Popayán.',
   'De acuerdo con el artículo 332 de la Constitución y con el artículo 5 de la Ley 685 de 2001, el procurador judicial debe sostener que',
  ('la situación de la sociedad debe respetarse, porque se salvaguardan los derechos adquiridos y perfeccionados con arreglo a las leyes preexistentes', 'Correcto. La propiedad estatal del subsuelo se entiende sin perjuicio de esos derechos.'),
  [('la mina puede ofrecerse en concesión, porque desde la Constitución de 1991 todos los recursos del subsuelo son del Estado sin excepción alguna', 'Olvida la salvedad expresa del art. 332.'),
   ('la mina puede ofrecerse en concesión, porque el Código de Minas de 2001 extinguió sin compensación alguna los reconocimientos de propiedad privada de minas', 'El art. 5 deja a salvo esas situaciones jurídicas.'),
   ('la situación debe respetarse solo si la sociedad paga regalías dobles, porque así compensa al Estado por no someterse a la concesión', 'Requisito inventado.')],
  'CP, art. 332; Ley 685 de 2001, art. 5', lib='CPECO', d=3, b=3, f='contrastado', r='Derechos adquiridos y perfeccionados sobre minas: se respetan.'),

 MQ('M39q23', 'Una sociedad con título y licencia ambiental explota oro en un área que, tras la delimitación oficial, quedó dentro de un páramo de Norte de Santander. Propone seguir operando a cambio de una compensación ambiental generosa y pide al procurador judicial ambiental y agrario de Cúcuta que respalde esa propuesta ante la autoridad ambiental. No se trata de pequeños mineros tradicionales.',
   'De acuerdo con el artículo 5 de la Ley 1930 de 2018, sobre la gestión integral de los páramos, el procurador judicial debe sostener que',
  ('la explotación minera está prohibida en el páramo y la autoridad ambiental debe aplicar las medidas de la Ley 1333 a la actividad prohibida', 'Correcto. La ley prohíbe la minería en páramos; las reconversiones son para pequeños mineros tradicionales.'),
  [('la explotación puede continuar con la compensación propuesta, porque la prohibición de minería en páramos admite excepciones compensadas', 'La ley no prevé esa excepción.'),
   ('la explotación puede continuar, porque los programas de reconversión de la ley amparan a toda empresa con título y licencia previos', 'Esos programas son para pequeños mineros tradicionales.'),
   ('la explotación puede continuar hasta que la sociedad obtenga una sustracción del páramo, como ocurre en las zonas de reserva forestal', 'Los páramos no admiten esa sustracción para minería.')],
  'Ley 1930 de 2018, art. 5', lib='L1930', d=3, b=4, f='mejor', r='Páramo: no hay minería ni hidrocarburos.'),

 MQ('M39q24', 'Un grupo de mineros tradicionales de oro con más de diez años de actividad radicó su solicitud de formalización. La autoridad minera descubrió que el área solicitada está íntegramente dentro de una reserva forestal protectora, en el Tolima. Los mineros piden al procurador judicial ambiental y agrario de Ibagué que respalde la formalización, porque cumplen todos los demás requisitos.',
   'De acuerdo con el artículo 4 de la Ley 2250 de 2022, sobre la ruta de legalización y formalización minera, el procurador judicial debe sostener que',
  ('la formalización no puede autorizar minería en esa área, porque la ley excluye expresamente las reservas forestales protectoras', 'Correcto. El par. 3 del art. 4 excluye parques, reservas forestales protectoras, páramos y humedales Ramsar.'),
  [('la formalización procede, porque basta acreditar diez años de minería tradicional para formalizar en cualquier área del territorio nacional', 'Olvida las áreas excluidas.'),
   ('la formalización procede si la autoridad ambiental sustrae el área, porque la sustracción permite formalizar en cualquier zona de reserva forestal', 'La ley excluye las protectoras sin prever esa salida.'),
   ('la formalización procede, porque la Ley 2250 solo excluye de la ruta de formalización los parques nacionales naturales y los páramos', 'Enumeración incompleta: también las reservas protectoras, los parques regionales y los humedales Ramsar.')],
  'Ley 2250 de 2022, art. 4, par. 3', lib='L2250', d=3, b=4, f='quepasa', r='Formalización: nunca en parques, reservas protectoras, páramos ni humedales Ramsar.'),

 MQ('M39q25', 'Un grupo con subcontrato de formalización inscrito dentro de un título minero de Córdoba pidió su licencia ambiental temporal, que la CVS aún no ha decidido. Mientras tanto, llevó dos retroexcavadoras y empezó a explotar. El titular del contrato dice que el subcontrato basta. La comunidad se queja ante el procurador judicial ambiental y agrario de Montería.',
   'De acuerdo con los artículos 27 y 29 de la Ley 2250 de 2022, el procurador judicial debe pedir a la CVS que',
  ('aplique las medidas de la Ley 1333, porque sin licencia ambiental temporal aprobada no se puede minar ni usar equipos mecanizados', 'Correcto. Art. 27: equipos mecanizados solo con licencia temporal aprobada; art. 29: sin ella se aplica la Ley 1333.'),
  [('se abstenga de actuar, porque el subcontrato de formalización inscrito autoriza la explotación con cualquier equipo mientras se decide la licencia', 'El subcontrato no reemplaza la licencia ambiental temporal.'),
   ('dé por aprobada la licencia, porque vencidos los cuatro meses de trámite opera el silencio positivo a favor de quien la solicitó', 'La ley no prevé silencio positivo.'),
   ('pida al alcalde el amparo administrativo, porque la explotación mecanizada en el área de un título se controla con esa figura', 'El amparo lo pide el titular contra terceros perturbadores; aquí se trata de una infracción ambiental.')],
  'Ley 2250 de 2022, arts. 27 y 29', lib='L2250', d=3, b=4, f='mejor', r='Formalización: sin licencia temporal, no hay explotación mecanizada.'),

 MQ('M39q26', 'Un oleoducto de un campo de producción licenciado por la ANLA se rompió en zona rural de Yopal y vertió crudo a un caño. Corporinoquia llegó primero, impuso la suspensión preventiva del bombeo y ahora proyecta abrir el sancionatorio e imponer la multa ella misma, porque el daño ocurrió en su jurisdicción. El procurador judicial ambiental y agrario revisa el caso.',
   'De acuerdo con el parágrafo 1 del artículo 2 de la Ley 1333 de 2009 y con el artículo 8 del Decreto 2041 de 2014, el procurador judicial debe conceptuar que',
  ('la corporación debía trasladar lo actuado a la ANLA, que sanciona porque otorgó la licencia del proyecto, aunque la medida preventiva fue válida', 'Correcto. Sanciona la autoridad que otorgó el instrumento; la CAR puede actuar a prevención y debe trasladar.'),
  [('la corporación debe sancionar, porque la competencia sancionatoria es siempre de la autoridad ambiental con jurisdicción en el sitio del daño', 'Esa regla es subsidiaria: aplica cuando la actividad no tiene instrumento.'),
   ('la medida preventiva es nula, porque Corporinoquia no podía actuar en un proyecto licenciado por la ANLA ni siquiera de manera preventiva', 'La facultad a prevención le permite imponer la medida.'),
   ('el Ministerio de Minas y Energía debe sancionar, porque la responsabilidad ambiental de los oleoductos es competencia del sector de hidrocarburos', 'El sector minero energético no es autoridad ambiental.')],
  'Ley 1333 de 2009, art. 2, par. 1; Decreto 2041 de 2014, art. 8, num. 1', lib='L1333', d=3, b=4, f='quien', r='Proyecto de la ANLA: la CAR previene, la ANLA sanciona.'),

 MQ('M39q27', 'En un retén cerca de Garzón, la Policía detiene un vehículo que transporta dos kilos de oro en bruto sin factura ni constancia de la mina de donde proviene. El conductor dice que lo compró a mineros de la zona. La Policía lo deja a disposición del alcalde, quien responde que no tiene competencia y propone devolver el oro. El procurador judicial ambiental y agrario interviene.',
   'De acuerdo con los artículos 160 y 161 de la Ley 685 de 2001, el procurador judicial debe advertir que',
  ('el alcalde debe hacer el decomiso provisional del oro, porque se transportaba sin constancia de su origen, y ponerlo a disposición penal si es ilícito', 'Correcto. El art. 161 asigna al alcalde el decomiso provisional; probado el origen ilícito, va a la autoridad penal.'),
  [('el alcalde debe devolver el oro, porque solo la autoridad minera nacional puede retener los minerales que se transportan o comercian dentro del país', 'El art. 161 da la competencia al alcalde.'),
   ('el alcalde debe devolver el oro, porque haberlo comprado a terceros de buena fe excluye cualquier aprovechamiento ilícito del conductor', 'La compra de mineral sin título es la conducta del art. 160.'),
   ('el alcalde debe rematar el oro de inmediato, porque los minerales sin constancia de origen pasan a ser del municipio donde se hallan', 'El decomiso es provisional y no hay remate inmediato a favor del municipio.')],
  'Ley 685 de 2001, arts. 160 y 161', lib='L685', d=3, b=4, f='quien', r='Mineral sin constancia de origen: decomiso provisional del alcalde.'),

 MQ('M39q28', 'Tras un sancionatorio con todas las garantías, Corpourabá impuso como sanción la revocatoria de la licencia ambiental de una mina de materiales de construcción de Turbo. En la misma resolución, declaró «terminado y caducado» el contrato de concesión minera y ordenó su cancelación en el Registro Minero. El concesionario acude al procurador judicial ambiental y agrario.',
   'De acuerdo con los artículos 112 y 288 de la Ley 685 de 2001 y con el artículo 40 de la Ley 1333 de 2009, el procurador judicial debe conceptuar que',
  ('la revocatoria es válida, pero la caducidad del contrato la declara la autoridad minera, por esa causal y con el trámite del Código de Minas', 'Correcto. La revocatoria de las autorizaciones ambientales es causal de caducidad (lit. g), que declara la autoridad minera con el art. 288.'),
  [('todo lo resuelto es válido, porque la autoridad que revoca la licencia ambiental extingue con ella el contrato de concesión minera que la soporta', 'La CAR no tiene competencia sobre el contrato minero.'),
   ('la revocatoria es nula, porque una corporación no puede revocar la licencia de un proyecto que cuenta con contrato de concesión inscrito', 'La revocatoria de la licencia es una sanción ambiental prevista en la Ley 1333.'),
   ('la revocatoria es válida y el contrato terminó de pleno derecho, porque la ley no exige ningún trámite cuando la licencia desaparece', 'La caducidad exige el trámite del art. 288.')],
  'Ley 685 de 2001, arts. 112, lit. g), y 288; Ley 1333 de 2009, art. 40', lib='L685', d=3, b=5, f='quien', r='La CAR revoca la licencia; la autoridad minera declara la caducidad.'),
]

PACK = MOD('M39', '39', 'Minas, energía y petróleos',
  'Propiedad estatal del subsuelo, Código de Minas (zonas excluidas, caducidad, amparo administrativo), minería ilícita, formalización, páramos, consulta previa, consultas populares y regalías',
  '#EFE8DA', 'inferido', [1, 3, 11],
  'Funciones 1, 3 y 11: intervenir como agente del Ministerio Público en asuntos minero energéticos y ambientales y hacer seguimiento a las autoridades que imponen y ejecutan medidas y sanciones', 3,
  LECC, MAPA, QS, CARDS)

EX = {
'M39q01': '''**La regla.** Los parques nacionales naturales son zonas excluidas de la minería (Ley 685, art. 34). En los contratos de concesión esas zonas **se entienden excluidas de pleno derecho** y, si de hecho se superponen, **se retiran de inmediato del área contratada sin pago de indemnización** (art. 36). Violar las normas sobre zonas excluidas es **causal de caducidad** (art. 112, lit. h).

**Interpretación.** El título minero no da un derecho adquirido sobre lo que la ley excluye: la exclusión opera aunque no se mencione en el contrato. La sustracción que permite el inciso final del art. 34 no se aplica a los parques.

**En este caso.** La sociedad explota dentro del parque. El procurador debe sostener que el área se retira sin indemnización y pedir que se inicie la caducidad.

**Las trampas.** Invocar el derecho adquirido es usar el art. 332 de la Constitución fuera de su alcance. La sustracción no procede en parques. Y la ley niega expresamente la indemnización.''',
'M39q02': '''**La regla.** El art. 34 de la Ley 685 excluye de la minería, entre otras, las zonas de reserva forestal. Pero su último inciso permite que la autoridad minera autorice actividades mineras **en forma restringida o solo por determinados métodos**, previa **sustracción** del área decretada mediante acto fundamentado de la **autoridad ambiental**, **con excepción de los parques**.

**Interpretación.** La exclusión de las reservas no es absoluta: la sustracción ambiental es el filtro. Los parques sí son intangibles para la minería.

**En este caso.** El concesionario obtuvo la sustracción y la autoridad minera limitó los métodos: la minería restringida es lícita. Contrasta con el caso del parque nacional, donde la sustracción no cabe.

**Las trampas.** Decir que en reservas nunca hay minería olvida la excepción. Decir que basta el título olvida la sustracción. Y la sustracción no la decreta la autoridad minera, sino la ambiental.''',
'M39q03': '''**La regla.** Son zonas de **minería restringida**, entre otras, las áreas ocupadas por construcciones rurales, con sus huertas, jardines y solares anexos: allí se puede explotar **siempre que se cuente con el consentimiento del dueño o poseedor y no haya peligro** para la salud e integridad de sus moradores (Ley 685, art. 35).

**Interpretación.** La zona restringida opera dentro del área del título: el título no habilita a explotar sin cumplir las condiciones de la restricción.

**En este caso.** No hay consentimiento y el perito advierte riesgo de deslizamiento. El concesionario no puede explotar ese sector.

**Las trampas.** El título no autoriza explotar toda el área sin restricción. La indemnización no sustituye el consentimiento. Y la restricción no convierte todo el título en zona excluida.''',
'M39q04': '''**La regla.** Recibida la solicitud de amparo, el alcalde **fija dentro de las 48 horas siguientes** fecha y hora para la diligencia, que se practica **dentro de los 20 días siguientes** (Ley 685, art. 309). Esos plazos son **perentorios e improrrogables**; su incumplimiento es **falta disciplinaria grave**, y la **delegación no exime** de responsabilidad (art. 314).

**Interpretación.** El amparo es un mecanismo policivo de reacción rápida: los plazos protegen el título frente a la perturbación. La función del procurador es exigir su cumplimiento y valorar la responsabilidad disciplinaria.

**En este caso.** Solicitud del 1 de febrero; diligencia fijada para el 15 de marzo. El alcalde desconoció ambos términos.

**Las trampas.** Los plazos no son orientadores. Delegar en la Secretaría de Gobierno no traslada la responsabilidad. El procurador no practica la diligencia.''',
'M39q05': '''**La regla.** En la diligencia de amparo **la única defensa admisible** del perturbador es presentar un **título minero vigente e inscrito** (Ley 685, art. 309). Los minerales son del Estado **sin consideración a que la propiedad o posesión de los terrenos sea de particulares** (art. 5).

**Interpretación.** El amparo no discute la propiedad del suelo ni la posesión: protege el derecho a explotar que solo da el título. La antigüedad de la explotación tiene su propia ruta, la formalización, pero no es defensa en el amparo.

**En este caso.** El perturbador tiene escritura y testimonios, pero no título minero. El amparo procede.

**Las trampas.** La propiedad del predio no da derecho al mineral. El amparo no se suspende por un pleito civil sobre el suelo. Y treinta años de explotación no constituyen un derecho adquirido frente al título.''',
'M39q06': '''**La regla.** Si el presunto perturbador presenta un **título inscrito** y el perito encuentra que las áreas **se superponen** y que los trabajos están en la zona superpuesta, **se suspende el desalojo** y el expediente se remite a la **autoridad minera nacional** para que resuelva (Ley 685, art. 311).

**Interpretación.** El alcalde no es juez de la prelación entre títulos: la superposición es un problema técnico y jurídico de la autoridad minera.

**En este caso.** Hay dos títulos inscritos y trabajos en la franja común. El alcalde debe suspender el desalojo y remitir. Contrasta con el perturbador sin título, frente al que el amparo procede.

**Las trampas.** No prevalece automáticamente el título más antiguo ante el alcalde. El expediente no se archiva. El alcalde no decide la validez de los títulos.''',
'M39q07': '''**La regla.** Cuando la perturbación proviene de una **autoridad** que ordena o ejecuta trabajos mineros sin fundamento legal, el titular puede pedir amparo, pero **solo se ordena la cesación** de los actos perturbatorios, **sin decomiso** de equipos ni de minerales, sin perjuicio de las acciones contencioso administrativas. Conoce **de forma exclusiva e indelegable la autoridad minera nacional** (Ley 685, art. 315).

**Interpretación.** El régimen especial evita que un alcalde decomise bienes públicos o juzgue sus propios actos. Por eso la competencia sale del municipio.

**En este caso.** La perturbadora es la propia alcaldía. El alcalde no debe tramitar el amparo ni decomisar la maquinaria: el titular debe acudir a la autoridad minera nacional.

**Las trampas.** El procedimiento ordinario no se aplica igual a las autoridades. El amparo sí procede contra ellas, además de la vía contenciosa. El gobernador no asume la competencia.''',
'M39q08': '''**La regla.** Los alcaldes **suspenden, en cualquier tiempo, de oficio o por aviso o queja** de cualquier persona, la explotación de minerales **sin título inscrito**; la suspensión es indefinida hasta que se presente el título, y **la omisión del alcalde**, recibido el aviso, **es falta disciplinaria grave** (Ley 685, art. 306).

**Interpretación.** La competencia del alcalde es directa y no depende de que la autoridad minera actúe. El procurador vigila su cumplimiento y da traslado disciplinario.

**En este caso.** El alcalde recibió aviso con fotos y coordenadas y no actuó. Lo ajustado es requerirle que suspenda y dar traslado disciplinario.

**Las trampas.** «Es asunto de la Agencia» desconoce el art. 306. La suspensión no depende de un amparo. El procurador no suspende directamente.''',
'M39q09': '''**La regla.** Los mineros tradicionales radican una sola vez su solicitud; la autoridad minera define su condición dentro de los **45 días** siguientes. **Vencidos los 45 días o en firme el acto**, no proceden contra los interesados las medidas de los **arts. 161 y 306** del Código de Minas, ni las acciones penales de los arts. 159 y 160 si no superan los volúmenes de pequeña minería (Ley 2250, art. 4). Deben presentar en un año el programa de trabajos y obras diferencial y los instrumentos ambientales, o pierden la protección.

**Interpretación.** La ley protege temporalmente a quien entra en la ruta de formalización, sin convertir la solicitud en título.

**En este caso.** Pasaron cincuenta días desde la radicación: la suspensión del art. 306 no procede. Contrasta con el caso de explotación sin título y sin solicitud, donde el alcalde debe suspender.

**Las trampas.** Exigir contrato inscrito ignora la Ley 2250. La solicitud no equivale a título. Y la protección no espera la aprobación del programa de trabajos.''',
'M39q10': '''**La regla.** El art. 332 del Código Penal, en la redacción de la Ley 2111 de 2021, sanciona a quien sin permiso o con incumplimiento de la normatividad **explore, explote o extraiga yacimiento minero** por medios capaces de causar graves daños a los recursos naturales o al ambiente. El art. 338, lit. a), **agrava** la pena cuando la conducta se comete, entre otros, en **territorios de comunidades étnicas**. El Código de Minas remite al Código Penal la exploración y explotación ilícitas (art. 159).

**Interpretación.** Después de 2021 la numeración cambió: el art. 338 ya no es el tipo de explotación ilícita, sino la norma de agravantes del título.

**En este caso.** Tres dragas, sedimentación grave y territorio colectivo de un consejo comunitario: art. 332 agravado por el 338, lit. a).

**Las trampas.** Citar el art. 338 como tipo es usar la numeración vieja. El ecocidio exige daño masivo y generalizado. Y la minería sin título sí es delito.''',
'M39q11': '''**La regla.** El tipo del art. 332 del Código Penal exige que la explotación se haga **por medios capaces de causar graves daños** a los recursos naturales o al ambiente (Ley 2111 de 2021).

**Interpretación.** No toda extracción sin título es delito: el elemento de los medios capaces de causar grave daño separa la conducta penal de la infracción administrativa o minera. El derecho penal es la última herramienta.

**En este caso.** Una batea de madera, sin herramientas mecánicas y sin afectación medible: la conducta no se ajusta al tipo. Eso no impide las actuaciones administrativas que correspondan.

**Las trampas.** Decir que basta extraer sin título omite un elemento del tipo. El río Atrato no es, por ese solo hecho, un parque nacional. Y la T-622 de 2016 no autorizó minería sin requisitos.''',
'M39q12': '''**La regla.** La licencia ambiental se otorga con base en el estudio de impacto ambiental y **sin ella no pueden iniciarse** los trabajos de construcción, montaje y explotación (Ley 685, arts. 204 y 205). Entre las medidas preventivas está la **suspensión** de la actividad iniciada sin licencia (Ley 1333, art. 36).

**Interpretación.** Título minero y licencia ambiental son dos requisitos independientes: el primero da el derecho frente al Estado dueño del mineral; el segundo, la autorización ambiental para ejercerlo.

**En este caso.** La sociedad tiene título y programa de trabajos, pero no licencia. La CAR debe suspender la explotación.

**Las trampas.** El título y el programa de trabajos no habilitan a explotar. La CAR no declara la caducidad del contrato. La licencia no es un trámite reglado automático.''',
'M39q13': '''**La regla.** Para declarar la caducidad, la autoridad minera dicta una resolución de trámite y concede al concesionario un plazo **no mayor de treinta días** para subsanar o formular su defensa; vencido, decide dentro de los **diez días** siguientes (Ley 685, art. 288). Los días de los plazos legales son hábiles (Ley 4 de 1913, art. 62).

**Interpretación.** El término empieza el día siguiente a la notificación y excluye sábados, domingos y festivos.

**Paso a paso.** Notificación: lunes 5 de abril de 2027. Del martes 6 de abril se cuentan 30 días hábiles, sin el festivo del lunes 10 de mayo: abril aporta 19 días (6 al 30), mayo del 3 al 18 aporta 11 sin el 10 → vence el **martes 18 de mayo**. Diez días hábiles más desde el 19 de mayo, sin el festivo del 31: 19, 20, 21, 24, 25, 26, 27, 28 de mayo, 1 y 2 de junio → vence el **miércoles 2 de junio de 2027**.

**En este caso.** La procuradora debe controlar ambos vencimientos.

**Las trampas.** Contar días calendario o desde el mismo día de la notificación. La ley no da un mes para decidir.''',
'M39q14': '''**La regla.** Son causales de caducidad, entre otras, **dar falsa procedencia a minerales** de otro origen (Ley 685, art. 112, lit. j). El beneficio, comercio o adquisición de minerales extraídos de áreas no amparadas por un título es **aprovechamiento ilícito** (art. 160). La caducidad exige el trámite del art. 288: resolución de trámite y plazo de defensa.

**Interpretación.** La regalía paga el aprovechamiento lícito del recurso del Estado; no sanea el mineral extraído sin título. Usar el título para legalizar mineral ilegal es la conducta que la causal busca castigar.

**En este caso.** El titular declara como propio mineral de socavones ilegales. Procede iniciar la caducidad y poner en conocimiento de la Fiscalía el aprovechamiento ilícito.

**Las trampas.** El pago de regalías no sanea el origen. La falsa procedencia sí es causal de caducidad. Y la prueba de la causal no permite omitir el trámite de defensa.''',
}

EX.update({
'M39q15': '''**La regla.** La acción de amparo administrativo **prescribe en seis meses**, contados desde la ocurrencia de los actos o hechos perturbatorios (Ley 685, art. 316). La exploración y explotación ilícitas son conductas penales (Ley 685, art. 159; Código Penal, art. 332).

**Interpretación.** El amparo es una vía rápida y por eso tiene un término corto. Su prescripción no borra la ilicitud del hecho ni afecta las acciones penales, que tienen sus propias reglas.

**En este caso.** Los hechos ocurrieron en marzo y el amparo se pidió en diciembre: prescribió. Los hechos pueden ponerse en conocimiento de la Fiscalía.

**Las trampas.** El amparo no se puede pedir en cualquier tiempo. Los tres años de la regla general no aplican. Y la prescripción del amparo no extingue la acción penal.''',
'M39q16': '''**La regla.** El Convenio 169 obliga a consultar **cada vez que se prevean medidas susceptibles de afectar directamente** a los pueblos (art. 6) y, en particular, antes de autorizar la explotación de recursos del subsuelo en sus tierras (art. 15). La SU-123 de 2018 fijó que el criterio es la **afectación directa** y que **la falta de reconocimiento oficial no basta para negar la consulta**, porque la propiedad colectiva se funda en la posesión ancestral.

**Interpretación.** La certificación oficial es un insumo, no una verdad indiscutible: cuando la prueba muestra presencia ancestral y afectación directa, prevalece el derecho fundamental.

**En este caso.** Pastoreo ancestral, un cementerio y un jagüey que el proyecto secaría: hay afectación directa. El procurador debe pedir que se verifique y se consulte.

**Las trampas.** La certificación no es prueba incontrovertible. No se exige resguardo constituido. Y la consulta no prohíbe por sí la explotación.''',
'M39q17': '''**La regla.** La consulta se hace de buena fe con la finalidad de llegar a un acuerdo (Convenio 169, art. 6), pero **no otorga derecho de veto**: si no hay acuerdo, la autoridad decide de forma **motivada, razonable y proporcionada**. El **consentimiento** se exige, en principio, cuando la medida **amenaza la subsistencia** de la comunidad (SU-123 de 2018). El Convenio protege a pueblos indígenas y **tribales**, categoría que incluye a las comunidades negras.

**Interpretación.** La consulta es un diálogo con efectos reales: obliga a ajustar y motivar, pero no paraliza al Estado cuando la afectación no es extrema.

**En este caso.** Consulta de buena fe, sin acuerdo, impacto moderado: la autoridad puede decidir motivadamente.

**Las trampas.** No hay veto. Las comunidades negras sí son sujetos del Convenio. Exigir repetir la consulta hasta lograr el sí es un veto disfrazado.''',
'M39q18': '''**La regla.** Los pueblos no deben ser trasladados de sus tierras; **excepcionalmente**, el traslado solo se hace **con su consentimiento libre y con pleno conocimiento de causa** y, si no se obtiene, únicamente al término de procedimientos adecuados de la legislación nacional, con derecho a regresar (Convenio 169, art. 16). La SU-123 de 2018 exige el consentimiento cuando la medida amenaza la subsistencia de la comunidad.

**Interpretación.** El traslado es la afectación más intensa: por eso la regla general de «sin acuerdo decide la autoridad» cede.

**En este caso.** El proyecto exige trasladar a la comunidad, que lo rechaza. No basta la consulta sin acuerdo. Contrasta con el gasoducto de impacto moderado, donde la autoridad sí podía decidir.

**Las trampas.** Aplicar el «no veto» sin mirar la intensidad. Creer que una indemnización reemplaza el consentimiento. Y pensar que la propiedad estatal del subsuelo excusa la consulta, cuando el art. 15 la exige justamente por eso.''',
'M39q19': '''**La regla.** En la SU-095 de 2018 la Corte concluyó que, por los **límites competenciales**, una entidad territorial **no puede someter a consulta popular** la decisión de explotar o no los recursos naturales no renovables del subsuelo, que son del Estado (CP, art. 332); la relación entre Nación y territorio se rige por la **coordinación, la concurrencia y la subsidiariedad**. Por su parte, la C-273 de 2016 declaró **inexequible** el art. 37 del Código de Minas.

**Interpretación.** La improcedencia de la consulta no se funda en el art. 37, que ya no existe, sino en la distribución constitucional de competencias.

**En este caso.** La pregunta busca prohibir los hidrocarburos en el municipio. El concepto debe ser desfavorable por los límites competenciales.

**Las trampas.** Fundarlo en el art. 37 llega a la conclusión correcta con una norma inexistente. La autonomía territorial no alcanza para decidir sobre el subsuelo. Y no se trata solo del uso del suelo.''',
'M39q20': '''**La regla.** Las entidades territoriales donde se explotan recursos no renovables y los municipios portuarios tienen derecho a **asignaciones directas** (CP, art. 361). La Ley 2056 de 2020 (art. 22) asigna a ellas el **20 %** de los ingresos del Sistema General de Regalías, más un **5 % adicional** para los municipios productores.

**Interpretación.** La distribución tiene varias bolsas; el examen confunde sus porcentajes.

**Paso a paso.** Asignaciones directas: 20 %. Adicional municipios productores: 5 %. Inversión local: 15 %. Inversión regional: 34 %. Ciencia, tecnología e innovación: 10 %. Conservación ambiental: 1 %.

**En este caso.** A Barrancabermeja, productor y portuario, le corresponde participar en el 20 % de asignaciones directas y, como productor, en el 5 % adicional.

**Las trampas.** La mitad es una cifra inventada. El 34 % es inversión regional. El 10 % es ciencia, tecnología e innovación.''',
'M39q21': '''**La regla.** El Estado es propietario del subsuelo y de los recursos no renovables, sin perjuicio de los derechos adquiridos y perfeccionados con arreglo a las leyes preexistentes (CP, art. 332). Los minerales son del Estado **sin consideración a que la propiedad de los terrenos sea de particulares**, quedando a salvo los **títulos de propiedad privada de minas perfeccionados** (Ley 685, art. 5).

**Interpretación.** La salvedad protege títulos de propiedad sobre minas, no cláusulas de compraventa del suelo. Una escritura entre particulares no puede transferir lo que no es del vendedor.

**En este caso.** El propietario solo tiene la escritura del predio. El carbón es del Estado y la concesión es oponible.

**Las trampas.** La cláusula sobre el subsuelo no crea propiedad minera. Una escritura anterior a 1991 no es por sí un derecho adquirido sobre el mineral. Y los recursos no son del municipio.''',
'M39q22': '''**La regla.** La propiedad estatal del subsuelo se entiende **sin perjuicio de los derechos adquiridos y perfeccionados con arreglo a las leyes preexistentes** (CP, art. 332), y el Código de Minas deja **a salvo las situaciones jurídicas** que provienen de títulos de propiedad privada de minas perfeccionados (Ley 685, art. 5).

**Interpretación.** La salvedad es estrecha, pero existe: un reconocimiento de propiedad privada de minas perfeccionado y vigente no puede tratarse como área libre.

**En este caso.** La sociedad acredita con actos oficiales ese reconocimiento perfeccionado. Debe respetarse. Contrasta con el propietario de la finca que solo tenía escritura del suelo.

**Las trampas.** La Constitución sí prevé la excepción. El Código de 2001 no extinguió esas situaciones. Y no existe la regla de pagar regalías dobles.''',
'M39q23': '''**La regla.** La Ley 1930 de 2018 (art. 5) **prohíbe en los páramos la exploración y explotación minera y de hidrocarburos**, entre otras actividades. Para los **pequeños mineros tradicionales** con título y autorización ambiental prevé programas de reconversión o reubicación, y ordena a las autoridades ambientales aplicar las medidas de la **Ley 1333** a las actividades prohibidas.

**Interpretación.** La prohibición no se negocia con compensaciones: la compensación sirve para impactos permitidos, no para habilitar una actividad prohibida.

**En este caso.** La sociedad no es pequeño minero tradicional y propone compensar para seguir. El procurador debe sostener que la explotación está prohibida y pedir medidas de la Ley 1333.

**Las trampas.** No hay excepción compensada. Los programas de reconversión no cubren a toda empresa. Y en el páramo no opera la sustracción propia de las reservas forestales.''',
'M39q24': '''**La regla.** El parágrafo 3 del art. 4 de la Ley 2250 de 2022 dispone que **no se autoriza** la exploración ni explotación en el **Sistema de Parques Nacionales Naturales, parques naturales regionales, reservas forestales protectoras, páramos y humedales Ramsar**.

**Interpretación.** La formalización reconoce la minería tradicional, pero no la lleva a áreas de máxima protección. Cumplir los demás requisitos no supera la exclusión.

**En este caso.** El área está dentro de una reserva forestal protectora. La formalización no puede autorizar minería allí.

**Las trampas.** Diez años de actividad no bastan en cualquier área. La ley no prevé sustracción para formalizar en reservas protectoras. Y la lista de exclusiones es más larga que «parques y páramos».''',
'M39q25': '''**La regla.** Quienes están en una figura de formalización sujeta a **licencia ambiental temporal** solo pueden usar **equipos mecanizados una vez aprobada** esa licencia (Ley 2250, art. 27). Quien no tenga el acto de certificación y la licencia **no puede realizar actividades mineras**; si lo hace, se aplica la **Ley 1333 de 2009** (art. 29).

**Interpretación.** El subcontrato da la posibilidad de formalizarse, no la autorización ambiental. La autoridad ambiental es quien debe reaccionar con medidas preventivas.

**En este caso.** Licencia pendiente y retroexcavadoras trabajando: la CVS debe aplicar las medidas de la Ley 1333.

**Las trampas.** El subcontrato no basta. No hay silencio positivo en la licencia temporal. Y el amparo administrativo es una figura del titular contra terceros, no la respuesta a esta infracción ambiental.''',
'M39q26': '''**La regla.** Las sanciones las impone **la autoridad competente para otorgar el instrumento** ambiental del proyecto; solo si la actividad no tiene instrumento sanciona la autoridad del lugar (Ley 1333, art. 2, par. 1). Las demás autoridades pueden imponer **medidas preventivas a prevención** y deben **trasladar** lo actuado. La ANLA licencia la explotación de hidrocarburos (Decreto 2041 de 2014, art. 8, num. 1).

**Interpretación.** El reparto evita que dos autoridades sancionen el mismo proyecto y concentra el seguimiento en quien conoce la licencia.

**En este caso.** El campo y el oleoducto son de la ANLA. Corporinoquia actuó bien al prevenir, pero debe trasladar: la ANLA sanciona.

**Las trampas.** La regla del lugar del daño es subsidiaria. La medida preventiva de la CAR no es nula. El Ministerio de Minas no es autoridad ambiental.''',
'M39q27': '''**La regla.** Los **alcaldes** efectúan el **decomiso provisional** de los minerales que se transporten o comercien **sin constancia de la mina de donde provienen** y, si se comprueba su procedencia ilícita, los ponen a disposición de la autoridad penal (Ley 685, art. 161). Comprar o comerciar minerales extraídos de áreas sin título es **aprovechamiento ilícito** (art. 160).

**Interpretación.** El control del transporte y del comercio corta la cadena de la minería ilegal; por eso la ley lo pone en manos de la autoridad local.

**En este caso.** Dos kilos de oro sin factura ni constancia de origen. El alcalde debe decomisarlos provisionalmente.

**Las trampas.** La autoridad minera no tiene la competencia exclusiva. La compra a terceros no excluye el aprovechamiento ilícito. Y el decomiso es provisional, sin remate a favor del municipio.''',
'M39q28': '''**La regla.** La **revocatoria de la licencia ambiental** es una sanción ambiental (Ley 1333, art. 40) que impone la autoridad ambiental. La **caducidad del contrato de concesión** la declara la **autoridad minera**, y una de sus causales es precisamente **la revocación de las autorizaciones ambientales** necesarias para los trabajos (Ley 685, art. 112, lit. g), con el trámite del art. 288.

**Interpretación.** Cada autoridad actúa en su campo: la ambiental sobre la licencia, la minera sobre el contrato. La revocatoria abre la causal, pero no termina el contrato por sí sola.

**En este caso.** La revocatoria es válida, pero la declaratoria de caducidad hecha por Corpourabá excede su competencia.

**Las trampas.** Revocar la licencia no extingue el contrato. La CAR sí puede revocar la licencia de un proyecto con título. Y la caducidad no opera de pleno derecho sin el trámite del art. 288.''',
})

ENSAYOS = [E('P39', 'g2', 'Una draga, un título y una comunidad: cómo ordena el procurador un caso minero', ['M39'], 9, '''
En minería, el examen casi nunca pregunta una sola norma. Pone sobre la mesa un río, un título, una comunidad y tres autoridades que se culpan entre sí, y le pide al procurador judicial ambiental y agrario escoger qué hacer. Esta lectura resuelve un caso compuesto con el método **hechos → problema jurídico → norma → valoración de la prueba → decisión**, y señala en cada paso la trampa típica.

## Los hechos

En un municipio ribereño, una sociedad tiene un contrato de concesión de oro inscrito en el Registro Minero. Parte de su área se superpone con un parque natural regional, y en otra parte vive una comunidad negra organizada en consejo comunitario. Sin licencia ambiental, la sociedad abrió un frente en la zona del parque. Al mismo tiempo, dos dragas sin título trabajan en el río dentro del área de la concesión; la sociedad pidió amparo al alcalde hace un mes y la diligencia no se ha fijado. Una camioneta con oro sin constancia de origen fue retenida en la vía. Y el concejo prepara una consulta popular para «prohibir la minería en el municipio».

## Primer problema: qué permite el título

El punto de partida es la **propiedad estatal del subsuelo** (CP, art. 332; Ley 685, art. 5): el título minero inscrito es el único que da derecho a explotar (art. 14), pero no da derecho a hacerlo donde la ley lo excluye. Los parques nacionales y regionales y las reservas forestales son zonas excluibles (art. 34), y las zonas excluidas **se entienden retiradas de pleno derecho del contrato, sin indemnización** (art. 36). En las reservas forestales cabe minería restringida si la autoridad ambiental sustrae el área; en los parques, nunca.

Además, el título no reemplaza la **licencia ambiental**: sin ella no se explota (arts. 204 y 205). Ante el frente abierto en el parque, el procurador pide a la autoridad ambiental la **suspensión** como medida preventiva (Ley 1333, art. 36) y a la autoridad minera que inicie la **caducidad** por violar zonas excluidas (art. 112, lit. h), con el trámite del art. 288: resolución de trámite, hasta treinta días para defenderse y decisión en diez. La trampa: pedir a la corporación que declare la caducidad del contrato. Eso es de la autoridad minera; la corporación revoca o suspende lo ambiental.

## Segundo problema: las dragas sin título

Aquí conviven tres herramientas. El **alcalde suspende** la explotación sin título de oficio o por aviso, y si no lo hace comete falta grave (art. 306). El titular puede pedir **amparo administrativo**: el alcalde fija la diligencia en **48 horas** y la practica en **20 días**, plazos perentorios cuya violación es falta grave aunque haya delegado (arts. 309 y 314). En la diligencia, la única defensa del perturbador es un título vigente e inscrito; si lo tiene y hay superposición, se suspende el desalojo y decide la autoridad minera nacional (art. 311). La acción prescribe en seis meses (art. 316).

El procurador requiere al alcalde por los dos frentes y da traslado disciplinario. Y como las dragas causan grave daño, pone el hecho en conocimiento de la Fiscalía por **explotación ilícita de yacimiento minero** (Código Penal, art. 332), **agravada** si ocurre en territorio étnico o área protegida (art. 338, lit. a). La trampa: citar el art. 338 como el tipo de explotación ilícita; desde la Ley 2111 de 2021 es la norma de agravantes.

## Tercer problema: el oro en la camioneta

El **alcalde decomisa provisionalmente** los minerales que se transportan sin constancia de origen y, probado su origen ilícito, los pone a disposición penal (art. 161). Comprarlos a quien no tiene título es aprovechamiento ilícito (art. 160). Si quien lo transporta es un minero tradicional que está en la ruta de la Ley 2250 de 2022 y ya pasaron los 45 días desde su solicitud, esas medidas no proceden contra él, siempre que no supere los volúmenes de pequeña minería; pero la formalización nunca opera en parques, reservas forestales protectoras, páramos ni humedales Ramsar.

## Cuarto problema: la comunidad y la consulta popular

Antes de autorizar la explotación en tierras de la comunidad hay que **consultarla** (Convenio 169, arts. 6 y 15), sin importar que no figure en una certificación: manda la **afectación directa** (SU-123 de 2018). La consulta no es veto, salvo que la medida amenace la subsistencia o implique traslado, donde se exige consentimiento (art. 16).

La consulta popular del concejo, en cambio, choca con los **límites competenciales**: un municipio no decide por esa vía si se explota el subsuelo (SU-095 de 2018). Y no sirve citar el art. 37 del Código de Minas: fue declarado inexequible (C-273 de 2016).

## La decisión del procurador

El caso se ordena por autoridades: a la **ambiental**, medidas preventivas y sancionatorio; a la **minera**, caducidad y resolución de superposiciones; al **alcalde**, suspensión, amparo en término y decomiso; a la **Fiscalía**, la noticia del delito; y a la autoridad que decide el proyecto, la consulta previa. Los distractores lo sacan de su silla: declarar él la caducidad, practicar la diligencia, decomisar o, en el otro extremo, esperar a que «la Agencia» resuelva todo.
''')]
