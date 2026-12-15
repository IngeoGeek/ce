# -*- coding: utf-8 -*-
"""Módulo M43 · Lo civil y el proceso civil: la intervención del Ministerio Público.
Fuentes leídas el 15 dic. 2026:
- CGP (Ley 1564 de 2012), Cancillería (normograma, actualizado a jul. 2019):
  https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012_pr001.htm (arts. 43 a 81: arts. 45 y 46)
  https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012_pr002.htm (arts. 82 a 121: arts. 90 y 94)
  https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012_pr003.htm (arts. 122 a 158: nulidades)
  https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012_pr006.htm (arts. 248 a 290: arts. 278 y 282)
  https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012_pr007.htm (recursos: arts. 318 a 328)
  https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012_pr008.htm (queja: arts. 352 y 353)
  https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012_pr009.htm (verbal, pertenencia, verbal sumario)
  https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012_pr011.htm y _pr012.htm (sucesión)
  https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012_pr013.htm y _pr014.htm (jurisdicción voluntaria)
- Ley 1996 de 2019, Función Pública: https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=99712
  (arts. 1, 3 a 6, 9 a 11, 15 a 18, 32 a 48, 52 a 56 y 61; los arts. 35 a 38 y 42 modifican los arts. 22, 577, 586, 396 y 587 del CGP)
- Ley 1996 de 2019, Cancillería (arts. 19, 20, 37, 38, 39, 40, 48 y 53): https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1996_2019.htm
- CGP, Cancillería (arts. 492, 494, 501 y 509): https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012_pr012.htm
- Corte Constitucional, C-022 de 2021 (fecha y publicación de la Ley 1996): https://www.corteconstitucional.gov.co/relatoria/2021/C-022-21.htm
- Corte Constitucional, T-488 de 2014: https://www.corteconstitucional.gov.co/relatoria/2014/T-488-14.htm
- Código Civil, Cancillería: https://cancilleria.gov.co/sites/default/files/Normograma/docs/codigo_civil_pr078.htm (arts. 2503 a 2534)
  y https://cancilleria.gov.co/sites/default/files/Normograma/docs/codigo_civil_pr079.htm (arts. 2535 a 2545)
Casos y textos propios. Fechas calculadas con tools/festivos.py y datetime."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

LIB = [
 LB("L1564", "Ley 1564 de 2012 (Código General del Proceso)", "Nulidades, recursos, procesos declarativos, sucesión y jurisdicción voluntaria", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012_pr003.htm",
    [("Art. 90", "El juez admite la demanda que reúna los requisitos legales; la rechaza si carece de jurisdicción o competencia o si está vencido el término de caducidad; la declara inadmisible por defectos formales, falta de anexos o falta del requisito de procedibilidad, y concede cinco días para subsanar."),
     ("Art. 94", "La presentación de la demanda interrumpe la prescripción e impide la caducidad si el auto admisorio o el mandamiento de pago se notifica al demandado dentro del año siguiente a la notificación al demandante; pasado ese término, esos efectos se producen con la notificación al demandado. El requerimiento escrito del acreedor al deudor interrumpe la prescripción por una sola vez."),
     ("Art. 133", "El proceso es nulo, en todo o en parte, solo en los casos taxativos: actuar después de declarar la falta de jurisdicción o competencia; proceder contra providencia ejecutoriada del superior, revivir un proceso concluido o pretermitir íntegramente una instancia; adelantar el proceso durante su interrupción o suspensión; indebida representación o falta de poder; omitir oportunidades probatorias; omitir los alegatos o la sustentación de la apelación; dictar sentencia un juez distinto al que escuchó los alegatos; y no practicar en legal forma la notificación del admisorio o el emplazamiento, o no citar en debida forma al Ministerio Público o a quien la ley ordene citar. Parágrafo: las demás irregularidades se convalidan si no se impugnan oportunamente."),
     ("Art. 134", "Las nulidades pueden alegarse en cualquiera de las instancias antes de la sentencia o después de ella si ocurrieron en ella; las de indebida representación o notificación también en la diligencia de entrega, como excepción en la ejecución o mediante revisión. El juez resuelve previo traslado y pruebas."),
     ("Art. 135", "Quien alega la nulidad debe tener legitimación, expresar la causal y los hechos y aportar o pedir pruebas. No puede alegarla quien dio lugar al hecho, quien no la alegó como excepción previa pudiendo hacerlo, ni quien actuó en el proceso después de ocurrida sin proponerla. La indebida representación o notificación solo puede alegarla la persona afectada. Se rechaza de plano la fundada en causal distinta, en hechos que pudieron alegarse como excepciones previas, la ya saneada o la propuesta por quien carece de legitimación."),
     ("Art. 136", "La nulidad se sanea cuando la parte que podía alegarla no lo hizo oportunamente o actuó sin proponerla; cuando la convalidó en forma expresa antes de renovarse la actuación; cuando la interrupción o suspensión no se alegó dentro de los cinco días siguientes a su cesación; o cuando, pese al vicio, el acto cumplió su finalidad y no se violó el derecho de defensa. Son insaneables las de proceder contra providencia ejecutoriada del superior, revivir un proceso concluido o pretermitir íntegramente la instancia."),
     ("Art. 137", "En cualquier estado del proceso el juez ordena poner en conocimiento de la parte afectada la nulidad no saneada; si es por los numerales 4 u 8 del art. 133, se notifica según los arts. 291 y 292; si en los tres días siguientes no la alega, queda saneada."),
     ("Art. 138", "Declarada la falta de jurisdicción o de competencia funcional o subjetiva, lo actuado conserva validez y se remite al competente, pero si se hubiera dictado sentencia esta se invalida. La nulidad solo comprende la actuación posterior al motivo que la produjo y que dependa de ella; la prueba practicada conserva validez frente a quienes tuvieron oportunidad de contradecirla y las medidas cautelares se mantienen."),
     ("Art. 278", "Las providencias son autos o sentencias. El juez dicta sentencia anticipada, total o parcial, cuando las partes lo piden, cuando no hay pruebas por practicar o cuando encuentra probada la cosa juzgada, la transacción, la caducidad, la prescripción extintiva o la carencia de legitimación en la causa."),
     ("Art. 282", "El juez reconoce de oficio las excepciones cuyos hechos encuentre probados, salvo las de prescripción, compensación y nulidad relativa, que deben alegarse en la contestación de la demanda."),
     ("Art. 318", "La reposición procede contra los autos del juez para que se reformen o revoquen; debe motivarse; en audiencia se interpone verbalmente después de pronunciado el auto, y fuera de ella, por escrito dentro de los tres días siguientes a su notificación. El auto que la decide no es susceptible de recursos, salvo que contenga puntos no decididos en el anterior. Si se interpone un recurso improcedente, el juez lo tramita por las reglas del procedente si se interpuso oportunamente."),
     ("Art. 320", "La apelación busca que el superior examine la cuestión decidida, únicamente en relación con los reparos concretos formulados por el apelante, para que la revoque o reforme. Puede interponerla la parte a quien le haya sido desfavorable la providencia."),
     ("Art. 321", "Son apelables las sentencias de primera instancia, salvo las que se dicten en equidad, y, entre otros, los autos que rechacen la demanda, su reforma o la contestación; nieguen la intervención de sucesores o terceros; nieguen el decreto o la práctica de pruebas; nieguen total o parcialmente el mandamiento de pago; rechacen de plano un incidente o lo resuelvan; nieguen o resuelvan una nulidad procesal; pongan fin al proceso; resuelvan sobre medidas cautelares; y los demás expresamente señalados en el código."),
     ("Art. 322", "La apelación contra providencia dictada en audiencia se interpone en forma verbal inmediatamente después de pronunciada; la dictada por fuera de audiencia, ante el juez que la profirió, en el acto de su notificación personal o por escrito dentro de los tres días siguientes a su notificación por estado. La de autos puede interponerse directamente o en subsidio de la reposición. La de sentencias exige precisar los reparos concretos al interponerla o dentro de los tres días siguientes. Si no se sustenta, se declara desierta. La parte que no apeló puede adherir en lo que la providencia le fuere desfavorable."),
     ("Art. 323", "Efectos: suspensivo, devolutivo o diferido. Se otorga en efecto suspensivo la apelación de las sentencias que versen sobre el estado civil, las que hayan sido recurridas por ambas partes, las que nieguen la totalidad de las pretensiones y las que sean simplemente declarativas; las demás sentencias, en el devolutivo, pero no se hará entrega de dineros u otros bienes hasta que se resuelva la apelación. La de autos, por regla general, en el devolutivo."),
     ("Art. 328", "El juez de segunda instancia se pronuncia solo sobre los argumentos del apelante, sin perjuicio de lo que deba decidir de oficio; si ambas partes apelaron toda la sentencia o la que no apeló adhirió, resuelve sin limitaciones. No puede hacer más desfavorable la situación del apelante único, salvo que sea indispensable reformar puntos íntimamente relacionados con el recurso."),
     ("Art. 352", "Si el juez de primera instancia deniega la apelación, el recurrente puede interponer queja para que el superior la conceda si fuere procedente; lo mismo cuando se deniega la casación."),
     ("Art. 353", "La queja se interpone en subsidio de la reposición contra el auto que denegó la apelación o la casación (directamente, dentro de la ejecutoria, si la denegación fue consecuencia de la reposición de la otra parte); denegada la reposición, el juez ordena reproducir las piezas y remitirlas al superior; el escrito queda en secretaría tres días a disposición de la otra parte y luego se resuelve; si el superior estima indebida la denegación, admite el recurso."),
     ("Art. 368", "Se sujeta al proceso verbal todo asunto contencioso que no esté sometido a un trámite especial."),
     ("Art. 372", "Audiencia inicial: el juez cita a las partes a rendir interrogatorio; la inasistencia injustificada del demandante hace presumir ciertos los hechos en que se fundan las excepciones susceptibles de confesión, y la del demandado, los de la demanda; a la parte o apoderado que no concurra se le impone multa de cinco SMLMV; el juez debe intentar la conciliación, decidir excepciones previas, sanear, fijar el litigio y decretar pruebas."),
     ("Art. 375", "Pertenencia: la puede pedir quien haya adquirido el bien por prescripción. No procede respecto de bienes imprescriptibles o de propiedad de las entidades de derecho público; si la demanda versa sobre bienes de uso público, fiscales, fiscales adjudicables o baldíos, o cualquier otro imprescriptible o de entidades de derecho público, el juez la rechaza de plano o declara la terminación anticipada, por providencia motivada y apelable. Se acompaña certificado del registrador sobre titulares de derechos reales; el admisorio ordena emplazar a las personas que se crean con derechos e informar a la Superintendencia de Notariado y Registro, al Incoder (hoy ANT), a la Unidad para las Víctimas y al IGAC; se instala una valla visible y se publica en el Registro Nacional de Procesos de Pertenencia; se designa curador ad litem; el juez debe practicar personalmente inspección judicial al inmueble; la sentencia es oponible a todos y no lo es contra la entidad de tierras en lo de su competencia."),
     ("Art. 390", "Se tramitan por el proceso verbal sumario, en única instancia, los asuntos contenciosos de mínima cuantía y, entre otros, los de propiedad horizontal, fijación, aumento, disminución y exoneración de alimentos, y los que la ley señale."),
     ("Art. 392", "En el verbal sumario se cita a una sola audiencia en la que se aplican los arts. 372 y 373; no se pueden decretar más de dos testimonios por cada hecho ni las partes formular más de diez preguntas; son inadmisibles la reforma de la demanda, la acumulación de procesos, los incidentes y la suspensión del proceso por causa distinta al común acuerdo."),
     ("Art. 490", "El juez declara abierto el proceso de sucesión, ordena notificar a los herederos conocidos y al cónyuge o compañero, y emplazar a los demás; si no se conocen herederos y el demandante no lo es, notifica al ICBF u otras entidades con vocación legal; siempre informa a la DIAN. Los menores e incapaces se notifican a través de su representante y, si hace falta, de curador ad litem."),
     ("Art. 492", "El juez requiere a cada heredero para que en veinte días, prorrogables por otros veinte, declare si acepta o repudia la herencia, y al cónyuge o compañero para que elija entre gananciales y porción conyugal o marital; quien no comparezca se presume que repudia, salvo que antes hubiera aceptado."),
     ("Art. 494", "La solicitud de repudio de asignaciones a favor de incapaces o ausentes se tramita como incidente, con intervención del Ministerio Público y del defensor de familia; lo que se decida es apelable en el efecto diferido."),
     ("Art. 501", "Inventarios y avalúos: los elaboran los interesados de común acuerdo y por escrito; se incluyen los bienes denunciados por cualquiera de ellos; las deudas con título que preste mérito ejecutivo se incluyen si no se objetan; las que no tienen ese título solo si todos los herederos (y el cónyuge o compañero) las aceptan. Las objeciones las resuelve el juez, que puede decretar pruebas."),
     ("Art. 507", "Aprobados los inventarios y avalúos, el juez decreta la partición; reconoce al partidor designado por los interesados o el testador o, si no lo hay, lo designa de la lista de auxiliares; si hay incapaces, el decreto implica autorización judicial para partir y el juez designa al partidor."),
     ("Art. 509", "Presentada la partición, si los herederos y el cónyuge o compañero lo piden, se dicta sentencia aprobatoria; si no, se da traslado de cinco días para objeciones; si no se objeta, el juez dicta sentencia aprobatoria, la cual no es apelable. Aun sin objeciones, el juez ordena rehacerla si no está conforme a derecho y el cónyuge o compañero o algún heredero es incapaz o está ausente y carece de apoderado."),
     ("Art. 577 (num. 6 mod. Ley 1996, art. 36)", "Se tramitan por jurisdicción voluntaria, entre otros: la licencia que piden padres o guardadores para enajenar o gravar bienes del representado; la emancipación voluntaria; la designación de guardadores; la declaración de ausencia y de muerte presunta; la adjudicación, modificación o terminación de apoyos cuando la promueve la persona titular del acto; la autorización para constituir patrimonio de familia inembargable; el divorcio de mutuo acuerdo; y la corrección de partidas del estado civil."),
     ("Art. 579", "En la jurisdicción voluntaria, presentada la demanda se ordenan las citaciones y avisos y se notifica al Ministerio Público en los casos de los numerales 1 a 8 del art. 577 y en los demás que la ley señale; luego se decretan pruebas, se cita a audiencia y se dicta sentencia."),
     ("Art. 581", "En las licencias o autorizaciones se expresa la necesidad o utilidad y la destinación; la licencia caduca si no se utiliza dentro de los seis meses siguientes a la sentencia."),
     ("Art. 586 (mod. Ley 1996, art. 37)", "Adjudicación de apoyos promovida por la persona titular del acto: la demanda expresa la voluntad de pedir apoyos para actos concretos; puede acompañarse valoración de apoyos y el juez puede pedir otra; el admisorio ordena notificar a los posibles apoyos; recibido el informe, se corre traslado por diez días a los intervinientes y al Ministerio Público; en audiencia se escucha al titular; la sentencia precisa los actos, los apoyos, sus funciones y las salvaguardias, y no se pronuncia sobre actos no debatidos."),
     ("Art. 396 (mod. Ley 1996, art. 38)", "Adjudicación de apoyos promovida por persona distinta del titular: procede solo en beneficio exclusivo de la persona con discapacidad, demostrando que está absolutamente imposibilitada para manifestar su voluntad y preferencias por cualquier medio, modo y formato de comunicación posible, y que esa imposibilidad le impide ejercer su capacidad legal con riesgo de vulneración o amenaza de sus derechos por parte de un tercero; hay valoración de apoyos, traslado por diez días a los intervinientes y al Ministerio Público, y la sentencia fija actos, apoyos, salvaguardias y duración.")],
    vig="Texto del normograma de la Cancillería con corte a julio de 2019, completado con las modificaciones de la Ley 1996 de 2019 a los arts. 577, 586 y 396 leídas en el texto de esa ley; no se revisaron otras reformas posteriores.", v=True),
 LB("CCIV", "Código Civil (Ley 84 de 1873)", "Prescripción adquisitiva y extintiva", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/codigo_civil_pr078.htm",
    [("Art. 2512", "La prescripción es un modo de adquirir las cosas ajenas o de extinguir las acciones o derechos ajenos, por haberse poseído las cosas o no haberse ejercido las acciones durante cierto tiempo, con los demás requisitos legales."),
     ("Art. 2513 (adic. Ley 791 de 2002)", "El que quiera aprovecharse de la prescripción debe alegarla; el juez no puede declararla de oficio. Puede invocarse por vía de acción o de excepción, por el prescribiente, sus acreedores o cualquier interesado, aunque aquel haya renunciado."),
     ("Art. 2518", "Se gana por prescripción el dominio de los bienes corporales, raíces o muebles, que están en el comercio y se han poseído con las condiciones legales; también los otros derechos reales no exceptuados."),
     ("Art. 2519", "Los bienes de uso público no se prescriben en ningún caso."),
     ("Art. 2529 (mod. Ley 791 de 2002)", "El tiempo de la prescripción adquisitiva ordinaria es de tres años para los muebles y de cinco para los bienes raíces."),
     ("Art. 2530 (mod. Ley 791 de 2002)", "La prescripción ordinaria puede suspenderse sin extinguirse; cesando la causa, se cuenta el tiempo anterior. Se suspende, entre otros, en favor de los menores y de quienes están bajo tutela o curaduría; no corre contra quien se encuentre en imposibilidad absoluta de hacer valer su derecho, mientras dure."),
     ("Art. 2532 (mod. Ley 791 de 2002)", "El lapso para la prescripción extraordinaria es de diez años contra toda persona y no se suspende a favor de las enumeradas en el art. 2530."),
     ("Art. 2535", "La prescripción que extingue las acciones y derechos ajenos exige solo cierto lapso durante el cual no se hayan ejercido; se cuenta desde que la obligación se haya hecho exigible."),
     ("Art. 2536 (mod. Ley 791 de 2002)", "La acción ejecutiva prescribe en cinco años y la ordinaria en diez; la ejecutiva se convierte en ordinaria por el lapso de cinco años y, convertida, dura otros cinco. Interrumpida o renunciada la prescripción, comienza a contarse nuevamente el término."),
     ("Art. 2539", "La prescripción extintiva se interrumpe natural o civilmente: naturalmente, por el hecho de reconocer el deudor la obligación, expresa o tácitamente; civilmente, por la demanda judicial, salvo los casos del art. 2524.")], v=True),
 LB("L1996", "Ley 1996 de 2019 (régimen para el ejercicio de la capacidad legal de las personas con discapacidad mayores de edad), de 26 de agosto de 2019, Diario Oficial 51.057", "Capacidad legal, apoyos y ajustes razonables; eliminación de la interdicción", "Función Pública · Gestor Normativo",
    "https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=99712",
    [("Art. 3", "Apoyos: tipos de asistencia que se prestan a la persona con discapacidad para facilitar el ejercicio de su capacidad legal (comunicación, comprensión de actos jurídicos y sus consecuencias, manifestación de voluntad y preferencias). Ajustes razonables: modificaciones y adaptaciones necesarias en un caso particular que no impongan una carga desproporcionada. Valoración de apoyos: proceso con estándares técnicos que determina los apoyos formales que requiere la persona."),
     ("Art. 4", "Principios: dignidad, autonomía (incluido el derecho a equivocarse), primacía de la voluntad y preferencias de la persona, no discriminación, accesibilidad, igualdad de oportunidades y celeridad. Si la voluntad no puede establecerse pese a los ajustes razonables, rige la mejor interpretación de la voluntad, según su trayectoria de vida y manifestaciones previas."),
     ("Art. 6", "Todas las personas con discapacidad mayores de edad son sujetos de derecho y obligaciones y tienen capacidad legal en igualdad de condiciones, sin distinción alguna e independientemente de si usan apoyos. En ningún caso la discapacidad es motivo para restringir la capacidad de ejercicio."),
     ("Art. 9", "Los apoyos pueden establecerse por un acuerdo de apoyos entre la persona titular del acto y las personas que escoja, o por un proceso de adjudicación judicial de apoyos."),
     ("Art. 11", "La valoración de apoyos la pueden hacer entes públicos o privados; cualquier persona puede pedirla gratuitamente a los entes públicos; como mínimo deben prestarla la Defensoría del Pueblo, las personerías y los entes territoriales."),
     ("Arts. 15 a 18", "Los acuerdos de apoyo se celebran por escritura pública ante notario (que entrevista por separado a la persona) o ante conciliadores extrajudiciales en derecho inscritos en centros de conciliación; no pueden extenderse por más de cinco años."),
     ("Art. 32", "La adjudicación judicial de apoyos es el proceso jurisdiccional para designar apoyos formales a una persona con discapacidad, mayor de edad, para el ejercicio de su capacidad legal frente a uno o varios actos jurídicos concretos. La promovida por el titular se tramita por jurisdicción voluntaria ante el juez de familia de su domicilio; excepcionalmente, la promovida por un tercero, por el verbal sumario, en las condiciones del art. 38."),
     ("Art. 34", "En la adjudicación se favorecen la voluntad y preferencias del titular sobre el tipo e intensidad del apoyo; su participación en el proceso es indispensable so pena de nulidad, salvo las excepciones del art. 38; se tiene en cuenta la relación de confianza; pueden designarse apoyos distintos para actos distintos; deben garantizarse ajustes razonables en todas las etapas."),
     ("Art. 39", "Si existe sentencia de adjudicación de apoyos en firme, la persona debe usar los apoyos allí fijados para los actos correspondientes, como requisito de validez; el acto celebrado sin ellos es anulable con nulidad relativa. Eso no obliga a la persona a seguir el criterio del apoyo."),
     ("Art. 40", "El Ministerio Público debe velar por los derechos de las personas con discapacidad en los procesos de adjudicación judicial de apoyos y por el cumplimiento de las sentencias."),
     ("Art. 48", "Los apoyos solo representan a la persona si tienen mandato expreso; sin él, la representación judicialmente autorizada procede solo si la persona está absolutamente imposibilitada para manifestar su voluntad y el acto corresponde a la mejor interpretación de su voluntad."),
     ("Art. 52", "La ley rige desde su promulgación, salvo los artículos con plazos especiales y el capítulo V (adjudicación judicial de apoyos), que rige veinticuatro meses después."),
     ("Art. 53", "Desde la promulgación queda prohibido iniciar procesos de interdicción o inhabilitación, o solicitar sentencias de interdicción o inhabilitación para cualquier trámite público o privado."),
     ("Art. 55", "Los procesos de interdicción o inhabilitación en curso se suspenden de inmediato; el juez puede levantar la suspensión excepcionalmente para decretar medidas cautelares de protección del patrimonio."),
     ("Art. 56", "Dentro de los treinta y seis meses siguientes a la entrada en vigencia del capítulo V, los jueces de familia deben citar de oficio a quienes tengan sentencia de interdicción o inhabilitación, y a sus curadores o consejeros, para determinar si requieren apoyos; las personas bajo esas medidas también pueden pedir directamente la revisión. En firme la sentencia de revisión, la persona se tiene como plenamente capaz.")],
    nota="La C-022 de 2021 estudió si la ley debía tramitarse como estatutaria y concluyó que no afectaba el núcleo esencial del derecho a la personalidad jurídica (se leyó el resumen de la Sala Plena, no la parte resolutiva).", v=True),
 LB("T488", "Corte Constitucional, sentencia T-488 de 2014", "Pertenencia sobre presuntos baldíos", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2014/T-488-14.htm",
    [("Hechos", "Un juzgado promiscuo del circuito de Orocué (Casanare) declaró la pertenencia sobre un predio rural de unas 13 hectáreas sin titulares inscritos de derechos reales; la oficina de registro se negó a inscribir la sentencia porque podía tratarse de un baldío."),
     ("Subreglas", "Los baldíos son imprescriptibles y solo se adquieren por adjudicación del Estado (Ley 160 de 1994, art. 65); el ocupante no es poseedor. Ante un predio rural sin titulares inscritos, el juez debe verificar su naturaleza jurídica y decretar las pruebas necesarias, incluido el concepto de la autoridad de tierras, antes de declarar la pertenencia; el juez civil no puede declararla sobre bienes imprescriptibles."),
     ("Decisión", "La Corte encontró defectos fáctico y orgánico y desconocimiento del precedente en la sentencia de pertenencia, y consideró ajustada a derecho la negativa del registrador.")], v=True),
]

PACK = MOD('M43', '43', 'Lo civil y el proceso civil: la intervención del Ministerio Público',
  'CGP: funciones del Ministerio Público, nulidades, recursos, verbal y verbal sumario, pertenencia, sucesión y jurisdicción voluntaria; Ley 1996 de 2019 (apoyos); prescripción y caducidad',
  '#EEF0E2', 'inferido', [2, 5, 12],
  'Conocimiento derivado de las funciones 2 (intervención ante jueces), 5 (vigilancia en procesos de garantía de derechos) y 12 (casos relevantes y términos)', 3,
  [L('M43l1', 'El Ministerio Público en el proceso civil y de familia', '''
**Base legal.** Sin perjuicio de leyes especiales, el Ministerio Público interviene en toda clase de procesos en defensa del **ordenamiento jurídico**, de las **garantías y derechos fundamentales** y de los derechos colectivos; interpone acciones populares, de cumplimiento y de tutela; actúa como **defensor de incapaces** en los casos legales (CGP, art. 46). El Decreto 262 de 2000 precisa que los procuradores judiciales intervienen en los procesos civiles cuando sea necesario para defender el orden jurídico, el patrimonio público o los derechos fundamentales (art. 45), y en familia, especialmente cuando pueden resultar afectados la institución familiar o los derechos de los menores (art. 47).

**Intervención obligatoria en la jurisdicción ordinaria (art. 46, num. 4):**

| Supuesto | Qué hace |
|---|---|
| La Nación o una entidad territorial es **parte** | Interviene siempre |
| La Nación o la entidad se **allana, desiste o transige** | Rinde **concepto**, que la ley califica como no obligatorio |
| Exhortos consulares | Emite concepto |

**Otras citaciones legales que el examen pregunta:** el incidente de **repudio** de asignaciones de incapaces o ausentes en la sucesión (art. 494); la jurisdicción voluntaria de los numerales 1 a 8 del art. 577 (art. 579), entre ellos la licencia para enajenar bienes de menores; el **traslado de diez días** en la adjudicación judicial de apoyos (arts. 586 y 396, mod. Ley 1996) y la vigilancia del cumplimiento de esas sentencias (Ley 1996, art. 40).

**Sus herramientas.** Actúa como **sujeto procesal especial** con amplias facultades: interponer recursos, emitir conceptos, solicitar nulidades y pedir, aportar y controvertir pruebas (art. 46, par.).

**Si no lo citan.** Es causal de nulidad **no citar en debida forma al Ministerio Público** cuando la ley lo ordena (art. 133, num. 8). Pero la nulidad por indebida citación solo la alega el afectado y se **sanea** si actúa sin proponerla (arts. 135 y 136).

> Para recordarlo: **Nación o entidad territorial parte, incapaces, apoyos y jurisdicción voluntaria de menores: el procurador va siempre.**
''', rec='CGP, art. 46: defensa del orden jurídico y de los derechos; obligatoria si la Nación o una entidad territorial es parte; concepto en allanamiento, desistimiento o transacción. Si no lo citan: nulidad del art. 133, num. 8.', trampa='Creer que el procurador civil interviene en todos los procesos entre particulares por obligación, o que su concepto en un allanamiento obliga al juez.', fuentes=['L1564', 'D262J']),
   L('M43l2', 'Nulidades procesales: causales, oportunidad y saneamiento', '''
**Taxatividad.** El proceso es nulo, en todo o en parte, **solo** en los casos del art. 133 del CGP. Las demás irregularidades se convalidan si no se impugnan a tiempo (parágrafo).

| Causal (art. 133) | Ejemplo |
|---|---|
| 1. Actuar tras declarar falta de jurisdicción o competencia | Seguir tramitando después del auto que la declara |
| 2. Contra providencia ejecutoriada del superior, revivir proceso concluido o pretermitir una instancia | Insaneable |
| 3. Durante la interrupción o suspensión | Muerte del apoderado único |
| 4. Indebida representación o falta de poder | Apoderado sin poder |
| 5. Omitir oportunidades probatorias | Saltar el decreto de pruebas |
| 6. Omitir alegatos o sustentación de la apelación | Fallar sin alegatos |
| 7. Sentencia por juez distinto al que oyó alegatos | Cambio de titular |
| 8. Indebida notificación o emplazamiento, o no citar al Ministerio Público | Procurador no citado |

**Oportunidad (art. 134):** antes de la sentencia en cualquier instancia, o después si nace en ella. Las de indebida representación o notificación también en la entrega, como excepción en la ejecución o por revisión.

**Quién y cómo (art. 135):** con legitimación, causal, hechos y pruebas. **No puede alegarla** quien dio lugar al hecho, quien pudo proponerla como excepción previa y no lo hizo, ni **quien actuó después sin proponerla**. La indebida notificación o representación **solo la alega el afectado**. El juez **rechaza de plano** la nulidad por causal distinta, la ya saneada o la de quien no tiene legitimación.

**Saneamiento (art. 136):** silencio o actuación sin alegarla, convalidación expresa, o que el acto cumpla su finalidad sin violar el derecho de defensa. **Insaneables:** las del numeral 2.

**Efectos (art. 138):** si se declara **falta de jurisdicción o de competencia funcional o subjetiva**, lo actuado conserva validez y se remite al competente, **pero la sentencia se invalida**. La nulidad solo cubre lo posterior y dependiente; la prueba practicada vale frente a quienes pudieron contradecirla, y las medidas cautelares se mantienen.

> Para recordarlo: **taxativa, oportuna, alegada por el afectado y no saneada.**
''', rec='Solo las causales del art. 133. Se sanea si el afectado actúa sin alegarla. Falta de jurisdicción o competencia funcional: vale lo actuado, cae la sentencia.', trampa='Alegar como nulidad cualquier irregularidad, o alegarla después de haber actuado sin proponerla.', fuentes=['L1564']),
   L('M43l3', 'Recursos y procesos declarativos: verbal y verbal sumario', '''
**Reposición (art. 318):** contra autos, ante el mismo juez, motivada; en audiencia, verbalmente enseguida; fuera de ella, por escrito en **tres días**. El auto que la decide no tiene recursos, salvo puntos nuevos.

**Apelación (arts. 320 a 323):**
- Contra sentencias de primera instancia (salvo en equidad) y contra los **autos enlistados** en el art. 321: rechazo de la demanda, negativa de pruebas, rechazo o decisión de incidentes, decisión sobre nulidades, terminación del proceso, medidas cautelares, entre otros. El auto que **decreta** pruebas no está en la lista; el que las **niega**, sí.
- Oportunidad: en audiencia, verbal e inmediata; fuera de audiencia, **tres días** desde la notificación por estado. Contra sentencias se precisan **reparos concretos** al interponerla o en los tres días siguientes; si no se sustenta, se declara **desierta**. Quien no apeló puede **adherir** (art. 322).
- Efectos: **suspensivo** para sentencias sobre estado civil, las apeladas por ambas partes, las que niegan todas las pretensiones y las simplemente declarativas; **devolutivo** para las demás, pero **sin entregar dineros o bienes** hasta resolver; autos, por regla, devolutivo (art. 323).
- **No reformatio in pejus:** no se empeora la situación del apelante único (art. 328).

**Queja (arts. 352 y 353):** si se **deniega** la apelación, se interpone **en subsidio de la reposición** contra el auto que la negó; el superior decide si la concede.

**Proceso verbal (arts. 368, 372 y 373):** para todo asunto contencioso sin trámite especial. En la audiencia inicial la inasistencia injustificada hace **presumir ciertos** los hechos de la contraparte susceptibles de confesión y genera **multa de cinco SMLMV**; el juez intenta conciliar, sanea, fija el litigio y decreta pruebas.

**Verbal sumario (arts. 390 y 392):** **única instancia**; mínima cuantía, propiedad horizontal, alimentos, entre otros. Una sola audiencia; máximo **dos testimonios por hecho** y diez preguntas por parte; **no** se admiten reforma de la demanda, acumulación de procesos ni incidentes.

> Para recordarlo: **niega pruebas: apelable; decreta pruebas: reposición. Niegan la apelación: queja.**
''', rec='Tres días para reponer y para apelar fuera de audiencia. Sentencia que condena a pagar: efecto devolutivo, sin entregar dinero hasta resolver. Verbal sumario: única instancia, sin reforma ni incidentes.', trampa='Apelar un auto que no está en la lista del art. 321, o pedir apelación en un verbal sumario de única instancia.', fuentes=['L1564']),
   L('M43l4', 'Pertenencia, sucesión y jurisdicción voluntaria', '''
**Pertenencia (CGP, art. 375).** La pide quien adquirió por prescripción. **No procede** sobre bienes **imprescriptibles** o de **entidades de derecho público**: si la demanda versa sobre bienes de uso público, fiscales, baldíos u otros imprescriptibles, el juez la **rechaza de plano** o declara la **terminación anticipada**, por auto motivado y apelable. Los bienes de uso público no se prescriben en ningún caso (CC, art. 2519).

Garantías del trámite: certificado del registrador; emplazamiento de indeterminados; aviso a Superintendencia de Notariado y Registro, autoridad de tierras, Unidad para las Víctimas e IGAC; **valla**; curador ad litem; **inspección judicial personal y obligatoria** del juez.

**Baldíos (T-488 de 2014).** Ante un predio **rural sin titulares inscritos**, el juez debe verificar su naturaleza y pedir el concepto de la autoridad de tierras: los baldíos solo se adquieren por adjudicación del Estado (Ley 160 de 1994, art. 65), el ocupante no es poseedor y el juez civil no puede declarar pertenencia sobre ellos.

**Sucesión (arts. 487 a 509):**
- Apertura: se notifica a herederos conocidos y cónyuge o compañero y se emplaza a los demás; **sin herederos conocidos**, se notifica al **ICBF**; **siempre se informa a la DIAN** (art. 490).
- Cada heredero dice si acepta o repudia en veinte días (art. 492). El **repudio** de asignaciones de **incapaces o ausentes** es un incidente con intervención del **Ministerio Público y del defensor de familia** (art. 494).
- Inventarios: deudas sin título ejecutivo se incluyen solo si todos los herederos las aceptan (art. 501).
- Partición sin objeciones: **sentencia aprobatoria no apelable**; pero el juez ordena **rehacerla** si no está conforme a derecho y el cónyuge o algún heredero es **incapaz o ausente y carece de apoderado** (art. 509).

**Jurisdicción voluntaria (arts. 577 a 581):** asuntos sin contraparte, como la **licencia** para enajenar bienes de un menor, la designación de guardadores, la declaración de ausencia y la adjudicación de apoyos promovida por el titular. En los numerales 1 a 8 del art. 577 se **notifica al Ministerio Público** (art. 579). La licencia **caduca** si no se usa en **seis meses** (art. 581).

> Para recordarlo: **imprescriptible o baldío: rechazo o terminación; incapaz que repudia: incidente con procurador y defensor.**
''', rec='Art. 375: no hay pertenencia sobre bienes imprescriptibles ni de entidades públicas; inspección judicial obligatoria. Predio rural sin titulares: verificar si es baldío (T-488 de 2014). Sucesión: ICBF si no hay herederos; DIAN siempre.', trampa='Tratar a un ocupante de baldío como poseedor, o creer que la sentencia aprobatoria de la partición sin objeciones es apelable.', fuentes=['L1564', 'T488', 'CCIV']),
   L('M43l5', 'Capacidad legal (Ley 1996 de 2019) y prescripción', '''
**El cambio de paradigma.** La Ley 1996 de 2019 (26 de agosto de 2019) parte de que **todas las personas con discapacidad mayores de edad tienen capacidad legal** en igualdad de condiciones, usen o no apoyos; la discapacidad **nunca** es motivo para restringirla (art. 6). Desde su promulgación está **prohibido iniciar procesos de interdicción o inhabilitación** (art. 53), y los que estaban en curso se suspendieron (art. 55).

**Los mecanismos (art. 9):**

| Mecanismo | Quién | Dónde |
|---|---|---|
| Acuerdo de apoyos | La persona y quienes ella elija | Notario o centro de conciliación; máximo cinco años (arts. 15 a 18) |
| Adjudicación judicial promovida por el titular | La propia persona | Juez de familia, jurisdicción voluntaria (art. 32; CGP, art. 586) |
| Adjudicación promovida por un tercero | Excepcional | Verbal sumario; solo en beneficio exclusivo de la persona y si está **absolutamente imposibilitada** para manifestar su voluntad **por cualquier medio** (CGP, art. 396) |

**Reglas que deciden casos:** prima la **voluntad y preferencias** de la persona; su participación es indispensable; se garantizan **ajustes razonables** (art. 34). Si hay sentencia de apoyos y la persona celebra el acto sin usarlos, el acto es **anulable con nulidad relativa** (art. 39). Los apoyos solo **representan** con mandato expreso (art. 48). El **Ministerio Público** recibe traslado de diez días en ambos procesos, vela por los derechos de la persona y vigila el cumplimiento de la sentencia (art. 40). Las sentencias de interdicción anteriores se revisan; en firme la revisión, la persona se tiene como **plenamente capaz** (art. 56).

**Prescripción y caducidad en lo civil:**
- Adquisitiva **ordinaria**: tres años muebles, **cinco** inmuebles, y se **suspende** a favor de menores (CC, arts. 2529 y 2530). **Extraordinaria**: **diez** años y **no se suspende** (art. 2532).
- Extintiva: acción **ejecutiva** cinco años, **ordinaria** diez, desde la exigibilidad (arts. 2535 y 2536). Se interrumpe **naturalmente** por reconocimiento del deudor o **civilmente** por la demanda (art. 2539); interrumpida, el término se reinicia.
- La prescripción **debe alegarse**: el juez no la declara de oficio (CC, art. 2513; CGP, art. 282). La **caducidad**, en cambio, se verifica de oficio: es causal de rechazo de la demanda (CGP, art. 90).
- La demanda interrumpe la prescripción si el admisorio se notifica al demandado **dentro del año** siguiente a la notificación al demandante (CGP, art. 94).

> Para recordarlo: **nadie pierde su capacidad por la discapacidad; la prescripción se alega, la caducidad se declara.**
''', rec='Ley 1996: capacidad plena, prohibición de interdicción, apoyos por acuerdo o por juez; tercero solo si hay imposibilidad absoluta por cualquier medio. Prescripción: se alega; extraordinaria de diez años sin suspensión.', trampa='Admitir una «adjudicación» pedida por la familia de quien sí se comunica, o declarar de oficio una prescripción que nadie alegó.', fuentes=['L1996', 'L1564', 'CCIV']),
  ],
  T('El procurador en lo civil', T('!Funciones (CGP, art. 46)', 'Entidad territorial parte', 'Concepto en allanamiento o transacción', 'Defensor de incapaces'),
    T('!Nulidades', 'Taxativas (art. 133)', 'Alega el afectado', 'Saneamiento (art. 136)'),
    T('!Recursos', 'Reposición', 'Apelación y efectos', 'Queja'),
    T('!Procesos', 'Pertenencia y baldíos', 'Sucesión', 'Jurisdicción voluntaria', 'Verbal sumario'),
    T('!Capacidad y tiempo', 'Ley 1996: apoyos', 'Prescripción adquisitiva y extintiva', 'Caducidad')),
  [MQ('M43q01', 'En el Juzgado Primero Civil del Circuito de Yopal, Rubén Cachay demanda la pertenencia de «La Esperanza», un predio rural de 18 hectáreas de sabana que dice poseer desde 2009 con ganado y cercas. El registrador certifica que el inmueble no tiene titulares de derechos reales inscritos y que su folio se abrió con una escritura de venta de mejoras. El juez ya emplazó a indeterminados y se instaló la valla. El procurador judicial interviene en defensa del patrimonio público.',
     'Con base en el numeral 4 del artículo 375 del CGP y en la sentencia T-488 de 2014 de la Corte Constitucional, la solicitud más adecuada del procurador judicial en este punto es',
     ('que se pida concepto a la autoridad de tierras sobre la naturaleza del predio y, si es baldío, se declare la terminación anticipada del proceso', 'Correcto. Sin titulares inscritos el predio rural se presume baldío: el juez debe verificar su naturaleza y, si lo es, terminar el proceso (art. 375, num. 4).'),
     [('que se dicte sentencia de pertenencia, porque quien posee más de diez años un inmueble rural sin dueño inscrito adquiere por prescripción extraordinaria', 'Los baldíos no se adquieren por prescripción; su ocupante no es poseedor.'),
      ('que siga el trámite, porque el emplazamiento de indeterminados y la valla bastan para vincular a la Nación, que puede oponerse si tiene interés en el bien', 'El emplazamiento no suple el deber del juez de verificar si el bien es imprescriptible.'),
      ('que se declare la nulidad por falta de jurisdicción, porque toda controversia sobre la propiedad de predios rurales corresponde al juez administrativo', 'No existe esa regla: el juez civil conoce de la pertenencia, pero no puede declararla sobre baldíos.')],
     'CGP, art. 375, num. 4; Corte Constitucional, T-488 de 2014', lib='T488', d=3, b=5, f='mejor', r='Predio rural sin titulares inscritos: presunción de baldío y verificación antes de fallar.'),

   MQ('M43q02', 'Mismo predio de Yopal, pero ahora el certificado del registrador muestra una cadena de compraventas inscritas desde 1958 y como última titular del dominio a Graciela Moreno, ya fallecida, cuyos herederos no han abierto la sucesión. Rubén dirigió la demanda solo contra personas indeterminadas. Su apoderada pide que se dicte sentencia porque el emplazamiento y la valla ya se cumplieron y nadie se opuso.',
     'Conforme al numeral 5 del artículo 375 y al numeral 8 del artículo 133 del CGP, el procurador judicial debe advertir al juez que',
     ('la demanda también debe dirigirse contra los herederos de la titular inscrita, y que fallar sin vincularlos expone la sentencia a una nulidad', 'Correcto. Si el certificado muestra un titular de derecho real, la demanda se dirige contra él o, si murió, contra sus herederos; omitirlos es indebida notificación.'),
     [('el predio se presume baldío y el proceso debe terminar, porque toda tierra rural de sabana pertenece a la Nación mientras no se pruebe su adjudicación', 'Con titulares inscritos no se presenta el supuesto de la T-488 de 2014, que parte de la ausencia de titulares.'),
      ('puede fallarse de inmediato, porque el emplazamiento de personas indeterminadas cubre a los herederos de cualquier titular inscrito que haya fallecido', 'El emplazamiento de indeterminados no reemplaza la citación de quien figura como titular ni de sus herederos.'),
      ('el proceso debe suspenderse hasta que se tramite la sucesión, porque no puede demandarse a los herederos mientras no exista partición aprobada', 'No hay esa prejudicialidad: los herederos pueden ser demandados sin que exista partición.')],
     'CGP, arts. 133, num. 8, y 375, num. 5', lib='L1564', d=3, b=4, f='contrastado', r='Titular inscrito: la demanda va contra él o sus herederos; el emplazamiento no lo suple.'),

   MQ('M43q03', 'Ante el Juzgado Segundo Civil del Circuito de Montería, Abelardo Pacheco demanda al municipio de Montería para que se declare que adquirió por prescripción extraordinaria 400 metros cuadrados de un parque de barrio, donde levantó un taller hace catorce años sin que nadie lo perturbara. El folio registra el lote como zona de cesión destinada a parque. El municipio no contestó, el juez admitió la demanda y fijó fecha para la audiencia inicial.',
     'Teniendo en cuenta el artículo 2519 del Código Civil y el numeral 4 del artículo 375 del CGP, el procurador judicial que interviene en el proceso debe solicitar',
     ('que se declare la terminación anticipada del proceso, porque el lote es un bien de uso público y ningún tiempo de ocupación permite adquirirlo', 'Correcto. Los bienes de uso público no se prescriben en ningún caso; advertido el error, el juez termina anticipadamente el proceso.'),
     [('que se dicte sentencia favorable al demandante, porque el silencio del municipio y los catorce años superan el término de la prescripción extraordinaria', 'El silencio de la entidad no vuelve prescriptible un bien de uso público.'),
      ('que se suspenda el proceso hasta que el concejo desafecte el parque, porque solo así podrá reconocerse la posesión que el demandante ya cumplió', 'La ocupación de un bien de uso público no es posesión útil para prescribir.'),
      ('que se declare la nulidad de lo actuado por no agotarse la conciliación, porque es requisito de procedibilidad en todo proceso contra un municipio', 'La pertenencia no exige conciliación previa y ese no es el defecto del caso.')],
     'Código Civil, art. 2519; CGP, art. 375, num. 4', lib='L1564', d=3, b=5, f='mejor', r='Bien de uso público: imprescriptible; rechazo o terminación anticipada.'),

   MQ('M43q04', 'En el Juzgado Promiscuo Municipal de Ventaquemada (Boyacá), cerca de Tunja, se tramita la pertenencia de una casa campesina contra los herederos indeterminados de su antiguo dueño. El procurador judicial interviene en defensa del orden jurídico. En la audiencia de instrucción el juez anuncia que no hará la inspección judicial, porque un dictamen pericial ya describe linderos y construcciones, y que dictará sentencia en esa misma diligencia.',
     'Según el numeral 9 del artículo 375 y el numeral 5 del artículo 133 del CGP, frente al anuncio del juez el procurador judicial debe',
     ('pedir que el juez practique personalmente la inspección, porque es una prueba obligatoria y omitirla es causal de nulidad del proceso', 'Correcto. El juez debe practicar personalmente la inspección judicial; omitir una prueba obligatoria es nulidad, y el procurador debe alegarla en cuanto ocurre.'),
     [('aceptar la decisión, porque el dictamen pericial sobre linderos y construcciones sustituye la inspección cuando el juez lo considera suficiente', 'La ley exige la inspección personal; el dictamen no la reemplaza.'),
      ('proponer que se comisione al inspector de policía del municipio, porque la inspección en la pertenencia puede delegarse si el juez tiene audiencias pendientes', 'El numeral 9 exige que el juez la practique personalmente.'),
      ('guardar silencio y esperar la sentencia, porque solo después de dictada puede alegarse la omisión de una prueba como causal de nulidad del proceso', 'Callar y seguir actuando sanea la nulidad; debe alegarse en cuanto se presenta.')],
     'CGP, arts. 133, num. 5, y 375, num. 9', lib='L1564', d=3, b=5, f='mejor', r='Pertenencia: inspección judicial personal y obligatoria; omitirla es nulidad.'),

   MQ('M43q05', 'El departamento de La Guajira demandó en proceso verbal reivindicatorio a una sociedad hotelera para que le restituya un lote de su propiedad que ocupa sin título. El Juzgado Tercero Civil del Circuito de Riohacha tramitó todo el proceso sin citar al Ministerio Público y, terminada la audiencia de instrucción, fijó fecha para dictar sentencia. El procurador judicial se entera por la consulta del estado del proceso y revisa el expediente antes de esa fecha.',
     'De acuerdo con los artículos 46, 133, 134 y 135 del CGP, la actuación más ajustada del procurador judicial es',
     ('alegar la nulidad por no haber sido citado, antes de la sentencia, expresando la causal, los hechos y su legitimación para proponerla', 'Correcto. Si una entidad territorial es parte, su citación es obligatoria; la falta de citación es nulidad del art. 133, num. 8, que el afectado alega antes de la sentencia.'),
     [('pedir que se dicte sentencia y luego apelarla, porque la falta de citación del Ministerio Público solo puede discutirse en la segunda instancia', 'La nulidad se alega en cuanto se conoce; actuar sin alegarla la sanea.'),
      ('abstenerse de actuar, porque en un proceso entre un departamento y un particular la intervención del Ministerio Público es facultativa', 'Si una entidad territorial es parte, la intervención es obligatoria (art. 46, num. 4, lit. a).'),
      ('pedir que el juez declare de oficio la nulidad de todo el proceso, porque la falta de citación del Ministerio Público es insaneable', 'No es insaneable: solo la alega el afectado y se sanea si actúa sin proponerla.')],
     'CGP, arts. 46, num. 4, lit. a, 133, num. 8, 134 y 135', lib='L1564', d=3, b=5, f='mejor', r='Entidad territorial parte sin citar al Ministerio Público: nulidad que el procurador alega antes de la sentencia.'),

   MQ('M43q06', 'Mismo proceso de Riohacha, pero el procurador judicial, al enterarse, presentó un memorial pidiendo que se decretara una inspección al lote y asistió a la audiencia de instrucción, donde interrogó al representante del hotel. Una semana después propone la nulidad por no haber sido citado desde la admisión de la demanda. El apoderado del hotel pide que la solicitud se rechace de plano.',
     'Conforme a los artículos 135 y 136 del CGP, el juez debe decidir que la solicitud de nulidad del procurador judicial',
     ('se rechaza de plano, porque el procurador actuó en el proceso sin alegarla y con ello la nulidad quedó saneada', 'Correcto. No puede alegar la nulidad quien actuó después sin proponerla; la nulidad saneada se rechaza de plano.'),
     [('prospera, porque la falta de citación del Ministerio Público es una causal insaneable que puede alegarse hasta antes de la sentencia', 'Las insaneables son las del numeral 2 del art. 133; esta se sanea.'),
      ('prospera en parte, porque solo se anula lo actuado antes de la primera intervención del procurador y se conserva todo lo posterior', 'Al actuar sin alegarla, la nulidad quedó saneada por completo.'),
      ('debe tramitarse con pruebas, porque el rechazo de plano solo procede cuando la nulidad la propone una parte distinta del afectado', 'El rechazo de plano procede también frente a la nulidad ya saneada.')],
     'CGP, arts. 135 y 136', lib='L1564', d=3, b=4, f='contrastado', r='Quien actúa sin alegar la nulidad la sanea; el juez la rechaza de plano.'),

   MQ('M43q07', 'En Florencia, un comerciante demandó ante el Juzgado Segundo Civil del Circuito al municipio por los daños que le causó la caída de un árbol del parque principal sobre su camioneta. Nadie cuestionó la jurisdicción, se practicaron pruebas con plena contradicción y el juez civil condenó al municipio. El procurador judicial apeló y, ya en segunda instancia, advierte que la pretensión es de responsabilidad extracontractual de una entidad pública.',
     'Según el artículo 104 del CPACA y el artículo 138 del CGP, el procurador judicial debe pedir al tribunal que',
     ('declare la falta de jurisdicción, invalide la sentencia, conserve lo actuado y remita el expediente al juez administrativo', 'Correcto. La responsabilidad extracontractual de una entidad pública es de lo contencioso administrativo; declarada la falta de jurisdicción, lo actuado vale, pero la sentencia se invalida.'),
     [('confirme la condena, porque al no proponerse la excepción de falta de jurisdicción esta quedó saneada en favor del juez civil que conoció', 'La falta de jurisdicción no se purga con el silencio: el art. 138 ordena invalidar la sentencia.'),
      ('declare la nulidad de todo el proceso desde la admisión, porque las pruebas recaudadas por un juez sin jurisdicción carecen de validez', 'Lo actuado conserva validez y la prueba practicada con contradicción se aprovecha.'),
      ('revoque la condena y absuelva al municipio, porque escoger una vía equivocada extingue la pretensión de reparación del demandante', 'La vía errada no extingue la pretensión: el expediente se remite al competente.')],
     'CPACA, art. 104; CGP, art. 138', lib='L1564', d=3, b=5, f='quepasa', r='Falta de jurisdicción: vale lo actuado, cae la sentencia y se remite al competente.'),

   MQ('M43q08', 'En el Juzgado Cuarto Civil del Circuito de Cartagena, el distrito demanda a una constructora particular para que le restituya un lote fiscal que ocupa sin título. Fuera de audiencia, por auto escrito, el juez negó la medida cautelar de inscripción de la demanda que pidió el procurador judicial. El auto se notificó por estado el jueves 6 de mayo de 2027. El lunes 10 de mayo de 2027 es festivo. El procurador quiere apelar.',
     'Según los artículos 118, 321 y 322 del CGP, el último día para que el procurador judicial interponga la apelación es',
     ('el miércoles 12 de mayo de 2027, porque son tres días hábiles desde el día siguiente a la notificación por estado', 'Correcto. Viernes 7 (día 1), lunes 10 festivo, martes 11 (día 2) y miércoles 12 (día 3).'),
     [('el lunes 10 de mayo de 2027, porque los tres días se cuentan en días calendario desde el día siguiente a la notificación por estado', 'Los términos de días son hábiles; el lunes 10 además es festivo.'),
      ('el martes 11 de mayo de 2027, porque el festivo cuenta como día del término cuando cae dentro de los tres días para recurrir', 'Los festivos no se cuentan en los términos de días.'),
      ('el jueves 13 de mayo de 2027, porque la apelación de autos se interpone dentro de los cinco días siguientes a su notificación', 'Fuera de audiencia el plazo es de tres días, no de cinco.')],
     'CGP, arts. 118, 321 y 322', lib='L1564', d=3, b=3, f='cuando', r='Apelación fuera de audiencia: tres días hábiles desde la notificación por estado.'),

   MQ('M43q09', 'En el proceso verbal que el municipio de Dosquebradas sigue contra una empresa privada de transporte cuyo camión derribó varios semáforos, ante el Juzgado Quinto Civil del Circuito de Pereira, el juez decretó en la audiencia inicial un dictamen pericial pedido por la empresa sobre el valor de los semáforos. El procurador judicial considera que la prueba es impertinente porque ese valor ya fue admitido por la empresa en la contestación.',
     'Con fundamento en los artículos 318 y 321 del CGP, el recurso que procede contra el auto que decretó el dictamen y la forma de proponerlo es',
     ('la reposición, interpuesta verbalmente en la misma audiencia, porque el auto que decreta pruebas no está entre los autos apelables', 'Correcto. El art. 321 enlista el auto que niega pruebas, no el que las decreta; en audiencia, la reposición se propone verbalmente enseguida.'),
     [('la apelación en el efecto devolutivo, porque todo auto que se pronuncia sobre pruebas es apelable ante el superior funcional del juez', 'Solo el que niega el decreto o la práctica de pruebas está en la lista del art. 321.'),
      ('la reposición por escrito dentro de los tres días siguientes a la audiencia, porque los recursos contra autos nunca se proponen en forma verbal', 'En audiencia, la reposición se interpone verbalmente, inmediatamente después del auto.'),
      ('la apelación en subsidio de la reposición, porque el superior puede revisar cualquier auto si antes el juez tuvo ocasión de reconsiderarlo', 'La apelación subsidiaria solo procede si el auto es apelable.')],
     'CGP, arts. 318 y 321', lib='L1564', d=3, b=4, f='mejor', r='Decreta pruebas: solo reposición. Niega pruebas: apelable.'),

   MQ('M43q10', 'En Cúcuta, el procurador judicial apeló el auto que negó la nulidad que propuso en un proceso verbal promovido por el departamento de Norte de Santander contra un particular. El juez, por auto escrito, se negó a conceder la apelación porque, en su criterio, las decisiones sobre nulidades solo admiten reposición. Ese auto se notificó por estado ayer.',
     'Según los artículos 321, 352 y 353 del CGP, la actuación procedente del procurador judicial para que el superior revise la negativa del juez es',
     ('interponer reposición contra el auto que denegó la apelación y, en subsidio, el recurso de queja ante el superior', 'Correcto. El auto que resuelve sobre una nulidad es apelable; si se niega la apelación, procede la queja en subsidio de la reposición.'),
     [('presentar directamente la queja ante el tribunal, porque este recurso se formula ante el superior sin pasar por el juez que negó la apelación', 'La queja se interpone en subsidio de la reposición contra el auto que denegó la apelación.'),
      ('formular de nuevo la apelación con mejores argumentos, porque el juez debe concederla si el recurrente la sustenta con mayor precisión', 'Reiterar la apelación no es el mecanismo previsto; lo es la queja.'),
      ('presentar una acción de tutela contra el auto, porque la negativa a conceder un recurso no tiene mecanismo ordinario de impugnación', 'Existe la queja; la tutela es subsidiaria.')],
     'CGP, arts. 321, 352 y 353', lib='L1564', d=3, b=4, f='quesigue', r='Niegan la apelación: reposición y, en subsidio, queja.'),

   MQ('M43q11', 'El Juzgado Décimo Civil del Circuito de Medellín condenó a una sociedad privada de transporte a pagar $640 millones al municipio de Bello por los daños que uno de sus buses causó a un puente vehicular. Solo la sociedad apeló. El municipio pide al juez que, mientras se decide el recurso, le entregue los dineros que se embargaron a la sociedad durante el proceso. El juez pide la opinión del procurador judicial.',
     'Conforme al artículo 323 del CGP, el procurador judicial debe advertir que la apelación de esta sentencia se concede',
     ('en el efecto devolutivo, pero que los dineros embargados no pueden entregarse al municipio hasta que se resuelva la apelación', 'Correcto. La sentencia condenatoria se apela en el devolutivo, pero no se entregan dineros u otros bienes hasta resolver el recurso.'),
     [('en el efecto suspensivo, porque toda sentencia que condena a un particular a pagar a una entidad pública suspende su cumplimiento', 'El suspensivo es para estado civil, apelación de ambas partes, negativa total y sentencias declarativas.'),
      ('en el efecto devolutivo, por lo que el juez debe entregar de inmediato los dineros al municipio, titular del patrimonio público afectado', 'El art. 323 prohíbe entregar dineros u otros bienes hasta que se resuelva la apelación.'),
      ('en el efecto suspensivo solo para las costas, porque las demás órdenes de pago a entidades públicas se cumplen sin esperar el recurso', 'No hay esa división: el efecto es devolutivo y no se entregan dineros hasta resolver.')],
     'CGP, art. 323', lib='L1564', d=3, b=4, f='quepasa', r='Sentencia condenatoria apelada: devolutivo, sin entregar dinero hasta resolver.'),

   MQ('M43q12', 'El Juzgado Primero Civil del Circuito de Barrancabermeja condenó a un particular a pagar al distrito $90 millones por los daños que causó a una ambulancia en un choque, aunque el distrito pidió $210 millones con un dictamen que el juez no valoró. Solo el particular apeló. La apelación acaba de concederse y el expediente aún no se ha remitido al tribunal. El jefe jurídico del distrito consulta al procurador judicial.',
     'Según los artículos 322 y 328 del CGP, el procurador judicial debe explicar al jefe jurídico del distrito que',
     ('el distrito aún puede adherir al recurso en lo que la sentencia le fue desfavorable y que, sin adhesión, el tribunal no podrá aumentar la condena', 'Correcto. La parte que no apeló puede adherir; sin adhesión rige la prohibición de reformar en perjuicio del apelante único.'),
     [('el tribunal puede aumentar la condena de oficio, porque al tratarse de patrimonio público el superior revisa la sentencia sin ningún límite', 'Con apelante único, el superior no puede hacer más desfavorable su situación (art. 328).'),
      ('el distrito perdió toda posibilidad de mejorar la condena, porque quien no apela dentro de los tres días queda conforme con todo el fallo', 'La parte que no apeló puede adherir al recurso de la otra.'),
      ('el distrito debe interponer el recurso de queja, porque es la vía para que el vencido que no apeló pida al superior revisar la sentencia', 'La queja procede solo cuando se deniega la apelación.')],
     'CGP, arts. 322 y 328', lib='L1564', d=3, b=4, f='quepasa', r='Quien no apeló puede adherir; sin adhesión, no se agrava la situación del apelante único.'),

   MQ('M43q13', 'En el Juzgado Segundo Civil Municipal de Santa Marta, la copropiedad de un edificio demanda por el proceso verbal sumario al distrito, dueño de un local, por el uso de una zona común; por eso interviene el procurador judicial. En la audiencia, el apoderado del edificio pide reformar la demanda para incluir otra pretensión, solicita cinco testimonios sobre el mismo hecho y anuncia que, si pierde, apelará la sentencia.',
     'Conforme a los artículos 390 y 392 del CGP, sobre las tres peticiones del apoderado el procurador judicial debe sostener que en este proceso',
     ('no cabe la reforma, solo pueden decretarse dos testimonios por ese hecho y la sentencia será de única instancia', 'Correcto. En el verbal sumario la reforma es inadmisible, no se decretan más de dos testimonios por hecho y no hay segunda instancia.'),
     [('cabe la reforma antes de la audiencia, se decretan todos los testimonios y la sentencia será apelable ante el juez del circuito', 'En el verbal sumario la reforma es inadmisible, hay límite de testigos y no hay apelación.'),
      ('la reforma solo cabe si el distrito la acepta, se decretan tres testimonios y la apelación se concede en el efecto devolutivo', 'No hay reforma ni apelación; el límite es de dos testimonios por hecho.'),
      ('cabe la reforma por ser parte una entidad pública, se decretan los cinco testimonios y la sentencia se consulta ante el superior', 'Que una parte sea una entidad territorial no cambia las reglas del verbal sumario.')],
     'CGP, arts. 390 y 392', lib='L1564', d=2, b=3, f='comprension', r='Verbal sumario: única instancia, sin reforma ni incidentes, dos testimonios por hecho.'),

   MQ('M43q14', 'El departamento del Quindío demandó en Armenia, en proceso verbal, a una empresa privada de carga cuyo tractocamión derribó una baranda y una pila de un puente sobre el río Quindío. El dictamen aportado tasa la reparación en $310 millones. Antes de la audiencia, el apoderado del departamento y la empresa presentan una transacción por $45 millones, sin ningún estudio que explique la rebaja. El juez pide concepto al procurador judicial.',
     'De acuerdo con el literal b del numeral 4 del artículo 46 del CGP, frente a la transacción presentada el procurador judicial debe',
     ('rendir concepto desfavorable por lesionar el patrimonio público, sabiendo que la ley califica ese concepto como no obligatorio', 'Correcto. El Ministerio Público rinde concepto, no obligatorio, cuando la entidad territorial transige; aquí la rebaja no tiene soporte frente al dictamen.'),
     [('abstenerse de conceptuar, porque la transacción es un acto dispositivo de las partes que el Ministerio Público no puede controvertir', 'El art. 46 ordena rendir concepto cuando la entidad territorial transige.'),
      ('rendir concepto favorable, porque toda transacción que termina un litigio es preferible a la sentencia y ahorra al departamento los costos', 'El concepto debe valorar el patrimonio público; aquí la rebaja carece de soporte.'),
      ('rendir concepto desfavorable y anular él mismo el acuerdo, porque el concepto del Ministerio Público obliga al juez a negar la transacción', 'El concepto no es obligatorio y el procurador no anula actos; decide el juez.')],
     'CGP, art. 46, num. 4, lit. b', lib='L1564', d=3, b=5, f='mejor', r='Transacción de una entidad territorial: concepto del Ministerio Público, no obligatorio.'),

   MQ('M43q15', 'En la sucesión de Ernesto Barrera ante el Juzgado Primero de Familia de Sogamoso, Valeria, de nueve años, hereda por representación de su padre fallecido. Su madre presenta un escrito en el que repudia la asignación de la niña porque, según dice, la herencia tiene más deudas que bienes; no aporta inventario ni avalúo. El juez está por aceptar el repudio con un auto de trámite y el procurador judicial revisa el expediente.',
     'Según el artículo 494 del CGP, sobre el repudio de la asignación de la niña el procurador judicial debe pedir que',
     ('la solicitud se tramite como incidente con intervención del Ministerio Público y del defensor de familia, y que se decida por auto apelable', 'Correcto. El repudio de asignaciones de incapaces o ausentes se tramita como incidente con el Ministerio Público y el defensor de familia; el auto es apelable en el efecto diferido.'),
     [('se acepte el escrito de la madre sin más trámite, porque quien ejerce la patria potestad puede repudiar libremente las herencias de sus hijos', 'El repudio en nombre de un incapaz exige el incidente con intervención del Ministerio Público y del defensor de familia.'),
      ('se rechace de plano el escrito, porque los menores de edad no pueden repudiar herencias y siempre se entiende que aceptan con beneficio de inventario', 'La ley sí prevé el repudio de asignaciones de incapaces, con un trámite especial.'),
      ('la madre inicie un proceso separado de jurisdicción voluntaria, porque el juez de la sucesión carece de competencia para decidir sobre el repudio', 'El repudio se decide dentro de la sucesión, como incidente.')],
     'CGP, art. 494', lib='L1564', d=3, b=4, f='quesigue', r='Repudio de incapaces o ausentes: incidente con Ministerio Público y defensor de familia.'),

   MQ('M43q16', 'En la sucesión de los esposos Liévano ante el Juzgado de Familia de Garzón, uno de los cuatro hijos, Mauricio, está desaparecido desde 2019 y no tiene apoderado. El partidor adjudica a los otros tres las casas urbanas y a Mauricio un lote rural inundable, de valor muy inferior a su cuota. Nadie objeta la partición en el traslado y los tres herederos presentes piden la sentencia aprobatoria. El procurador judicial asiste a la audiencia.',
     'Conforme a los artículos 507 y 509 del CGP, frente a la partición sin objeciones el procurador judicial debe solicitar que',
     ('el juez ordene rehacer la partición, porque no está conforme a derecho y uno de los herederos está ausente y carece de apoderado', 'Correcto. Aun sin objeciones, el juez ordena rehacer la partición si no está conforme a derecho y un heredero es incapaz o ausente sin apoderado (art. 509).'),
     [('se apruebe la partición, porque al no haberse objetado en el traslado el juez debe dictar sentencia aprobatoria sin revisar su contenido', 'El art. 509 obliga a revisar la partición cuando hay herederos ausentes sin apoderado.'),
      ('se apruebe la partición y luego se apele la sentencia, porque el Ministerio Público puede recurrirla aunque los herederos no la hayan objetado', 'La sentencia aprobatoria sin objeciones no es apelable; el control se hace antes.'),
      ('se suspenda la sucesión hasta que se declare la muerte presunta de Mauricio, porque no puede adjudicarse cuota a un heredero desaparecido', 'La desaparición no impide adjudicar; lo que exige es proteger su cuota en la partición.')],
     'CGP, arts. 507 y 509', lib='L1564', d=3, b=5, f='mejor', r='Partición sin objeciones con heredero ausente sin apoderado: si no está conforme a derecho, se rehace.'),

   MQ('M43q17', 'En Quibdó, el acreedor de Ramiro Palacios, fallecido sin cónyuge ni hijos conocidos, pide abrir su sucesión para cobrar un crédito. Denuncia como bienes una casa y un depósito bancario. Nadie se ha presentado como heredero. El Juzgado Civil Municipal declara abierto el proceso y ordena emplazar a quienes se crean con derecho. El procurador judicial revisa el auto de apertura.',
     'De acuerdo con el artículo 490 del CGP, en el auto de apertura de esta sucesión el juez también debía ordenar',
     ('notificar al ICBF o a las entidades con vocación legal, por no conocerse herederos, e informar en todo caso a la DIAN', 'Correcto. Sin herederos conocidos se notifica al ICBF o a las entidades con vocación legal, y siempre se informa a la DIAN.'),
     [('declarar vacantes los bienes y entregarlos al municipio, porque si nadie se presenta como heredero el acreedor no puede abrir la sucesión', 'El acreedor puede pedir la apertura; la vocación del ICBF se garantiza con su notificación.'),
      ('notificar solo a la Superintendencia de Notariado, porque es la entidad que custodia los bienes de quien muere sin herederos conocidos', 'La norma ordena notificar al ICBF y avisar a la DIAN.'),
      ('suspender la apertura hasta que vuelvan los emplazados, porque sin herederos el juez no puede designar un curador para la herencia', 'El emplazamiento no suspende la apertura ni impide las notificaciones de ley.')],
     'CGP, art. 490', lib='L1564', d=2, b=3, f='comprension', r='Sucesión sin herederos conocidos: ICBF; DIAN, siempre.'),

   MQ('M43q18', 'En la audiencia de inventarios y avalúos de la sucesión de Hernán Daza, en el Juzgado de Familia de Valledupar, un proveedor pide incluir en el pasivo $95 millones por insumos agrícolas, con una relación de remisiones sin firma del causante. Dos de los tres herederos aceptan la deuda. La tercera heredera, una adolescente representada por su madre, se opone expresamente. El procurador judicial interviene por la menor.',
     'Según el artículo 501 del CGP, sobre la inclusión de esa deuda en el pasivo el procurador judicial debe sostener que',
     ('no puede incluirse, porque no consta en título ejecutivo y para ello todos los herederos debían aceptarla expresamente en la audiencia', 'Correcto. Las deudas sin título ejecutivo solo entran al pasivo si todos los herederos las aceptan expresamente.'),
     [('debe incluirse, porque la aceptación de la mayoría de los herederos basta para obligar a la sucesión frente a deudas de menor cuantía', 'La regla exige la aceptación de todos, no de la mayoría.'),
      ('debe incluirse solo en la cuota de los dos herederos que la aceptaron, porque cada uno responde por las deudas en proporción a lo que admite', 'La norma no prevé un pasivo parcial por heredero: sin aceptación de todos, no se incluye.'),
      ('debe incluirse, porque la oposición de la madre de la adolescente carece de efecto sin autorización del defensor de familia', 'La heredera, por medio de su representante, puede oponerse; su oposición impide la inclusión.')],
     'CGP, art. 501, num. 1', lib='L1564', d=3, b=4, f='quepasa', r='Deuda sin título ejecutivo: solo al pasivo si todos los herederos la aceptan.'),

   MQ('M43q19', 'En octubre de 2026, los tres hijos de Aníbal Rentería, de 81 años, con alzhéimer avanzado, presentan ante el Juzgado de Familia de Turbo una demanda de interdicción para que se designe curador a uno de ellos y pueda vender una finca. Afirman que su padre ya no reconoce a nadie ni responde por ningún medio. El juez corre traslado al procurador judicial antes de decidir sobre la admisión.',
     'Conforme al artículo 53 de la Ley 1996 de 2019 y al artículo 396 del CGP modificado por su artículo 38, el procurador judicial debe advertir que',
     ('no puede iniciarse la interdicción y que, si se prueba que el padre no puede expresar su voluntad por ningún medio, cabe la adjudicación de apoyos', 'Correcto. Está prohibido iniciar interdicciones; la vía excepcional es la adjudicación de apoyos promovida por un tercero, en beneficio exclusivo de la persona.'),
     [('debe admitirse la interdicción, porque la prohibición de la Ley 1996 solo se aplica a las personas con discapacidad que todavía pueden comunicarse con ayuda de apoyos', 'La prohibición es general: no pueden iniciarse procesos de interdicción.'),
      ('debe admitirse la demanda como interdicción provisional, porque la venta urgente de la finca autoriza al juez a designar un curador mientras tanto', 'La ley no prevé interdicciones provisionales; la figura desapareció.'),
      ('la familia debe acudir a un notario para firmar un acuerdo de apoyos en nombre del padre, porque así se evita todo proceso judicial', 'El acuerdo de apoyos lo celebra la persona titular; nadie lo firma en su nombre.')],
     'Ley 1996 de 2019, arts. 38 y 53; CGP, art. 396', lib='L1996', d=3, b=5, f='mejor', r='Desde 2019 no hay interdicción; tercero solo pide apoyos si hay imposibilidad absoluta.'),

   MQ('M43q20', 'Ante el Juzgado de Familia de Zipaquirá, Lorena Castaño, de 34 años, con discapacidad intelectual, pide por sí misma que se le adjudiquen apoyos para comprar un apartamento con su indemnización. Quiere que la acompañe su prima y no su padre. El informe de valoración propone como apoyo al padre, porque administra el dinero de la familia. El juez corre traslado del informe al procurador judicial.',
     'Según el artículo 586 del CGP, modificado por el artículo 37 de la Ley 1996, y los artículos 32 y 40 de esa ley, el procurador judicial debe',
     ('pronunciarse en los diez días del traslado y pedir que se designe como apoyo a la prima, porque debe primar la voluntad y preferencia de Lorena', 'Correcto. En el traslado de diez días el Ministerio Público vela por los derechos de la persona; los apoyos deben responder a su voluntad y preferencias.'),
     [('pedir que se designe al padre, porque el informe de valoración es una prueba técnica que obliga al juez a escoger a la persona allí propuesta', 'El informe orienta, pero la decisión respeta la voluntad y preferencias del titular.'),
      ('pedir que se designe un curador para la compra, porque una persona con discapacidad intelectual no puede adquirir inmuebles por sí sola', 'La persona tiene capacidad legal plena; puede contar con apoyos, no con un curador.'),
      ('abstenerse de intervenir, porque en la jurisdicción voluntaria promovida por el titular no hay contraparte y el Ministerio Público no participa', 'La ley ordena el traslado al Ministerio Público y le asigna la vigilancia de estos procesos.')],
     'CGP, art. 586 (mod. Ley 1996 de 2019, art. 37); Ley 1996 de 2019, arts. 32 y 40', lib='L1996', d=3, b=5, f='mejor', r='Adjudicación de apoyos: prima la voluntad y preferencia de la persona.'),

   MQ('M43q21', 'Ante el Juzgado de Familia de Arauca, Yesenia Pérez demanda por el proceso verbal sumario la adjudicación de apoyos para su hermano Rodolfo, de 40 años, sordo de nacimiento, para administrar el arriendo de un local. Rodolfo se comunica con fluidez en lengua de señas colombiana, pero el juzgado no ha conseguido intérprete. En la audiencia, Yesenia afirma que «nadie entiende lo que él quiere» y el procurador judicial pide la palabra.',
     'Conforme al artículo 396 del CGP, modificado por el artículo 38 de la Ley 1996, y a los ajustes razonables de esa ley, el procurador judicial debe pedir',
     ('que se niegue la adjudicación promovida por la hermana, porque Rodolfo puede manifestar su voluntad, y que el juzgado garantice un intérprete', 'Correcto. La adjudicación por un tercero exige imposibilidad absoluta de manifestar la voluntad por cualquier medio; la falta de intérprete es una barrera que el juzgado debe remover.'),
     [('que se adjudiquen los apoyos pedidos, porque si el juzgado no consigue intérprete se entiende que Rodolfo no puede expresar su voluntad', 'La falta de intérprete es una barrera del juzgado, no una imposibilidad de la persona.'),
      ('que se designe a Yesenia como apoyo provisional, porque la sordera es una discapacidad que impide administrar bienes sin un representante legal designado', 'La discapacidad nunca restringe la capacidad legal; Rodolfo decide por sí mismo.'),
      ('que se suspenda el proceso hasta que Rodolfo aprenda a leer y escribir, porque solo la comunicación escrita prueba su voluntad', 'La voluntad puede expresarse por cualquier medio, incluida la lengua de señas.')],
     'CGP, art. 396 (mod. Ley 1996 de 2019, art. 38); Ley 1996 de 2019, arts. 6 y 34', lib='L1996', d=3, b=5, f='contrastado', r='Si la persona puede comunicarse por cualquier medio, un tercero no puede pedir que le adjudiquen apoyos.'),

   MQ('M43q22', 'En Caucasia, una sentencia ejecutoriada de 2024 adjudicó a Darío Mejía, persona con discapacidad psicosocial, un apoyo a cargo de su tía para la venta de inmuebles. En agosto de 2026, Darío vendió solo, sin la participación de su tía, una casa a un vecino por la mitad de su valor comercial. La tía acude a la Procuraduría Judicial de Caucasia y pregunta si la venta es válida.',
     'Según el artículo 39 de la Ley 1996 de 2019, el procurador judicial debe explicar que la venta celebrada por Darío',
     ('es anulable con nulidad relativa, porque Darío no utilizó el apoyo fijado en la sentencia para un acto allí especificado', 'Correcto. Si existe sentencia de apoyos ejecutoriada y la persona celebra sin ellos el acto especificado, el acto es anulable con nulidad relativa.'),
     [('es inexistente, porque la sentencia de apoyos trasladó a la tía la facultad de vender y Darío ya no podía disponer de sus bienes', 'Darío conserva su capacidad legal; el apoyo no lo sustituye.'),
      ('tiene nulidad absoluta, porque los actos de una persona con discapacidad psicosocial sin apoyo violan una norma de orden público', 'La consecuencia legal es la nulidad relativa, no la absoluta.'),
      ('es plenamente válida, porque la Ley 1996 reconoce la capacidad legal plena y el derecho a equivocarse sin ninguna consecuencia', 'Si hay sentencia de apoyos, usarlos para el acto fijado es requisito de validez.')],
     'Ley 1996 de 2019, art. 39', lib='L1996', d=3, b=4, f='quepasa', r='Acto celebrado sin el apoyo fijado en la sentencia: nulidad relativa.'),

   MQ('M43q23', 'En Mocoa, Nelly Jamioy fue declarada en interdicción en 2015 y su tío fue nombrado curador. Hoy trabaja, maneja su cuenta de ahorros y pide al Juzgado de Familia que revise su situación. El tío se opone y sostiene que mientras la sentencia de 2015 esté vigente él puede vender la finca de Nelly como curador. El procurador judicial debe intervenir en la revisión.',
     'Conforme al artículo 56 de la Ley 1996 de 2019, frente a la oposición del tío el procurador judicial debe sostener en la revisión que',
     ('la propia Nelly puede pedir la revisión y que, ejecutoriada la sentencia que la decida, se tendrá como persona con capacidad legal plena', 'Correcto. Las personas con sentencia de interdicción pueden pedir la revisión; firme la sentencia de revisión, se entienden con capacidad legal plena.'),
     [('solo el curador puede pedir la revisión, porque mientras la interdicción esté vigente Nelly carece de capacidad para actuar en el proceso', 'La ley permite a la propia persona pedir la revisión de su situación.'),
      ('la revisión solo puede terminar con la designación de apoyos, porque quien fue declarado interdicto conserva para siempre una capacidad limitada', 'La revisión determina si se requieren apoyos; la persona queda con capacidad plena.'),
      ('la revisión procede solo si el curador rinde antes cuentas de su gestión, porque así lo exige la ley para levantar toda interdicción', 'La ley no condiciona la revisión a la rendición previa de cuentas.')],
     'Ley 1996 de 2019, art. 56', lib='L1996', d=3, b=4, f='mejor', r='Interdicción anterior: la persona pide la revisión y queda con capacidad plena.'),

   MQ('M43q24', 'Ante el Juzgado Civil del Circuito de Magangué, Ovidio Arrieta demanda la pertenencia de una casa que posee sin título desde marzo de 2015. La dueña inscrita murió en 2019 y la heredaron sus dos nietos, hoy de 8 y 12 años, representados por su madre. Ella sostiene que la prescripción se suspendió a favor de los niños desde 2019 y que, por eso, no se han cumplido los diez años. El procurador judicial interviene.',
     'Según los artículos 2530 y 2532 del Código Civil, frente al argumento de la madre de los niños el procurador judicial debe sostener que',
     ('la prescripción extraordinaria no se suspende a favor de los menores, de modo que, si se prueban diez años de posesión, la pretensión prospera', 'Correcto. La suspensión a favor de incapaces opera en la prescripción ordinaria; la extraordinaria de diez años no se suspende.'),
     [('la prescripción se suspendió desde 2019, porque ninguna prescripción corre contra menores de edad mientras estén bajo la patria potestad de su madre', 'La suspensión no opera en la prescripción extraordinaria.'),
      ('la prescripción solo se suspende en favor del menor de doce años, porque el adolescente ya puede defender por sí mismo sus derechos', 'No hay esa distinción; además, la extraordinaria no se suspende.'),
      ('la demanda debe rechazarse, porque contra herederos menores solo cabe la prescripción ordinaria, que exige justo título y buena fe', 'Nada impide alegar la extraordinaria contra herederos menores.')],
     'Código Civil, arts. 2530 y 2532', lib='CCIV', d=3, b=4, f='quepasa', r='La extraordinaria de diez años no se suspende a favor de menores.'),

   MQ('M43q25', 'En Melgar, el municipio cobra en proceso verbal a un hotel privado $70 millones por los daños que una obra del hotel causó en 2013 a un colector de aguas lluvias. El hotel contestó la demanda sin proponer la prescripción y solo discutió el valor. En la audiencia, el juez anuncia que declarará de oficio la prescripción extintiva porque es evidente que pasaron más de diez años. El procurador judicial pide la palabra.',
     'Conforme al artículo 2513 del Código Civil y al artículo 282 del CGP, el procurador judicial debe advertir al juez que',
     ('no puede declarar la prescripción de oficio, porque quien quiera aprovecharse de ella debe alegarla y el hotel no lo hizo en la contestación', 'Correcto. La prescripción debe alegarse; el juez no la reconoce de oficio, a diferencia de otras excepciones.'),
     [('puede declararla de oficio, porque toda excepción de fondo que aparezca probada debe reconocerse aunque el demandado no la haya alegado en el proceso', 'La prescripción es una de las excepciones que deben alegarse en la contestación.'),
      ('debe declararla de oficio, porque se trata de una obligación a favor de una entidad pública y la prescripción protege el orden jurídico', 'Que el acreedor sea una entidad pública no autoriza declarar de oficio la prescripción.'),
      ('puede declararla de oficio, porque la prescripción y la caducidad son la misma figura y ambas se verifican sin necesidad de alegarlas', 'La caducidad se declara de oficio; la prescripción debe alegarse.')],
     'Código Civil, art. 2513; CGP, art. 282', lib='CCIV', d=3, b=4, f='mejor', r='La prescripción se alega; el juez no la declara de oficio.'),

   MQ('M43q26', 'El municipio de Funza demandó a una sociedad privada por los daños que uno de sus camiones causó a un puente el 15 de julio de 2016, conocidos ese mismo día. La demanda, de acción ordinaria, se presentó el 2 de junio de 2025 y el auto admisorio se notificó al demandante por estado el viernes 20 de junio de 2025. Por demoras del municipio, la sociedad fue notificada el lunes 3 de agosto de 2026 y propuso la excepción de prescripción.',
     'Según el artículo 94 del CGP y el artículo 2536 del Código Civil, el procurador judicial debe conceptuar que la excepción de prescripción',
     ('prospera, porque al notificarse a la sociedad después del año la demanda no interrumpió y los diez años vencieron el 15 de julio de 2026', 'Correcto. El año corría desde el 21 de junio de 2025 y terminaba el lunes 22 de junio de 2026 (el 20 fue sábado); la interrupción solo operó el 3 de agosto de 2026, ya vencido el término.'),
     [('no prospera, porque la sola presentación de la demanda el 2 de junio de 2025 interrumpió la prescripción, cualquiera que sea la fecha de notificación', 'La presentación interrumpe solo si el admisorio se notifica al demandado dentro del año.'),
      ('no prospera, porque el año del artículo 94 se cuenta en días hábiles y, por tanto, no había vencido cuando se notificó a la sociedad', 'El término de un año se cuenta por el calendario, no en días hábiles.'),
      ('prospera, pero solo si el municipio no prueba fuerza mayor, porque la carga de notificar dentro del año se presume cumplida por la entidad', 'No hay presunción en favor de la entidad; la demora fue suya.')],
     'CGP, arts. 94 y 118; Código Civil, art. 2536', lib='L1564', d=3, b=4, f='calculo', r='Si el admisorio no se notifica al demandado en el año, la interrupción opera solo con esa notificación.', v=True),

   MQ('M43q27', 'En Santander de Quilichao, el juez de familia concedió el 4 de noviembre de 2025, con notificación al Ministerio Público, licencia a los padres de Tomás, de 7 años, para vender un lote del niño y comprar con el producto una vivienda a su nombre. Los padres no encontraron comprador y ahora, en junio de 2026, presentan la licencia ante una notaría para firmar la venta. El notario consulta a la Procuraduría Judicial.',
     'Según los artículos 577, 579 y 581 del CGP, el procurador judicial debe indicar que, para vender el lote del niño en junio de 2026,',
     ('se requiere una nueva licencia, porque la otorgada caducó al no usarse dentro de los seis meses siguientes a la sentencia', 'Correcto. La licencia caduca si no se utiliza en seis meses; se requiere un nuevo trámite de jurisdicción voluntaria con notificación al Ministerio Público.'),
     [('basta la licencia de 2025, porque las licencias judiciales para enajenar bienes de menores no tienen fecha de vencimiento mientras no se revoquen', 'La ley fija una caducidad de seis meses.'),
      ('basta la licencia de 2025 si el notario la prorroga, porque la caducidad puede levantarse con la autorización del defensor de familia', 'Ni el notario ni el defensor de familia prorrogan una licencia judicial caducada.'),
      ('no se requiere licencia, porque los padres que ejercen la patria potestad pueden vender los bienes del hijo cuando el destino es su vivienda', 'La enajenación de bienes del menor exige licencia judicial.')],
     'CGP, arts. 577, 579 y 581', lib='L1564', d=3, b=4, f='cuando', r='Licencia para vender bienes del menor: caduca si no se usa en seis meses.'),

   MQ('M43q28', 'En Aguachica, Herminia Rojas presentó demanda de pertenencia sobre la casa urbana que posee desde hace dieciocho años, contra el titular inscrito y contra personas indeterminadas. El Juzgado Civil del Circuito inadmitió la demanda porque no se acreditó la conciliación extrajudicial como requisito de procedibilidad y concedió cinco días para subsanar. El procurador judicial interviene en defensa del orden jurídico.',
     'De acuerdo con el artículo 68 de la Ley 2220 de 2022 y el artículo 375 del CGP, el procurador judicial debe advertir que',
     ('la conciliación no es requisito en la pertenencia, porque en ese proceso deben citarse personas indeterminadas', 'Correcto. La Ley 2220 exceptúa del requisito los procesos en que deben citarse indeterminados, como la pertenencia.'),
     [('la conciliación es requisito en todo proceso declarativo civil y el municipio debe agotarla ante un procurador judicial antes de subsanar', 'Los procesos con citación obligatoria de indeterminados están exceptuados.'),
      ('la conciliación solo es exigible si el municipio conoce al titular inscrito, y en ese caso debe celebrarse ante un notario del lugar del lote', 'La excepción no depende de que se conozca o no al titular inscrito.'),
      ('la conciliación es requisito porque la pretensión es patrimonial y supera la mínima cuantía, de modo que debe agotarse antes de subsanar la demanda', 'La cuantía no elimina la excepción para los procesos con citación de indeterminados.')],
     'Ley 2220 de 2022, art. 68; CGP, art. 375', lib='L2220', d=2, b=3, f='comprension', r='Pertenencia: no exige conciliación previa, porque se cita a indeterminados.'),
  ],
  [C('¿Cuándo es obligatoria la intervención del Ministerio Público en lo civil?', 'Cuando la Nación o una entidad territorial es parte; además rinde concepto, no obligatorio, si se allana, desiste o transige.', 'CGP, art. 46, num. 4'),
   C('¿Qué pasa si no se cita al Ministerio Público cuando la ley lo ordena?', 'Hay nulidad, pero solo la alega el afectado y se sanea si actúa sin proponerla.', 'CGP, arts. 133, num. 8, 135 y 136'),
   C('Nulidades insaneables', 'Las del numeral 2 del art. 133: actuar contra providencia ejecutoriada del superior, revivir un proceso concluido o pretermitir una instancia.', 'CGP, art. 136'),
   C('Falta de jurisdicción declarada en el proceso', 'Lo actuado conserva validez y el expediente se remite al competente, pero la sentencia se invalida.', 'CGP, art. 138'),
   C('¿Es apelable el auto que decreta pruebas?', 'No: solo el que las niega. Contra el que las decreta cabe reposición.', 'CGP, arts. 318 y 321'),
   C('Plazo para apelar un auto fuera de audiencia', 'Tres días hábiles desde la notificación por estado.', 'CGP, art. 322'),
   C('Efecto de la apelación de una sentencia que condena a pagar', 'Devolutivo, pero no se entregan dineros u otros bienes hasta que se resuelva.', 'CGP, art. 323'),
   C('¿Qué hacer si el juez niega la apelación?', 'Reposición y, en subsidio, queja.', 'CGP, arts. 352 y 353'),
   C('Verbal sumario en tres reglas', 'Única instancia; sin reforma, acumulación ni incidentes; máximo dos testimonios por hecho.', 'CGP, arts. 390 y 392'),
   C('¿Procede la pertenencia sobre baldíos o bienes de uso público?', 'No: el juez rechaza de plano o declara la terminación anticipada; predio rural sin titulares: presunción de baldío.', 'CGP, art. 375, num. 4; T-488 de 2014'),
   C('Repudio de la herencia de un menor', 'Incidente con intervención del Ministerio Público y del defensor de familia; auto apelable en el efecto diferido.', 'CGP, art. 494'),
   C('¿Cuándo se rehace una partición que nadie objetó?', 'Cuando no está conforme a derecho y el cónyuge o un heredero es incapaz o ausente y carece de apoderado.', 'CGP, art. 509'),
   C('¿Se puede iniciar hoy una interdicción?', 'No: está prohibido desde la Ley 1996 de 2019; un tercero solo pide apoyos si la persona no puede expresar su voluntad por ningún medio.', 'Ley 1996 de 2019, arts. 38 y 53'),
   C('Acto celebrado sin el apoyo fijado en la sentencia', 'Es anulable con nulidad relativa.', 'Ley 1996 de 2019, art. 39'),
   C('¿Se suspende la prescripción extraordinaria a favor de menores?', 'No: la suspensión opera en la ordinaria.', 'Código Civil, arts. 2530 y 2532'),
   C('Prescripción y caducidad frente al juez', 'La prescripción debe alegarse; la caducidad se verifica de oficio y es causal de rechazo de la demanda.', 'Código Civil, art. 2513; CGP, arts. 90 y 282'),
  ])

EX = {
'M43q01': '''**La regla.** El juez rechaza de plano la demanda o declara la terminación anticipada del proceso cuando advierta que la pertenencia recae sobre bienes de uso público, fiscales, baldíos u otros imprescriptibles, o de propiedad de una entidad de derecho público (CGP, art. 375, num. 4).

**Interpretación.** La Corte Constitucional, en la T-488 de 2014, explicó que cuando un predio rural no tiene titulares de derechos reales inscritos surge una presunción de que es baldío: los baldíos solo se adquieren por adjudicación del Estado (Ley 160 de 1994, art. 65), el ocupante no es poseedor y el juez debe verificar la naturaleza del bien, pidiendo el concepto de la autoridad de tierras, antes de decidir.

**En este caso.** El certificado dice que no hay titulares inscritos y el folio nació de una venta de mejoras, que no transmite dominio. El procurador, en defensa del patrimonio público, pide la prueba sobre la naturaleza del predio y, si se confirma que es baldío, la terminación anticipada.

**Las trampas.** Los diez años de «posesión» no cuentan sobre un baldío. El emplazamiento y la valla son garantías del trámite, no prueba de que el bien sea privado. Y el juez civil sí conoce de la pertenencia: el problema no es la jurisdicción sino la imprescriptibilidad del bien.''',
'M43q02': '''**La regla.** Si el certificado del registrador muestra a una persona como titular de un derecho real sobre el bien, la demanda de pertenencia debe dirigirse contra ella (CGP, art. 375, num. 5). Es causal de nulidad la indebida notificación o emplazamiento de las personas que deben ser citadas (art. 133, num. 8).

**Interpretación.** El emplazamiento de personas indeterminadas cubre a quienes no aparecen en el folio, pero no reemplaza la citación del titular inscrito. Si el titular murió, se vincula a sus herederos; no es necesario esperar la sucesión ni la partición.

**En este caso.** Cambió un hecho frente al caso anterior: ahora el folio tiene una cadena de títulos y una titular inscrita. Ya no estamos ante la presunción de baldío de la T-488 de 2014, sino ante un bien privado. El procurador debe advertir que falta vincular a los herederos de Graciela Moreno y que fallar así expone la sentencia a una nulidad.

**Las trampas.** Confundir este supuesto con el anterior lleva a pedir la terminación por baldío sin fundamento. Creer que el emplazamiento de indeterminados basta deja por fuera a quienes la ley ordena citar. Y suspender hasta la sucesión inventa una prejudicialidad que no existe.''',
'M43q03': '''**La regla.** Los bienes de uso público no se prescriben en ningún caso (Código Civil, art. 2519). El juez rechaza de plano o declara la terminación anticipada del proceso de pertenencia que recae sobre bienes de uso público o de propiedad de entidades de derecho público, por auto motivado y apelable (CGP, art. 375, num. 4).

**Interpretación.** La ocupación de un parque, por larga y pacífica que sea, no es posesión útil para prescribir. La terminación anticipada procede en cualquier momento en que el juez lo advierta, aunque haya admitido la demanda. Como el municipio es parte, la intervención del Ministerio Público es obligatoria (art. 46, num. 4, lit. a).

**En este caso.** El folio registra el lote como zona de cesión destinada a parque: es un bien de uso público. El procurador pide la terminación anticipada del proceso.

**Las trampas.** El silencio del municipio no convierte en prescriptible lo que no lo es. La desafectación posterior no valida una ocupación que nunca fue posesión. Y la conciliación previa no es requisito en la pertenencia, que exige citar a indeterminados (Ley 2220 de 2022, art. 68).''',
'M43q04': '''**La regla.** En la pertenencia, el juez debe practicar personalmente inspección judicial sobre el inmueble para verificar los hechos de la demanda (CGP, art. 375, num. 9). Es causal de nulidad omitir la práctica de una prueba que según la ley sea obligatoria (art. 133, num. 5).

**Interpretación.** La inspección personal es la garantía de que el juez constata la posesión, la identidad del bien y la valla. Un dictamen pericial puede complementarla, pero no reemplazarla. Las nulidades se alegan en cuanto se conocen: quien actúa después sin proponerlas las sanea (arts. 135 y 136).

**En este caso.** El juez anuncia que fallará sin inspección. El procurador, que interviene en defensa del orden jurídico, debe pedir en ese momento que se practique la inspección personal y dejar planteada la nulidad si no se hace.

**Las trampas.** Aceptar el dictamen como sustituto desconoce el texto del numeral 9. Proponer comisionar al inspector de policía choca con la exigencia de que el juez la practique personalmente. Y esperar la sentencia para alegar la omisión expone al procurador a que se entienda saneada.''',
'M43q05': '''**La regla.** El Ministerio Público interviene obligatoriamente en los procesos en que sea parte la Nación o una entidad territorial (CGP, art. 46, num. 4, lit. a). No citarlo en debida forma cuando la ley lo ordena es causal de nulidad (art. 133, num. 8). La nulidad se alega antes de la sentencia, expresando la causal, los hechos y la legitimación (arts. 134 y 135).

**Interpretación.** La nulidad por falta de citación es de las que solo puede alegar el afectado; por eso el procurador debe proponerla en su primera actuación y no seguir actuando sin alegarla, pues la sanearía (art. 136).

**En este caso.** El departamento de La Guajira es demandante y nunca se citó al Ministerio Público. El procurador, antes de la fecha de la sentencia, alega la nulidad en su primer escrito.

**Las trampas.** Esperar a apelar la sentencia significa actuar sin alegarla. Creer que la intervención es facultativa desconoce el literal a del numeral 4. Y llamarla insaneable confunde esta causal con las del numeral 2 del art. 133.''',
'M43q06': '''**La regla.** No puede alegar la nulidad quien, después de ocurrida la causal, actuó en el proceso sin proponerla (CGP, art. 135). La nulidad se considera saneada cuando la parte que podía alegarla no lo hizo oportunamente o actuó sin proponerla (art. 136). El juez rechaza de plano la nulidad ya saneada (art. 135).

**Interpretación.** El saneamiento protege la lealtad procesal: quien conoce la irregularidad y sigue actuando acepta el proceso tal como está. Solo las causales del numeral 2 del art. 133 son insaneables.

**En este caso.** Cambió un hecho frente al anterior: el procurador ya intervino, pidió una prueba y asistió a la audiencia sin alegar la falta de citación. Su nulidad posterior debe rechazarse de plano.

**Las trampas.** La falta de citación del Ministerio Público no está entre las insaneables. No hay anulación parcial de lo anterior a su primera intervención: la nulidad quedó saneada por completo. Y el rechazo de plano procede también cuando la nulidad está saneada, no solo cuando la propone quien carece de legitimación.''',
'M43q07': '''**La regla.** La jurisdicción de lo contencioso administrativo conoce de los procesos relativos a la responsabilidad extracontractual de cualquier entidad pública (CPACA, art. 104). Cuando se declara la falta de jurisdicción, lo actuado conserva su validez y el proceso se envía al juez competente, pero la sentencia que se hubiere dictado se invalida (CGP, art. 138).

**Interpretación.** La falta de jurisdicción no se purga porque las partes callen. El legislador conserva lo actuado para no perder pruebas practicadas con contradicción, pero no deja en pie una sentencia dictada por quien no podía dictarla.

**En este caso.** Un juez civil condenó a un municipio por la caída de un árbol del parque: es una reparación directa. El procurador pide declarar la falta de jurisdicción, invalidar la sentencia, conservar lo actuado y remitir al juez administrativo.

**Las trampas.** Confirmar la condena supone una prórroga de jurisdicción que la ley no admite. Anularlo todo desconoce que lo actuado conserva validez. Y absolver confunde la vía equivocada con la inexistencia del derecho.''',
'M43q08': '''**La regla.** Fuera de audiencia, la apelación de un auto se interpone ante el juez que lo dictó dentro de los tres días siguientes a su notificación por estado (CGP, art. 322). El auto que resuelve sobre una medida cautelar es apelable (art. 321). En los términos de días no se cuentan los inhábiles (art. 118).

**Interpretación.** El término empieza a correr el día hábil siguiente a la notificación por estado. Sábados, domingos y festivos no se cuentan.

**Paso a paso.** Notificación por estado: jueves 6 de mayo de 2027. Día 1: viernes 7 de mayo. Sábado 8 y domingo 9: inhábiles. Lunes 10 de mayo: festivo. Día 2: martes 11 de mayo. Día 3: miércoles 12 de mayo de 2027.

**En este caso.** El procurador puede apelar hasta el miércoles 12 de mayo de 2027.

**Las trampas.** Contar días calendario o contar el festivo acorta el término. Cinco días es un plazo que no corresponde a la apelación de autos en el CGP.''',
'M43q09': '''**La regla.** La reposición procede contra los autos y, si se dictan en audiencia, se interpone verbalmente inmediatamente después de pronunciado el auto (CGP, art. 318). El art. 321 enlista los autos apelables; entre ellos está el que niega el decreto o la práctica de pruebas, no el que las decreta.

**Interpretación.** La lista del art. 321 es la regla; la apelación de un auto solo procede si está allí o en norma especial. Una apelación «en subsidio» no vuelve apelable lo que no lo es.

**En este caso.** El juez decretó un dictamen en la audiencia inicial. El procurador, que lo considera impertinente, solo tiene la reposición, que debe proponer en la misma audiencia.

**Las trampas.** Decir que todo auto sobre pruebas es apelable olvida la diferencia entre negar y decretar. Proponer la reposición por escrito tres días después es extemporáneo en audiencia. Y la apelación subsidiaria no cabe frente a un auto que no es apelable.''',
'M43q10': '''**La regla.** El auto que resuelve sobre una nulidad procesal es apelable (CGP, art. 321). Cuando el juez de primera instancia deniega la apelación, el recurrente puede interponer el recurso de queja para que el superior la conceda si es procedente (art. 352). La queja se interpone en subsidio de la reposición contra el auto que denegó la apelación (art. 353).

**Interpretación.** La queja no se presenta directamente al superior: primero el juez que negó la apelación tiene ocasión de reponer su decisión; si no lo hace, envía la actuación al superior para que decida.

**En este caso.** El juez se equivocó al negar la apelación del auto sobre la nulidad. El procurador debe pedir reposición y, en subsidio, queja.

**Las trampas.** Acudir directo al tribunal omite el paso que exige el art. 353. Reiterar la apelación no es un mecanismo previsto. Y la tutela es improcedente si existe un recurso ordinario como la queja.''',
'M43q11': '''**La regla.** La apelación de la sentencia se concede en el efecto suspensivo cuando versa sobre el estado civil, la apelan ambas partes, niega la totalidad de las pretensiones o es simplemente declarativa; en los demás casos se concede en el devolutivo, pero no puede hacerse entrega de dineros u otros bienes hasta que se resuelva la apelación (CGP, art. 323).

**Interpretación.** El efecto devolutivo permite que el proceso siga, pero el legislador protege al apelante impidiendo que se le despoje de dineros mientras el superior decide.

**En este caso.** Solo la sociedad apeló una sentencia que condena a pagar. El efecto es devolutivo y los dineros embargados no pueden entregarse al municipio hasta la decisión del tribunal. El procurador debe advertirlo aunque el municipio sea el beneficiario.

**Las trampas.** No toda condena a favor de una entidad pública se apela en el suspensivo. El patrimonio público no autoriza la entrega anticipada que la ley prohíbe. Y no existe un efecto mixto que separe costas de las demás condenas.''',
'M43q12': '''**La regla.** La parte que no apeló puede adherir al recurso interpuesto por otra en lo que la providencia apelada le fuere desfavorable (CGP, art. 322). El juez de segunda instancia no puede hacer más desfavorable la situación del apelante único, salvo que sea indispensable reformar puntos íntimamente relacionados (art. 328).

**Interpretación.** La adhesión es la oportunidad que tiene el vencido parcial que no apeló para que el superior examine también lo que le fue adverso. Si no adhiere, el tribunal solo revisa lo que el apelante único le propone.

**En este caso.** El distrito obtuvo menos de lo que pidió y no apeló. El procurador debe explicarle que todavía puede adherir y que, si no lo hace, la condena no podrá aumentar.

**Las trampas.** El patrimonio público no levanta la prohibición de reformar en perjuicio. Quien no apeló no queda definitivamente conforme si puede adherir. Y la queja sirve solo cuando se deniega la apelación.''',
'M43q13': '''**La regla.** Los procesos verbales sumarios son de única instancia (CGP, art. 390). En ellos son inadmisibles, entre otros, la reforma de la demanda, la acumulación de procesos y los incidentes; no pueden decretarse más de dos testimonios por cada hecho ni formularse más de diez preguntas a la contraparte en los interrogatorios (art. 392).

**Interpretación.** El verbal sumario es un trámite breve y concentrado. Sus límites se aplican aunque una de las partes sea una entidad territorial; esa condición solo hace obligatoria la intervención del Ministerio Público (art. 46).

**En este caso.** El apoderado pide reforma, cinco testimonios sobre el mismo hecho y anuncia apelación. El procurador debe sostener que no cabe la reforma, que solo se decretan dos testimonios por ese hecho y que no habrá segunda instancia.

**Las trampas.** Aplicar las reglas del verbal ordinario. Inventar una reforma condicionada a la aceptación del distrito. Y creer que la presencia de una entidad pública abre la consulta o la apelación.''',
'M43q14': '''**La regla.** El Ministerio Público debe rendir concepto, que no será obligatorio, en los casos de allanamiento a la demanda, desistimiento o transacción por parte de la Nación o de una entidad territorial (CGP, art. 46, num. 4, lit. b).

**Interpretación.** El concepto sirve para que el juez decida con una opinión independiente sobre la protección del patrimonio público y del orden jurídico. No es vinculante y no convierte al procurador en quien decide; tampoco puede abstenerse, porque la ley lo ordena.

**En este caso.** El departamento transige por $45 millones un daño que el dictamen tasa en $310 millones, sin explicar la rebaja. El concepto debe ser desfavorable y fundado en la falta de soporte de esa cifra.

**Las trampas.** Callar porque la transacción es un acto dispositivo desconoce el mandato del literal b. Avalar toda transacción porque termina el pleito ignora el daño al patrimonio público. Y atribuir al concepto efecto vinculante, o pretender que el procurador anule el acuerdo, contradice la norma.''',
'M43q15': '''**La regla.** La solicitud de repudio de asignaciones a favor de incapaces o ausentes se tramita como incidente con intervención del Ministerio Público y del defensor de familia, y el auto que lo decide es apelable en el efecto diferido (CGP, art. 494).

**Interpretación.** La ley no prohíbe repudiar en nombre de un menor, pero exige un trámite que permita verificar que el repudio le conviene. Por eso intervienen el Ministerio Público y el defensor de familia, y por eso el auto es apelable.

**En este caso.** La madre de Valeria repudia sin inventario ni avalúo, y el juez iba a aceptarlo con un simple auto. El procurador pide que se tramite el incidente, con pruebas sobre el activo y el pasivo, y con la participación del defensor de familia.

**Las trampas.** La patria potestad no autoriza a repudiar sin control judicial. Los menores sí pueden repudiar por medio de su representante, con este trámite. Y el repudio se decide dentro de la sucesión, no en un proceso separado.''',
'M43q16': '''**La regla.** Si ninguna objeción se propone, el juez dicta sentencia aprobatoria de la partición, que no es apelable. Pero, se hayan propuesto o no objeciones, el juez ordena rehacer la partición cuando no esté conforme a derecho y el cónyuge o compañero, o alguno de los herederos, sea incapaz o esté ausente y carezca de apoderado (CGP, art. 509).

**Interpretación.** El silencio de los presentes no protege al ausente. El control de legalidad de la partición se hace antes de la sentencia, precisamente porque esta no admite apelación.

**En este caso.** Mauricio está desaparecido, no tiene apoderado y recibió un lote muy inferior a su cuota. El procurador pide al juez que ordene rehacer la partición.

**Las trampas.** Aprobar sin revisar ignora el deber del art. 509. Pensar en apelar después olvida que la sentencia aprobatoria sin objeciones no es apelable. Y la desaparición no exige declarar primero la muerte presunta: exige proteger la cuota del ausente.''',
'M43q17': '''**La regla.** En el auto que declara abierto el proceso de sucesión, si no se conocen herederos, el juez ordena notificar al Instituto Colombiano de Bienestar Familiar o a las entidades que tengan vocación legal; en todo caso, ordena informar a la Dirección de Impuestos y Aduanas Nacionales (CGP, art. 490).

**Interpretación.** La notificación al ICBF protege la vocación hereditaria del Estado cuando no hay herederos; el aviso a la DIAN permite el control tributario de los bienes del causante. Los acreedores pueden pedir la apertura de la sucesión.

**En este caso.** No hay herederos conocidos. El auto de apertura debía incluir la notificación al ICBF y el aviso a la DIAN; el procurador pide que se adicione.

**Las trampas.** Declarar vacantes los bienes y entregarlos al municipio no es lo que ordena la norma. La Superintendencia de Notariado no es la entidad que la ley menciona. Y el emplazamiento no suspende la apertura.''',
'M43q18': '''**La regla.** En la audiencia de inventarios y avalúos, el pasivo incluye las obligaciones que consten en título que preste mérito ejecutivo, siempre que no se objeten, y las que, sin tener esa calidad, se acepten expresamente en ella por todos los herederos; quienes no asistan se entiende que aceptan las deudas que los demás admitan (CGP, art. 501, num. 1).

**Interpretación.** La regla exige unanimidad para las deudas sin título ejecutivo. La oposición expresa de un solo heredero presente basta para dejarlas por fuera del inventario; el acreedor conserva su acción contra la sucesión por otra vía.

**En este caso.** Las remisiones sin firma no son título ejecutivo y la heredera adolescente, por medio de su madre, se opuso. La deuda no se incluye.

**Las trampas.** La mayoría no basta. No existe un pasivo parcial solo para los herederos que aceptan. Y la representante legal de la menor no necesita autorización del defensor de familia para oponerse a una deuda.''',
'M43q19': '''**La regla.** Desde la promulgación de la Ley 1996 de 2019 queda prohibido iniciar procesos de interdicción o inhabilitación, o pedir sentencias de interdicción para cualquier trámite público o privado (art. 53). La adjudicación judicial de apoyos promovida por persona distinta del titular procede solo en beneficio exclusivo de la persona con discapacidad y cuando esta se encuentre absolutamente imposibilitada para manifestar su voluntad por cualquier medio (CGP, art. 396, mod. art. 38).

**Interpretación.** El nuevo régimen reconoce capacidad legal plena a todas las personas mayores con discapacidad. La familia no puede pedir un curador; solo puede pedir apoyos en el supuesto excepcional y con prueba de la imposibilidad absoluta.

**En este caso.** La demanda pide una interdicción en 2026. El procurador advierte que no puede tramitarse como tal y que, si se prueba que don Aníbal no puede expresar su voluntad por ningún medio, la vía es la adjudicación de apoyos por un tercero.

**Las trampas.** La prohibición es general. No existe una interdicción provisional. Y el acuerdo de apoyos lo celebra la propia persona, nadie en su nombre.''',
'M43q20': '''**La regla.** En la adjudicación de apoyos promovida por el titular, recibido el informe de valoración, el juez corre traslado por diez días a las personas involucradas y al Ministerio Público (CGP, art. 586, mod. Ley 1996, art. 37). El Ministerio Público vela por los derechos de las personas con discapacidad en estos procesos (Ley 1996, art. 40), y los apoyos deben respetar la voluntad y preferencias de la persona.

**Interpretación.** El informe de valoración orienta la decisión, pero no la sustituye. Quien elige a la persona de apoyo, en principio, es el titular del acto.

**En este caso.** Lorena quiere que la apoye su prima, no su padre. En el traslado, el procurador pide que se respete esa preferencia y que los apoyos se limiten a la compra del apartamento.

**Las trampas.** Tratar el informe como dictamen obligatorio. Pedir un curador, figura que no existe para mayores con discapacidad en el nuevo régimen. Y creer que en la jurisdicción voluntaria el Ministerio Público no participa.''',
'M43q21': '''**La regla.** La adjudicación de apoyos promovida por persona distinta del titular solo procede cuando este se encuentra absolutamente imposibilitado para manifestar su voluntad y preferencias por cualquier medio, modo y formato de comunicación posible (CGP, art. 396, mod. Ley 1996, art. 38). La discapacidad nunca es motivo para restringir la capacidad (Ley 1996, art. 6), y deben garantizarse ajustes razonables (art. 34).

**Interpretación.** La imposibilidad debe ser de la persona, no del juzgado. Si la persona se comunica en lengua de señas, la falta de intérprete es una barrera que el juzgado debe remover, no una prueba de imposibilidad.

**En este caso.** Cambió un hecho frente al caso de Turbo: Rodolfo sí puede expresar su voluntad. El procurador pide negar la adjudicación promovida por la hermana y garantizar un intérprete.

**Las trampas.** Convertir la barrera de comunicación en incapacidad. Designar a la hermana como apoyo provisional sin el supuesto legal. Y exigir comunicación escrita cuando la ley admite cualquier medio.''',
'M43q22': '''**La regla.** La persona titular del acto jurídico que tenga una sentencia de adjudicación de apoyos ejecutoriada debe utilizarlos para los actos especificados en ella, como requisito de validez; si celebra esos actos sin usar los apoyos, son anulables con nulidad relativa (Ley 1996 de 2019, art. 39).

**Interpretación.** La persona conserva su capacidad legal plena: puede vender. Pero si la sentencia fijó un apoyo para ese tipo de acto, celebrarlo sin él produce nulidad relativa, que se declara judicialmente; el acto no es inexistente ni absolutamente nulo.

**En este caso.** La sentencia fijó un apoyo para la venta de inmuebles y Darío vendió sin él. El procurador explica que la venta es anulable con nulidad relativa.

**Las trampas.** Creer que el apoyo sustituye a la persona y que esta no puede disponer de sus bienes. Calificar el acto como de nulidad absoluta. Y entender el derecho a equivocarse como ausencia de toda consecuencia cuando hay sentencia de apoyos.''',
'M43q23': '''**La regla.** Las personas con sentencia de interdicción o inhabilitación anterior a la Ley 1996 de 2019 pueden pedir la revisión de su situación jurídica ante el juez de familia que adelantó el proceso, que determina si requieren adjudicación de apoyos; ejecutoriada la sentencia de revisión, se entienden como personas con capacidad legal plena (Ley 1996, art. 56).

**Interpretación.** La revisión no es un trámite del curador, sino un derecho de la persona. Su resultado es el reconocimiento de la capacidad plena, con apoyos solo si se requieren.

**En este caso.** Nelly pide la revisión y el tío pretende vender la finca invocando la sentencia de 2015. El procurador sostiene que Nelly puede pedir la revisión por sí misma y que, firme la decisión, tendrá capacidad legal plena.

**Las trampas.** Negarle legitimación a Nelly. Creer que la revisión deja una capacidad limitada. Y condicionar la revisión a una rendición de cuentas que la norma no exige.''',
'M43q24': '''**La regla.** La prescripción ordinaria puede suspenderse a favor de los incapaces (Código Civil, art. 2530). La prescripción extraordinaria es de diez años y no se suspende a favor de las personas enumeradas en el art. 2530 (art. 2532).

**Interpretación.** El legislador protege a los incapaces frente a la prescripción ordinaria, que corre con justo título y buena fe en plazos más cortos; la extraordinaria exige una posesión más larga y no admite esa suspensión.

**Paso a paso.** Posesión desde marzo de 2015. Diez años: marzo de 2025. La muerte de la titular en 2019 y la minoría de sus nietos no detienen el cómputo de la extraordinaria. Si se prueba la posesión continua desde marzo de 2015, el término está cumplido.

**En este caso.** El procurador sostiene que el argumento de la madre no prospera.

**Las trampas.** Generalizar la suspensión a toda prescripción. Distinguir entre niños y adolescentes, cosa que la norma no hace. Y creer que contra menores solo cabe la ordinaria.''',
'M43q25': '''**La regla.** El que quiera aprovecharse de la prescripción debe alegarla; el juez no puede declararla de oficio (Código Civil, art. 2513). Cuando el juez halle probados los hechos de una excepción la reconoce de oficio, salvo las de prescripción, compensación y nulidad relativa, que deben alegarse en la contestación de la demanda (CGP, art. 282).

**Interpretación.** La prescripción es renunciable y depende de la voluntad del deudor; por eso solo opera si este la propone. La caducidad, en cambio, se verifica de oficio y puede llevar al rechazo de la demanda (art. 90).

**En este caso.** El hotel contestó sin alegar la prescripción. El procurador advierte al juez que no puede declararla de oficio.

**Las trampas.** Aplicar a la prescripción la regla general de las excepciones probadas. Creer que el carácter público del acreedor cambia la regla. Y confundir prescripción con caducidad.''',
'M43q26': '''**La regla.** La presentación de la demanda interrumpe la prescripción siempre que el auto admisorio se notifique al demandado dentro del año contado a partir del día siguiente a la notificación de esa providencia al demandante; pasado ese término, los efectos solo se producen con la notificación al demandado (CGP, art. 94). La acción ordinaria prescribe en diez años (Código Civil, art. 2536). Si un término de años vence en día inhábil, se extiende al siguiente hábil (CGP, art. 118).

**Interpretación.** La interrupción civil por la demanda depende de la diligencia del demandante en notificar. Si no logra notificar dentro del año, la demanda no interrumpe desde su presentación y el término sigue corriendo hasta el día de la notificación al demandado.

**Paso a paso.** Notificación al demandante: viernes 20 de junio de 2025. El año corre desde el 21 de junio de 2025 y vencía el sábado 20 de junio de 2026; se extiende al lunes 22 de junio de 2026. La sociedad fue notificada el lunes 3 de agosto de 2026: fuera del año. Los diez años desde el 15 de julio de 2016 vencieron el miércoles 15 de julio de 2026. La interrupción, que solo operó el 3 de agosto de 2026, llegó tarde.

**En este caso.** La sociedad alegó la prescripción; el procurador conceptúa que prospera.

**Las trampas.** Creer que la sola presentación interrumpe. Contar el año en días hábiles. E inventar una presunción a favor de la entidad que se demoró en notificar.''',
'M43q27': '''**La regla.** La licencia para enajenar bienes de incapaces se tramita por jurisdicción voluntaria (CGP, art. 577, num. 1), con notificación al Ministerio Público (art. 579). La licencia caduca si no se utiliza dentro de los seis meses siguientes a la sentencia (art. 581).

**Interpretación.** La caducidad asegura que la autorización corresponda a la situación del bien y del menor en el momento de la venta. Vencido el plazo, se requiere un nuevo proceso.

**Paso a paso.** Licencia concedida el 4 de noviembre de 2025. Seis meses después: 4 de mayo de 2026. La firma se pretende en junio de 2026: la licencia ya caducó.

**En este caso.** El procurador indica que los padres necesitan una nueva licencia.

**Las trampas.** Creer que la licencia no vence. Atribuir al notario o al defensor de familia una facultad de prórroga que no tienen. Y pensar que la patria potestad permite vender bienes del hijo sin licencia judicial.''',
'M43q28': '''**La regla.** La conciliación extrajudicial en derecho es requisito de procedibilidad en los asuntos civiles conciliables, con excepciones, entre ellas los procesos en que deba citarse a personas indeterminadas (Ley 2220 de 2022, art. 68). En la pertenencia es obligatorio emplazar a las personas indeterminadas (CGP, art. 375).

**Interpretación.** Como no es posible conciliar con quien no se conoce, la ley exceptúa del requisito los procesos que exigen citar indeterminados.

**En este caso.** El juez inadmitió la demanda de pertenencia de Herminia por no acreditar la conciliación. El procurador advierte que ese requisito no se exige y que el defecto señalado no existe.

**Las trampas.** Aplicar la regla general sin su excepción. Hacer depender la excepción de que se conozca al titular inscrito. Y creer que la cuantía elimina la excepción.''',
}

ENSAYOS = [E('P43', 'g2', 'Una semana del procurador judicial en los juzgados civiles y de familia', ['M43'], 7, '''
## Por qué el procurador está en un proceso civil

El proceso civil parece un asunto entre particulares, y muchas veces lo es. Pero el Código General del Proceso le da al Ministerio Público un lugar propio: interviene en defensa del ordenamiento jurídico, de las garantías y derechos fundamentales y de los derechos colectivos, y actúa como sujeto procesal especial, con facultades para interponer recursos, rendir conceptos, pedir nulidades y pedir, aportar y controvertir pruebas (CGP, art. 46 y parágrafo). En la jurisdicción ordinaria hay supuestos en que su intervención es **obligatoria**: cuando la Nación o una entidad territorial es parte, y cuando estas se allanan, desisten o transigen, caso en el que rinde un concepto que la ley califica como no obligatorio (art. 46, num. 4).

Para estudiar el tema conviene seguir una semana de trabajo imaginaria de una procuradora judicial con sede en Yopal, que atiende juzgados civiles y de familia.

## Lunes: un predio rural que nadie tiene inscrito

En un juzgado civil se tramita la pertenencia de un predio de sabana. El demandante dice poseerlo hace quince años, y el registrador certifica que no hay titulares de derechos reales inscritos. La procuradora sabe que ese dato cambia todo. La Corte Constitucional, en la T-488 de 2014, explicó que un predio rural sin titulares inscritos se presume baldío; que los baldíos solo se adquieren por adjudicación del Estado (Ley 160 de 1994, art. 65), y que el juez debe verificar la naturaleza del bien antes de fallar, pidiendo el concepto de la autoridad de tierras.

Su memorial pide esa prueba y recuerda la regla del art. 375, num. 4: si la pretensión recae sobre baldíos, bienes de uso público, bienes fiscales u otros imprescriptibles, o de propiedad de una entidad de derecho público, el juez rechaza de plano la demanda o declara la terminación anticipada del proceso, por auto motivado y apelable.

En otro expediente del mismo juzgado el folio sí tiene titulares: una cadena de compraventas desde mediados del siglo pasado. Allí no hay presunción de baldío; el problema es otro: la demanda debe dirigirse contra el titular inscrito o sus herederos (art. 375, num. 5), y el emplazamiento de indeterminados no los reemplaza. La procuradora lo advierte para evitar una nulidad por indebida notificación (art. 133, num. 8).

## Martes: la audiencia sin inspección

En una pertenencia de una casa campesina, el juez anuncia que no hará la inspección judicial porque un dictamen ya describe el inmueble. La procuradora pide la palabra: el juez debe practicar personalmente la inspección (art. 375, num. 9) y omitir una prueba obligatoria es causal de nulidad (art. 133, num. 5). Si calla y sigue actuando, la nulidad quedará saneada (arts. 135 y 136). Por eso su intervención es inmediata.

## Miércoles: nulidades y recursos

Un departamento demandó a un particular y el juzgado nunca citó al Ministerio Público. La procuradora lo descubre antes de la sentencia y alega la nulidad en su primer escrito, con la causal, los hechos y su legitimación (arts. 134 y 135). Sabe que la falta de citación no es insaneable: si hubiera pedido pruebas o asistido a audiencias sin alegarla, el juez debería rechazar de plano su solicitud.

El mismo día recibe un auto que niega una medida cautelar. Es apelable (art. 321) y, como se dictó fuera de audiencia, tiene tres días hábiles desde la notificación por estado para apelar (art. 322). En otro proceso el juez decretó un dictamen impertinente: contra ese auto solo cabe reposición, porque el art. 321 enlista el que **niega** pruebas, no el que las decreta. Y si un juez le niega una apelación procedente, la vía es la reposición y, en subsidio, la queja (arts. 352 y 353).

Cuando la sentencia condena a un particular a pagar a una entidad pública y solo el particular apela, el efecto es devolutivo, pero no se entregan dineros hasta resolver el recurso (art. 323). Si la entidad no apeló, todavía puede adherir (art. 322); de lo contrario, rige la prohibición de reformar en perjuicio del apelante único (art. 328).

## Jueves: sucesiones con niños y ausentes

En una sucesión, la madre de una niña quiere repudiar la herencia en su nombre. La procuradora pide que se tramite el incidente con intervención del Ministerio Público y del defensor de familia, como exige el art. 494. En otra, la partición no fue objetada, pero adjudica a un heredero desaparecido y sin apoderado un lote de valor ínfimo: el juez debe ordenar rehacerla porque no está conforme a derecho (art. 509), y no hay que esperar a la sentencia, que en ese caso no sería apelable. Y en una tercera, sin herederos conocidos, recuerda que el auto de apertura debe notificar al ICBF o a las entidades con vocación legal e informar a la DIAN (art. 490).

## Viernes: capacidad legal y apoyos

La Ley 1996 de 2019 cambió el centro del derecho de familia: todas las personas mayores de edad con discapacidad tienen capacidad legal plena, y desde su promulgación está prohibido iniciar procesos de interdicción (art. 53). La procuradora recibe tres asuntos:

- Una familia pide la «interdicción» de un adulto mayor con alzhéimer avanzado. No puede tramitarse como tal. Solo si se prueba que la persona no puede expresar su voluntad por ningún medio cabe la adjudicación de apoyos promovida por un tercero, en su beneficio exclusivo (CGP, art. 396, mod. art. 38).
- Una hermana pide apoyos para un hombre sordo que se comunica en lengua de señas. No hay imposibilidad absoluta; hay una barrera de comunicación que el juzgado debe remover con un intérprete, como ajuste razonable.
- Una mujer pide por sí misma apoyos para comprar un apartamento y quiere que la apoye su prima. En el traslado de diez días del informe de valoración (CGP, art. 586, mod. art. 37), la procuradora pide que se respete esa preferencia y luego vigilará el cumplimiento de la sentencia (Ley 1996, art. 40).

Si una persona con sentencia de apoyos celebra sin ellos el acto especificado, el acto es anulable con nulidad relativa (art. 39). Y quien fue declarado en interdicción antes de 2019 puede pedir la revisión de su situación y, firme la decisión, se entiende con capacidad legal plena (art. 56).

## Lo que debe quedar

El procurador en lo civil no reemplaza a las partes: controla la legalidad del trámite y protege a quienes la ley le encarga. Tres ideas resumen la semana:

1. **La oportunidad lo es todo.** Las nulidades se alegan en cuanto se conocen; los recursos tienen términos cortos de días hábiles; la prescripción debe alegarla quien quiera aprovecharse de ella (Código Civil, art. 2513; CGP, art. 282), mientras la caducidad se verifica de oficio (art. 90).
2. **Lo público no se prescribe.** Baldíos, bienes de uso público y bienes de entidades públicas no se ganan por pertenencia.
3. **La persona decide.** En los apoyos y en los incidentes de familia, el centro es la voluntad y el interés de la persona protegida, no la conveniencia de los demás.
''')]
