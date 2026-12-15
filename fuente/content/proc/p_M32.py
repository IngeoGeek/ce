# -*- coding: utf-8 -*-
"""Módulo M32 · Derecho probatorio: valorar la prueba como agente del Ministerio Público.
Fuentes leídas el 15 dic. 2026:
- CGP (Ley 1564 de 2012), Normograma de la Cancillería: https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012.htm (art. 46),
  .../ley_1564_2012_pr004.htm (arts. 164 a 176, 191, 196, 198), .../ley_1564_2012_pr005.htm (arts. 205, 208 a 247),
  .../ley_1564_2012_pr006.htm (arts. 262, 269, 270, 272, 275, 276), .../ley_1564_2012_pr009.htm (arts. 372 y 373).
- Ley 906 de 2004, Normograma de la Cancillería: .../ley_0906_2004.htm (arts. 7, 15, 16, 23), .../ley_0906_2004_pr003.htm (arts. 153 a 155),
  .../ley_0906_2004_pr005.htm (arts. 232 y 237), .../ley_0906_2004_pr008.htm (arts. 357, 359, 360, 361),
  .../ley_0906_2004_pr009.htm (arts. 372 a 404), .../ley_0906_2004_pr010.htm (arts. 437, 438, 443), .../ley_0906_2004_pr011.htm (arts. 455 y 457).
- CPACA (Ley 1437 de 2011): https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr005.htm (arts. 211 a 222, texto anterior a 2021)
  y Ley 2080 de 2021, arts. 53 a 58: https://cancilleria.gov.co/normograma/compilacion/docs/ley_2080_2021.htm
- Corte Constitucional: https://www.corteconstitucional.gov.co/relatoria/2016/C-086-16.htm ; https://www.corteconstitucional.gov.co/relatoria/2005/C-591-05.htm ;
  https://www.corteconstitucional.gov.co/relatoria/2002/SU159-02.htm
Casos y textos propios. Fechas calculadas con tools/festivos.py."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

LIB = [
 LB("L1564", "Ley 1564 de 2012 (Código General del Proceso)", "Régimen probatorio: necesidad, carga, decreto, valoración y medios de prueba", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012_pr004.htm",
    [("Art. 164", "Toda decisión judicial debe fundarse en las pruebas regular y oportunamente allegadas al proceso. Las pruebas obtenidas con violación del debido proceso son nulas de pleno derecho."),
     ("Art. 165", "Son medios de prueba la declaración de parte, la confesión, el juramento, el testimonio de terceros, el dictamen pericial, la inspección judicial, los documentos, los indicios, los informes y cualesquiera otros útiles para formar el convencimiento del juez."),
     ("Art. 167", "Incumbe a las partes probar el supuesto de hecho de las normas cuyo efecto persiguen. El juez puede, de oficio o a petición de parte, distribuir la carga al decretar las pruebas, durante su práctica o antes de fallar, exigiendo probar a la parte en mejor posición (cercanía con el material probatorio, tener en su poder el objeto de prueba, circunstancias técnicas especiales, haber intervenido directamente en los hechos, estado de indefensión o incapacidad de la contraparte); le otorga el término necesario y la prueba se somete a contradicción. La decisión es susceptible de recurso. Los hechos notorios y las afirmaciones o negaciones indefinidas no requieren prueba."),
     ("Art. 168", "El juez rechaza, mediante providencia motivada, las pruebas ilícitas, las notoriamente impertinentes, las inconducentes y las manifiestamente superfluas o inútiles."),
     ("Arts. 169 y 170", "Las pruebas se decretan a petición de parte o de oficio cuando sean útiles para verificar los hechos; los testigos de oficio deben aparecer mencionados en otras pruebas o en actos de las partes; el auto que decreta pruebas de oficio no admite recurso y los gastos se reparten por igual. El juez debe decretar pruebas de oficio en las oportunidades probatorias y antes de fallar cuando sean necesarias para esclarecer los hechos; quedan sujetas a la contradicción de las partes."),
     ("Art. 173", "Las pruebas se piden, practican e incorporan en los términos del código. El juez se abstiene de ordenar las pruebas que la parte pudo conseguir directamente o por derecho de petición, salvo que la petición no hubiese sido atendida, lo que debe acreditarse sumariamente."),
     ("Art. 174", "La prueba practicada válidamente en un proceso puede trasladarse a otro y apreciarse sin más formalidades si en el de origen la parte contra quien se aduce tuvo oportunidad de controvertirla; en caso contrario debe surtirse la contradicción en el proceso al que se traslada."),
     ("Art. 176", "Las pruebas se aprecian en conjunto, de acuerdo con las reglas de la sana crítica, sin perjuicio de las solemnidades que la ley sustancial exija para ciertos actos. El juez expone razonadamente el mérito que asigna a cada prueba."),
     ("Arts. 191 y 196", "La confesión exige capacidad y poder dispositivo sobre el derecho, hechos con consecuencias adversas al confesante o favorables a la contraparte, que la ley no exija otro medio de prueba, declaración expresa, consciente y libre, sobre hechos personales o que deba conocer, y prueba debida si es extrajudicial o trasladada. La simple declaración de parte se valora con las reglas generales. La confesión se acepta con sus modificaciones, aclaraciones y explicaciones, salvo prueba que las desvirtúe; los hechos distintos sin íntima conexión se aprecian por separado."),
     ("Art. 205", "La inasistencia del citado al interrogatorio, la renuencia a responder o las respuestas evasivas hacen presumir ciertos los hechos susceptibles de confesión de las preguntas asertivas admisibles; sin interrogatorio escrito, la presunción recae sobre los hechos de la demanda, de las excepciones o de sus contestaciones. Si los hechos no admiten prueba de confesión, la conducta se aprecia como indicio grave."),
     ("Arts. 226 y 227", "El dictamen procede para verificar hechos que requieran conocimientos científicos, técnicos o artísticos especializados; cada parte puede presentar un solo dictamen sobre un mismo hecho; no se admiten dictámenes sobre puntos de derecho. Debe incluir, entre otros, la identidad y la idoneidad del perito, las publicaciones de los últimos diez años, los casos de los últimos cuatro años, si ha sido designado antes por la misma parte o apoderado, si está incurso en las causales del art. 50, los métodos usados y los documentos e información que tuvo en cuenta. La parte lo aporta en la oportunidad para pedir pruebas o, si el término es insuficiente, lo anuncia y lo aporta en el plazo que fije el juez, no inferior a diez días."),
     ("Art. 228", "La parte contra quien se aduce el dictamen puede pedir la comparecencia del perito, aportar otro dictamen o ambas cosas, dentro del traslado o de los tres días siguientes a la notificación de la providencia que lo ponga en conocimiento. El perito es interrogado bajo juramento sobre su idoneidad, imparcialidad y el contenido del dictamen. Si el perito citado no asiste, el dictamen no tiene valor; puede excusarse una sola vez por fuerza mayor o caso fortuito. No hay trámite especial de objeción por error grave."),
     ("Arts. 232 y 235", "El juez aprecia el dictamen con la sana crítica, teniendo en cuenta su solidez, claridad, exhaustividad, precisión y calidad de sus fundamentos, la idoneidad del perito, su comportamiento en la audiencia y las demás pruebas. El perito debe ser objetivo e imparcial; no se aportan dictámenes de quien esté en causal de recusación; el juez puede negar efectos al dictamen si la credibilidad del perito queda seriamente afectada; está prohibido pactar honorarios sujetos al resultado del proceso."),
     ("Arts. 240 a 242", "Para que un hecho pueda considerarse indicio debe estar debidamente probado en el proceso. El juez puede deducir indicios de la conducta procesal de las partes. Los indicios se aprecian en conjunto, teniendo en cuenta su gravedad, concordancia y convergencia, y su relación con las demás pruebas."),
     ("Arts. 244 a 247", "Documento auténtico es aquel sobre cuyo autor hay certeza. Los documentos públicos y privados, en original o copia, se presumen auténticos mientras no hayan sido tachados de falsos o desconocidos; la parte que aporta un documento reconoce su autenticidad y no puede impugnarlo, salvo que al aportarlo alegue su falsedad. Las copias tienen el mismo valor del original, salvo exigencia legal. Los mensajes de datos se valoran como tales si se aportan en el formato en que se generaron o en otro que los reproduzca con exactitud; la simple impresión en papel se valora con las reglas generales de los documentos."),
     ("Arts. 262 y 272", "Los documentos declarativos emanados de terceros se aprecian sin ratificación, salvo que la parte contraria la solicite. Los documentos no firmados ni manuscritos por la parte a quien se atribuyen, y los dispositivos y representativos de terceros, pueden desconocerse en la oportunidad de la tacha, con expresión de los motivos; si no se establece su autenticidad, el documento carece de eficacia probatoria."),
     ("Art. 372, nums. 4 y 10", "La inasistencia injustificada del demandado a la audiencia inicial hace presumir ciertos los hechos de la demanda susceptibles de confesión, y la del demandante, los de las excepciones. El juez decreta las pruebas con los límites del art. 168 y el dictamen debe aportarse con no menos de diez días de antelación a la audiencia de instrucción y juzgamiento."),
    ], vig="Texto del Normograma de la Cancillería (actualizado a julio de 2019); estos artículos no aparecen modificados.", v=True),
 LB("L906", "Ley 906 de 2004 (Código de Procedimiento Penal)", "Prueba en el sistema acusatorio: exclusión, admisibilidad y conocimiento para condenar", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_0906_2004.htm",
    [("Art. 7", "Toda persona se presume inocente; la duda se resuelve a favor del procesado; para condenar debe existir convencimiento de la responsabilidad penal del acusado, más allá de toda duda."),
     ("Art. 23", "Cláusula de exclusión: toda prueba obtenida con violación de las garantías fundamentales es nula de pleno derecho y debe excluirse; igual tratamiento reciben las pruebas que sean consecuencia de las excluidas o que solo puedan explicarse en razón de su existencia."),
     ("Art. 232", "Si la orden de registro y allanamiento se expide sin los requisitos esenciales, la diligencia es inválida y los elementos que de ella dependan carecen de valor y se excluyen (la Corte retiró las expresiones «directa y exclusivamente» y el uso para fines de impugnación)."),
     ("Arts. 357, 359, 360 y 361", "En la audiencia preparatoria las partes piden sus pruebas; excepcionalmente, agotadas esas solicitudes, el Ministerio Público puede pedir una prueba no solicitada que pueda tener esencial influencia en los resultados del juicio. Las partes y el Ministerio Público pueden pedir la exclusión, el rechazo o la inadmisibilidad de los medios de prueba; el juez excluye la prueba ilegal, incluida la obtenida con violación de los requisitos formales. El juez no puede decretar pruebas de oficio."),
     ("Arts. 375 y 376", "Es pertinente la prueba que se refiere directa o indirectamente a los hechos, la que hace más o menos probable un hecho o la que toca la credibilidad de un testigo o perito. Toda prueba pertinente es admisible salvo peligro de grave perjuicio indebido, probabilidad de confusión o escaso valor probatorio, o dilación injustificada."),
     ("Arts. 379 y 381", "El juez solo valora las pruebas practicadas y controvertidas en su presencia; la admisibilidad de la prueba de referencia es excepcional. Para condenar se requiere conocimiento más allá de toda duda, fundado en las pruebas debatidas en el juicio; la sentencia condenatoria no puede fundarse exclusivamente en pruebas de referencia."),
     ("Arts. 437 y 438", "Prueba de referencia es toda declaración hecha fuera del juicio oral que se aduce para probar o excluir elementos del delito cuando no puede rendirse en él; solo es admisible en los casos del art. 438, entre ellos el declarante que ha fallecido."),
     ("Art. 455", "Para los efectos del art. 23 se tienen en cuenta los criterios del vínculo atenuado, la fuente independiente, el descubrimiento inevitable y los demás que establezca la ley."),
    ], v=True),
 LB("L1437P2", "Ley 1437 de 2011 (CPACA), parte segunda", "Pruebas en lo contencioso administrativo", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr005.htm",
    [("Art. 211", "En lo no regulado en el CPACA se aplican en materia probatoria las normas del procedimiento civil (hoy el Código General del Proceso, que derogó el CPC)."),
     ("Art. 212 (num. 2 mod. Ley 2080, art. 53)", "En primera instancia las pruebas se piden con la demanda, la contestación, la reforma, la reconvención, las excepciones y los incidentes. En segunda instancia solo se decretan en los casos enumerados, entre ellos las que se dejaron de practicar sin culpa de la parte que las pidió."),
     ("Art. 213", "El juez o magistrado ponente puede decretar de oficio, en cualquier instancia, las pruebas necesarias para esclarecer la verdad; también, oídas las alegaciones y antes de sentenciar, para aclarar puntos oscuros o difusos, con práctica hasta en diez días; las partes pueden pedir, por una vez, pruebas para contraprobar."),
     ("Art. 214", "Toda prueba obtenida con violación del debido proceso es nula de pleno derecho y debe excluirse, igual que las que sean consecuencia necesaria de ella; la practicada en una actuación anulada conserva validez frente a quienes pudieron contradecirla."),
     ("Art. 217", "No vale la confesión de los representantes de las entidades públicas; puede pedirse que el representante administrativo rinda informe escrito bajo juramento sobre los hechos, so pena de multa de cinco a diez salarios mínimos si no lo rinde a tiempo o no responde explícitamente."),
     ("Arts. 218 a 222 (mod. Ley 2080, arts. 54 a 58)", "Las partes pueden aportar el dictamen o pedir que el juez lo decrete, y el juez puede decretarlo de oficio; su contradicción y práctica se rigen por el CGP en lo no previsto. El dictamen pedido por las partes se pone a su disposición y la audiencia de contradicción solo se hace pasados al menos quince días; si lo rinde una autoridad pública el juez puede prescindir de la audiencia de contradicción. Las entidades públicas pueden contratar directamente expertos para aportar o contradecir dictámenes."),
    ], vig="Arts. 211, 213, 214 y 217 leídos en texto de 2019 sin modificaciones de la Ley 2080 para ellos; arts. 212 (num. 2) y 218 a 222 leídos en el texto de la Ley 2080.", v=True),
 LB("C086", "Corte Constitucional, sentencia C-086 de 2016", "Carga dinámica de la prueba (art. 167 CGP)", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2016/C-086-16.htm",
    [("Decisión", "Declaró exequible la expresión «podrá» del inciso 2 del art. 167 del CGP."),
     ("Subregla", "La regla general es que cada parte prueba el supuesto de hecho que invoca; la distribución de la carga es una excepción que el juez valora caso por caso, motivadamente y con recurso. El decreto oficioso de pruebas es un instrumento distinto que no releva a las partes de su diligencia; en algunos casos el decreto de oficio o la distribución de la carga se vuelven un verdadero deber funcional del juez.")], v=True),
 LB("SU159", "Corte Constitucional, sentencia SU-159 de 2002", "Prueba ilícita: se excluye la prueba, no necesariamente el proceso", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2002/SU159-02.htm",
    [("Subregla", "La nulidad del art. 29 de la Constitución recae sobre la prueba obtenida con violación del debido proceso, que debe excluirse expresamente; no contamina por sí sola todo el proceso. Solo hay defecto de la decisión si la prueba ilícita fue determinante y no existen otras pruebas válidas e independientes que la sostengan.")], v=True),
 LB("C591", "Corte Constitucional, sentencia C-591 de 2005", "Cláusula de exclusión en la Ley 906 de 2004", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2005/C-591-05.htm",
    [("Subreglas", "La regla de exclusión opera en todas las etapas y cubre elementos materiales probatorios y evidencia física. Los criterios del art. 455 (vínculo atenuado, fuente independiente, descubrimiento inevitable) solo permiten admitir ciertas pruebas derivadas. Cuando la prueba se obtuvo mediante tortura, desaparición forzada o ejecución extrajudicial, el juez debe declarar la nulidad del proceso, excluir la prueba ilícita y sus derivadas, y el asunto pasa a otro juez."),
     ("Art. 232", "Halló contraria al art. 29 de la Constitución la restricción de la exclusión a lo que dependa «directa y exclusivamente» del registro inválido.")],
    nota="La parte resolutiva no pudo leerse completa en la página (texto truncado); las subreglas se tomaron de la parte motiva y la inexequibilidad de las expresiones del art. 232 de la nota del Normograma de la Cancillería.", v=True),
]

LECC = [
 L('M32l1', 'Qué hay que probar, quién lo prueba y cuándo', '''
**Necesidad de la prueba.** Toda decisión judicial se funda en pruebas **regular y oportunamente** allegadas (CGP, art. 164). El agente del Ministerio Público no puede pedir ni conceptuar sobre hechos que el expediente no acredita: su concepto también parte de lo probado.

**Carga de la prueba (art. 167).**

| Regla | Contenido | Pista en el caso |
|---|---|---|
| General | Cada parte prueba el supuesto de hecho de la norma cuyo efecto persigue | «El demandante dice que…, pero no aporta» |
| Carga dinámica | El juez, **de oficio o a petición**, exige probar a la parte en **mejor posición**: cercanía con la prueba, tener el objeto de prueba, conocimiento técnico, haber intervenido en los hechos, indefensión de la contraparte | Historia clínica en poder de la clínica; registros de la empresa |
| Momento | Al decretar pruebas, durante su práctica o **antes de fallar**; con término para aportar y contradicción; la decisión es **recurrible** | |
| Sin prueba | Hechos **notorios** y afirmaciones o negaciones **indefinidas** | «Nunca me pagaron» |

La Corte Constitucional (C-086 de 2016) declaró exequible el «podrá» del art. 167: la distribución es una herramienta que el juez valora caso por caso y motiva, no una inversión automática; el decreto de oficio es otra herramienta, que no releva a las partes de su diligencia.

**Oportunidades (art. 173).** Las pruebas se piden y practican en los términos del código. El juez **no ordena** lo que la parte pudo conseguir por **derecho de petición**, salvo que la petición no se haya atendido, hecho que se acredita **sumariamente**.

**El Ministerio Público en el proceso civil y de familia.** Interviene como **sujeto procesal especial** con facultades para **pedir, aportar y controvertir pruebas**, interponer recursos, emitir conceptos y solicitar nulidades (CGP, art. 46, par.). Por eso puede pedir la distribución de la carga, el rechazo de una prueba o un decreto de oficio, pero **no decreta** nada: decide el juez.

> Para recordarlo: **prueba quien afirma; si el otro tiene la prueba en la mano, el juez puede repartir la carga, y el agente puede pedírselo.**
''', rec='Art. 167: regla general + carga dinámica (de oficio o a petición, con término, contradicción y recurso). Hechos notorios y negaciones indefinidas: sin prueba. Art. 173: lo que se consigue por derecho de petición no se pide al juez, salvo petición no atendida.', trampa='Tratar la carga dinámica como una presunción automática contra la parte fuerte, o creer que solo procede a solicitud de parte.', fuentes=['L1564', 'C086']),
 L('M32l2', 'Decretar, rechazar y pedir pruebas: CGP, CPACA y Ley 906', '''
**Rechazo (CGP, art. 168).** El juez rechaza, por **auto motivado**, las pruebas **ilícitas**, las notoriamente **impertinentes** (no tocan los hechos), las **inconducentes** (el medio no sirve legalmente para probar ese hecho) y las manifiestamente **superfluas** (sobran porque el hecho ya está probado).

**De oficio (arts. 169 y 170).** El juez **debe** decretar de oficio las pruebas necesarias para esclarecer los hechos, también antes de fallar. Los testigos de oficio deben estar mencionados en otras pruebas o en actos de las partes; el auto no admite recurso y las pruebas quedan sujetas a contradicción.

**Contencioso administrativo.**

| Norma | Regla |
|---|---|
| CPACA, art. 211 | Lo no regulado se rige por el régimen probatorio civil (hoy CGP) |
| Art. 212 | En segunda instancia solo se decretan pruebas en los casos enumerados, entre ellos las que no se practicaron **sin culpa** de quien las pidió (Ley 2080, art. 53) |
| Art. 213 | Pruebas de oficio en cualquier instancia y, oídas las alegaciones, **antes de sentenciar**, para aclarar puntos oscuros; práctica en diez días |
| Art. 217 | **No vale la confesión** del representante de una entidad pública; se pide **informe escrito bajo juramento** |
| Art. 180, num. 10 | En la audiencia inicial solo se decretan las pruebas necesarias sobre hechos en **disconformidad** |

**Proceso penal (Ley 906).** Las partes piden sus pruebas en la audiencia preparatoria; el Ministerio Público solo **excepcionalmente**, **agotadas** las solicitudes de las partes, puede pedir una prueba no solicitada con **esencial influencia** en el resultado (art. 357). El juez **no** decreta pruebas de oficio (art. 361). Las partes **y el Ministerio Público** pueden pedir exclusión, rechazo o inadmisión (art. 359). Toda prueba pertinente es admisible, salvo grave perjuicio indebido, confusión o escaso valor probatorio, o dilación (art. 376).

> Para recordarlo: **civil y contencioso: el juez prueba de oficio; penal: nunca de oficio, y el Ministerio Público pide prueba solo por excepción y al final.**
''', rec='CGP 168: ilícitas, impertinentes, inconducentes, superfluas, por auto motivado. CPACA 213: oficio antes de sentenciar; 217: sin confesión de la entidad, informe juramentado. Ley 906: 357 (MP excepcional), 359 (MP pide exclusión), 361 (sin oficio).', trampa='Trasladar al proceso penal el decreto de oficio del CGP, o pedir confesión al alcalde en lo contencioso.', fuentes=['L1564', 'L1437P2', 'L906']),
 L('M32l3', 'Valorar: sana crítica, indicios, dictamen, documentos y declaración de parte', '''
**Sana crítica (CGP, art. 176).** Las pruebas se aprecian **en conjunto**, con las reglas de la lógica, la ciencia y la experiencia, y el juez explica el mérito de cada una. El concepto del agente del Ministerio Público debe hacer lo mismo: decir **qué prueba** sostiene cada hecho y **por qué** le cree.

**Indicios (arts. 240 a 242).** El hecho indicador debe estar **debidamente probado**; la conducta procesal de las partes puede ser indicio; se aprecian en conjunto por **gravedad, concordancia y convergencia**. Un indicio montado sobre una afirmación sin prueba no vale.

**Dictamen pericial (arts. 226 a 235).** Un dictamen por parte sobre un mismo hecho; nada de puntos de derecho; debe revelar idoneidad, casos y designaciones anteriores por la misma parte. Contradicción: citar al perito, aportar otro dictamen o ambas, dentro del traslado o de los **tres días** siguientes a la notificación del auto que lo pone en conocimiento. **Si el perito citado no asiste, el dictamen no tiene valor.** Se valora por solidez, claridad, exhaustividad, precisión, idoneidad del perito y su comportamiento (art. 232). Los **honorarios sujetos al resultado** están prohibidos y la falta de imparcialidad puede restarle todo efecto (art. 235). En lo contencioso, la Ley 2080 remite al CGP y prevé audiencia de contradicción no antes de quince días (CPACA, arts. 218 y 219).

**Documentos (arts. 244 a 272).** Se presumen **auténticos** mientras no se tachen de falsos o se desconozcan; quien aporta un documento **reconoce su autenticidad**. La impresión de un mensaje de datos se valora como documento común (art. 247). El documento no firmado por la parte a quien se atribuye puede **desconocerse** con motivos; si no se establece su autenticidad, **carece de eficacia** (art. 272).

**Declaración de parte y confesión.** La declaración favorable a quien la rinde **no es confesión** y se valora con las reglas generales (art. 191). La confesión se acepta con sus explicaciones, **salvo prueba que las desvirtúe** (art. 196). La inasistencia al interrogatorio hace presumir ciertos los hechos **susceptibles de confesión** (arts. 205 y 372, num. 4).

**Prueba trasladada (art. 174).** Vale sin más formalidades si la parte contra quien se aduce pudo controvertirla en el proceso de origen; si no, debe contradecirse en el nuevo.

> Para recordarlo: **sin hecho probado no hay indicio; sin perito en la audiencia no hay dictamen; lo que uno dice a su favor no es confesión.**
''', rec='Sana crítica y motivación. Indicio: hecho indicador probado + gravedad, concordancia, convergencia. Dictamen: perito citado que no asiste, sin valor; honorarios por resultado, prohibidos. Documento aportado: su aportante no lo impugna. Declaración favorable: no es confesión.', trampa='Dar por probado un hecho con la sola afirmación de la parte que lo alega, o preferir automáticamente un dictamen por venir de una entidad oficial.', fuentes=['L1564', 'L1437P2']),
 L('M32l4', 'Prueba ilícita, estándar penal y respaldo probatorio de la conciliación', '''
**La regla constitucional.** Es nula de pleno derecho la prueba obtenida con violación del debido proceso (CP, art. 29). La repiten el CGP (art. 164), el CPACA (art. 214, que excluye también las pruebas que sean consecuencia necesaria) y la Ley 906 (art. 23, que extiende la exclusión a las pruebas derivadas).

**Qué se anula.** La nulidad recae sobre **la prueba**, no sobre todo el proceso. Solo hay defecto en la decisión si la prueba ilícita fue **determinante** y no quedan otras pruebas válidas e independientes (SU-159 de 2002). **Excepción grave:** si la prueba se obtuvo con **tortura, desaparición forzada o ejecución extrajudicial**, el juez declara la **nulidad del proceso**, excluye la prueba y sus derivadas y el asunto pasa a otro juez (C-591 de 2005).

**Derivadas (Ley 906, art. 455).** Se pueden admitir ciertas pruebas derivadas por **vínculo atenuado**, **fuente independiente** o **descubrimiento inevitable**. Quien pretende usarlas debe demostrar el criterio; no se presumen.

**Registros inválidos (art. 232).** Si la orden de registro carece de requisitos esenciales, lo que dependa de la diligencia se excluye. La Corte retiró la limitación a lo que dependiera «directa y exclusivamente» del registro y el uso para impugnar.

**Estándar penal.** Para condenar se exige **conocimiento más allá de toda duda**, fundado en pruebas debatidas en el juicio; la duda favorece al procesado (arts. 7 y 381). La condena **no puede fundarse exclusivamente en prueba de referencia**, aunque esta sea admisible (arts. 381 y 438). El Ministerio Público puede solicitar condena **o absolución** (art. 111).

**Conciliación.** El agente vela porque el acuerdo no lesione el patrimonio público y **tenga respaldo probatorio** (Ley 2220, art. 95); puede pedir pruebas y apoyo técnico (art. 98). Si la cifra pactada excede lo que las pruebas soportan, no la avala.

> Para recordarlo: **se excluye la prueba, no el proceso (salvo tortura); la derivada entra solo con criterio probado; referencia sola no condena; acuerdo sin prueba no se avala.**
''', rec='CP 29, CGP 164, CPACA 214, Ley 906 art. 23: exclusión. SU-159/02: se excluye la prueba; el proceso cae solo si era determinante. C-591/05: tortura = nulidad del proceso y cambio de juez. Ley 906, 381: más allá de toda duda; no solo con referencia. Ley 2220, 95: respaldo probatorio.', trampa='Pedir la nulidad de todo el proceso por cualquier prueba ilícita, o creer que una prueba de referencia admisible basta para condenar.', fuentes=['CPDER', 'L906', 'L1437P2', 'SU159', 'C591', 'L2220']),
]

MAPA = T('Derecho probatorio del agente del Ministerio Público',
  T('!Qué y quién prueba', 'Necesidad (CGP 164)', 'Carga general y dinámica (167; C-086/16)', 'Notorios y negaciones indefinidas', 'Derecho de petición (173)'),
  T('!Decreto y rechazo', 'Ilícitas, impertinentes, inconducentes, superfluas (168)', 'Oficio: CGP 169-170, CPACA 213', 'Penal: sin oficio (361); MP excepcional (357)', 'Entidad pública: informe juramentado (CPACA 217)'),
  T('!Valoración', 'Sana crítica (176)', 'Indicios (240-242)', 'Dictamen (226-235)', 'Documentos (244-272)', 'Confesión y declaración (191, 196, 205)'),
  T('!Prueba ilícita', 'CP 29 · CGP 164 · CPACA 214 · Ley 906 art. 23', 'Se excluye la prueba (SU-159/02)', 'Derivadas: art. 455', 'Tortura: nulidad del proceso (C-591/05)'),
  T('!Estándares', 'Penal: más allá de toda duda (381)', 'Referencia sola no condena', 'Conciliación: respaldo probatorio (Ley 2220, 95)'))

FICHAS = [
 C('¿Quién debe probar en el proceso civil?', 'La parte que persigue el efecto jurídico de la norma; el juez puede distribuir la carga hacia quien está en mejor posición.', 'CGP, art. 167'),
 C('¿Cuándo puede el juez distribuir la carga?', 'Al decretar pruebas, durante su práctica o antes de fallar; de oficio o a petición; con término y contradicción; la decisión es recurrible.', 'CGP, art. 167'),
 C('¿Qué hechos no requieren prueba?', 'Los notorios y las afirmaciones o negaciones indefinidas.', 'CGP, art. 167'),
 C('¿Qué pruebas se rechazan de plano?', 'Ilícitas, notoriamente impertinentes, inconducentes y manifiestamente superfluas, por auto motivado.', 'CGP, art. 168'),
 C('¿Vale la confesión del alcalde en lo contencioso?', 'No; se pide informe escrito bajo juramento al representante.', 'CPACA, art. 217'),
 C('¿Decreta pruebas de oficio el juez penal?', 'No. El Ministerio Público puede pedir una prueba excepcionalmente, agotadas las solicitudes de las partes.', 'Ley 906, arts. 357 y 361'),
 C('¿Qué pasa si el perito citado no asiste?', 'El dictamen no tiene valor, salvo excusa por fuerza mayor o caso fortuito (una sola vez).', 'CGP, art. 228'),
 C('¿Con qué criterios se valora un dictamen?', 'Solidez, claridad, exhaustividad, precisión y calidad de fundamentos, idoneidad del perito, su comportamiento y las demás pruebas.', 'CGP, art. 232'),
 C('¿Qué requisito tiene un indicio?', 'El hecho indicador debe estar debidamente probado; se valoran en conjunto por gravedad, concordancia y convergencia.', 'CGP, arts. 240 y 242'),
 C('¿La declaración favorable de la parte es confesión?', 'No; se valora con las reglas generales de la prueba.', 'CGP, art. 191'),
 C('¿La prueba ilícita anula todo el proceso?', 'No, se excluye la prueba; la decisión cae solo si era determinante y no hay otras pruebas válidas. Con tortura, nulidad del proceso.', 'SU-159 de 2002; C-591 de 2005'),
 C('¿Qué criterios admiten pruebas derivadas en lo penal?', 'Vínculo atenuado, fuente independiente y descubrimiento inevitable.', 'Ley 906, art. 455'),
 C('¿Basta la prueba de referencia para condenar?', 'No; la condena no puede fundarse exclusivamente en ella.', 'Ley 906, art. 381'),
 C('¿Qué verifica el agente antes de avalar un acuerdo conciliatorio?', 'Que no lesione el patrimonio público ni el orden jurídico y que tenga respaldo probatorio.', 'Ley 2220, art. 95'),
]

QS1 = [
 MQ('M32q01', 'En un proceso verbal de responsabilidad médica que se tramita en un juzgado civil del circuito de Montería, Rubén Ospina, adulto mayor con discapacidad visual, demanda a una clínica privada por una cirugía de cataratas que le dejó sin visión en el ojo derecho. La historia clínica, los registros de esterilización y el protocolo quirúrgico están en poder de la clínica, que no los aportó. El demandante pagó la consulta con tarjeta de crédito. Usted, procurador judicial, interviene en defensa de sus derechos fundamentales.',
   'De acuerdo con los artículos 46 y 167 del Código General del Proceso, la actuación más ajustada del agente del Ministerio Público en la audiencia inicial es',
   ('pedir al juez que exija a la clínica aportar esos registros, porque los tiene en su poder y el juez puede distribuir la carga de la prueba', 'Correcto: la parte en mejor posición (tiene el objeto de prueba) puede ser llamada a probar; el MP puede pedirlo como sujeto procesal especial.'),
   [('pedir que se tenga por presumida la culpa de la clínica, porque en la responsabilidad médica la carga dinámica invierte automáticamente la prueba', 'La carga dinámica no es una presunción automática: el juez la decide caso por caso y motivadamente (C-086 de 2016).'),
    ('abstenerse de intervenir en la prueba, porque la distribución de la carga solo procede a solicitud de la parte demandante y no del Ministerio Público', 'Falso: el juez puede hacerlo de oficio o a petición de parte, y el MP puede pedir pruebas (art. 46, par.).'),
    ('pedir que se nieguen las pretensiones desde ya, porque incumbe al demandante probar la culpa y no aportó la historia clínica con la demanda', 'Aplica la regla general donde cabe la excepción y desconoce que la prueba está en poder de la contraparte.')],
   'Ley 1564 de 2012, arts. 46 y 167; Corte Constitucional, C-086 de 2016', lib='L1564', d=3, b=5, f='mejor', r='Prueba en manos del contrario: pida que el juez distribuya la carga; no la presuma.'),
 MQ('M32q02', 'En un proceso verbal de responsabilidad civil extracontractual en Medellín, el apoderado de Lucía Arango, menor de edad lesionada en un accidente de tránsito, pide en la demanda que el juez oficie a la Secretaría de Movilidad para obtener el informe policial del accidente. No aporta prueba de haber pedido ese informe a la Secretaría. La madre de Lucía es docente. El procurador judicial, que interviene en defensa de los derechos de la menor, debe fijar posición frente a esa solicitud.',
   'Conforme al artículo 173 del Código General del Proceso, el agente del Ministerio Público debe advertir que el juez',
   ('se abstiene de oficiar, porque el informe podía obtenerse por derecho de petición y no se acreditó que la petición haya quedado sin atender', 'Correcto: es la regla del art. 173; la excepción exige prueba sumaria de la petición no atendida.'),
   [('debe oficiar de inmediato, porque cuando hay una menor de edad todas las pruebas pedidas se decretan sin examinar si la parte pudo conseguirlas', 'La condición de menor no elimina la regla del art. 173 sobre pruebas obtenibles por derecho de petición.'),
    ('debe rechazar el informe por inconducente, porque un informe de una autoridad de tránsito no sirve para probar cómo ocurrió un accidente', 'El informe no es inconducente; el problema es quién debía conseguirlo.'),
    ('debe oficiar, siempre que el apoderado jure en la audiencia que pidió el documento, porque el juramento basta para acreditar la petición', 'La norma exige acreditar sumariamente que la petición no se atendió, no un juramento genérico en audiencia.')],
   'Ley 1564 de 2012, art. 173', lib='L1564', d=2, b=3, f='quepasa', r='Lo que se consigue con un derecho de petición no se le pide al juez, salvo petición no atendida y acreditada.'),
 MQ('M32q03', 'Mismo proceso de Medellín por las lesiones de la menor Lucía Arango. Esta vez el apoderado aporta con la demanda la copia del derecho de petición radicado ante la Secretaría de Movilidad dos meses antes, con el número de radicado y la constancia de entrega, y afirma que nunca recibió respuesta. La Secretaría queda en el mismo municipio del juzgado. El procurador judicial debe conceptuar sobre la solicitud de oficiar.',
   'Conforme al artículo 173 del Código General del Proceso, el agente del Ministerio Público debe sostener que el juez',
   ('debe decretar el oficio, porque se acreditó sumariamente que la petición no fue atendida y la prueba es útil para el caso', 'Correcto: se cumple la excepción del art. 173 y la prueba es pertinente.'),
   [('debe negar el oficio, porque la parte debía interponer primero una acción de tutela para obtener la respuesta de la Secretaría', 'La norma no exige tutela; basta acreditar sumariamente que la petición no se atendió.'),
    ('debe negar el oficio, porque las pruebas documentales solo pueden aportarse directamente por la parte y nunca pedirse al juez', 'El art. 173 permite pedirlas al juez cuando la petición no fue atendida; el art. 275 prevé informes de entidades.'),
    ('debe decretar el oficio, porque el demandante siempre puede pedir al juez cualquier documento público sin cargas previas', 'Misma conclusión con razón falsa: la regla general exige agotar el derecho de petición.')],
   'Ley 1564 de 2012, art. 173', lib='L1564', d=3, b=4, f='contrastado', r='Petición radicada y sin respuesta, acreditada: ahora sí el juez oficia.'),
 MQ('M32q04', 'Ante la Procuraduría Judicial para Asuntos Administrativos de Yopal, la sociedad Transportes Llanos convoca al municipio a conciliar el pago de la última cuenta de un contrato de transporte escolar. Aporta el contrato, el acta de recibo final firmada por el supervisor y la factura, y afirma que el municipio «nunca pagó» esa cuenta. El apoderado del municipio responde que el contratista debe probar el no pago antes de cualquier acuerdo. El contrato se firmó en temporada de lluvias.',
   'De acuerdo con el artículo 167 del Código General del Proceso y el artículo 95 de la Ley 2220 de 2022, el procurador judicial debe considerar que',
   ('el no pago es una negación indefinida que no requiere prueba, y el respaldo del acuerdo está en el contrato y el acta de recibo', 'Correcto: la negación indefinida no se prueba; el respaldo probatorio está en la obligación y su cumplimiento.'),
   [('el contratista debe aportar un certificado bancario de no pago, porque sin esa prueba el acuerdo carece de respaldo probatorio', 'Exige probar una negación indefinida; el respaldo está en la existencia y exigibilidad de la obligación.'),
    ('basta que las partes estén de acuerdo para dejar constancia del acuerdo, porque la conciliación no exige respaldo probatorio', 'Falso: el agente vela porque el acuerdo tenga respaldo probatorio (art. 95).'),
    ('debe declarar no conciliable el asunto, porque el cobro de una cuenta de un contrato estatal solo puede tramitarse por proceso ejecutivo', 'Sin título ejecutivo reconocido la controversia contractual es conciliable; no basta el cobro para excluirla.')],
   'Ley 1564 de 2012, art. 167; Ley 2220 de 2022, arts. 90 y 95', lib='L1564', d=3, b=5, f='mejor', r='«Nunca me pagaron» no se prueba; el pago lo prueba quien dice haber pagado.'),
 MQ('M32q05', 'En un proceso declarativo en un juzgado civil de Tunja, en el que interviene el procurador judicial en defensa de los derechos del demandado, una persona con discapacidad intelectual que actúa con un apoyo, el demandante pide catorce testimonios para probar que entregó un lote. En la audiencia inicial el demandado, por medio de su apoyo, reconoció la entrega y el juez fijó ese hecho como no controvertido. El juzgado tiene audiencias programadas hasta el mes siguiente.',
   'Según el artículo 168 del Código General del Proceso, frente a los catorce testimonios el agente del Ministerio Público debe pedir que el juez',
   ('los rechace por superfluos en auto motivado, porque el hecho que pretenden probar ya no está en discusión', 'Correcto: el hecho está fijado como no controvertido; las pruebas sobran (art. 168; art. 372, num. 10).'),
   [('los decrete todos, porque el derecho a probar es absoluto y el juez no puede limitar los medios pedidos por las partes', 'El derecho a probar tiene límites legales: el art. 168 ordena rechazar las superfluas.'),
    ('los rechace por ilícitos sin necesidad de motivar, porque la prueba repetida viola el debido proceso de la contraparte', 'No son ilícitos, y el rechazo exige providencia motivada.'),
    ('decrete solo dos de oficio y declare desierta la solicitud, porque el Ministerio Público fija el número de testigos', 'Silla equivocada: el MP pide; el juez decide. Y no existe la «deserción» de la prueba.')],
   'Ley 1564 de 2012, arts. 168 y 372', lib='L1564', d=2, b=3, f='mejor', r='Hecho no controvertido: los testimonios sobran; rechazo motivado.'),
 MQ('M32q06', 'En una reparación directa contra el municipio de Florencia por la muerte de un motociclista que cayó en una zanja sin señalizar, el apoderado de la familia pide el interrogatorio de parte del alcalde para que «confiese» que la obra no tenía señales. El procurador judicial asignado al juzgado administrativo revisa las solicitudes antes de la audiencia inicial. El alcalde fue elegido en 2023.',
   'De acuerdo con los artículos 211 y 217 del CPACA, el agente del Ministerio Público debe advertir que lo procedente es',
   ('pedir que el representante de la entidad rinda informe escrito bajo juramento, porque su confesión no tiene valor probatorio', 'Correcto: art. 217 del CPACA; el informe juramentado es el medio idóneo.'),
   [('decretar el interrogatorio con efecto de confesión, porque el CPACA remite al CGP y allí la confesión de parte es plena prueba', 'La remisión al CGP opera en lo no regulado; el art. 217 regula expresamente el caso.'),
    ('decretar el interrogatorio del alcalde y valorar su silencio como confesión presunta, porque el art. 205 del CGP se aplica a toda parte', 'Contradice el art. 217: no vale la confesión del representante de la entidad.'),
    ('negar cualquier prueba sobre la señalización, porque los hechos de una obra pública se presumen ajustados a la ley', 'Esa presunción no existe para los hechos; el daño debe probarse por los medios idóneos.')],
   'Ley 1437 de 2011, arts. 211 y 217', lib='L1437P2', d=3, b=4, f='mejor', r='Entidad pública: no confiesa; rinde informe bajo juramento.'),
 MQ('M32q07', 'En el Tribunal Administrativo del Cauca, en Popayán, se tramita la nulidad y restablecimiento de una docente desvinculada. Oídas las alegaciones, el procurador judicial advierte que hay dos certificaciones de salario contradictorias y que de ellas depende la liquidación del restablecimiento. Ninguna parte pidió aclararlas. La demandante trabajó en una institución rural del municipio de Timbío.',
   'De acuerdo con el artículo 213 del CPACA, la solicitud más ajustada del agente del Ministerio Público es',
   ('pedir al magistrado ponente que, antes de sentenciar, decrete de oficio la prueba que aclare el salario, con práctica hasta en diez días', 'Correcto: el art. 213 permite pruebas de oficio, oídas las alegaciones, para aclarar puntos oscuros o difusos.'),
   [('pedir que se nieguen las pretensiones, porque la carga era de la demandante y en lo contencioso no caben pruebas de oficio después de alegar', 'Falso: el art. 213 permite el decreto oficioso antes de sentenciar.'),
    ('ordenar directamente a la secretaría de educación que expida una certificación definitiva, porque el Ministerio Público dirige la prueba', 'Silla equivocada: el MP pide; decreta el magistrado ponente.'),
    ('pedir una sentencia inhibitoria, porque cuando las pruebas se contradicen el juez no puede decidir el fondo', 'La contradicción se resuelve con valoración o con prueba de oficio, no con fallo inhibitorio.')],
   'Ley 1437 de 2011, art. 213', lib='L1437P2', d=3, b=5, f='mejor', r='Punto oscuro después de alegar: pida prueba de oficio antes de sentencia.'),
 MQ('M32q08', 'En la audiencia preparatoria de un juicio por homicidio en Cúcuta, la Fiscalía y la defensa terminan sus solicitudes probatorias. Ninguna pidió el testimonio del médico legista que practicó la necropsia, cuyo informe menciona una trayectoria del disparo incompatible con la versión de la Fiscalía. El procurador judicial considera que esa declaración puede cambiar el resultado. En la sala hay periodistas.',
   'Conforme a los artículos 357 y 361 de la Ley 906 de 2004, la actuación correcta del agente del Ministerio Público es',
   ('solicitar excepcionalmente el testimonio del legista, porque se agotaron las solicitudes de las partes y puede ser decisivo', 'Correcto: es la hipótesis exacta del art. 357.'),
   [('pedir al juez que decrete de oficio el testimonio, porque el juez de conocimiento debe buscar la verdad cuando las partes omiten pruebas', 'El art. 361 prohíbe al juez decretar pruebas de oficio.'),
    ('abstenerse, porque en el sistema acusatorio el Ministerio Público nunca puede pedir pruebas y solo vigila la legalidad', 'Falso: el art. 357 le da esa facultad excepcional.'),
    ('pedir el testimonio antes de que la Fiscalía presente sus solicitudes, para que el juez lo tenga en cuenta al ordenar las demás', 'El MP solo pide cuando se han agotado las solicitudes de las partes.')],
   'Ley 906 de 2004, arts. 357 y 361', lib='L906', d=3, b=5, f='mejor', r='Penal: el MP pide prueba solo al final y por excepción; el juez nunca de oficio.'),
 MQ('M32q09', 'En Barrancabermeja, la policía judicial allanó una vivienda con una orden del fiscal que no indicaba el lugar ni los motivos. Hallaron 2 kilos de cocaína y, en el celular incautado, los datos de un comprador que después declaró contra el acusado. Antes del allanamiento, un vecino ya había declarado ante la Fiscalía que vio al acusado vender droga en la esquina. En la audiencia preparatoria el procurador judicial fija su posición.',
   'De acuerdo con los artículos 23, 232 y 359 de la Ley 906 de 2004 y la sentencia SU-159 de 2002, el agente del Ministerio Público debe solicitar',
   ('la exclusión de la droga, del celular y del testimonio del comprador, sin pedir la nulidad, porque lo del vecino es independiente', 'Correcto: se excluyen la prueba ilícita y sus derivadas; la nulidad recae sobre la prueba y subsiste la fuente independiente.'),
   [('la nulidad de toda la actuación desde el allanamiento, porque una prueba ilícita contamina necesariamente todo el proceso penal', 'La SU-159 rechaza esa tesis: se excluye la prueba, no el proceso.'),
    ('la exclusión solo de la droga, porque el testimonio del comprador es prueba testimonial y no depende directa y exclusivamente del registro', 'La Corte retiró esa limitación; la prueba derivada también se excluye (art. 23).'),
    ('la admisión de todo para fines de impugnación, porque las pruebas ilícitas sirven para atacar la credibilidad del acusado', 'Esa posibilidad del art. 232 fue retirada del ordenamiento.')],
   'Ley 906 de 2004, arts. 23, 232 y 359; SU-159 de 2002; C-591 de 2005', lib='L906', d=3, b=5, f='mejor', r='Allanamiento inválido: fuera la prueba y sus derivadas; lo independiente queda.'),
 MQ('M32q10', 'En Barrancabermeja, la policía judicial allanó una vivienda con una orden del fiscal que no indicaba el lugar ni los motivos, y en el celular incautado halló los datos de un comprador. Antes, un vecino había declarado ante la Fiscalía que vio al acusado vender droga. Ahora la Fiscalía alega que el celular debe admitirse porque, de todos modos, se habría encontrado: muestra que una segunda orden de registro, válida y expedida con base en la declaración del vecino, ya estaba firmada y en camino a la misma vivienda cuando se hizo el allanamiento defectuoso. La defensa insiste en la exclusión total. El procurador judicial interviene.',
   'De acuerdo con los artículos 23 y 455 de la Ley 906 de 2004, el agente del Ministerio Público debe sostener que',
   ('el celular puede admitirse si la Fiscalía demuestra el descubrimiento inevitable con la orden válida ya expedida y en camino', 'Correcto: el art. 455 admite el descubrimiento inevitable; la carga de demostrarlo es de quien lo invoca.'),
   [('el celular debe excluirse en todo caso, porque la ley no admite ninguna excepción a la exclusión de las pruebas derivadas', 'Falso: el art. 455 prevé vínculo atenuado, fuente independiente y descubrimiento inevitable.'),
    ('el celular debe admitirse sin más análisis, porque la defensa no objetó la incautación en el momento de la diligencia', 'La falta de objeción en la diligencia no convalida la prueba ni releva de probar el criterio.'),
    ('el celular debe admitirse porque su contenido confirma la culpabilidad, y una prueba que resulta cierta deja de ser ilícita', 'La veracidad del resultado no sanea la ilicitud; se exige un criterio legal.')],
   'Ley 906 de 2004, arts. 23 y 455; C-591 de 2005', lib='L906', d=3, b=5, f='contrastado', r='Derivada: entra solo si se prueba vínculo atenuado, fuente independiente o descubrimiento inevitable.'),
 MQ('M32q11', 'En Valledupar, un capturado por secuestro firmó una declaración en la que reveló dónde estaba la víctima. El dictamen de Medicina Legal establece lesiones compatibles con descargas eléctricas causadas durante su custodia policial, y dos agentes reconocen en entrevista que lo «presionaron». La víctima fue rescatada en el lugar indicado. El juez de conocimiento ya conoció la declaración al resolver una solicitud previa. El procurador judicial debe fijar su posición.',
   'De acuerdo con los artículos 23 y 455 de la Ley 906 de 2004 y la sentencia C-591 de 2005, el agente del Ministerio Público debe solicitar',
   ('la nulidad del proceso y la exclusión de la declaración y sus derivadas, con remisión a otro juez, por haber mediado tortura', 'Correcto: la C-591 fija esa consecuencia especial para la tortura.'),
   [('solo la exclusión de la declaración, porque la ilicitud de una prueba nunca afecta la validez del proceso ni la competencia del juez', 'Es la regla general, pero con tortura la Corte ordena la nulidad del proceso y el cambio de juez.'),
    ('la admisión de la declaración, porque el rescate de la víctima en el lugar indicado demuestra que lo dicho era cierto', 'La verdad del resultado no sanea una prueba obtenida con tortura.'),
    ('la exclusión de la declaración y la admisión del hallazgo por vínculo atenuado, porque el rescate ocurrió días después', 'Con tortura se excluyen la prueba y sus derivadas; el tiempo transcurrido no atenúa el vínculo aquí.')],
   'Ley 906 de 2004, arts. 23 y 455; Corte Constitucional, C-591 de 2005', lib='C591', d=3, b=5, f='quepasa', r='Tortura: nulidad del proceso, exclusión de todo lo derivado y otro juez.'),
 MQ('M32q12', 'En el juicio por acceso carnal violento en Riohacha, la única prueba de la responsabilidad es la entrevista que la víctima, mayor de edad, rindió ante la policía judicial antes de fallecer por causas ajenas al proceso; el juez la admitió como prueba de referencia. El médico que la atendió declaró en juicio que no encontró lesiones. No hay más testigos. El procurador judicial prepara su alegato de conclusión.',
   'De acuerdo con los artículos 7, 381 y 438 de la Ley 906 de 2004, la solicitud más ajustada del agente del Ministerio Público es',
   ('pedir la absolución, porque la condena no puede fundarse solo en prueba de referencia, aunque se haya admitido', 'Correcto: admisible no es suficiente; el art. 381 prohíbe condenar solo con referencia.'),
   [('pedir la condena, porque la prueba de referencia admitida por fallecimiento de la declarante tiene el mismo valor que un testimonio en juicio', 'Confunde admisibilidad con suficiencia; el art. 381 lo impide.'),
    ('pedir la nulidad del juicio para que la Fiscalía repita la entrevista con otro investigador, porque así se perfecciona la prueba', 'No hay causal de nulidad y la declarante falleció; además se busca corregir el déficit probatorio de la acusación.'),
    ('pedir al juez que decrete de oficio nuevas pruebas, porque ante la duda debe buscar la verdad antes de fallar', 'El juez penal no decreta pruebas de oficio (art. 361); la duda favorece al acusado.')],
   'Ley 906 de 2004, arts. 7, 111, 381 y 438', lib='L906', d=3, b=5, f='mejor', r='Prueba de referencia sola: no condena, aunque sea admisible.'),
 MQ('M32q13', 'En un proceso de simulación que se tramita en Sogamoso, interviene el procurador judicial porque uno de los herederos demandantes es un adolescente. Están probados con documentos el parentesco entre vendedor y comprador y que el vendedor siguió viviendo y cobrando arriendos del inmueble; la escritura muestra un precio muy inferior al avalúo catastral. La demanda afirma, sin ninguna prueba, que el comprador no tenía ingresos para pagar.',
   'De acuerdo con los artículos 240 y 242 del Código General del Proceso, la valoración más ajustada que debe proponer el agente del Ministerio Público es',
   ('valorar en conjunto el parentesco, la retención del bien y el precio, y descartar la falta de ingresos por no estar probada', 'Correcto: solo los hechos probados sirven de indicio; los demás se aprecian por gravedad, concordancia y convergencia.'),
   [('tener por probada la simulación con el solo indicio del parentesco, porque entre familiares la ley presume que las ventas son simuladas', 'No existe esa presunción; un solo indicio leve no basta.'),
    ('valorar los cuatro indicios, porque las afirmaciones de la demanda se presumen ciertas mientras el demandado no las desvirtúe', 'Las afirmaciones de la demanda no son prueba; el hecho indicador debe estar probado (art. 240).'),
    ('descartar todos los indicios, porque la simulación solo puede probarse con una contraescritura firmada por las partes', 'Falso: los indicios son medio de prueba (art. 165) y se valoran con sana crítica.')],
   'Ley 1564 de 2012, arts. 165, 176, 240 y 242', lib='L1564', d=3, b=5, f='comprension', r='Sin hecho indicador probado no hay indicio.'),
 MQ('M32q14', 'En un proceso de alimentos en un juzgado de familia de Armenia, a favor de dos niños, el padre demandado no asistió a la audiencia inicial ni presentó excusa en los tres días siguientes. La demanda afirma que él gana 6 millones de pesos mensuales como contratista de una constructora; obra además un certificado de la constructora con su vinculación, sin el valor de los honorarios. El procurador judicial de familia conceptúa sobre la capacidad económica.',
   'De acuerdo con los artículos 205 y 372 del Código General del Proceso, el agente del Ministerio Público debe sostener que',
   ('se presumen ciertos los ingresos afirmados en la demanda, por ser un hecho personal del demandado susceptible de confesión', 'Correcto: la inasistencia injustificada del demandado presume ciertos los hechos de la demanda susceptibles de confesión.'),
   [('no puede presumirse nada, porque en los procesos de familia con niños la inasistencia del demandado no produce efectos probatorios', 'Falso: el art. 372, num. 4, se aplica; los niños son los beneficiados por la presunción.'),
    ('los ingresos solo se prueban con declaración de renta, porque la capacidad económica es un hecho que no admite confesión', 'Los ingresos propios son hechos personales que admiten confesión.'),
    ('debe archivarse el proceso, porque la inasistencia de una parte a la audiencia inicial lo termina por desistimiento tácito', 'El proceso termina solo si no concurre ninguna de las partes.')],
   'Ley 1564 de 2012, arts. 191, 205 y 372, num. 4', lib='L1564', d=3, b=4, f='quepasa', r='Demandado ausente sin excusa: se presumen ciertos los hechos de la demanda que él podría confesar.'),
]

QS2 = [
 MQ('M32q15', 'En una reparación directa contra el departamento del Tolima por las lesiones que sufrió Ernesto Quiroga al caer de un puente peatonal en Ibagué, la única prueba de sus ingresos es su propio interrogatorio, en el que afirma que ganaba 4 millones de pesos al mes como comerciante independiente. No aportó libros, declaraciones tributarias ni testigos. El apoderado del departamento no le hizo preguntas sobre ese punto. El procurador judicial prepara su concepto sobre el lucro cesante.',
   'De acuerdo con los artículos 167 y 191 del Código General del Proceso, aplicables por remisión del artículo 211 del CPACA, el agente del Ministerio Público debe sostener que',
   ('ese ingreso no queda probado con la sola declaración del demandante, porque lo que la parte dice a su favor no es confesión', 'Correcto: la declaración favorable se valora con las reglas generales y, sin respaldo, no prueba el monto.'),
   [('el ingreso está confesado, porque toda declaración rendida bajo juramento por una parte en el interrogatorio constituye confesión', 'La confesión exige hechos adversos al confesante o favorables a la contraparte (art. 191, num. 2).'),
    ('el ingreso quedó aceptado, porque el apoderado del departamento no lo controvirtió y el silencio de la contraparte equivale a admitirlo', 'No hay regla que convierta el silencio de la contraparte en prueba del hecho.'),
    ('la declaración debe excluirse por ilícita, porque las partes no pueden rendir declaraciones que les sean favorables en su propio proceso', 'La declaración de parte es medio de prueba (art. 165); no es ilícita, se valora.')],
   'Ley 1564 de 2012, arts. 165, 167 y 191; Ley 1437 de 2011, art. 211', lib='L1564', d=3, b=4, f='comprension', r='Lo que la parte dice a su favor no es confesión: necesita respaldo.'),
 MQ('M32q16', 'En un juzgado de familia de Zipaquirá se tramita la rendición de cuentas de la guarda de Daniela Rojas, hoy mayor de edad. En el interrogatorio, el exguardador admite que recibió 30 millones de pesos por arriendos de un apartamento de Daniela, pero añade que todo lo gastó en la pensión del colegio. El colegio certifica que Daniela estudió esos años con beca total. El exguardador vive en Cajicá. El procurador judicial de familia conceptúa.',
   'De acuerdo con el artículo 196 del Código General del Proceso, el agente del Ministerio Público debe sostener que',
   ('la confesión de los arriendos se mantiene y la explicación del gasto cae, porque la certificación del colegio la desvirtúa', 'Correcto: la confesión se acepta con sus explicaciones salvo prueba que las desvirtúe.'),
   [('debe aceptarse la confesión con su explicación completa, porque la confesión es indivisible y no admite ser separada por el juez', 'La indivisibilidad cede ante la prueba que desvirtúa la explicación (art. 196).'),
    ('la confesión no vale, porque una declaración acompañada de explicaciones favorables al confesante deja de ser confesión', 'Las explicaciones no destruyen la confesión del hecho adverso.'),
    ('el juez puede dividir la confesión a su arbitrio y tomar solo lo desfavorable, porque la confesión siempre se aprecia por partes', 'La división no es libre: requiere prueba que desvirtúe la explicación o hechos sin conexión.')],
   'Ley 1564 de 2012, arts. 191 y 196', lib='L1564', d=3, b=5, f='comprension', r='Confesión con explicación: se acepta toda, salvo prueba que desvirtúe la explicación.'),
 MQ('M32q17', 'En un juzgado civil de Barranquilla, una mujer con discapacidad física demanda a una constructora por el colapso de una rampa de acceso. La constructora aportó el dictamen de un ingeniero que atribuye el colapso al mal uso. La demandante pidió a tiempo la comparecencia del perito. El día de la audiencia de instrucción el perito no asistió ni presentó excusa. El juez propone valorar el dictamen «con cautela». El procurador judicial interviene.',
   'De acuerdo con el artículo 228 del Código General del Proceso, el agente del Ministerio Público debe solicitar que',
   ('se declare que el dictamen no tiene valor, porque el perito citado no asistió a la audiencia de instrucción ni presentó excusa por fuerza mayor', 'Correcto: es la consecuencia expresa del art. 228.'),
   [('se valore el dictamen con menor peso, porque la inasistencia del perito afecta su credibilidad, pero no lo priva de eficacia probatoria', 'La ley no deja margen: sin comparecencia del perito citado, el dictamen no tiene valor.'),
    ('se fije nueva fecha y se cite otra vez al perito, porque el perito siempre puede ser excusado una vez antes de perder el dictamen', 'La excusa solo opera por fuerza mayor o caso fortuito, y aquí no hubo ninguna.'),
    ('se tramite una objeción por error grave contra el dictamen, porque la inasistencia del perito equivale a un error grave en su trabajo', 'El CGP no prevé trámite especial de objeción por error grave (art. 228).')],
   'Ley 1564 de 2012, art. 228', lib='L1564', d=2, b=3, f='quepasa', r='Perito citado que no va, dictamen sin valor.'),
 MQ('M32q18', 'En un proceso de responsabilidad contractual en Cartagena, interviene el procurador judicial porque la demandante es una asociación de víctimas. En la audiencia, el perito del demandado reconoce que pactó como honorarios el 5 % de lo que su cliente deje de pagar si gana el proceso, y que el mismo apoderado lo ha designado en seis procesos en los últimos cuatro años, dato que no incluyó en el dictamen. El dictamen es técnicamente extenso.',
   'De acuerdo con los artículos 226 y 235 del Código General del Proceso, el agente del Ministerio Público debe pedir que el juez',
   ('le niegue efectos, porque pactar honorarios según el resultado está prohibido y afecta seriamente la credibilidad del perito', 'Correcto: el art. 235 prohíbe ese pacto y autoriza negar efectos; la omisión del art. 226 refuerza la falta de credibilidad.'),
   [('lo valore como cualquier otro, porque recibir honorarios por el dictamen no genera por sí solo interés del perito en el resultado', 'Eso vale para honorarios proporcionales, no para los pactados según el resultado, que están prohibidos.'),
    ('suspenda el proceso hasta que la justicia penal decida si el perito cometió delito, porque sin esa decisión no se puede valorar', 'No hay prejudicialidad aquí: el juez valora la imparcialidad con la sana crítica.'),
    ('tramite una tacha de falsedad contra el dictamen, porque es el único camino para restarle valor a una prueba pericial parcializada', 'La tacha de falsedad es para documentos atribuidos a la parte; la imparcialidad se valora por el art. 235.')],
   'Ley 1564 de 2012, arts. 226, 232 y 235', lib='L1564', d=3, b=5, f='mejor', r='Honorarios según el resultado: prohibidos; el dictamen puede quedar sin efectos.'),
 MQ('M32q19', 'En una reparación directa en Pereira por las lesiones de un recluso, obran dos dictámenes: el de Medicina Legal, hecho sobre la historia clínica sin examinar al lesionado, concluye que no hay secuelas; el de un neurólogo aportado por la familia, que examinó al paciente, describe sus métodos y anexa imágenes, concluye que hay secuela permanente. Ambos peritos fueron interrogados. El procurador judicial elabora su concepto.',
   'De acuerdo con el artículo 232 del Código General del Proceso, aplicable por remisión del CPACA, el agente del Ministerio Público debe',
   ('apreciar ambos por su solidez, exhaustividad e idoneidad y explicar por qué uno merece más crédito, sin preferir ninguno por su origen', 'Correcto: el art. 232 manda valorar con sana crítica; el origen oficial no da prevalencia automática.'),
   [('preferir el de Medicina Legal, porque los dictámenes de las entidades oficiales se presumen ciertos mientras no sean tachados de falsos', 'No existe esa presunción; el dictamen se valora con los criterios del art. 232.'),
    ('descartar ambos, porque dos dictámenes contradictorios se anulan entre sí y el daño queda sin prueba en el proceso', 'La contradicción se resuelve valorando; no hay anulación recíproca.'),
    ('promediar las conclusiones, porque cuando los dictámenes difieren el juez debe tomar un valor intermedio entre ellos', 'No hay regla de promedio; se escoge con razones la conclusión más sólida.')],
   'Ley 1564 de 2012, arts. 176 y 232; Ley 1437 de 2011, art. 218', lib='L1564', d=3, b=5, f='mejor', r='Dictamen contra dictamen: gana el más sólido, explicado, no el más oficial.'),
 MQ('M32q20', 'En un juzgado civil del circuito de Garzón, en un proceso en el que interviene el procurador judicial porque el demandante tiene una discapacidad intelectual, el demandado aportó un dictamen. El auto que lo puso en conocimiento se notificó por estado el jueves 6 de mayo de 2027. El apoderado del demandante pidió la comparecencia del perito el jueves 13 de mayo. El lunes 10 de mayo de 2027 es festivo y el juzgado funciona de lunes a viernes.',
   'De acuerdo con los artículos 118 y 228 del Código General del Proceso, el término para pedir la comparecencia del perito vencía el',
   ('miércoles 12 de mayo de 2027, porque los tres días hábiles corren desde el día siguiente a la notificación y el festivo no se cuenta', 'Correcto: 7, 11 y 12 de mayo. La solicitud del 13 fue extemporánea.'),
   [('lunes 10 de mayo de 2027, porque los tres días se cuentan como calendario desde el día siguiente a la notificación por estado', 'Los términos de días son hábiles; el festivo no se cuenta.'),
    ('martes 11 de mayo de 2027, porque el día de la notificación por estado se cuenta como el primero de los tres días del término', 'El término fuera de audiencia corre desde el día siguiente a la notificación.'),
    ('jueves 13 de mayo de 2027, porque el término se cuenta desde el día hábil siguiente al festivo, cuando el estado queda en firme', 'No hay regla que posponga el inicio hasta después del festivo.')],
   'Ley 1564 de 2012, arts. 118 y 228', lib='L1564', d=3, b=3, f='calculo', r='Tres días para citar al perito: desde el día siguiente al estado, sin festivos.'),
 MQ('M32q21', 'En una controversia contractual contra el municipio de Funza, el municipio aportó con su contestación el acta de liquidación bilateral firmada por el alcalde y el contratista, sin hacer ninguna salvedad. En los alegatos, el apoderado del municipio afirma que el acta es falsa y pide que no se tenga en cuenta. El contratista se opone. La obra fue un salón comunal. El procurador judicial conceptúa sobre el valor del acta.',
   'De acuerdo con el artículo 244 del Código General del Proceso, aplicable por remisión del CPACA, el agente del Ministerio Público debe sostener que',
   ('el municipio no puede impugnar el acta, porque al aportarla sin alegar su falsedad reconoció su autenticidad', 'Correcto: quien aporta un documento reconoce su autenticidad, salvo que al aportarlo alegue su falsedad.'),
   [('el acta pierde valor, porque cualquier parte puede tachar de falso un documento en los alegatos de conclusión', 'La tacha tiene oportunidades precisas, y el aportante no puede impugnar su propio documento.'),
    ('el acta debe excluirse por ilícita, porque un documento cuya falsedad se alega queda viciado mientras no se pruebe lo contrario', 'La falsedad alegada no convierte el documento en ilícito; rige la presunción de autenticidad.'),
    ('el acta solo vale si el contratista prueba con un dictamen grafológico la firma del alcalde, porque la carga es suya', 'El documento se presume auténtico; no hay carga de probar la firma de quien lo aportó.')],
   'Ley 1564 de 2012, arts. 244 y 269; Ley 1437 de 2011, art. 211', lib='L1564', d=2, b=4, f='quepasa', r='Documento que usted aporta, documento que usted reconoce.'),
 MQ('M32q22', 'En un proceso de custodia en un juzgado de familia de Santa Marta, el padre aporta impresiones en papel de supuestos mensajes de WhatsApp de la madre, en los que esta admitiría dejar sola a la niña. En la oportunidad legal, la madre desconoce los mensajes: dice que el número no es suyo y explica sus razones. El padre no aporta el archivo original ni pide prueba técnica. La niña tiene siete años. El procurador judicial de familia conceptúa.',
   'De acuerdo con los artículos 247 y 272 del Código General del Proceso, el agente del Ministerio Público debe sostener que',
   ('las impresiones se valoran como documento común desconocido y, si no se establece su autenticidad, carecen de eficacia', 'Correcto: la impresión se valora con las reglas de los documentos; el desconocimiento sin verificación le quita eficacia.'),
   [('las impresiones son plena prueba, porque los mensajes de datos se presumen auténticos aunque se aporten en simple papel', 'Impresos, se valoran como documento común, y el desconocimiento rompe la presunción mientras no se verifique.'),
    ('las impresiones deben excluirse por ilícitas, porque aportar conversaciones de otra persona siempre viola su intimidad', 'Mensajes recibidos por quien los aporta no son, por eso solo, ilícitos.'),
    ('la madre debía tacharlas de falsas con dictamen grafológico, porque solo la tacha de falsedad desvirtúa un documento', 'Para documentos no firmados ni manuscritos por la parte, el camino es el desconocimiento.')],
   'Ley 1564 de 2012, arts. 244, 247 y 272', lib='L1564', d=3, b=4, f='comprension', r='Chat impreso y desconocido: sin verificar su autenticidad no sirve.'),
 MQ('M32q23', 'En una reparación directa contra la Nación – Ministerio de Defensa en Quibdó por la muerte de un joven en un retén, la familia pide trasladar los testimonios de tres soldados recibidos en otro proceso de reparación directa por el mismo hecho, promovido por otra víctima, en el que el apoderado de la Nación asistió y contrainterrogó a los testigos. El juzgado de origen queda en Medellín. El procurador judicial conceptúa sobre su valor.',
   'De acuerdo con el artículo 174 del Código General del Proceso, aplicable por remisión del CPACA, el agente del Ministerio Público debe sostener que los testimonios',
   ('pueden apreciarse sin más formalidades, porque la Nación, contra quien se aducen, pudo controvertirlos en el proceso de origen', 'Correcto: hubo contradicción de la parte contra quien se aducen.'),
   [('deben recibirse de nuevo en este proceso, porque toda prueba trasladada debe practicarse otra vez ante el juez que va a fallar', 'Solo si en el origen no hubo contradicción de la parte contra quien se aducen.'),
    ('no pueden valorarse, porque la prueba trasladada solo procede cuando el proceso de origen terminó con sentencia ejecutoriada', 'El art. 174 no exige sentencia ejecutoriada en el proceso de origen.'),
    ('solo valen como indicio, porque los testimonios de otro proceso pierden su naturaleza de prueba testimonial al trasladarse', 'Conservan su naturaleza; se aprecian como testimonios.')],
   'Ley 1564 de 2012, art. 174; Ley 1437 de 2011, art. 211', lib='L1564', d=3, b=4, f='comprension', r='Trasladada con contradicción de quien la sufre: vale sin más formalidades.'),
 MQ('M32q24', 'Mismo proceso de Quibdó. Ahora la familia pide trasladar los testimonios de los tres soldados, pero recibidos en un proceso civil entre el conductor de un vehículo y su aseguradora por un choque ocurrido en el mismo retén. En ese proceso la Nación no fue parte ni fue citada. Los testigos siguen en servicio activo en Chocó. El procurador judicial conceptúa sobre su valor.',
   'De acuerdo con el artículo 174 del Código General del Proceso, aplicable por remisión del CPACA, el agente del Ministerio Público debe sostener que los testimonios',
   ('solo pueden apreciarse si se controvierten en este proceso, porque la Nación no pudo hacerlo en el de origen', 'Correcto: sin contradicción en el origen, debe surtirse en el proceso al que se trasladan.'),
   [('pueden apreciarse sin más formalidades, porque fueron rendidos bajo juramento ante un juez de la República', 'El juramento no suple la contradicción de la parte contra quien se aducen.'),
    ('deben rechazarse de plano por ilícitos, porque una prueba practicada sin la Nación viola necesariamente su debido proceso', 'No es ilícita; la ley prevé su contradicción en el nuevo proceso.'),
    ('pueden apreciarse sin más formalidades, porque la Nación puede tacharlos de falsos en los alegatos si no está de acuerdo', 'La tacha de falsedad no es el mecanismo de contradicción de un testimonio.')],
   'Ley 1564 de 2012, art. 174; Ley 1437 de 2011, art. 211', lib='L1564', d=3, b=4, f='contrastado', r='Trasladada sin la parte que la sufre: hay que contradecirla aquí.'),
 MQ('M32q25', 'En la Procuraduría Judicial para Asuntos Administrativos de Mocoa, un hospital departamental y un paciente lesionado en una caída dentro del hospital llegan a una fórmula: el hospital pagará lucro cesante calculado sobre una pérdida de capacidad laboral del 50 %. El dictamen de la junta regional de calificación de invalidez aportado por el propio paciente fija esa pérdida en 15 %. El comité de conciliación aprobó la fórmula. Llueve desde la mañana.',
   'De acuerdo con los artículos 95 y 98 de la Ley 2220 de 2022, la actuación más ajustada del procurador judicial es',
   ('advertir que la fórmula excede lo que soporta el dictamen y no avalarla en ese punto, proponiendo ajustarla al 15 % probado', 'Correcto: el acuerdo debe tener respaldo probatorio y no lesionar el patrimonio público; el agente puede proponer fórmulas.'),
   [('dejar constancia del acuerdo, porque el comité de conciliación lo aprobó y el agente no puede apartarse de la decisión de la entidad', 'El agente vela por el respaldo probatorio y el patrimonio público, aun con aprobación del comité.'),
    ('dejar constancia del acuerdo y advertir al juez, porque al juez le toca valorar la prueba y no al agente del Ministerio Público', 'El deber de velar por el respaldo probatorio es también del agente (art. 95).'),
    ('declarar no conciliable el asunto, porque las lesiones personales causadas en hospitales públicos no pueden conciliarse', 'La reparación directa es conciliable; el problema es la cifra sin prueba.')],
   'Ley 2220 de 2022, arts. 95 y 98', lib='L2220', d=3, b=5, f='mejor', r='Cifra conciliada sin prueba que la sostenga: el agente no la avala.'),
 MQ('M32q26', 'En el Tribunal Administrativo de Cundinamarca, en Bogotá, se tramita la apelación de una sentencia que negó la nulidad y restablecimiento de un exfuncionario. Al apelar, el demandante pide dos pruebas: un testimonio decretado en primera instancia que no se practicó porque el juzgado nunca libró la citación, y un certificado que ya existía y que no pidió en primera instancia. El exfuncionario vive en Chía. El procurador judicial conceptúa.',
   'De acuerdo con el artículo 212 del CPACA, modificado por la Ley 2080 de 2021, el agente del Ministerio Público debe sostener que',
   ('procede el testimonio, que no se practicó sin culpa de quien lo pidió, y no el certificado, que debió pedirse antes', 'Correcto: en segunda instancia solo proceden las pruebas de los casos enumerados, como las no practicadas sin culpa.'),
   [('proceden ambas pruebas, porque en segunda instancia el apelante puede pedir todas las que necesite para sustentar el recurso', 'Falso: en segunda instancia las pruebas son excepcionales y taxativas.'),
    ('no procede ninguna, porque en la segunda instancia de lo contencioso administrativo está prohibido decretar pruebas', 'El art. 212 sí las admite en los casos que enumera.'),
    ('procede solo el certificado, porque los documentos pueden aportarse en cualquier momento y los testimonios no se repiten', 'Invierte la regla: el certificado pudo pedirse a tiempo; el testimonio dejó de practicarse sin culpa.')],
   'Ley 1437 de 2011, art. 212, num. 2 (mod. Ley 2080 de 2021, art. 53)', lib='L1437P2', d=3, b=4, f='quepasa', r='Segunda instancia: entra lo que no se practicó sin culpa; no lo que se olvidó pedir.'),
 MQ('M32q27', 'En el juzgado administrativo de Arauca se demanda la nulidad del acto que destituyó a una auxiliar de una empresa social del Estado. La única prueba del cargo disciplinario es la grabación de una llamada privada de la auxiliar, obtenida por un jefe que instaló un programa espía en su celular personal, sin orden judicial. La auxiliar tiene veinte años de servicio. El procurador judicial elabora su concepto de fondo.',
   'De acuerdo con el artículo 29 de la Constitución, el artículo 214 del CPACA y la sentencia SU-159 de 2002, el agente del Ministerio Público debe conceptuar que',
   ('la grabación es nula de pleno derecho y, al ser la única prueba determinante del cargo, el acto queda sin soporte válido', 'Correcto: se excluye la prueba ilícita; como era determinante y no hay otras, la decisión carece de sustento.'),
   [('la grabación es válida, porque su contenido es cierto y la regla de exclusión solo se aplica en el proceso penal', 'La exclusión rige en toda actuación (CP, art. 29; CPACA, art. 214).'),
    ('el juez no puede revisar las pruebas del proceso disciplinario, porque el control judicial se limita a las formas del acto', 'El juez de lo contencioso controla la legalidad del acto, incluido su sustento probatorio.'),
    ('debe anularse todo el proceso judicial, porque una prueba ilícita en el expediente administrativo contamina la demanda', 'La nulidad recae sobre la prueba; no invalida el proceso judicial que la examina.')],
   'Constitución, art. 29; Ley 1437 de 2011, art. 214; SU-159 de 2002', lib='SU159', d=3, b=5, f='mejor', r='Prueba ilícita y única: el acto se queda sin piso.'),
 MQ('M32q28', 'En la audiencia preparatoria de un juicio por lesiones personales en Leticia, la Fiscalía pide introducir dos sentencias condenatorias del acusado por hurto, de hace diez años, para mostrar su «personalidad delictiva». Los hechos del juicio son una riña en un establecimiento público. La defensa, distraída, no se opone. El acusado es pescador. El procurador judicial considera que esas condenas no prueban nada sobre la riña.',
   'De acuerdo con los artículos 359 y 376 de la Ley 906 de 2004, la actuación más ajustada del agente del Ministerio Público es',
   ('pedir su inadmisión, porque su escaso valor probatorio frente a la riña genera un peligro de grave perjuicio indebido', 'Correcto: aun si se considerara pertinente, la prueba es inadmisible por las causales del art. 376; el MP puede pedirlo (art. 359).'),
   [('guardar silencio, porque solo la defensa puede pedir la inadmisión de las pruebas de la Fiscalía en la audiencia preparatoria', 'El art. 359 faculta también al Ministerio Público.'),
    ('pedir su admisión, porque toda prueba pertinente es admisible sin excepción y los antecedentes siempre son pertinentes', 'El art. 376 prevé excepciones a la admisibilidad de la prueba pertinente.'),
    ('pedir la nulidad de la audiencia preparatoria, porque la sola solicitud de esa prueba viola la presunción de inocencia', 'La solicitud no genera nulidad; el remedio es la inadmisión.')],
   'Ley 906 de 2004, arts. 359, 375 y 376', lib='L906', d=3, b=5, f='mejor', r='Antecedentes para mostrar «personalidad»: inadmisión por perjuicio indebido.'),
]

PACK = MOD('M32', '32', 'Derecho probatorio: valorar la prueba como agente del Ministerio Público',
  'Qué está probado, a quién le toca probar, qué prueba pedir, qué hacer con la prueba ilícita y cómo valorar dictámenes, indicios, documentos y confesiones en lo civil, lo contencioso, lo penal y la conciliación',
  '#F7EBDD', 'oficial', [2, 3, 12],
  'Criterio de desempeño (d): intervenciones con valoración probatoria y del trámite procesal · Funciones 2, 3 y 12', 4,
  LECC, MAPA, QS1 + QS2, FICHAS)

EX = {
'M32q01': '''**La regla.** Incumbe a las partes probar el supuesto de hecho de las normas cuyo efecto persiguen, pero el juez puede, de oficio o a petición de parte, distribuir la carga y exigir la prueba a la parte en mejor posición, entre otras razones por tener en su poder el objeto de prueba; le otorga término para aportarla, la prueba se somete a contradicción y la decisión es recurrible (CGP, art. 167). El Ministerio Público interviene como sujeto procesal especial con facultad de pedir, aportar y controvertir pruebas (art. 46, par.).

**Interpretación.** La Corte Constitucional, en la C-086 de 2016, declaró exequible el «podrá» del art. 167: la distribución es excepcional, se decide caso por caso y con motivación. No es una presunción de culpa.

**En este caso.** La historia clínica y los registros están en manos de la clínica y el demandante es un adulto mayor con discapacidad visual. Lo que debe hacer el agente es pedir que el juez distribuya la carga hacia la clínica.

**Las trampas.** «Presumir la culpa» convierte la herramienta en una inversión automática. Decir que solo la parte puede pedirla desconoce el «de oficio o a petición» y el art. 46. Negar las pretensiones de entrada aplica la regla general donde cabe la excepción. El pago con tarjeta es relleno.''',
'M32q02': '''**La regla.** Las pruebas se piden y practican en los términos del código; el juez se abstiene de ordenar la práctica de las pruebas que la parte, directamente o por medio del ejercicio del derecho de petición, hubiera podido conseguir, salvo cuando la petición no hubiese sido atendida, lo que debe acreditarse sumariamente (CGP, art. 173).

**Interpretación.** La norma traslada a la parte una carga de diligencia previa: antes de pedirle al juez que oficie, debe haber pedido el documento a quien lo tiene. La excepción exige prueba sumaria de que la petición no se atendió.

**En este caso.** El apoderado pidió oficiar a la Secretaría de Movilidad sin acreditar haber pedido el informe. El juez debe abstenerse de oficiar, y así debe advertirlo el procurador, aunque intervenga a favor de la menor.

**Las trampas.** La condición de menor no deroga el art. 173. El informe no es inconducente: sirve para probar el accidente; el problema es quién debía conseguirlo. Un juramento genérico en audiencia no es la acreditación sumaria de que la petición quedó sin respuesta. La profesión de la madre es relleno.''',
'M32q03': '''**La regla.** El juez no ordena las pruebas que la parte pudo conseguir por derecho de petición, **salvo** cuando la petición no hubiese sido atendida, circunstancia que debe acreditarse sumariamente (CGP, art. 173). El juez también puede pedir informes a entidades públicas (art. 275).

**Interpretación.** Es el caso contrastado del anterior: cambia un solo hecho, la prueba de la petición radicada y no respondida, y con él cambia la solución. La acreditación sumaria se cumple con la copia de la petición, el radicado y la constancia de entrega.

**En este caso.** El apoderado aportó la petición radicada dos meses antes, con constancia de entrega, sin respuesta. Se cumple la excepción y el informe es útil para esclarecer el accidente: el juez debe oficiar.

**Las trampas.** No se exige tutela previa para que opere la excepción. Decir que los documentos nunca se piden al juez contradice los arts. 173 y 275. La opción «el demandante siempre puede pedir cualquier documento» llega a la misma conclusión con una razón falsa: desconoce la carga de diligencia de la regla general.''',
'M32q04': '''**La regla.** Los hechos notorios y las afirmaciones o negaciones indefinidas no requieren prueba (CGP, art. 167, último inciso). En la conciliación contencioso administrativa el agente vela porque el acuerdo no lesione el patrimonio público y tenga respaldo probatorio (Ley 2220 de 2022, art. 95). No son conciliables los asuntos que deban tramitarse por proceso ejecutivo de contratos estatales (art. 90, num. 2).

**Interpretación.** «Nunca me pagaron» es una negación indefinida: quien la afirma no puede probar un hecho que no ocurrió en ningún momento; quien alega el pago debe probarlo. El respaldo probatorio del acuerdo se busca en la existencia de la obligación y en su cumplimiento: contrato, acta de recibo y factura.

**En este caso.** El contratista aportó contrato, acta de recibo final y factura. Ese es el respaldo. Si el municipio sostiene que pagó, a él le corresponde demostrarlo.

**Las trampas.** Exigir un certificado de «no pago» es pedir la prueba de una negación indefinida. Dejar constancia porque las partes quieren omite el control del art. 95. La controversia es contractual, no un ejecutivo con título reconocido, de modo que es conciliable. La lluvia es relleno.''',
'M32q05': '''**La regla.** El juez rechaza, mediante providencia motivada, las pruebas ilícitas, las notoriamente impertinentes, las inconducentes y las manifiestamente superfluas o inútiles (CGP, art. 168). En la audiencia inicial el juez fija los hechos no controvertidos y decreta las pruebas con los límites del art. 168, descartando las que recaen sobre hechos ya probados (art. 372, nums. 7 y 10).

**Interpretación.** Una prueba es superflua cuando el hecho que pretende demostrar ya está acreditado o no se discute. El derecho a probar no comprende repetir pruebas sobre lo que nadie discute.

**En este caso.** El demandado, con su apoyo, reconoció la entrega del lote y el juez la fijó como hecho no controvertido. Los catorce testimonios sobran. El agente debe pedir su rechazo por auto motivado.

**Las trampas.** El derecho a probar no es absoluto. Las pruebas superfluas no son ilícitas, y el rechazo nunca es inmotivado. El Ministerio Público no fija cuántos testigos se oyen: pide, y el juez decide. La agenda del juzgado es relleno.''',
'M32q06': '''**La regla.** En lo no regulado, el CPACA remite al régimen probatorio civil (art. 211). Pero el art. 217 regula expresamente la declaración de las entidades públicas: **no vale la confesión de sus representantes**, cualquiera que sea el orden al que pertenezcan; puede pedirse que el representante administrativo rinda **informe escrito bajo juramento** sobre los hechos, so pena de multa si no lo rinde o no responde explícitamente.

**Interpretación.** La remisión al CGP no alcanza lo que el CPACA ya reguló. Por eso tampoco aplica la confesión presunta del art. 205 del CGP al alcalde.

**En este caso.** El apoderado quiere que el alcalde «confiese» la falta de señalización. Esa confesión no tendría valor. El medio idóneo es el informe juramentado, además de las pruebas sobre la obra (testimonios, fotografías, inspección).

**Las trampas.** Aplicar el CGP por remisión cuando hay norma especial. Valorar el silencio como confesión presunta. Inventar una presunción de legalidad de los «hechos» de la obra: la presunción de legalidad es de los actos administrativos, no de los hechos dañosos. El año de elección del alcalde es relleno.''',
'M32q07': '''**La regla.** El juez o magistrado ponente puede decretar de oficio, en cualquier instancia, las pruebas necesarias para esclarecer la verdad. Además, oídas las alegaciones y antes de sentenciar, puede ordenar pruebas para aclarar puntos oscuros o difusos de la contienda, que se practican hasta en diez días; las partes pueden pedir, por una sola vez, pruebas para contraprobar (CPACA, art. 213).

**Interpretación.** El momento procesal no es un obstáculo: la ley prevé expresamente el decreto oficioso después de las alegaciones. El agente del Ministerio Público, que actúa en defensa del orden jurídico (art. 303), puede pedirlo; decide el ponente.

**En este caso.** Dos certificaciones de salario contradictorias determinan la liquidación del restablecimiento. Lo ajustado es pedir al ponente que decrete la prueba que aclare el punto antes de fallar.

**Las trampas.** Negar las pretensiones por carga de la prueba olvida el art. 213. Ordenar directamente a la secretaría es actuar como juez. La sentencia inhibitoria no es la respuesta a pruebas contradictorias. El municipio de Timbío es relleno.''',
'M32q08': '''**La regla.** En la audiencia preparatoria el juez oye las solicitudes probatorias de las partes. «Excepcionalmente, agotadas las solicitudes probatorias de las partes», el Ministerio Público puede pedir la práctica de una prueba no solicitada que pueda tener esencial influencia en los resultados del juicio (Ley 906, art. 357). El juez no puede decretar pruebas de oficio (art. 361).

**Interpretación.** La facultad del Ministerio Público es excepcional, subsidiaria (después de las partes) y cualificada (esencial influencia). No convierte al agente en acusador ni en defensor.

**En este caso.** El informe de necropsia muestra una trayectoria incompatible con la teoría de la Fiscalía y nadie pidió el testimonio del legista. Se agotaron las solicitudes de las partes: el agente puede pedir esa prueba.

**Las trampas.** El juez penal no decreta pruebas de oficio, de modo que pedírselo es pedir lo prohibido. Decir que el Ministerio Público nunca pide pruebas desconoce el art. 357. Pedirla antes de que las partes terminen invierte el orden legal. Los periodistas son relleno.''',
'M32q09': '''**La regla.** Es nula de pleno derecho la prueba obtenida con violación del debido proceso (CP, art. 29). En lo penal, la prueba obtenida con violación de garantías fundamentales se excluye, igual que las pruebas que sean consecuencia de ella o que solo puedan explicarse por su existencia (Ley 906, art. 23). La orden de registro sin requisitos esenciales invalida la diligencia y lo que de ella dependa (art. 232). Las partes y el Ministerio Público pueden pedir la exclusión (art. 359).

**Interpretación.** La SU-159 de 2002 fijó que la nulidad recae sobre la prueba, no sobre todo el proceso. La C-591 de 2005 retiró la limitación de la exclusión a lo que dependiera «directa y exclusivamente» del registro, y el uso para impugnación fue retirado del art. 232.

**En este caso.** La droga y el celular salen del registro inválido; el testimonio del comprador se conoció por el celular: es derivado. El testimonio del vecino es anterior e independiente y se mantiene.

**Las trampas.** Pedir la nulidad total confunde exclusión con nulidad. Excluir solo la droga revive una expresión retirada. Admitir para impugnación usa una regla que ya no existe.''',
'M32q10': '''**La regla.** Para los efectos del art. 23, se tienen en cuenta los criterios del vínculo atenuado, la fuente independiente, el descubrimiento inevitable y los demás que establezca la ley (Ley 906, art. 455). La C-591 de 2005 los declaró ajustados a la Constitución porque solo permiten admitir **determinadas** pruebas derivadas.

**Interpretación.** El descubrimiento inevitable exige demostrar que la prueba se habría obtenido de todos modos por un medio lícito en curso. La carga de demostrarlo es de quien pretende usar la prueba, aquí la Fiscalía.

**En este caso.** Es el caso contrastado del anterior: cambia un hecho, la existencia de una orden válida ya expedida y en camino a la misma vivienda. Con eso, el celular puede admitirse si la Fiscalía prueba ese criterio.

**Las trampas.** Decir que no hay excepciones ignora el art. 455. La falta de objeción de la defensa durante la diligencia no sanea la prueba. Que el contenido confirme la culpabilidad no vuelve lícito lo ilícito: el criterio es el origen, no el resultado.''',
'M32q11': '''**La regla.** La prueba obtenida con violación de garantías fundamentales se excluye junto con sus derivadas (Ley 906, art. 23); los criterios del art. 455 solo admiten algunas pruebas derivadas. La C-591 de 2005 fijó una consecuencia especial: cuando la prueba se obtuvo mediante **tortura**, desaparición forzada o ejecución extrajudicial, el juez debe declarar la **nulidad del proceso**, excluir la prueba ilícita y sus derivadas, y el asunto debe pasar a otro juez, porque su imparcialidad quedó comprometida.

**Interpretación.** Es la excepción a la regla general de la SU-159 de 2002 (se excluye la prueba, no se anula el proceso). La gravedad de la violación arrastra la actuación.

**En este caso.** El dictamen de Medicina Legal y la admisión de los agentes muestran tortura. El juez ya conoció la declaración. El agente debe pedir nulidad, exclusión de la declaración y sus derivadas (el hallazgo) y remisión a otro juez.

**Las trampas.** «Solo exclusión» aplica la regla general donde rige la excepción. El rescate exitoso no sanea la tortura. El paso de unos días no crea un vínculo atenuado frente a una confesión arrancada con tortura.''',
'M32q12': '''**La regla.** Para condenar se requiere conocimiento más allá de toda duda acerca del delito y de la responsabilidad del acusado, fundado en las pruebas debatidas en el juicio; la sentencia condenatoria no puede fundamentarse exclusivamente en pruebas de referencia (Ley 906, art. 381). La prueba de referencia es admisible solo en los casos del art. 438, entre ellos el declarante fallecido. La duda se resuelve a favor del procesado (art. 7). El Ministerio Público puede solicitar condena o absolución (art. 111).

**Interpretación.** Admisibilidad y suficiencia son preguntas distintas: la entrevista entra al juicio porque la declarante murió, pero por sí sola no alcanza para condenar.

**En este caso.** La única prueba de responsabilidad es la entrevista; el médico no encontró lesiones y no hay otros testigos. El agente, que no es acusador, debe pedir la absolución.

**Las trampas.** Equiparar la referencia admitida con un testimonio en juicio. Pedir una nulidad para que la Fiscalía mejore su prueba. Pedir pruebas de oficio, que el art. 361 prohíbe.''',
'M32q13': '''**La regla.** Para que un hecho pueda considerarse como indicio debe estar debidamente probado en el proceso (CGP, art. 240). El juez aprecia los indicios en conjunto, teniendo en consideración su gravedad, concordancia y convergencia y su relación con las demás pruebas (art. 242). Los indicios son medio de prueba (art. 165) y se valoran con la sana crítica (art. 176).

**Interpretación.** El indicio tiene dos partes: el hecho indicador, que debe probarse, y la inferencia. Si el hecho indicador solo está afirmado en la demanda, no hay indicio que valorar.

**En este caso.** Están probados el parentesco, la retención del bien y los arriendos, y el precio muy inferior al avalúo. La falta de ingresos del comprador solo está afirmada. El agente propone valorar en conjunto los tres primeros y descartar el cuarto.

**Las trampas.** No existe presunción legal de simulación entre parientes. Las afirmaciones de la demanda no se presumen ciertas por no ser desvirtuadas (salvo las consecuencias de la inasistencia, que aquí no se dan). La simulación no exige contraescritura: puede probarse por indicios.''',
'M32q14': '''**La regla.** La inasistencia injustificada del demandado a la audiencia inicial hace presumir ciertos los hechos en que se funda la demanda, siempre que sean susceptibles de confesión (CGP, art. 372, num. 4). El art. 205 regula la confesión presunta; si el hecho no admite confesión, la conducta se aprecia como indicio grave. La excusa posterior solo se admite dentro de los tres días siguientes y por fuerza mayor o caso fortuito (art. 372, num. 3).

**Interpretación.** Los ingresos del demandado son un hecho personal suyo, adverso a él: son susceptibles de confesión (art. 191). La presunción es legal, de modo que admite prueba en contrario.

**En este caso.** El padre no asistió ni se excusó. Se presume cierto que gana 6 millones de pesos mensuales; el certificado de vinculación de la constructora es concordante. El agente puede sostenerlo en su concepto.

**Las trampas.** La presunción también opera en los procesos de familia. Los ingresos propios no exigen declaración de renta como única prueba. La inasistencia de una sola parte no termina el proceso: solo la de ambas.''',
'M32q15': '''**La regla.** La confesión requiere, entre otros requisitos, que verse sobre hechos que produzcan consecuencias jurídicas adversas al confesante o que favorezcan a la parte contraria; la simple declaración de parte se valora de acuerdo con las reglas generales de apreciación de las pruebas (CGP, art. 191). La declaración de parte es medio de prueba (art. 165) y la carga de probar el supuesto de hecho es de quien lo invoca (art. 167). El CPACA remite al régimen probatorio civil (art. 211).

**Interpretación.** Lo que una parte dice a su favor no se descarta, pero tampoco prueba por sí solo: debe apreciarse en conjunto, con sana crítica, y sin otro respaldo difícilmente acredita un monto.

**En este caso.** El único soporte de los 4 millones es la palabra del demandante. El agente debe sostener que ese ingreso no queda probado con ella sola.

**Las trampas.** No toda declaración jurada es confesión. El silencio del apoderado contrario no convierte el hecho en probado. La declaración de parte no es ilícita: es un medio de prueba que se valora.''',
'M32q16': '''**La regla.** La confesión se acepta con las modificaciones, aclaraciones y explicaciones concernientes al hecho confesado, excepto cuando exista prueba que las desvirtúe; cuando la declaración contiene hechos distintos que no guardan íntima conexión con el confesado, se aprecian por separado (CGP, art. 196).

**Interpretación.** Es la llamada indivisibilidad de la confesión: el juez no puede quedarse con lo desfavorable y descartar sin razón lo favorable. Pero cede cuando hay prueba que desvirtúa la explicación.

**En este caso.** El exguardador confiesa que recibió 30 millones y explica que los gastó en el colegio. El colegio certifica beca total: la explicación queda desvirtuada. Se mantiene el hecho confesado (recibió el dinero) y cae la explicación (lo gastó en la pensión).

**Las trampas.** La indivisibilidad no es absoluta. Las explicaciones no destruyen la confesión. La división tampoco es libre: requiere prueba que desvirtúe o hechos sin conexión. El domicilio del exguardador es relleno.''',
'M32q17': '''**La regla.** La parte contra la cual se aduzca un dictamen puede solicitar la comparecencia del perito a la audiencia, aportar otro dictamen o ambas cosas. Si el perito citado no asiste a la audiencia, el dictamen no tiene valor; si se excusa antes por fuerza mayor o caso fortuito, se fija nueva fecha, y solo puede excusarse una vez. No hay trámite especial de objeción por error grave (CGP, art. 228).

**Interpretación.** La comparecencia del perito es la forma de contradicción del dictamen. Sin ella, la ley no deja al juez la opción de valorarlo «con cautela»: le quita todo valor.

**En este caso.** La demandante pidió a tiempo la comparecencia; el perito no fue ni se excusó. El agente debe pedir que se declare que el dictamen no tiene valor.

**Las trampas.** La menor credibilidad no es la consecuencia legal. La reprogramación solo procede con excusa por fuerza mayor o caso fortuito. La objeción por error grave no existe como trámite en el CGP.''',
'M32q18': '''**La regla.** El perito debe ser imparcial y objetivo; el juez aprecia el cumplimiento de ese deber con la sana crítica y puede negar efectos al dictamen cuando la credibilidad del perito resulte seriamente afectada. Recibir honorarios proporcionales por el dictamen no genera por sí solo interés en el proceso, pero está prohibido pactar honorarios sujetos al resultado (CGP, art. 235). El dictamen debe indicar si el perito ha sido designado antes por la misma parte o apoderado (art. 226, num. 6).

**Interpretación.** El pacto de un porcentaje de lo que el cliente gane hace al perito interesado en el resultado: es la hipótesis prohibida. La omisión del dato de designaciones refuerza la afectación de la credibilidad.

**En este caso.** El perito confesó en audiencia el 5 % según el resultado y ocultó seis designaciones del mismo apoderado. El agente debe pedir que se le nieguen efectos.

**Las trampas.** La regla de honorarios proporcionales no cubre los pactados según el resultado. No hay prejudicialidad penal para valorar. La tacha de falsedad es para documentos atribuidos a la parte, no para la imparcialidad del perito.''',
'M32q19': '''**La regla.** El juez aprecia el dictamen de acuerdo con las reglas de la sana crítica, teniendo en cuenta la solidez, claridad, exhaustividad, precisión y calidad de sus fundamentos, la idoneidad del perito y su comportamiento en la audiencia, y las demás pruebas (CGP, art. 232). En lo contencioso, la prueba pericial se rige por el CGP en lo no previsto (CPACA, art. 218, mod. Ley 2080).

**Interpretación.** Ningún dictamen prevalece por su origen. Frente a dos dictámenes contrarios, el juez (y el agente en su concepto) explica por qué uno es más sólido: quién examinó al lesionado, qué métodos usó, qué soportes anexó.

**En este caso.** El de Medicina Legal se hizo sin examinar al lesionado; el del neurólogo examinó, describió métodos y anexó imágenes. El agente debe valorarlos con esos criterios y explicar a cuál le da más crédito.

**Las trampas.** No existe presunción de certeza del dictamen oficial. Dos dictámenes contradictorios no se anulan. El promedio no es un método de valoración.''',
'M32q20': '''**La regla.** La parte contra la cual se aduce el dictamen puede pedir la comparecencia del perito dentro del término del traslado o dentro de los tres días siguientes a la notificación de la providencia que lo ponga en conocimiento (CGP, art. 228). El término concedido fuera de audiencia corre desde el día siguiente al de la notificación, y en los términos de días no se cuentan los inhábiles (art. 118).

**Interpretación.** Los tres días son hábiles y empiezan al día siguiente de la notificación por estado.

**Paso a paso.** Notificación por estado: jueves 6 de mayo de 2027. Día 1: viernes 7. Sábado 8 y domingo 9: no cuentan. Lunes 10: festivo, no cuenta. Día 2: martes 11. Día 3: miércoles 12 de mayo. La solicitud del jueves 13 fue extemporánea.

**En este caso.** El agente debe advertir la extemporaneidad; como sujeto procesal especial puede, en todo caso, controvertir el dictamen por los medios a su alcance (art. 46, par.).

**Las trampas.** Contar días calendario; contar el día de la notificación; o correr el inicio del término hasta después del festivo.''',
'M32q21': '''**La regla.** Los documentos públicos y privados se presumen auténticos mientras no hayan sido tachados de falsos o desconocidos. La parte que aporta al proceso un documento, en original o en copia, reconoce con ello su autenticidad y no podrá impugnarlo, excepto cuando al presentarlo alegue su falsedad (CGP, art. 244). La tacha tiene oportunidades precisas (art. 269). El CPACA remite a estas reglas (art. 211).

**Interpretación.** La regla protege la lealtad procesal: quien usa un documento para defenderse no puede, cuando le estorba, decir que es falso.

**En este caso.** El municipio aportó el acta de liquidación sin salvedad alguna. En los alegatos no puede impugnarla. El agente debe sostener que el acta conserva su valor.

**Las trampas.** Los alegatos no son la oportunidad para tachar. Alegar falsedad no convierte el documento en ilícito. Exigir al contratista un dictamen grafológico desconoce la presunción de autenticidad y quién aportó el documento.''',
'M32q22': '''**La regla.** Los mensajes de datos se valoran como tales si se aportan en el formato en que fueron generados, enviados o recibidos, o en otro que los reproduzca con exactitud; la simple impresión en papel se valora de conformidad con las reglas generales de los documentos (CGP, art. 247). Los documentos no firmados ni manuscritos por la parte a quien se atribuyen pueden desconocerse con expresión de los motivos; si no se establece la autenticidad del documento desconocido, carece de eficacia probatoria (art. 272).

**Interpretación.** El pantallazo impreso pierde la condición de mensaje de datos y queda como documento común. Si la persona a quien se atribuye lo desconoce con razones, la presunción cede mientras no se verifique su autenticidad.

**En este caso.** La madre desconoció los mensajes y explicó por qué; el padre no aportó el archivo original ni pidió prueba técnica. El agente debe sostener que, sin verificación, las impresiones carecen de eficacia.

**Las trampas.** La presunción de autenticidad cede ante el desconocimiento. Recibir mensajes no los hace ilícitos. Para documentos no firmados, el camino es el desconocimiento, no la tacha con grafología.''',
'M32q23': '''**La regla.** Las pruebas practicadas válidamente en un proceso pueden trasladarse a otro en copia y apreciarse sin más formalidades, siempre que en el proceso de origen se hubieren practicado a petición de la parte contra quien se aducen o con audiencia de ella; en caso contrario, deberá surtirse la contradicción en el proceso al que están destinadas (CGP, art. 174). El CPACA remite al CGP (art. 211).

**Interpretación.** El criterio es la contradicción de la parte contra quien se aduce la prueba, no la identidad de los demandantes ni la terminación del proceso de origen.

**En este caso.** En el proceso de origen, la Nación, contra quien ahora se aducen los testimonios, asistió y contrainterrogó. Los testimonios pueden apreciarse sin más formalidades.

**Las trampas.** No toda prueba trasladada se repite. El art. 174 no exige sentencia ejecutoriada en el proceso de origen. Los testimonios trasladados no se degradan a indicios. La sede del juzgado de origen es relleno.''',
'M32q24': '''**La regla.** La prueba trasladada se aprecia sin más formalidades solo si en el proceso de origen se practicó a petición de la parte contra quien se aduce o con audiencia de ella; en caso contrario, debe surtirse la contradicción en el proceso al que se traslada (CGP, art. 174).

**Interpretación.** Es el caso contrastado del anterior: cambia un hecho, la presencia de la Nación en el proceso de origen. Sin esa presencia no hubo contradicción y el remedio legal es surtirla ahora, no excluir la prueba.

**En este caso.** En el proceso civil entre el conductor y la aseguradora la Nación no fue parte ni citada. Los testimonios solo podrán apreciarse si se contradicen en este proceso, por ejemplo, citando a los soldados, que siguen en servicio en Chocó.

**Las trampas.** El juramento ante juez no reemplaza la contradicción. La prueba no es ilícita: la ley prevé cómo sanear su falta de contradicción. La tacha de falsedad no es el mecanismo para controvertir un testimonio.''',
'M32q25': '''**La regla.** Los agentes del Ministerio Público velan porque el acuerdo conciliatorio no lesione el patrimonio público, el orden jurídico ni los derechos fundamentales, y tenga respaldo probatorio (Ley 2220 de 2022, art. 95). Pueden pedir pruebas, solicitar al comité de conciliación que reconsidere su decisión y proponer fórmulas de arreglo (art. 98).

**Interpretación.** La aprobación del comité no ata al agente. Su control recae sobre la relación entre lo que se paga y lo que está probado: una cifra que excede lo acreditado lesiona el patrimonio público.

**En este caso.** El dictamen de la junta regional, aportado por el propio paciente, fija la pérdida de capacidad en 15 %, no en 50 %. El agente debe advertirlo, no avalar ese punto y proponer ajustar la fórmula a lo probado.

**Las trampas.** «El comité ya aprobó» no releva al agente. Remitir todo al juez omite el deber propio del art. 95. La reparación directa es conciliable: el problema es la cifra, no la materia. La lluvia es relleno.''',
'M32q26': '''**La regla.** En primera instancia las pruebas se piden en la demanda, la contestación, la reforma, la reconvención, las excepciones y los incidentes. En segunda instancia solo se decretan en los casos que enumera el art. 212 del CPACA, entre ellos cuando fueron decretadas en primera instancia y se dejaron de practicar sin culpa de la parte que las pidió (num. 2, mod. Ley 2080 de 2021, art. 53).

**Interpretación.** La segunda instancia no es una nueva oportunidad para pedir lo que se omitió. El criterio es la ausencia de culpa del solicitante.

**En este caso.** El testimonio se decretó y no se practicó porque el juzgado no libró la citación: no hubo culpa del demandante. El certificado ya existía y no se pidió en primera instancia: no procede.

**Las trampas.** En segunda instancia no se piden «todas las pruebas necesarias». Tampoco está prohibido decretar pruebas. Preferir el documento porque «puede aportarse en cualquier momento» invierte la regla legal.''',
'M32q27': '''**La regla.** Es nula de pleno derecho la prueba obtenida con violación del debido proceso (CP, art. 29). En lo contencioso, toda prueba obtenida con violación al debido proceso es nula de pleno derecho y debe excluirse, al igual que las que sean consecuencia necesaria de ella (CPACA, art. 214). Según la SU-159 de 2002, la nulidad recae sobre la prueba; la decisión queda sin sustento cuando la prueba ilícita fue determinante y no existen otras pruebas válidas e independientes.

**Interpretación.** El juez de lo contencioso, al controlar la legalidad del acto sancionatorio, examina su sustento probatorio. Una grabación de una llamada privada obtenida con un programa espía y sin orden judicial viola la intimidad y el debido proceso.

**En este caso.** La grabación es la única prueba del cargo. Excluida, el acto de destitución queda sin soporte probatorio válido. El agente debe conceptuarlo así.

**Las trampas.** La regla de exclusión no es exclusiva del proceso penal. El control judicial no se limita a las formas. La nulidad recae sobre la prueba, no sobre el proceso judicial que la examina. Los años de servicio son relleno.''',
'M32q28': '''**La regla.** Es pertinente la prueba que se refiere directa o indirectamente a los hechos o que hace más o menos probable uno de ellos (Ley 906, art. 375). Toda prueba pertinente es admisible, salvo peligro de grave perjuicio indebido, probabilidad de confusión o escaso valor probatorio, o dilación injustificada (art. 376). Las partes y el Ministerio Público pueden solicitar la exclusión, el rechazo o la inadmisibilidad de los medios de prueba (art. 359).

**Interpretación.** Condenas viejas por delitos contra el patrimonio no dicen nada sobre quién causó las lesiones en una riña; usadas para mostrar «personalidad delictiva», invitan a condenar por lo que el acusado es y no por lo que hizo.

**En este caso.** La defensa no se opuso. El agente, que tiene facultad propia, debe pedir la inadmisión.

**Las trampas.** El Ministerio Público no depende de la defensa para oponerse. La admisibilidad de la prueba pertinente tiene excepciones. La sola solicitud de la Fiscalía no genera nulidad: se resuelve con inadmisión. La profesión del acusado es relleno.''',
}

ENSAYOS = [E('P32', 'g2', 'El concepto probatorio en una reparación directa: qué está probado y qué no', ['M32'], 8, '''
El concepto del agente del Ministerio Público no repite la demanda ni la contestación: dice qué hechos están probados, con qué prueba y por qué se le cree, qué hechos no lo están y qué consecuencia jurídica se sigue. Esta lectura resuelve un caso con el método **hechos → problema jurídico → norma y jurisprudencia → valoración probatoria → decisión**.

## Los hechos

Usted es procurador judicial para asuntos administrativos ante los juzgados de Montería. La familia de Wilmer Pacheco demanda en reparación directa al municipio por su muerte: Wilmer cayó de noche a un canal de aguas lluvias que el municipio estaba ampliando, en un tramo sin baranda ni señales. Al terminar la audiencia de pruebas el expediente contiene:

1. El registro civil de defunción y el informe de necropsia de Medicina Legal: muerte por trauma craneoencefálico compatible con caída de altura.
2. Tres testimonios de vecinos que vieron el tramo sin baranda ni señales esa semana; uno de ellos, además, dice que «seguramente» Wilmer iba borracho, aunque no lo vio esa noche.
3. El informe escrito bajo juramento que rindió el secretario de infraestructura, en el que reconoce que la obra estaba suspendida y que «no se alcanzó a instalar» la señalización.
4. Un video de la cámara de seguridad de una tienda vecina, entregado voluntariamente por su dueño, que muestra a Wilmer caminando sin tambalearse por el andén minutos antes.
5. Un dictamen aportado por el municipio que calcula la «culpa exclusiva de la víctima» a partir de una alcoholemia; el perito, citado por la familia, no asistió a la audiencia ni se excusó.
6. Las afirmaciones de la madre, en su interrogatorio, de que Wilmer ganaba 3 millones de pesos mensuales como ayudante de construcción, sin otro soporte.

## Problema jurídico

¿Está probado que la muerte de Wilmer Pacheco es imputable al municipio por la falta de señalización y protección de una obra pública a su cargo, o se acreditó una causa extraña (culpa exclusiva de la víctima) que rompa el nexo? Y, si hay condena, ¿qué perjuicios materiales están probados?

## Norma y jurisprudencia aplicables

- El CPACA remite, en lo no regulado, al régimen probatorio civil, hoy el CGP (art. 211). La confesión de los representantes de entidades públicas no vale, pero puede pedirse informe escrito bajo juramento (art. 217).
- Cada parte prueba el supuesto de hecho de la norma cuyo efecto persigue (CGP, art. 167). Quien alega la causa extraña debe probarla.
- Las pruebas se aprecian en conjunto y con sana crítica (art. 176). Un hecho solo es indicio si está probado (art. 240).
- Si el perito citado no asiste a la audiencia, el dictamen no tiene valor (art. 228).
- La declaración de parte favorable a quien la rinde no es confesión y se valora con las reglas generales (art. 191).

## Valoración probatoria, prueba por prueba

**El daño.** El registro civil y la necropsia lo acreditan. No hay discusión.

**La falla y el nexo.** Los tres vecinos coinciden en lo que vieron directamente: el tramo sin baranda ni señales. Su relato concuerda con el informe juramentado del secretario de infraestructura, que reconoce la falta de señalización. Ese informe no es una confesión (art. 217), pero es una prueba que se valora y que converge con los testimonios. La necropsia describe una lesión compatible con caída de altura. En conjunto, los medios son concordantes y convergentes.

**La causa extraña alegada.** El municipio apoyó la culpa exclusiva de la víctima en dos elementos. El primero, el dictamen, **no tiene valor**: el perito fue citado y no asistió ni se excusó (art. 228). El segundo, el comentario del vecino de que Wilmer «seguramente» iba borracho, no es percepción directa sino una suposición; el hecho indicador (la embriaguez) no está probado, de modo que no hay indicio (art. 240). Además, el video muestra a Wilmer caminando normalmente minutos antes. La carga de la causa extraña era del municipio y no se cumplió (art. 167).

**Una advertencia sobre el video.** Antes de valorarlo, el agente verifica su origen: lo entregó voluntariamente su dueño y registra un espacio público frente a la tienda. No hay indicio de violación del debido proceso, de modo que no hay razón para excluirlo (CP, art. 29; CPACA, art. 214). Si se hubiera obtenido de manera ilícita, la conclusión sería la contraria.

**El lucro cesante.** La única prueba del ingreso es la declaración de la madre. No es confesión, porque le favorece; valorada con las reglas generales y sin respaldo, no acredita los 3 millones (art. 191). El agente no debe inventar una cifra: debe advertir que ese monto no está probado y, si lo considera necesario para no dejar el punto en la oscuridad, pedir al juez que, oídas las alegaciones y antes de fallar, decrete de oficio la prueba que lo aclare (CPACA, art. 213), por ejemplo, la información de afiliación o de pagos a seguridad social.

## Decisión y solicitud concreta

El concepto termina con solicitudes precisas: (1) que se declare la responsabilidad del municipio por falla en la señalización de la obra; (2) que se niegue la causa extraña, porque el dictamen no tiene valor y la embriaguez no está probada; (3) que se reconozcan los perjuicios acreditados, y (4) que, respecto del lucro cesante, se decrete de oficio la prueba sobre los ingresos o se liquide solo lo que esté probado.

## Lo que deja el caso

- La pregunta no es «quién tiene razón», sino **qué está probado y con qué prueba**.
- Cada hecho se ata a un medio concreto; las suposiciones de un testigo no son hechos probados.
- La consecuencia de la inasistencia del perito es legal y tajante: no se valora «con cautela».
- Antes de valorar una prueba, el agente revisa su licitud.
- Si falta una prueba decisiva, la solicitud correcta en lo contencioso es la prueba de oficio antes de sentenciar, no una cifra inventada.
''')]
