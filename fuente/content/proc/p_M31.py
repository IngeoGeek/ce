# -*- coding: utf-8 -*-
"""Módulo M31 · Interpretación y argumentación jurídica: problema jurídico, precedente y ponderación. Fuentes leídas el 15 dic. 2026:
https://normograma.mintic.gov.co/mintic/compilacion/docs/codigo_civil.htm (Código Civil, arts. 8 y 25 a 32);
https://www.corteconstitucional.gov.co/relatoria/2006/c-820-06.htm (art. 25 del Código Civil);
https://cancilleria.gov.co/normograma/compilacion/docs/ley_0153_1887.htm (Ley 153 de 1887, arts. 1 a 9);
https://funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=17755 (Ley 169 de 1896, art. 4, con su nota de vigencia);
https://cancilleria.gov.co/sites/default/files/Normograma/docs/constitucion_politica_1991.htm, _pr007.htm y _pr008.htm (CP, arts. 4, 230, 241 y 243);
https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012.htm (CGP, arts. 7 y 12);
https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011.htm (CPACA, art. 10);
https://cancilleria.gov.co/normograma/compilacion/docs/ley_2080_2021.htm (Ley 2080, art. 17, que modifica el art. 102 del CPACA);
https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr006.htm (CPACA, arts. 269 a 271, versión del normograma sin la Ley 2080);
https://www.corteconstitucional.gov.co/relatoria/2001/C-836-01.htm; https://www.corteconstitucional.gov.co/relatoria/2011/c-539-11.htm;
https://www.corteconstitucional.gov.co/relatoria/2011/c-634-11.htm y la ficha de la ANLA sobre la C-634 de 2011;
https://www.corteconstitucional.gov.co/comunicados/No.%2045%20comunicado%2001%20y%2002%20de%20noviembre%20de%202011.php (C-816 y C-818 de 2011);
https://www.corteconstitucional.gov.co/relatoria/2005/C-590-05.htm; https://www.corteconstitucional.gov.co/relatoria/2019/C-345-19.htm;
https://funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=64529 (Consejo de Estado, Sala de Consulta, concepto 2177 de 2013, sobre los arts. 102, 269 y 270 del CPACA).
Casos y textos propios. Fechas calculadas con tools/festivos.py."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

LIB = [
 LB("CC", "Código Civil (Ley 57 de 1887)", "Interpretación de la ley y fuerza de la costumbre", "MinTIC · Normograma",
    "https://normograma.mintic.gov.co/mintic/compilacion/docs/codigo_civil.htm",
    [("Art. 8", "La costumbre en ningún caso tiene fuerza contra la ley; no puede alegarse el desuso para su inobservancia, ni práctica alguna, por inveterada y general que sea."),
     ("Art. 25", "La interpretación que se hace con autoridad para fijar el sentido de una ley oscura de manera general corresponde al legislador. La sentencia C-820 de 2006 declaró inexequibles las expresiones «sólo» y «con autoridad», de modo que el legislador no tiene el monopolio: la interpretación constitucional que de la ley oscura hace la Corte Constitucional en el control de constitucionalidad también es general y obligatoria."),
     ("Art. 26", "Los jueces y funcionarios aplican la ley a los casos concretos y la interpretan para fijar su verdadero alcance; los particulares también acomodan las reglas generales a sus propias situaciones."),
     ("Art. 27", "Cuando el sentido de la ley sea claro, no se desatenderá su tenor literal a pretexto de consultar su espíritu; para interpretar una expresión oscura puede recurrirse a su intención o espíritu, claramente manifestados en ella misma o en su historia fidedigna."),
     ("Art. 28", "Las palabras se entienden en su sentido natural y obvio, según el uso general; pero si el legislador las ha definido expresamente para ciertas materias, se les da en estas su significado legal."),
     ("Art. 29", "Las palabras técnicas de una ciencia o arte se toman en el sentido que les dan los que profesan esa ciencia o arte, a menos que aparezca claramente que se han tomado en sentido diverso."),
     ("Art. 30", "El contexto de la ley sirve para ilustrar el sentido de cada una de sus partes, de manera que haya entre todas ellas la debida correspondencia y armonía; los pasajes oscuros pueden ilustrarse con otras leyes, en particular si versan sobre el mismo asunto."),
     ("Art. 31", "Lo favorable u odioso de una disposición no se toma en cuenta para ampliar o restringir su interpretación; su extensión se determina por su genuino sentido y según las reglas anteriores."),
     ("Art. 32", "En los casos a que no pudieren aplicarse las reglas anteriores, los pasajes oscuros o contradictorios se interpretan del modo que más conforme parezca al espíritu general de la legislación y a la equidad natural.")],
    vig="Art. 25 condicionado por la sentencia C-820 de 2006.", v=True),
 LB("L153", "Ley 153 de 1887", "Reglas sobre aplicación e interpretación de las leyes", "Cancillería · Normograma",
    "https://cancilleria.gov.co/normograma/compilacion/docs/ley_0153_1887.htm",
    [("Art. 1", "Cuando haya incongruencia en las leyes, u ocurra oposición entre ley anterior y ley posterior, o trate de establecerse el tránsito legal de derecho antiguo a derecho nuevo, las autoridades, en especial las judiciales, aplican las reglas de los artículos siguientes."),
     ("Art. 2", "La ley posterior prevalece sobre la ley anterior: si dos leyes preexistentes al hecho que se juzga son contrarias, se aplica la posterior."),
     ("Art. 3", "Una disposición legal se estima insubsistente por declaración expresa del legislador, por incompatibilidad con disposiciones especiales posteriores, o por existir una ley nueva que regule íntegramente la materia a que la anterior disposición se refería."),
     ("Art. 4", "Los principios de derecho natural y las reglas de jurisprudencia sirven para ilustrar la Constitución en casos dudosos; la doctrina constitucional es, a su vez, norma para interpretar las leyes."),
     ("Art. 5", "Dentro de la equidad natural y la doctrina constitucional, la crítica y la hermenéutica sirven para fijar el pensamiento del legislador y aclarar o armonizar disposiciones legales oscuras o incongruentes."),
     ("Art. 8", "Cuando no haya ley exactamente aplicable al caso controvertido, se aplican las leyes que regulen casos o materias semejantes y, en su defecto, la doctrina constitucional y las reglas generales de derecho.")], v=True),
 LB("L169", "Ley 169 de 1896", "Doctrina probable", "Función Pública · Gestor Normativo",
    "https://funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=17755",
    [("Art. 4", "Tres decisiones uniformes dadas por la Corte Suprema como tribunal de casación sobre un mismo punto de derecho constituyen doctrina probable, y los jueces pueden aplicarla en casos análogos, lo cual no obsta para que la Corte varíe la doctrina si juzga erróneas las decisiones anteriores. Exequible en la sentencia C-836 de 2001, en el entendido de que los jueces que se aparten de la doctrina probable deben exponer clara y razonadamente los fundamentos jurídicos de su decisión.")],
    vig="La nota del Gestor Normativo indica que el art. 4 fue derogado por el art. 92 de la Ley 2430 de 2024; no se pudo leer el texto de ese art. 92: verificar. La regla de exponer razones al apartarse de la doctrina probable sigue en el art. 7 del CGP.", v=False),
 LB("CPDER", "Constitución Política de 1991 (principios, derechos, mecanismos de protección, deberes y Ministerio Público)", "Jueces, precedente y cosa juzgada", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/constitucion_politica_1991_pr008.htm",
    [("Art. 4", "La Constitución es norma de normas: en todo caso de incompatibilidad entre la Constitución y la ley u otra norma jurídica, se aplican las disposiciones constitucionales."),
     ("Art. 230", "Los jueces, en sus providencias, solo están sometidos al imperio de la ley; la equidad, la jurisprudencia, los principios generales del derecho y la doctrina son criterios auxiliares de la actividad judicial."),
     ("Art. 241", "A la Corte Constitucional se le confía la guarda de la integridad y supremacía de la Constitución, en los estrictos y precisos términos de este artículo."),
     ("Art. 243", "Los fallos de la Corte en ejercicio del control jurisdiccional hacen tránsito a cosa juzgada constitucional; ninguna autoridad puede reproducir el contenido material del acto declarado inexequible por razones de fondo, mientras subsistan en la Carta las disposiciones que sirvieron para hacer la confrontación.")], v=True),
 LB("L1564", "Ley 1564 de 2012 (Código General del Proceso)", "Legalidad y vacíos", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012.htm",
    [("Art. 7", "Los jueces, en sus providencias, están sometidos al imperio de la ley y deben tener en cuenta, además, la equidad, la costumbre, la jurisprudencia y la doctrina. Cuando se aparten de la doctrina probable deben exponer clara y razonadamente los fundamentos jurídicos que justifican su decisión; lo mismo cuando cambien de criterio en relación con sus decisiones en casos análogos."),
     ("Art. 12", "Cualquier vacío en las disposiciones del código se llena con las normas que regulen casos análogos; a falta de estas, el juez determina la forma de realizar los actos procesales con observancia de los principios constitucionales y generales del derecho procesal, procurando hacer efectivo el derecho sustancial.")], v=True),
 LB("L1437", "Ley 1437 de 2011 (CPACA)", "Aplicación uniforme y extensión de la jurisprudencia", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011.htm",
    [("Art. 10", "Al resolver los asuntos de su competencia, las autoridades aplicarán las disposiciones constitucionales, legales y reglamentarias de manera uniforme a situaciones que tengan los mismos supuestos fácticos y jurídicos, y tendrán en cuenta las sentencias de unificación del Consejo de Estado. Exequible en la C-634 de 2011, en el entendido de que también deben tener en cuenta, de manera preferente, las decisiones de la Corte Constitucional que interpreten las normas constitucionales aplicables."),
     ("Art. 102 (mod. Ley 2080 de 2021, art. 17)", "Las autoridades deben extender los efectos de una sentencia de unificación jurisprudencial a quien lo solicite y acredite los mismos supuestos fácticos y jurídicos, siempre que la pretensión judicial no haya caducado; la petición lleva justificación razonada, pruebas y referencia a la sentencia. Se decide dentro de los 30 días siguientes. Solo puede negarse exponiendo que la decisión no puede adoptarse sin un periodo probatorio, o que la situación del solicitante es distinta a la resuelta en la sentencia invocada. Si se niega o hay silencio, el interesado puede acudir al Consejo de Estado dentro de los 30 días siguientes (art. 269). La solicitud suspende los términos para demandar. La C-816 de 2011 condicionó el texto original: las autoridades deben observar con preferencia los precedentes de la Corte Constitucional.")],
    vig="Art. 102 modificado por el art. 17 de la Ley 2080 de 2021, que suprimió la causal de negativa por desacuerdo con la interpretación de la sentencia.", v=True),
 LB("CPACAU", "Ley 1437 de 2011 (CPACA), arts. 269 a 271", "Extensión ante el Consejo de Estado y sentencias de unificación", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr006.htm",
    [("Art. 269", "Negada la extensión o ante el silencio de la autoridad, el interesado acude al Consejo de Estado con escrito razonado y copia de la actuación; se corre traslado a la administración y a la Agencia Nacional de Defensa Jurídica del Estado y se cita a audiencia. Si prospera, la decisión tiene los mismos efectos del fallo aplicado."),
     ("Art. 270", "Son sentencias de unificación jurisprudencial las que profiere el Consejo de Estado por importancia jurídica, trascendencia económica o social o necesidad de unificar o sentar jurisprudencia; las que resuelven recursos extraordinarios, y las del mecanismo eventual de revisión."),
     ("Art. 271", "Por importancia jurídica, trascendencia económica o social o necesidad de sentar jurisprudencia, el Consejo de Estado puede asumir asuntos pendientes de fallo, de oficio, a solicitud de parte, por remisión de secciones, subsecciones o tribunales, o a petición del Ministerio Público.")],
    vig="Texto leído en una versión del normograma anterior a la Ley 2080 de 2021, que reformó estos artículos (por ejemplo, para incluir autos de unificación): verificar la redacción vigente.", v=False),
 LB("C836", "Corte Constitucional, sentencia C-836 de 2001", "Doctrina probable y carga para apartarse del precedente", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2001/C-836-01.htm",
    [("Decisión", "Declaró exequible el art. 4 de la Ley 169 de 1896, en el entendido de que los jueces que se aparten de la doctrina probable de la Corte Suprema deben exponer clara y razonadamente los fundamentos jurídicos de su decisión."),
     ("Fundamentos", "La igualdad de trato a casos iguales (CP, art. 13), la seguridad jurídica, la buena fe y la confianza legítima (art. 83) y la unidad del ordenamiento dan fuerza normativa a la jurisprudencia de los órganos de cierre."),
     ("Cuándo apartarse", "Por un cambio legislativo relevante, por un cambio social, político o económico que afecte el principio que sustentó la decisión, por error de la doctrina anterior, o por diferencias jurídicamente relevantes entre los casos, siempre que se explique. La carga del juez inferior es mayor que la de la propia Corte."),
     ("Ratio y obiter", "Solo la ratio decidendi es obligatoria; los obiter dicta son criterios auxiliares. Distingue el precedente vertical (jueces inferiores frente al órgano de cierre) del horizontal (el órgano frente a sus propias decisiones).")], v=True),
 LB("C539", "Corte Constitucional, sentencia C-539 de 2011", "Precedente y autoridades administrativas", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2011/c-539-11.htm",
    [("Objeto", "Revisó el art. 114 de la Ley 1395 de 2010 (precedentes en reconocimiento de prestaciones) y condicionó su exequibilidad a que los precedentes respeten la interpretación vinculante de la Corte Constitucional."),
     ("Reglas", "Las autoridades administrativas deben respetar y aplicar el precedente judicial; a diferencia de los jueces, no tienen autonomía funcional para apartarse de él. Son obligatorios el decisum y la ratio decidendi. Desconocerlo puede generar responsabilidad y dar lugar a tutela contra actos o providencias.")], v=True),
 LB("C634", "Corte Constitucional, sentencia C-634 de 2011", "Artículo 10 del CPACA", "Corte Constitucional · Relatoría; ANLA · Eureka",
    "https://www.corteconstitucional.gov.co/relatoria/2011/c-634-11.htm",
    [("Decisión", "Exequibilidad condicionada del art. 10 del CPACA (sentencia aditiva por omisión legislativa relativa): las autoridades tendrán en cuenta, junto con las sentencias de unificación del Consejo de Estado y de manera preferente, las decisiones de la Corte Constitucional que interpreten las normas constitucionales aplicables, sin perjuicio del carácter obligatorio erga omnes de las sentencias de control abstracto."),
     ("Reglas", "Para la administración el acatamiento del precedente es estricto; la jurisprudencia constitucional prevalece por la supremacía de la Constitución y la función de la Corte (CP, arts. 4, 241 y 243); la ratio decidendi contiene las subreglas vinculantes.")], v=True),
 LB("C816", "Corte Constitucional, sentencia C-816 de 2011", "Artículo 102 del CPACA", "Corte Constitucional · Comunicado 45 de 2011",
    "https://www.corteconstitucional.gov.co/comunicados/No.%2045%20comunicado%2001%20y%2002%20de%20noviembre%20de%202011.php",
    [("Decisión", "Declaró exequibles los incisos primero y séptimo del art. 102 del CPACA, en el entendido de que las autoridades, al extender los efectos de las sentencias de unificación, deben observar con preferencia los precedentes de la Corte Constitucional que interpreten las normas constitucionales aplicables.")], v=True),
 LB("C590", "Corte Constitucional, sentencia C-590 de 2005", "Tutela contra providencias judiciales", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2005/C-590-05.htm",
    [("Decisión", "Declaró inexequible la expresión «ni acción» del art. 185 de la Ley 906 de 2004, que impedía la tutela contra las sentencias de casación penal."),
     ("Requisitos generales", "a) evidente relevancia constitucional; b) agotamiento de los medios ordinarios y extraordinarios de defensa, salvo perjuicio irremediable; c) inmediatez; d) si es una irregularidad procesal, que tenga efecto decisivo en la sentencia; e) identificación de los hechos y derechos vulnerados, alegados en el proceso si era posible; f) que no se trate de sentencias de tutela."),
     ("Causales específicas", "Defecto orgánico, procedimental absoluto, fáctico, material o sustantivo; error inducido; decisión sin motivación; desconocimiento del precedente; violación directa de la Constitución.")], v=True),
 LB("C345", "Corte Constitucional, sentencia C-345 de 2019", "Juicio integrado de igualdad y sus intensidades", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2019/C-345-19.htm",
    [("Leve", "Regla general (materias económicas, tributarias, de política internacional, entre otras): fin no prohibido, medio no prohibido y potencialmente adecuado; no se examina la proporcionalidad en sentido estricto."),
     ("Intermedio", "Afectación de un derecho constitucional no fundamental, indicios de arbitrariedad o acciones afirmativas con criterios sospechosos: fin constitucionalmente importante, medio efectivamente conducente y medida no evidentemente desproporcionada."),
     ("Estricto", "Criterios sospechosos del art. 13, sujetos en debilidad manifiesta o grupos discriminados, impacto grave en un derecho fundamental o creación de un privilegio: fin imperioso, medio efectivamente conducente y necesario (no reemplazable por otro menos lesivo) y medida no desproporcionada.")], v=True),
]

LECC = [
 L('M31l1', 'El problema jurídico: la pregunta que ordena todo el concepto', '''
El criterio de desempeño (d) del empleo exige intervenciones con **identificación precisa del problema jurídico**, análisis riguroso de normas y jurisprudencia y valoración de la prueba y del trámite. Todo empieza por la pregunta.

**Cómo se formula.** Un buen problema jurídico es una pregunta concreta que une **los hechos jurídicamente relevantes** con **la norma en tensión** y **la consecuencia** que se discute:

| Mal formulado | Bien formulado |
|---|---|
| «¿Responde el Estado?» (demasiado general) | «¿Es imputable al municipio la caída del peatón por no señalizar una excavación que él mismo ordenó?» |
| «¿Se violó el debido proceso por la evidente arbitrariedad del alcalde?» (trae la respuesta: petición de principio) | «¿Se vulneró el debido proceso al sancionar sin correr traslado de las pruebas?» |
| Una pregunta que mezcla datos de relleno | Una pregunta que solo usa los hechos que cambian la decisión |

**El orden lógico.** Antes del fondo van las preguntas de procedibilidad: competencia, **caducidad**, legitimación, agotamiento de recursos. Si la acción caducó, el debate de fondo sobra. Un concepto que salta al fondo sin resolver lo previo está mal construido.

**Separar el hecho decisivo.** Pregúntese: si cambio este dato, ¿cambia la respuesta? Si no cambia, es relleno (el nombre del barrio, que haya «cobertura de prensa», la cantidad de audiencias de la semana).

**De la pregunta a la respuesta.** Estructura del concepto: hechos probados → problema jurídico → norma y jurisprudencia (con su ratio, no con frases sueltas) → aplicación a los hechos y valoración de la prueba → conclusión. La sentencia contencioso administrativa debe ser **motivada**, con análisis de las pruebas y de los fundamentos legales (CPACA, art. 187); la **decisión sin motivación** es causal específica de tutela contra providencias (C-590 de 2005).

**Argumentos débiles que el procurador debe detectar:**
- **Ad hominem:** ataca a la persona (el abogado fue sancionado antes) en lugar de la razón.
- **Autoridad sin razones:** «lo dice un tratadista famoso», sin explicar por qué la tesis es correcta.
- **Petición de principio:** la premisa ya contiene la conclusión.
- **Falsa analogía:** invocar un precedente cuyos hechos relevantes son distintos.
- **Generalización apresurada:** de dos o tres casos se deduce una regla universal.
- **Falso dilema:** presentar solo dos salidas cuando hay otras.

> Para recordarlo: **primero lo previo, luego el fondo; la pregunta usa solo los hechos que cambian la respuesta y nunca trae la respuesta adentro.**
''', rec='Problema jurídico = hechos relevantes + norma en tensión + consecuencia. Procedibilidad antes que fondo. Detectar ad hominem, autoridad sin razones, petición de principio y falsa analogía.', trampa='Elegir el problema que suena más importante o que ya contiene la conclusión, o resolver el fondo sin mirar la caducidad.', fuentes=['L1437P2', 'C590']),
 L('M31l2', 'Reglas de interpretación y de aplicación de la ley', '''
**Quién interpreta.** El legislador fija con carácter general el sentido de una ley oscura (Código Civil, art. 25), pero tras la **C-820 de 2006** no tiene el monopolio: la interpretación constitucional que de la ley oscura hace la Corte Constitucional en el control de constitucionalidad también es general y obligatoria. Los jueces y funcionarios interpretan para aplicar la ley a los casos concretos (art. 26).

**Las reglas del Código Civil (arts. 27 a 32):**

| Regla | Contenido | Trampa |
|---|---|---|
| Gramatical (27) | Si el sentido es claro, no se desatiende el tenor literal so pretexto de consultar su espíritu | Invocar el «espíritu» contra un texto claro |
| Palabras (28) | Sentido natural y obvio; pero si la ley las definió, rige la definición legal | Usar el diccionario contra una definición legal |
| Técnicas (29) | Se entienden como las usan los expertos de la ciencia o arte, salvo sentido distinto claro | |
| Contexto (30) | Cada parte se lee en armonía con las demás y con leyes de la misma materia | Leer un inciso aislado |
| Extensión (31) | Lo favorable u odioso no amplía ni restringe la interpretación | «Como es sanción, interpretemos a favor» sin otra razón |
| Supletoria (32) | Espíritu general de la legislación y equidad natural, si nada de lo anterior basta | Saltar a la equidad sin agotar las demás |

**Conflictos entre leyes (Ley 153 de 1887):** la ley posterior prevalece sobre la anterior (art. 2); una disposición es insubsistente por derogación expresa, por **incompatibilidad con disposiciones especiales posteriores** o porque una **ley nueva regula íntegramente la materia** (art. 3). La doctrina constitucional es norma para interpretar las leyes (art. 4).

**Vacíos.** Sin ley exactamente aplicable se usan las que regulan casos o materias **semejantes** (analogía) y, a falta de ellas, la doctrina constitucional y las reglas generales de derecho (Ley 153, art. 8). En lo procesal, el vacío del CGP se llena con normas que regulen casos análogos y, en su defecto, con los principios constitucionales y generales del derecho procesal (CGP, art. 12).

**Costumbre.** La costumbre **nunca** tiene fuerza contra la ley ni vale el desuso (Código Civil, art. 8).

**Supremacía.** La Constitución es norma de normas: si hay incompatibilidad, se aplica la Constitución (CP, art. 4). Esa es la base de la **excepción de inconstitucionalidad**: la autoridad inaplica en el caso concreto la norma incompatible, sin retirarla del ordenamiento, cosa que solo hacen el control abstracto (art. 241) o la nulidad. Los fallos de la Corte hacen **tránsito a cosa juzgada constitucional** y nadie puede reproducir el contenido material de lo declarado inexequible **por razones de fondo** mientras subsistan las normas superiores de la confrontación (art. 243).

> Para recordarlo: **texto claro manda; si es oscuro, contexto e historia; si falta ley, analogía; la costumbre nunca contra la ley; la Constitución sobre todo.**
''', rec='CC 27: tenor literal si es claro. CC 28: definición legal prevalece. Ley 153 arts. 2, 3 y 8: posterior, especial posterior, regulación integral, analogía. CP 4: excepción de inconstitucionalidad. CP 243: no reproducir lo inexequible por razones de fondo.', trampa='Usar el «espíritu» contra un texto claro, o creer que la prohibición del art. 243 cubre lo declarado inexequible por vicios de forma.', fuentes=['CC', 'L153', 'L1564', 'CPDER']),
 L('M31l3', 'El precedente: qué obliga, a quién y cómo apartarse', '''
**Del «criterio auxiliar» al precedente vinculante.** El art. 230 de la Constitución dice que los jueces solo están sometidos al imperio de la ley y que la jurisprudencia es criterio auxiliar. La Corte Constitucional, sin embargo, ha reconocido fuerza normativa a la jurisprudencia de los órganos de cierre, por razones de **igualdad**, **seguridad jurídica**, **buena fe y confianza legítima** (C-836 de 2001).

**Qué obliga.** Solo la **ratio decidendi**, la regla sin la cual la decisión no se explica, y la decisión misma. Los **obiter dicta** (comentarios de paso) son criterios auxiliares (C-836 de 2001; C-539 de 2011).

**A quién.**

| Destinatario | Fuerza | Fuente |
|---|---|---|
| Jueces inferiores (precedente vertical) | Deben seguirlo; pueden apartarse con carga argumentativa reforzada | C-836 de 2001; CGP, art. 7 |
| El mismo juez o corporación (horizontal) | Si cambia de criterio en casos análogos, debe exponer razones | CGP, art. 7 |
| Autoridades administrativas | Acatamiento **estricto**; no tienen la autonomía funcional del juez | C-539 y C-634 de 2011; CPACA, art. 10 |

**Cómo apartarse (juez).** Dos cargas: **transparencia** (reconocer el precedente, no ignorarlo) y **suficiencia** (dar razones válidas). Razones válidas según la C-836: cambio legislativo relevante; cambio social, político o económico que afecte el principio que sustentó la decisión; error de la doctrina anterior; o **diferencias jurídicamente relevantes** entre los casos (distinguir). La carga del juez inferior es mayor que la del órgano de cierre. El CGP lo recoge: quien se aparte de la doctrina probable expone «clara y razonadamente» los fundamentos (art. 7). Sobre la vigencia del art. 4 de la Ley 169 de 1896 (doctrina probable), el Gestor Normativo anota una derogatoria por la Ley 2430 de 2024 que no se pudo leer: **verificar**.

**Jerarquía entre precedentes.** Las autoridades tienen en cuenta las sentencias de unificación del Consejo de Estado y, **de manera preferente**, las decisiones de la Corte Constitucional que interpretan la Constitución (CPACA, art. 10, según la C-634 de 2011; art. 102, según la C-816 de 2011).

**Extensión de la jurisprudencia en lo contencioso.** Quien acredite los mismos supuestos de una **sentencia de unificación** (art. 270: las dictadas por importancia jurídica, trascendencia o necesidad de unificar, las que resuelven recursos extraordinarios y las de revisión eventual) puede pedir a la autoridad que le extienda sus efectos (art. 102, mod. Ley 2080, art. 17). La autoridad decide en **30 días** y solo puede negar por necesitar un **periodo probatorio** o porque la **situación es distinta**; la causal de desacuerdo con la interpretación fue suprimida. Negada o sin respuesta, el interesado acude al Consejo de Estado dentro de los **30 días** siguientes (art. 269). La solicitud suspende los términos para demandar. El Ministerio Público puede pedir la extensión (art. 303) y pedir al Consejo de Estado que avoque asuntos para unificar (art. 271).

> Para recordarlo: **obliga la ratio, no el comentario; el juez se aparta mostrando el precedente y dando razones; la administración no se aparta.**
''', rec='Ratio obliga, obiter no. Juez: transparencia y suficiencia (C-836; CGP 7). Administración: acatamiento estricto (C-539, C-634). Preferencia de la Corte Constitucional. Art. 102: 30 días, solo dos causales de negativa; luego 30 días ante el Consejo de Estado.', trampa='Citar una frase de paso como si fuera la regla, o aceptar que una entidad niegue la extensión porque «no comparte» la sentencia de unificación.', fuentes=['C836', 'C539', 'C634', 'C816', 'L1564', 'L1437', 'CPACAU', 'L169', 'CPDER']),
 L('M31l4', 'Ponderación, test de proporcionalidad y desconocimiento del precedente', '''
**Ponderar** es resolver una tensión entre principios o derechos midiendo cuánto se sacrifica uno para cuánto se gana del otro. En el control de medidas que diferencian o restringen, la Corte usa el **juicio integrado de igualdad**, que combina los pasos del test de proporcionalidad con tres intensidades (C-345 de 2019):

| Intensidad | Cuándo | Fin | Medio | Proporcionalidad estricta |
|---|---|---|---|---|
| **Leve** (regla general) | Materias económicas, tributarias, política internacional | No prohibido | No prohibido y potencialmente adecuado | No se examina |
| **Intermedia** | Derecho constitucional no fundamental, indicios de arbitrariedad, acciones afirmativas con criterio sospechoso | Constitucionalmente importante | Efectivamente conducente | No evidentemente desproporcionada |
| **Estricta** | Criterio sospechoso del art. 13, sujetos en debilidad manifiesta, impacto grave en derecho fundamental, privilegio | Imperioso | Conducente y **necesario** (no hay otro menos lesivo) | No desproporcionada |

**Cómo leer un test fallido.** Si el fin es legítimo pero el medio no sirve, falla la **adecuación**; si sirve pero existe otro igual de eficaz y menos lesivo, falla la **necesidad**; si es adecuado y necesario pero el sacrificio supera con creces el beneficio, falla la **proporcionalidad en sentido estricto**.

**Desconocer el precedente como causal de tutela.** La tutela contra providencias exige primero los **requisitos generales** (C-590 de 2005): relevancia constitucional, **agotamiento de los medios ordinarios y extraordinarios** (salvo perjuicio irremediable), **inmediatez**, efecto decisivo de la irregularidad procesal, identificación de hechos y derechos alegados en el proceso si era posible, y que no se dirija contra una sentencia de tutela. Solo superados esos requisitos se examinan las **causales específicas**: defectos orgánico, procedimental, fáctico, material o sustantivo; error inducido; **decisión sin motivación**; **desconocimiento del precedente**; violación directa de la Constitución.

**Cómo lo usa el procurador.** En un concepto de tutela contra una providencia:
1. Verifica los requisitos generales; si falta uno, la tutela es improcedente aunque el defecto exista.
2. Identifica la **ratio** del precedente invocado y compara los hechos relevantes.
3. Revisa si el juez cumplió la carga de **transparencia** (lo mencionó) y de **suficiencia** (dio una razón válida o distinguió).
4. Solo si el juez lo ignoró o se apartó sin razón válida, concluye que hay desconocimiento del precedente.

> Para recordarlo: **en la tutela contra providencias, primero la puerta (requisitos generales) y después el defecto; en el test, primero la intensidad y después los pasos.**
''', rec='C-345 de 2019: leve, intermedio, estricto. Adecuación, necesidad, proporcionalidad estricta. C-590 de 2005: requisitos generales antes que causales específicas; desconocimiento del precedente es causal específica.', trampa='Aplicar el test estricto a una medida tributaria, o declarar procedente una tutela contra providencia sin que se hayan agotado los recursos.', fuentes=['C345', 'C590', 'C836']),
]

MAPA = T('Interpretación y argumentación jurídica',
  T('!Problema jurídico', 'Hechos relevantes + norma + consecuencia', 'Procedibilidad antes que fondo', 'Falacias: ad hominem, autoridad, petición de principio, falsa analogía'),
  T('!Interpretar la ley', 'CC 27 a 32: texto, palabras, contexto, espíritu', 'Ley 153: posterior, especial, integral, analogía', 'CP 4: excepción de inconstitucionalidad', 'CP 243: cosa juzgada material'),
  T('!Precedente', 'Ratio obliga; obiter no', 'Juez: transparencia y suficiencia (C-836; CGP 7)', 'Administración: acatamiento estricto (C-539, C-634)', 'CPACA 10, 102, 269 a 271'),
  T('!Ponderación', 'Leve, intermedio, estricto (C-345)', 'Adecuación, necesidad, proporcionalidad estricta'),
  T('!Tutela contra providencias', 'Requisitos generales primero (C-590)', 'Desconocimiento del precedente: causal específica'))

QS = [
 MQ('M31q01', 'Ante el Juzgado Administrativo de Leticia, los padres de un alumno de 16 años demandan en reparación directa al Departamento del Amazonas porque su hijo se ahogó en la piscina de un colegio oficial departamental durante la clase de educación física, sin salvavidas presente. El departamento alega culpa exclusiva de la víctima: el joven habría entrado a la zona profunda pese a la orden del docente. El sustanciador de la Procuraduría propone como problema jurídico del concepto: «¿Es responsable el Estado por los daños que sufren los ciudadanos?».',
   'Para que el concepto del procurador judicial responda a lo que el juez debe decidir, la formulación más adecuada del problema jurídico es la que pregunta',
   ('si el departamento responde por la muerte del alumno en clase sin salvavidas o si la conducta del joven rompe el nexo, porque une hechos y defensa', 'Correcto. Un problema jurídico útil es una pregunta concreta que une los hechos relevantes (clase oficial sin salvavidas) con la regla de imputación y la defensa propuesta (culpa exclusiva de la víctima).'),
   [('si el Estado colombiano responde por los daños que sufren los ciudadanos en sus establecimientos, porque así se cubren todas las hipótesis', 'Demasiado general: no permite decidir el caso ni identifica la defensa que el juez debe resolver.'),
    ('qué monto de perjuicios morales debe pagar el departamento a los padres por la muerte del alumno, porque el daño ya está probado en el proceso', 'Petición de principio: da por resuelta la imputación, que es justamente lo discutido.'),
    ('si el docente de educación física debe ser sancionado disciplinariamente por la muerte del alumno, porque fue quien dio la orden en la clase', 'Cambia de proceso: la responsabilidad disciplinaria no es lo que decide el juez de reparación directa.')],
   'CPACA, art. 187 (la sentencia analiza hechos, pruebas y fundamentos); técnica del problema jurídico', lib='L1437P2', d=3, b=4, f='mejor', r='Problema jurídico: pregunta concreta que une hechos relevantes, regla y defensa.'),

 MQ('M31q02', 'En Buenaventura, una auxiliar administrativa demanda la nulidad y restablecimiento del derecho contra la resolución que la declaró insubsistente. La resolución que resolvió el recurso de reposición, con la que quedó agotado el procedimiento, se le notificó personalmente el martes 3 de noviembre de 2026. Ella radicó solicitud de conciliación extrajudicial el lunes 12 de abril de 2027 y, con la constancia de no acuerdo, presentó la demanda el viernes 2 de julio de 2027. El procurador judicial prepara su concepto.',
   'De acuerdo con el artículo 164 del CPACA, los artículos 56 y 90 de la Ley 2220 de 2022 y el artículo 62 de la Ley 4 de 1913, el primer problema jurídico que debe resolver el concepto es',
   ('la caducidad, que operó el 4 de marzo de 2027, porque la solicitud de conciliación se radicó con el término ya vencido y no pudo suspenderlo', 'Correcto. Cuatro meses desde el día siguiente a la notificación, contados por calendario: vencieron el 4 de marzo de 2027. La conciliación del 12 de abril llegó tarde.'),
   [('el fondo del acto, porque la solicitud de conciliación del 12 de abril suspendió la caducidad y la demanda se presentó a tiempo luego de la constancia', 'La suspensión del art. 56 opera sobre un término que aún corre; caducada la acción, el asunto ni siquiera es conciliable (art. 90, num. 3).'),
    ('el fondo del acto, porque los cuatro meses se cuentan en días hábiles y, descontados festivos y vacancia, el plazo llegaba hasta julio de 2027', 'Los plazos de meses se computan según el calendario (Ley 4 de 1913, art. 62).'),
    ('el fondo del acto, porque la caducidad solo se estudia cuando la entidad demandada la propone como excepción al contestar la demanda', 'La caducidad se examina aun de oficio: es causal de rechazo de la demanda (CPACA, art. 169).')],
   'CPACA, art. 164, num. 2, lit. d); Ley 2220 de 2022, arts. 56 y 90, num. 3; Ley 4 de 1913, art. 62', lib='L2220', d=3, b=5, f='calculo', r='Primero la procedibilidad: la conciliación no revive un término ya vencido.'),

 MQ('M31q03', 'El Juzgado Administrativo de Pasto negó en primera instancia la nulidad y restablecimiento de una docente, que pedía incluir una prima en la liquidación de sus cesantías. La sentencia no mencionó una sentencia de unificación del Consejo de Estado, aplicable a los mismos hechos, que reconoce ese derecho. La docente no apeló. Tres meses después de la ejecutoria presentó tutela por desconocimiento del precedente. El procurador judicial interviene en la tutela ante el tribunal.',
   'Con base en la sentencia C-590 de 2005 y el artículo 6 del Decreto 2591 de 1991, el concepto del procurador judicial sobre la tutela debe sostener que es',
   ('improcedente, porque la docente no agotó el recurso de apelación que tenía a su alcance y no alegó un perjuicio irremediable', 'Correcto. Falla el requisito general de subsidiariedad (C-590, lit. b): la tutela no reemplaza el recurso que se dejó de usar.'),
   [('procedente, porque el desconocimiento del precedente de unificación es una causal específica de tutela contra providencias judiciales', 'La causal específica solo se examina después de superar los requisitos generales, y aquí falla uno.'),
    ('improcedente, porque tres meses después de la ejecutoria de la sentencia ya no se cumple el requisito de la inmediatez de la acción', 'Misma conclusión, razón equivocada: tres meses suele ser un término razonable; lo que falla es la subsidiariedad.'),
    ('procedente como mecanismo transitorio, porque el pago de las cesantías de un docente compromete siempre su mínimo vital y su familia', 'No hay prueba de perjuicio irremediable; la afirmación genérica no habilita la tutela transitoria.')],
   'C-590 de 2005 (requisito general b); Decreto 2591 de 1991, art. 6', lib='C590', d=3, b=5, f='quepasa', r='Tutela contra providencia: primero los requisitos generales; sin apelar, improcedente.'),

 MQ('M31q04', 'El Juzgado Civil Municipal de Sogamoso falló en única instancia un proceso de mínima cuantía. La demandada transcribió en su contestación la ratio de una sentencia de unificación de la Corte Constitucional, dictada sobre hechos relevantes idénticos, que conducía a negar las pretensiones. La sentencia condenó a la demandada sin mencionar ese precedente ni explicar por qué no lo seguía. Seis semanas después, la demandada presentó tutela. El procurador judicial rinde concepto.',
   'Según las sentencias C-590 de 2005 y C-836 de 2001, el concepto del procurador judicial debe concluir que la tutela es',
   ('procedente, porque no había recurso disponible, se presentó a tiempo y el juez ignoró sin razón un precedente que gobernaba el caso', 'Correcto. Se cumplen los requisitos generales (única instancia, inmediatez) y se configura la causal específica de desconocimiento del precedente.'),
   [('improcedente, porque el artículo 230 superior somete al juez solo al imperio de la ley y la jurisprudencia es apenas un criterio auxiliar', 'Lectura superada: la ratio de las altas cortes vincula y apartarse exige razones (C-836 de 2001).'),
    ('improcedente, porque la demandada debió apelar la sentencia ante el juez civil del circuito antes de acudir a la acción de tutela', 'El fallo es de única instancia: no había apelación que agotar.'),
    ('procedente, pero por defecto orgánico, porque el juez municipal carecía de competencia para apartarse de una sentencia de unificación', 'Defecto mal identificado: el orgánico es falta de competencia para conocer el asunto, que el juez sí tenía.')],
   'C-590 de 2005 (requisitos generales y causal de desconocimiento del precedente); C-836 de 2001', lib='C590', d=3, b=5, f='quepasa', r='Única instancia + ratio ignorada sin razones = desconocimiento del precedente.'),

 MQ('M31q05', 'En otro proceso de única instancia ante el mismo Juzgado Civil Municipal de Sogamoso, la demandada invocó la misma sentencia de unificación de la Corte Constitucional. El juez la citó, resumió su ratio y explicó que en ella el deudor era un sujeto de especial protección, condición que fue decisiva para la regla, mientras que aquí la deudora es una sociedad comercial con utilidades. Con ese fundamento la condenó. La sociedad presentó tutela a las tres semanas y el procurador judicial debe conceptuar.',
   'A partir de la sentencia C-836 de 2001 sobre las cargas para apartarse del precedente, el concepto del procurador judicial debe sostener que',
   ('no hay desconocimiento del precedente, porque el juez lo identificó y lo distinguió por una diferencia fáctica que la propia regla hacía relevante', 'Correcto. El juez cumplió la carga de transparencia (lo citó) y de suficiencia (una diferencia relevante en los hechos).'),
   [('hay desconocimiento del precedente, porque los jueces inferiores tienen prohibido apartarse de una sentencia de unificación por cualquier razón', 'No existe esa prohibición absoluta: distinguir por hechos relevantes es legítimo.'),
    ('no hay desconocimiento, porque el juez solo está sometido al imperio de la ley y podía decidir sin tener en cuenta la jurisprudencia', 'Misma conclusión, razón errada: el juez debía tener en cuenta el precedente, y por eso lo distinguió.'),
    ('hay desconocimiento, porque la distinción de un precedente de unificación solo la puede hacer la misma corte que lo profirió', 'Regla inventada: cualquier juez puede distinguir cuando los hechos relevantes difieren.')],
   'C-836 de 2001 (cuándo apartarse); C-590 de 2005', lib='C836', d=3, b=5, f='contrastado', r='Citar y distinguir por hechos relevantes no es desconocer el precedente.'),

 MQ('M31q06', 'En una nulidad y restablecimiento ante el Tribunal Administrativo del Cauca, el apoderado del demandante transcribe en su alegato un párrafo de una sentencia de unificación del Consejo de Estado que empieza: «A manera de ilustración, y aunque no es necesario para resolver este asunto, la Sala advierte que…». Sostiene que ese párrafo es «obligatorio para el tribunal» porque está en una sentencia de unificación. La regla con la que esa sentencia decidió su caso trata otro tema.',
   'De acuerdo con las sentencias C-836 de 2001 y C-539 de 2011, el concepto del procurador judicial debe calificar ese párrafo como',
   ('un dicho de paso, que sirve como criterio auxiliar pero no obliga, porque lo vinculante es la razón necesaria para decidir el caso', 'Correcto. Solo la ratio decidendi (y el decisum) obligan; el obiter dictum es auxiliar.'),
   [('un precedente vinculante, porque todo lo que contiene una sentencia de unificación obliga a las autoridades según el artículo 10 del CPACA', 'Confunde la sentencia con su ratio: el art. 10 no convierte cada frase en regla.'),
    ('irrelevante para el proceso, porque ninguna parte de las sentencias del Consejo de Estado obliga al juez, que solo atiende a la ley', 'Exagera en sentido contrario: la ratio sí obliga y el obiter puede usarse como apoyo.'),
    ('un precedente vinculante, porque los dichos de paso obligan cuando la sentencia que los contiene es de unificación y no de una subsección', 'Regla inventada: la naturaleza del dicho no cambia por el tipo de sentencia.')],
   'C-836 de 2001; C-539 de 2011 (decisum y ratio obligan)', lib='C836', d=3, b=4, f='comprension', r='Obliga la ratio; el obiter es criterio auxiliar.'),

 MQ('M31q07', 'Un pensionado del Departamento de Boyacá pidió en Tunja que se le extendieran los efectos de una sentencia de unificación del Consejo de Estado sobre reliquidación pensional. La Gobernación aceptó que sus supuestos fácticos y jurídicos son los mismos, pero negó la petición «porque esta entidad no comparte la interpretación del Consejo de Estado», sin concepto de la Agencia Nacional de Defensa Jurídica. El pensionado consulta al procurador judicial en una jornada de atención.',
   'Conforme al artículo 102 del CPACA, modificado por la Ley 2080 de 2021, la orientación jurídica correcta del procurador judicial es que',
   ('la negativa no se apoya en una causal admisible, y el pensionado puede acudir al Consejo de Estado dentro de los treinta días siguientes', 'Correcto. Tras la Ley 2080 solo se niega por necesidad de periodo probatorio o situación distinta; el desacuerdo con la sentencia no es causal.'),
   [('la negativa es válida, porque la autoridad puede apartarse de la sentencia de unificación si expone clara y razonadamente su desacuerdo', 'Esa causal existía en el texto original del art. 102 y la Ley 2080 la suprimió.'),
    ('la negativa solo sería inválida por faltar el concepto previo de la Agencia, de modo que basta pedir que la entidad lo solicite y decida de nuevo', 'Ataca un requisito de la causal suprimida; el problema es que esa causal ya no existe.'),
    ('el pensionado debe interponer recurso de apelación ante el gobernador, porque es requisito previo para acudir al Consejo de Estado', 'El mecanismo de extensión lleva la negativa directamente al Consejo de Estado (art. 269).')],
   'CPACA, art. 102 (mod. Ley 2080 de 2021, art. 17) y art. 269; C-634 de 2011', lib='L1437', d=3, b=5, f='quesigue', r='Extensión de jurisprudencia: el desacuerdo con la sentencia ya no es causal de negativa.'),

 MQ('M31q08', 'En Tunja, una exfuncionaria radicó el lunes 5 de abril de 2027 ante una entidad departamental la petición de extensión de los efectos de una sentencia de unificación del Consejo de Estado, con las pruebas y la referencia a la sentencia. La entidad guardó silencio. Ella pregunta al procurador judicial hasta cuándo debía responder la entidad y hasta cuándo puede acudir al Consejo de Estado. En 2027 son festivos, entre otros, el 1, el 10 y el 31 de mayo, y el 7 de junio.',
   'Con el artículo 102 del CPACA (mod. Ley 2080), el artículo 269 del mismo código y el artículo 62 de la Ley 4 de 1913, la respuesta correcta es que la entidad debía decidir',
   ('a más tardar el 18 de mayo de 2027, y ella puede acudir al Consejo de Estado hasta el 1 de julio de 2027, porque ambos plazos son de días hábiles', 'Correcto. 30 días hábiles desde el 6 de abril: 18 de mayo; otros 30 hábiles desde el 19 de mayo: 1 de julio de 2027.'),
   [('a más tardar el 5 de mayo de 2027, y ella puede acudir al Consejo de Estado hasta el 4 de junio de 2027, porque esos plazos son de días calendario', 'Los plazos de días de la ley se entienden hábiles (Ley 4 de 1913, art. 62).'),
    ('a más tardar el 18 de mayo de 2027, y ella puede acudir al Consejo de Estado hasta el 17 de junio de 2027, porque ese segundo plazo es de días calendario', 'Mezcla criterios: el plazo para acudir al Consejo de Estado también es de días hábiles.'),
    ('a más tardar el 18 de mayo de 2027, y ella ya no puede acudir al Consejo de Estado, porque el mecanismo exige una negativa expresa de la entidad', 'El art. 102 y el art. 269 prevén expresamente el silencio como supuesto para acudir.')],
   'CPACA, art. 102 (mod. Ley 2080 de 2021, art. 17) y art. 269; Ley 4 de 1913, art. 62', lib='L1437', d=3, b=5, f='calculo', r='Extensión: 30 hábiles para la entidad; ante silencio, 30 hábiles para ir al Consejo de Estado.'),

 MQ('M31q09', 'El alcalde de Melgar expidió un decreto que convoca a proveer diez empleos de agente de tránsito y exige ser hombre, con el argumento de que el cargo exige «fuerza física y carácter». Una ciudadana demandó su nulidad y el procurador judicial administrativo debe conceptuar. La alcaldía alega que se trata de una decisión de organización interna y que el juez debe limitarse a verificar que el fin no esté prohibido. En el expediente no hay estudio alguno sobre las funciones del cargo.',
   'De acuerdo con el juicio integrado de igualdad de la sentencia C-345 de 2019, el concepto del procurador judicial debe aplicar',
   ('el test estricto, porque el sexo es un criterio sospechoso y exige un fin imperioso, con un medio necesario y proporcionado', 'Correcto. Las diferencias fundadas en criterios sospechosos del art. 13 superior activan el escrutinio estricto.'),
   [('el test leve, porque la organización de la planta de personal es una materia administrativa en la que la autoridad tiene amplio margen', 'El margen de configuración cede ante un criterio sospechoso como el sexo.'),
    ('el test intermedio, porque la medida es una acción afirmativa y estas siempre se examinan con un escrutinio de intensidad media', 'No es acción afirmativa: excluye a las mujeres, no favorece a un grupo discriminado.'),
    ('ningún test, porque la definición de requisitos para los empleos es una facultad discrecional del nominador que el juez no puede revisar', 'La discrecionalidad no excluye el control de igualdad; está sujeta a la Constitución.')],
   'C-345 de 2019 (intensidad estricta); CP, art. 13', lib='C345', d=3, b=4, f='quien', r='Criterio sospechoso (sexo): test estricto.'),

 MQ('M31q10', 'El Concejo de Girardot fijó en un acuerdo una tarifa del impuesto de industria y comercio para las actividades financieras más alta que la de las actividades comerciales, con la motivación de que aquellas tienen mayor capacidad contributiva. Una entidad financiera demandó la nulidad por violación del derecho a la igualdad. No se usa ningún criterio sospechoso ni se afecta un derecho fundamental. El procurador judicial administrativo debe conceptuar.',
   'Según el juicio integrado de igualdad de la sentencia C-345 de 2019, el concepto del procurador judicial debe examinar si',
   ('el fin y el medio no están prohibidos y el medio es potencialmente adecuado, sin entrar a la proporcionalidad estricta', 'Correcto. En materia tributaria, sin criterio sospechoso, rige el test leve.'),
   [('el fin es imperioso y la tarifa diferencial es necesaria, porque toda diferencia de trato entre contribuyentes exige escrutinio estricto', 'Exige un test estricto que solo procede con criterios sospechosos o afectación grave.'),
    ('el fin es importante y el medio es efectivamente conducente, porque la medida es una acción afirmativa a favor de los comerciantes', 'No hay acción afirmativa ni grupo discriminado: no se activa el test intermedio.'),
    ('el acuerdo es conveniente para el municipio, porque los tributos territoriales no son controlables por razones de igualdad', 'El control de igualdad sí alcanza los tributos; lo que cambia es la intensidad.')],
   'C-345 de 2019 (intensidad leve)', lib='C345', d=3, b=4, f='contrastado', r='Materia tributaria sin criterio sospechoso: test leve.'),

 MQ('M31q11', 'El alcalde de Zipaquirá prohibió por decreto, en todo el municipio y de forma indefinida, la venta informal de alimentos en el espacio público, para recuperarlo. En el proceso de nulidad, un estudio técnico de la propia secretaría de gobierno, que nadie controvirtió, concluye que regular zonas y horarios lograría la misma recuperación del espacio público con menor afectación de los vendedores. Nadie discute que el fin es legítimo ni que la prohibición sirve para recuperar el espacio.',
   'Al aplicar el juicio de proporcionalidad, el concepto del procurador judicial debe señalar como primer paso que la medida no supera',
   ('el de necesidad, porque existía una alternativa igual de eficaz y menos lesiva para los vendedores informales', 'Correcto. Fin legítimo y medio adecuado; falla la necesidad, porque hay un medio igual de eficaz y menos restrictivo.'),
   [('el de adecuación, porque la prohibición de las ventas informales no tiene relación con la recuperación del espacio público', 'Los hechos dicen que la prohibición sí sirve para recuperarlo: la adecuación se cumple.'),
    ('el de legitimidad del fin, porque recuperar el espacio público no es un objetivo que la Constitución permita a los municipios', 'La protección del espacio público es un fin constitucional legítimo, y nadie lo discute.'),
    ('el de proporcionalidad estricta, porque el análisis empieza por comparar el sacrificio de los vendedores con el beneficio general', 'Altera el orden: la proporcionalidad estricta se examina solo si la medida supera la necesidad.')],
   'C-345 de 2019 (pasos del juicio)', lib='C345', d=3, b=5, f='cuando', r='Hay un medio igual de eficaz y menos lesivo: falla la necesidad.'),

 MQ('M31q12', 'En una nulidad y restablecimiento ante el Juzgado Administrativo de Bucaramanga, la sanción impuesta al demandante se fundó en un artículo de un decreto departamental que, en su texto literal, contradice abiertamente una garantía de la Constitución. El decreto no ha sido anulado ni demandado. El procurador judicial considera que esa norma no puede servir de fundamento a la sanción y prepara su concepto.',
   'De acuerdo con los artículos 4 y 241 de la Constitución, lo que el procurador judicial puede pedir válidamente en este proceso es que el juez',
   ('inaplique el artículo del decreto en el caso concreto por inconstitucional, con efectos solo para este proceso', 'Correcto. Excepción de inconstitucionalidad (CP, art. 4): inaplicación con efectos entre las partes.'),
   [('declare inexequible el artículo del decreto con efectos generales, porque toda autoridad judicial guarda la supremacía de la Constitución', 'La declaración de inexequibilidad corresponde a la Corte Constitucional en los términos del art. 241, y no recae sobre decretos departamentales.'),
    ('declare la nulidad del artículo con efectos generales dentro de este mismo proceso, porque la excepción equivale a una demanda de nulidad', 'La excepción no anula: retirar la norma exige el medio de control de nulidad contra el decreto.'),
    ('aplique el decreto hasta que sea anulado, porque los actos administrativos se presumen legales y el juez no puede desconocerlos', 'Ignora el art. 4: ante una incompatibilidad con la Constitución, prevalece esta.')],
   'CP, arts. 4 y 241', lib='CPDER', d=3, b=4, f='quesigue', r='Excepción de inconstitucionalidad: inaplicar en el caso concreto.'),

 MQ('M31q13', 'La Corte Constitucional declaró inexequible, por razones de fondo, un artículo de una ley que permitía a los municipios cobrar una tasa por el uso de las vías públicas a quienes transitaran en motocicleta. Un año después, sin que cambiaran las normas constitucionales que sirvieron de parámetro, el Concejo de Villavicencio expidió un acuerdo que crea una tasa con el mismo contenido. Un ciudadano demandó su nulidad y el procurador judicial administrativo debe conceptuar.',
   'Con base en el artículo 243 de la Constitución, el concepto del procurador judicial debe sostener que el acuerdo',
   ('es nulo, porque reproduce el contenido material de una norma declarada inexequible por razones de fondo', 'Correcto. La cosa juzgada material impide a cualquier autoridad reproducir ese contenido mientras subsistan las normas de la Carta que sirvieron de parámetro.'),
   [('es válido, porque la prohibición de reproducir normas declaradas inexequibles solo vincula al Congreso cuando expide nuevas leyes', 'El art. 243 dice «ninguna autoridad», lo que incluye a los concejos.'),
    ('es válido, porque los fallos de inexequibilidad recaen sobre leyes y no alcanzan los actos que expiden las entidades territoriales', 'Lo prohibido es reproducir el contenido material, cualquiera que sea el acto que lo reproduzca.'),
    ('debe enviarse a la Corte Constitucional, porque solo ella puede declarar que un acuerdo reproduce el contenido de una ley inexequible', 'El juez administrativo conoce de la nulidad de los acuerdos y aplica directamente el art. 243.')],
   'CP, art. 243; CPACA, art. 137', lib='CPDER', d=3, b=5, f='quepasa', r='Inexequibilidad de fondo: nadie puede reproducir el contenido material.'),

 MQ('M31q14', 'Un caso similar se presenta ante el Tribunal Administrativo del Meta: la Corte Constitucional declaró inexequible un artículo de ley porque en su trámite se omitió un debate en el Congreso, sin pronunciarse sobre su contenido. Después, una asamblea departamental expidió una ordenanza con el mismo contenido material, dentro de sus competencias. El demandante pide la nulidad con un único cargo: violación del artículo 243 de la Constitución.',
   'Frente a ese único cargo de nulidad y con base en el artículo 243 de la Constitución, el concepto del procurador judicial debe sostener que',
   ('no prospera, porque la cosa juzgada material del artículo 243 solo opera frente a lo declarado inexequible por razones de fondo', 'Correcto. Un vicio de procedimiento no fija un juicio sobre el contenido; reproducirlo no viola el art. 243.'),
   [('prospera, porque cualquier declaración de inexequibilidad impide a todas las autoridades reproducir el contenido de la norma retirada', 'Omite la condición «por razones de fondo» que exige el texto del art. 243.'),
    ('prospera, porque los vicios de trámite de la ley se trasladan a la ordenanza que reproduce su contenido material en el departamento', 'La ordenanza tiene su propio trámite; el vicio del Congreso no se le transmite.'),
    ('no prospera, porque las ordenanzas departamentales no pueden ser objeto de control por parte de la jurisdicción contencioso administrativa', 'Misma conclusión, razón falsa: las ordenanzas sí son controlables por esa jurisdicción.')],
   'CP, art. 243', lib='CPDER', d=3, b=5, f='contrastado', r='Vicio de forma: no hay cosa juzgada material sobre el contenido.'),

 MQ('M31q15', 'Un acuerdo del Concejo de Pereira otorga un descuento en el impuesto predial «a los predios con destinación exclusivamente residencial». La secretaría de hacienda pretende aplicarlo a locales de uso mixto, vivienda y comercio, porque «el espíritu del acuerdo es promover la vivienda» y «las normas favorables deben ampliarse». Un concejal pide la nulidad del acto que así lo ordena, y el procurador judicial debe conceptuar sobre la interpretación propuesta.',
   'De acuerdo con los artículos 27 y 31 del Código Civil, el concepto del procurador judicial debe sostener que la interpretación de la secretaría',
   ('es errada, porque el texto es claro y no puede desatenderse a pretexto de su espíritu ni ampliarse por ser favorable', 'Correcto. Art. 27: texto claro manda; art. 31: lo favorable no amplía la interpretación.'),
   [('es correcta, porque el espíritu de la norma prevalece sobre su tenor literal cuando persigue un fin constitucional valioso', 'Invierte el art. 27: al espíritu se acude solo ante una expresión oscura.'),
    ('es correcta, porque las normas que conceden beneficios tributarios se interpretan siempre de la manera más amplia posible', 'El art. 31 dice lo contrario: lo favorable u odioso no amplía ni restringe la interpretación.'),
    ('es correcta, porque ante cualquier duda el intérprete debe acudir de inmediato a la equidad natural del artículo 32', 'El art. 32 es residual: opera cuando no pueden aplicarse las reglas anteriores, y aquí el texto es claro.')],
   'Código Civil, arts. 27, 31 y 32', lib='CC', d=3, b=4, f='mejor', r='Texto claro: no se desatiende a pretexto del espíritu; lo favorable no amplía.'),

 MQ('M31q16', 'Un decreto departamental de Nariño crea un subsidio para «hogares» y, en su artículo de definiciones, establece que para efectos del subsidio hogar es «el grupo de personas que comparten vivienda y presupuesto de alimentación». Una solicitante que vive sola alega que, según el diccionario, el hogar es «la casa o domicilio» y que ella tiene uno. La entidad negó el subsidio y el procurador judicial debe conceptuar sobre la interpretación.',
   'Conforme a los artículos 28 y 29 del Código Civil, el concepto del procurador judicial debe sostener que la palabra «hogar» se entiende',
   ('en el sentido que le dio el decreto, porque cuando la norma define una palabra para ciertas materias prevalece su significado legal', 'Correcto. Art. 28: definida la palabra expresamente para la materia, se le da su significado legal.'),
   [('en su sentido natural y obvio según el diccionario, porque el uso general de las palabras prevalece sobre cualquier otra definición', 'El sentido natural opera cuando no hay definición legal; aquí la hay.'),
    ('en el sentido técnico que le dan los sociólogos, porque las palabras de una ciencia se entienden como la usan quienes la profesan', 'El art. 29 se aplica a palabras técnicas, no a una palabra que la norma ya definió.'),
    ('en el sentido más favorable a la solicitante, porque las normas de beneficios sociales se interpretan siempre a favor del administrado', 'El art. 31 excluye ampliar la interpretación por ser favorable.')],
   'Código Civil, arts. 28, 29 y 31', lib='CC', d=2, b=3, f='comprension', r='Palabra definida por la norma: significado legal.'),

 MQ('M31q17', 'En un proceso ante el Juzgado Laboral del Circuito de Cartago se discute qué norma rige un trámite. Una ley anterior lo reguló en tres artículos; años después, una ley posterior reguló de manera completa y sistemática toda esa materia, sin derogar expresamente los tres artículos. Uno de ellos prevé un requisito que la ley nueva no contempla, y la demandada lo invoca porque «no ha sido derogado». El procurador judicial laboral prepara su concepto.',
   'De acuerdo con el artículo 3 de la Ley 153 de 1887, el concepto del procurador judicial debe sostener que el requisito de la ley anterior',
   ('es insubsistente, porque la ley posterior reguló íntegramente la materia a la que se refería la disposición anterior', 'Correcto. El art. 3 prevé la derogatoria por regulación integral, además de la expresa y la tácita por incompatibilidad.'),
   [('sigue vigente, porque una ley solo pierde vigencia por la declaración expresa del legislador en una norma derogatoria posterior', 'Desconoce las otras dos formas de insubsistencia que prevé el art. 3.'),
    ('sigue vigente, porque las disposiciones especiales anteriores prevalecen siempre sobre las disposiciones de una ley posterior general', 'La ley nueva no es solo general: regula toda la materia, lo que hace insubsistente la anterior.'),
    ('es insubsistente, porque el requisito es incompatible con la ley nueva aunque esta no regule toda la materia de la anterior', 'Misma conclusión, razón distinta: los hechos muestran una regulación integral, no una incompatibilidad puntual.')],
   'Ley 153 de 1887, arts. 2 y 3', lib='L153', d=3, b=4, f='comprension', r='Ley nueva que regula íntegramente la materia: la anterior queda insubsistente.'),

 MQ('M31q18', 'En el Juzgado Civil del Circuito de Duitama surge una actuación procesal que el Código General del Proceso no regula expresamente, aunque el mismo código sí regula una actuación análoga en otro tipo de proceso. El juez propone resolverla «como se ha hecho siempre en el despacho», con una práctica distinta de la prevista para el caso análogo. El procurador judicial civil interviene en el proceso.',
   'Con base en el artículo 12 del Código General del Proceso y el artículo 8 del Código Civil, el procurador judicial debe pedir que el vacío se llene',
   ('con las normas que regulan el caso análogo y, solo a falta de estas, con los principios constitucionales y procesales', 'Correcto. El art. 12 del CGP fija el orden: primero la analogía y luego los principios.'),
   [('con la práctica habitual del despacho, porque la costumbre judicial reiterada tiene fuerza de ley cuando el código guarda silencio', 'La costumbre no tiene fuerza contra la ley (CC, art. 8), y el art. 12 no la menciona como fuente para el vacío.'),
    ('directamente con los principios generales del derecho procesal, porque son la primera fuente para llenar los vacíos del código', 'Salta la analogía, que es la primera regla del art. 12.'),
    ('con una consulta al Consejo Superior de la Judicatura, porque solo una autoridad de gobierno judicial puede llenar los vacíos del código', 'Regla inventada: el juez llena el vacío con las fuentes del art. 12.')],
   'CGP, art. 12; Código Civil, art. 8; Ley 153 de 1887, art. 8', lib='L1564', d=3, b=4, f='quesigue', r='Vacío procesal: analogía primero, luego principios.'),

 MQ('M31q19', 'En un proceso de nulidad ante el Tribunal Administrativo de Caldas, el apoderado de un municipio sostiene que la interpretación que la Corte Constitucional dio a una ley oscura en una sentencia de control abstracto no obliga, porque el artículo 25 del Código Civil reserva al legislador la interpretación de las leyes con carácter general. El procurador judicial debe responder ese argumento en su concepto.',
   'Teniendo en cuenta la sentencia C-820 de 2006 sobre el artículo 25 del Código Civil, el concepto del procurador judicial debe sostener que',
   ('el legislador no tiene el monopolio, porque la Corte declaró inexequibles las expresiones «sólo» y «con autoridad» del artículo', 'Correcto. Tras la C-820 de 2006, la interpretación constitucional de la Corte también tiene alcance general.'),
   [('el argumento es correcto, porque la interpretación general de las leyes oscuras corresponde únicamente al Congreso de la República', 'Repite un texto que la C-820 retiró del ordenamiento.'),
    ('el argumento es correcto, porque las sentencias de la Corte Constitucional solo producen efectos entre las partes del proceso', 'Las sentencias de control abstracto tienen efectos generales.'),
    ('el legislador no tiene el monopolio, porque el artículo 25 del Código Civil fue derogado en su totalidad por la Constitución de 1991', 'Misma conclusión, razón falsa: el artículo sigue vigente, con las expresiones retiradas.')],
   'Código Civil, art. 25; C-820 de 2006', lib='CC', d=2, b=3, f='comprension', r='C-820 de 2006: la Corte también interpreta con alcance general.'),

 MQ('M31q20', 'Ante el Juzgado Laboral del Circuito de Montería, un pensionado de 74 años, sin representante judicial, reclama un reajuste. La Sala Laboral de la Corte Suprema tiene una línea uniforme cuya ratio, para los mismos hechos relevantes, reconoce el reajuste. El juez negó la pretensión y, en un párrafo, dijo que «la jurisprudencia es un criterio auxiliar que no obliga», sin analizar la línea. El procurador judicial laboral, que interviene por la condición del pensionado, decide apelar.',
   'De acuerdo con el artículo 230 de la Constitución, la sentencia C-836 de 2001 y el artículo 7 del CGP, el argumento central del recurso del procurador judicial debe ser que',
   ('la ratio del órgano de cierre vincula al juez, que para apartarse debía mencionarla y dar razones suficientes, y no lo hizo', 'Correcto. El precedente vertical obliga y apartarse exige transparencia y suficiencia; una fórmula genérica no basta.'),
   [('el artículo 230 obliga al juez a seguir cualquier sentencia de la Corte Suprema, sin posibilidad de apartarse por ninguna razón', 'Exagera: el juez puede apartarse, pero con razones válidas y expresas.'),
    ('la línea de la Corte Suprema es criterio auxiliar, pero el juez debió preferirla porque favorece a un sujeto de especial protección', 'Acepta la tesis del juez y cambia el fundamento por la favorabilidad, que no es la regla del precedente.'),
    ('el juez debió suspender el proceso y consultar a la Corte Suprema sobre la vigencia de su línea antes de decidir el reajuste', 'No existe esa consulta previa; el juez aplica o se aparta motivadamente.')],
   'CP, art. 230; C-836 de 2001; CGP, art. 7', lib='C836', d=3, b=5, f='mejor', r='«Criterio auxiliar» no autoriza ignorar la ratio del órgano de cierre.'),

 MQ('M31q21', 'El Juzgado Segundo Administrativo de Neiva falló cinco demandas idénticas de auxiliares de enfermería de un hospital departamental y reconoció en todas el recargo nocturno. En la sexta, con los mismos hechos relevantes, la misma entidad y la misma pretensión, negó el recargo sin mencionar sus decisiones anteriores. El procurador judicial administrativo prepara el recurso de apelación.',
   'Con base en el artículo 7 del CGP y la sentencia C-836 de 2001, el argumento del procurador judicial debe ser que el juzgado',
   ('cambió de criterio frente a casos análogos sin exponer las razones, lo que desconoce la igualdad y la seguridad jurídica', 'Correcto. Precedente horizontal: el juez puede cambiar de criterio, pero debe exponer clara y razonadamente por qué.'),
   [('estaba obligado a fallar igual que en los cinco casos anteriores, porque un juez nunca puede variar su propia jurisprudencia', 'Exagera: puede variar, con la carga de explicar el cambio.'),
    ('actuó válidamente, porque solo el precedente vertical de los órganos de cierre obliga y el propio criterio del juez no lo vincula', 'Desconoce el precedente horizontal y el inciso final del art. 7 del CGP.'),
    ('actuó válidamente, porque cada proceso es autónomo y el principio de independencia judicial permite decidir cada caso de cero', 'La independencia no autoriza el trato desigual inmotivado de casos iguales.')],
   'CGP, art. 7; C-836 de 2001 (precedente horizontal)', lib='L1564', d=3, b=4, f='quesigue', r='Precedente horizontal: cambiar de criterio exige razones.'),

 MQ('M31q22', 'El Tribunal Administrativo de Risaralda decidió no aplicar a un caso una regla fijada por una sentencia de unificación del Consejo de Estado, cuyos hechos relevantes son iguales. El procurador judicial revisa la providencia para decidir si recurre o si comparte la decisión. La sala mencionó expresamente la sentencia de unificación y dio, entre otras, las razones que se transcriben en las opciones.',
   'Según la sentencia C-836 de 2001, la razón que por sí sola puede justificar válidamente que el tribunal se aparte del precedente es que',
   ('la ley que sustentaba la regla de unificación fue modificada después de esa sentencia en el punto decisivo', 'Correcto. Un cambio legislativo relevante es razón válida para apartarse, si se expone.'),
   [('la sala cambió de integración y sus nuevos magistrados tienen una interpretación distinta de la norma aplicable al caso', 'El cambio de integración no altera los fundamentos del precedente.'),
    ('la sentencia de unificación tiene más de diez años y la jurisprudencia debe actualizarse cada cierto tiempo para mantenerse vigente', 'La antigüedad sola no es razón: el precedente no caduca por el paso del tiempo.'),
    ('la entidad demandada tiene problemas presupuestales y aplicar la regla de unificación le generaría un impacto fiscal considerable', 'Las consecuencias fiscales para una parte no son razón para romper la igualdad de trato.')],
   'C-836 de 2001 (razones válidas para apartarse)', lib='C836', d=3, b=5, f='contrastado', r='Razón válida: cambio legislativo relevante; no lo es el cambio de magistrados.'),

 MQ('M31q23', 'En la Procuraduría Judicial de Valledupar, un sustanciador entrega el borrador de un concepto en una nulidad y restablecimiento. Uno de sus párrafos dice: «La demanda carece de fundamento, pues el demandante ya fue sancionado disciplinariamente en dos ocasiones por faltas a la ética, lo que demuestra que sus afirmaciones no son confiables». El procurador judicial revisa el borrador antes de radicarlo.',
   'Desde la teoría de la argumentación jurídica, el defecto de ese párrafo que el procurador judicial debe corregir es',
   ('un argumento contra la persona, porque descalifica la tesis por los antecedentes del demandante y no por su contenido', 'Correcto. Falacia ad hominem: ataca a quien sostiene la tesis en lugar de examinar la tesis.'),
   [('una petición de principio, porque presupone en la premisa la misma conclusión que pretende demostrar sobre la demanda', 'No hay circularidad: la premisa (antecedentes) es distinta de la conclusión.'),
    ('una falsa analogía, porque compara el caso actual con los procesos disciplinarios anteriores sin que existan semejanzas', 'No compara casos para trasladar una regla: descalifica a la persona.'),
    ('un argumento de autoridad, porque apoya la conclusión en lo que decidió la autoridad disciplinaria en procesos anteriores', 'El párrafo no invoca la opinión de un experto sobre la tesis: usa la sanción para desacreditar al autor.')],
   'Teoría de la argumentación: falacias; CPACA, art. 187', lib='L1437P2', d=2, b=3, f='comprension', r='Atacar a la persona en lugar de la tesis: ad hominem.'),

 MQ('M31q24', 'En una nulidad y restablecimiento ante el Tribunal Administrativo de Antioquia, un docente del régimen de prestaciones del magisterio invoca, para reliquidar su pensión, una sentencia de unificación del Consejo de Estado cuya regla se fundó en que el pensionado pertenecía a un régimen distinto, con fuentes normativas propias, y esa pertenencia fue el hecho determinante de la regla. El apoderado sostiene que los dos casos son iguales porque «ambos son pensionados del sector público».',
   'Desde el razonamiento por precedentes, el concepto del procurador judicial debe sostener que el argumento del apoderado',
   ('incurre en falsa analogía, porque la semejanza que invoca no es la que hizo relevante la regla de la sentencia de unificación', 'Correcto. El precedente se aplica por identidad de hechos relevantes; aquí el hecho determinante (el régimen) es distinto.'),
   [('es correcto, porque basta que ambos sean pensionados del sector público para aplicar la regla de cualquier sentencia de unificación', 'Confunde una semejanza cualquiera con la semejanza relevante para la regla.'),
    ('es correcto, porque en materia pensional la regla de unificación debe extenderse siempre al caso más favorable al pensionado', 'La favorabilidad no convierte en análogos casos con hechos relevantes distintos.'),
    ('incurre en argumento contra la persona, porque usa la calidad de pensionado público del docente para sostener su pretensión', 'No ataca a nadie: compara casos, y el defecto está en esa comparación.')],
   'C-836 de 2001 (identidad de hechos relevantes); teoría de la argumentación', lib='C836', d=3, b=4, f='mejor', r='Semejanza irrelevante para la regla: falsa analogía.'),

 MQ('M31q25', 'El Juzgado Administrativo de Valledupar negó, en primera instancia, una reparación directa con una sentencia de una página que transcribe la demanda y la contestación y concluye «no se probó el daño», sin mencionar el dictamen pericial y los cuatro testimonios practicados. Al día siguiente de la notificación, la demandante dice al procurador judicial que presentará tutela por «decisión sin motivación».',
   'Con base en los artículos 187 y 243 del CPACA y la sentencia C-590 de 2005, la actuación más adecuada que el procurador judicial puede adoptar es',
   ('apelar la sentencia por falta de análisis probatorio, porque la tutela sería improcedente mientras exista ese recurso', 'Correcto. El vicio es real (art. 187), pero el medio idóneo es la apelación (art. 243); la tutela exige agotar los recursos.'),
   [('apoyar la tutela por decisión sin motivación, porque es una causal específica que permite acudir de inmediato al juez constitucional', 'Salta el requisito general de subsidiariedad: la apelación está disponible.'),
    ('pedir la nulidad procesal de la sentencia ante el mismo juzgado, porque la falta de motivación es una causal de nulidad del proceso', 'La falta de análisis probatorio se corrige con el recurso, no con un incidente de nulidad.'),
    ('interponer el recurso extraordinario de revisión, porque es el medio previsto para corregir los errores de valoración de las pruebas', 'La revisión procede contra sentencias ejecutoriadas por causales taxativas, no para revalorar pruebas.')],
   'CPACA, arts. 187 y 243; C-590 de 2005', lib='L1437P2', d=3, b=4, f='quesigue', r='Sentencia sin análisis probatorio: apelar, no tutelar.'),

 MQ('M31q26', 'El alcalde de Ibagué prohibió durante un año el parrillero en motocicleta en toda la ciudad para reducir el hurto en un sector del centro. Las cifras oficiales del expediente muestran que el hurto en ese sector bajó un 2 %, que la medida impide la movilidad de unas 40.000 personas que trabajan con su motocicleta y que no existía otra medida igual de eficaz. En la nulidad, el procurador judicial aplica el juicio de proporcionalidad.',
   'Con los datos del expediente y los pasos del juicio de proporcionalidad, el concepto del procurador judicial debe concluir que la medida',
   ('no supera la proporcionalidad estricta, porque el sacrificio impuesto es muy superior al beneficio que se obtuvo', 'Correcto. Es adecuada (el hurto bajó) y necesaria (no hay alternativa igual de eficaz), pero el costo supera con creces el beneficio.'),
   [('no supera la adecuación, porque una reducción del hurto del 2 % demuestra que la medida no tiene relación con el fin', 'El medio sí contribuye al fin, aunque poco: la adecuación se cumple.'),
    ('no supera la necesidad, porque toda medida que afecta a miles de personas tiene necesariamente una alternativa menos lesiva', 'El expediente dice que no existía otra medida igual de eficaz.'),
    ('supera el juicio, porque es adecuada y necesaria, y con esos dos pasos se agota el examen de proporcionalidad de una medida', 'Omite el tercer paso, la proporcionalidad en sentido estricto.')],
   'C-345 de 2019 (pasos del juicio)', lib='C345', d=3, b=5, f='cuando', r='Adecuada y necesaria, pero el sacrificio supera el beneficio: falla la estricta.'),

 MQ('M31q27', 'En una audiencia de conciliación extrajudicial ante la Procuraduría Judicial para asuntos administrativos de Florencia, el convocante pide que la entidad pague con base en «la sentencia de unificación» que adjunta: una sentencia ordinaria de una subsección del Consejo de Estado, que resolvió un recurso de apelación sin invocar importancia jurídica, trascendencia ni necesidad de unificar, y que no decidió un recurso extraordinario ni una revisión eventual.',
   'Conforme a los artículos 10, 102 y 270 del CPACA, el procurador judicial debe advertir en la audiencia que esa providencia',
   ('no es una sentencia de unificación, aunque provenga del Consejo de Estado, y no permite pedir la extensión de sus efectos', 'Correcto. Para el art. 270 solo son de unificación las que allí se enumeran; una apelación ordinaria no lo es.'),
   [('es una sentencia de unificación, porque toda decisión del Consejo de Estado como tribunal supremo unifica la jurisprudencia', 'Confunde el órgano de cierre con la categoría legal de sentencia de unificación.'),
    ('es una sentencia de unificación, porque la subsección reiteró en ella una tesis que ya había expuesto en otras dos providencias', 'La reiteración no convierte un fallo ordinario en sentencia de unificación.'),
    ('es una sentencia de unificación, porque está publicada en la relatoría del Consejo de Estado y su texto es de acceso público', 'La publicación no es criterio legal de unificación.')],
   'CPACA, arts. 10, 102 y 270', lib='CPACAU', d=3, b=4, f='quien', r='Fallo ordinario de subsección: no es sentencia de unificación.', v=False),

 MQ('M31q28', 'La Alcaldía de Sincelejo debe resolver una solicitud y encuentra dos interpretaciones de una misma norma constitucional: la de una sentencia de unificación del Consejo de Estado y otra, posterior e incompatible, contenida en la ratio de una sentencia de la Corte Constitucional. En una audiencia de conciliación extrajudicial, el jefe jurídico consulta al procurador judicial y anuncia que seguirá la del Consejo de Estado «por ser el juez especializado de la administración».',
   'Según las sentencias C-634 de 2011 y C-816 de 2011, la orientación del procurador judicial debe ser que la alcaldía',
   ('siga la interpretación de la Corte Constitucional, porque sus decisiones sobre normas constitucionales se tienen en cuenta de modo preferente', 'Correcto. C-634 (art. 10) y C-816 (art. 102): preferencia de la jurisprudencia constitucional al interpretar la Constitución.'),
   [('siga la interpretación del Consejo de Estado, porque es el órgano de cierre de la jurisdicción que juzga los actos de la administración', 'Ignora la preferencia fijada por la Corte para la interpretación de normas constitucionales.'),
    ('elija libremente entre ambas, porque cuando dos altas cortes discrepan la autoridad administrativa recupera su autonomía interpretativa', 'La administración no tiene autonomía para apartarse del precedente (C-539 de 2011).'),
    ('siga la interpretación más reciente, porque la ley posterior prevalece sobre la anterior y esa regla se aplica también a la jurisprudencia', 'Aplica a la jurisprudencia una regla de leyes; aquí el criterio es la preferencia constitucional, no la fecha.')],
   'C-634 de 2011; C-816 de 2011; CPACA, arts. 10 y 102', lib='C634', d=3, b=5, f='quien', r='Interpretación de normas constitucionales: prefiere la Corte Constitucional.'),
]

FICHAS = [
 C('¿Qué es un buen problema jurídico?', 'Una pregunta concreta que une los hechos relevantes, la regla aplicable y la defensa que el juez debe resolver; primero los de procedibilidad (caducidad, competencia), después el fondo.', 'CPACA, art. 187; técnica del concepto'),
 C('¿Cuándo puede acudirse al espíritu de la ley?', 'Solo para interpretar una expresión oscura; si el sentido es claro, no se desatiende su tenor literal.', 'Código Civil, art. 27'),
 C('¿Qué pasa si la norma define una palabra?', 'Para esa materia se le da su significado legal; si no, el sentido natural y obvio; las palabras técnicas, el de su ciencia.', 'Código Civil, arts. 28 y 29'),
 C('¿Lo favorable amplía la interpretación?', 'No: lo favorable u odioso no se toma en cuenta para ampliar o restringir; rige el genuino sentido.', 'Código Civil, art. 31'),
 C('¿Cuándo queda insubsistente una ley?', 'Por declaración expresa, por incompatibilidad con disposiciones especiales posteriores o por ley nueva que regule íntegramente la materia.', 'Ley 153 de 1887, art. 3'),
 C('¿Cómo se llena un vacío del CGP?', 'Con las normas de casos análogos; a falta de ellas, con los principios constitucionales y generales del derecho procesal.', 'CGP, art. 12'),
 C('¿Qué obliga de una sentencia?', 'El decisum y la ratio decidendi; los obiter dicta son criterios auxiliares.', 'C-836 de 2001; C-539 de 2011'),
 C('¿Cuándo puede un juez apartarse del precedente?', 'Mencionándolo y dando razones válidas: cambio legislativo, cambio social que afecte el principio, error o diferencias relevantes de hechos.', 'C-836 de 2001; CGP, art. 7'),
 C('¿Puede la administración apartarse del precedente?', 'No tiene autonomía funcional para hacerlo: su acatamiento es estricto; ante interpretación de normas constitucionales, prefiere la Corte Constitucional.', 'C-539 y C-634 de 2011'),
 C('¿Por qué puede negarse hoy la extensión de jurisprudencia?', 'Solo porque se requiere periodo probatorio o porque la situación del solicitante es distinta; negada o en silencio, Consejo de Estado dentro de 30 días.', 'CPACA, art. 102 (mod. Ley 2080) y art. 269'),
 C('¿Qué prohíbe el artículo 243 superior?', 'Reproducir el contenido material de lo declarado inexequible por razones de fondo, mientras subsistan las normas de la Carta que sirvieron de parámetro.', 'CP, art. 243'),
 C('¿Qué efectos tiene la excepción de inconstitucionalidad?', 'Inaplicación de la norma en el caso concreto; no la retira del ordenamiento.', 'CP, art. 4'),
 C('¿Qué pide cada intensidad del test de igualdad?', 'Leve: fin y medio no prohibidos, medio adecuado. Intermedio: fin importante, medio conducente, no evidentemente desproporcionado. Estricto: fin imperioso, medio necesario, no desproporcionado.', 'C-345 de 2019'),
 C('¿Qué se revisa primero en tutela contra providencias?', 'Los requisitos generales (relevancia, subsidiariedad, inmediatez, entre otros); solo después las causales específicas, como el desconocimiento del precedente.', 'C-590 de 2005'),
]

PACK = MOD('M31', '31', 'Interpretación y argumentación jurídica: problema jurídico, precedente y ponderación',
  'Problema jurídico, reglas de interpretación, precedente judicial y administrativo, extensión de jurisprudencia, cosa juzgada constitucional, test de igualdad y tutela contra providencias',
  '#EDE3F5', 'oficial', [2, 3, 12],
  'Funciones 2, 3 y 12: identificar el problema jurídico, aplicar normas y jurisprudencia y argumentar conceptos e intervenciones del Ministerio Público', 4,
  LECC, MAPA, QS, FICHAS)

EX = {
'M31q01': '''**La regla.** La sentencia debe ser motivada: resume la demanda y la contestación y analiza las pruebas y los fundamentos legales (CPACA, art. 187). El concepto del Ministerio Público sirve al juez si responde la misma pregunta que este debe resolver.

**Interpretación.** Un problema jurídico bien formulado es una pregunta concreta que reúne tres elementos: los **hechos relevantes**, la **regla** que los califica (aquí, la imputación del daño al Estado) y la **defensa** que el juez debe despachar (culpa exclusiva de la víctima como causal que rompe el nexo).

**En este caso.** La pregunta útil es si el departamento responde por la muerte del alumno durante una clase oficial sin salvavidas o si la conducta del joven, que entró a la zona profunda pese a la orden del docente, rompe el nexo causal. Esa pregunta ordena el análisis probatorio y permite una respuesta sí o no.

**Las trampas.** La pregunta del sustanciador es tan general que no decide nada. Preguntar por el monto de los perjuicios es una **petición de principio**: da por probada la responsabilidad. Preguntar por la sanción disciplinaria del docente cambia de proceso y de juez.''',
'M31q02': '''**La regla.** La nulidad y restablecimiento caduca a los **cuatro meses** contados desde el día siguiente a la notificación del acto (CPACA, art. 164, num. 2, lit. d). Los plazos de meses se computan según el calendario (Ley 4 de 1913, art. 62). La solicitud de conciliación **suspende** la caducidad, una sola vez (Ley 2220, art. 56), pero no es conciliable el asunto en que la acción ya caducó (art. 90, num. 3).

**Paso a paso.**
1. Notificación: martes 3 de noviembre de 2026. El término empieza el 4 de noviembre de 2026.
2. Cuatro meses de calendario: vencen el jueves 4 de marzo de 2027, día hábil.
3. Solicitud de conciliación: lunes 12 de abril de 2027, con el término ya vencido: no hay nada que suspender.
4. Demanda: 2 de julio de 2027, caducada.

**Interpretación.** La suspensión supone un término vivo; no revive uno extinguido. Por eso, antes del fondo, el concepto debe resolver la procedibilidad: si la demanda caducó, no hay que estudiar la legalidad del acto.

**En este caso.** El primer problema jurídico es la caducidad, y la respuesta es que operó el 4 de marzo de 2027.

**Las trampas.** Creer que la conciliación tardía suspende; contar los meses en días hábiles; pensar que la caducidad depende de que la proponga la entidad, cuando es causal de rechazo de la demanda (art. 169) y se examina de oficio.''',
'M31q03': '''**La regla.** La tutela contra providencias judiciales exige primero los **requisitos generales** de la C-590 de 2005, entre ellos el agotamiento de los medios ordinarios y extraordinarios de defensa, salvo que se pida para evitar un perjuicio irremediable (lit. b). El art. 6 del Decreto 2591 de 1991 la declara improcedente cuando existen otros recursos judiciales.

**Interpretación.** La tutela no es una instancia adicional ni una forma de recuperar el recurso que se dejó vencer. Si un requisito general falla, el juez constitucional no entra a examinar las causales específicas, aunque el defecto sea evidente.

**En este caso.** La docente tenía la apelación y no la usó; tampoco probó un perjuicio irremediable. La tutela es improcedente por subsidiariedad, aunque la sentencia haya ignorado la unificación.

**Las trampas.** Saltar a la causal específica (desconocimiento del precedente) sin pasar por la puerta de los requisitos generales; elegir la conclusión correcta por la razón equivocada (tres meses suele ser un plazo razonable de inmediatez); invocar un mínimo vital sin prueba para la tutela transitoria.''',
'M31q04': '''**La regla.** Superados los requisitos generales de la C-590 de 2005, procede la tutela si se configura una causal específica, entre ellas el **desconocimiento del precedente**. Según la C-836 de 2001, la ratio de las altas cortes vincula, y el juez que se aparta debe hacerlo de modo expreso y con razones suficientes.

**Interpretación.** Hay desconocimiento del precedente cuando el juez ignora una regla que gobernaba el caso, por identidad de hechos relevantes, o cuando se aparta sin dar razones válidas. La invocación del art. 230 superior no lo releva de esa carga.

**En este caso.** El fallo es de única instancia (no había recurso), la tutela se presentó a las seis semanas (inmediatez), el precedente se invocó en el proceso y el juez lo ignoró. La tutela es procedente.

**Las trampas.** Leer el art. 230 como si la jurisprudencia fuera un simple consejo; exigir una apelación que no existe en única instancia; confundir el defecto: el orgánico es falta de competencia para conocer el asunto, no desconocimiento del precedente.''',
'M31q05': '''**La regla.** El juez puede apartarse del precedente o, más exactamente, no aplicarlo, si cumple dos cargas: **transparencia** (lo identifica) y **suficiencia** (da una razón válida). Entre las razones válidas está la existencia de **diferencias jurídicamente relevantes** entre los casos (C-836 de 2001).

**Interpretación.** Distinguir no es desobedecer: el precedente obliga a resolver igual los casos iguales en lo relevante. Si el hecho que fue decisivo para la regla no está presente, la regla no gobierna el caso.

**En este caso.** El juez citó la sentencia de unificación, resumió su ratio y explicó que la especial protección del deudor era decisiva en ella y falta aquí. No hay desconocimiento del precedente: la tutela debe negarse.

**Las trampas.** Creer que un juez inferior nunca puede dejar de aplicar una unificación; acertar la conclusión con la tesis de que el juez no debe tener en cuenta la jurisprudencia; inventar que solo la corte que dictó el precedente puede distinguirlo.''',
'M31q06': '''**La regla.** De una sentencia obliga la **ratio decidendi**, la razón necesaria para decidir, junto con el decisum; los **obiter dicta**, dichos de paso, son criterios auxiliares (C-836 de 2001; C-539 de 2011). El art. 10 del CPACA ordena tener en cuenta las sentencias de unificación, es decir, sus reglas de decisión.

**Interpretación.** Para saber si un pasaje es ratio se pregunta: si se suprime, ¿cambia la decisión del caso? Si no cambia, es obiter. Las propias palabras «a manera de ilustración» y «aunque no es necesario para resolver» delatan un dicho de paso.

**En este caso.** El párrafo trata un tema distinto del que la sentencia decidió y se presenta como ilustración. El concepto debe calificarlo como obiter: puede citarse como apoyo, pero no obliga al tribunal.

**Las trampas.** Tratar todo el texto de una unificación como vinculante; irse al extremo contrario y negar toda fuerza a las sentencias del Consejo de Estado; inventar que el obiter de una unificación sí obliga.''',
'M31q07': '''**La regla.** El art. 102 del CPACA, modificado por el art. 17 de la Ley 2080 de 2021, obliga a extender los efectos de una sentencia de unificación a quien acredite los mismos supuestos fácticos y jurídicos. La autoridad solo puede negarla exponiendo que se requiere un **periodo probatorio** o que la **situación del solicitante es distinta**. Si niega o guarda silencio, el interesado acude al Consejo de Estado dentro de los **30 días** siguientes (art. 269).

**Interpretación.** El texto original permitía negar por desacuerdo razonado con la interpretación de la sentencia, previo concepto de la Agencia Nacional de Defensa Jurídica del Estado. La Ley 2080 suprimió esa causal. Además, la administración no tiene autonomía para apartarse del precedente (C-539 y C-634 de 2011).

**En este caso.** La Gobernación admitió la identidad de supuestos y negó por desacuerdo: la causal no existe. El pensionado debe acudir al Consejo de Estado dentro del plazo.

**Las trampas.** Aplicar la causal derogada; creer que el defecto es solo la falta del concepto de la Agencia; exigir una apelación administrativa que el mecanismo no prevé.''',
'M31q08': '''**La regla.** La autoridad decide la petición de extensión dentro de los **30 días** siguientes a su recepción (CPACA, art. 102, mod. Ley 2080). Si la niega o guarda silencio, el interesado puede acudir al Consejo de Estado dentro de los **30 días** siguientes (art. 269). Los plazos de días de la ley se entienden **hábiles** (Ley 4 de 1913, art. 62).

**Paso a paso.**
1. Radicación: lunes 5 de abril de 2027. El conteo empieza el martes 6 de abril.
2. Se descuentan sábados, domingos y el festivo del lunes 10 de mayo (el 1 de mayo cae en sábado): el día 30 hábil es el martes 18 de mayo de 2027.
3. Vencido ese día sin respuesta, hay silencio. El nuevo plazo empieza el miércoles 19 de mayo.
4. Se descuentan los fines de semana y los festivos del 31 de mayo y el 7 de junio: el día 30 hábil es el jueves 1 de julio de 2027.

**Interpretación.** El silencio de la autoridad habilita expresamente el acceso al Consejo de Estado; no hay que esperar una negativa expresa.

**En este caso.** La entidad debía decidir a más tardar el 18 de mayo, y la exfuncionaria puede acudir hasta el 1 de julio de 2027.

**Las trampas.** Contar días calendario en uno o en ambos plazos (5 de mayo, 4 de junio o 17 de junio); creer que se necesita negativa expresa.''',
'M31q09': '''**La regla.** La sentencia C-345 de 2019 sistematiza el juicio integrado de igualdad en tres intensidades. El **escrutinio estricto** se aplica, entre otros eventos, cuando la diferencia de trato se funda en un **criterio sospechoso** del art. 13 superior, como el sexo. Exige un fin constitucionalmente imperioso, un medio efectivamente conducente y necesario, y que la medida no sea desproporcionada.

**Interpretación.** La intensidad no la escoge la autoridad que expidió la medida: la determina el criterio de diferenciación y el derecho afectado. El margen de organización administrativa cede cuando se excluye a un grupo por un criterio sospechoso.

**En este caso.** El decreto excluye a las mujeres de los empleos de agente de tránsito, con una justificación estereotipada y sin estudio de funciones. El concepto debe aplicar el test estricto, y con esos datos difícilmente lo supera.

**Las trampas.** Aplicar el test leve por tratarse de organización interna; calificar como acción afirmativa una exclusión; sostener que la discrecionalidad del nominador escapa al control de igualdad.''',
'M31q10': '''**La regla.** Según la C-345 de 2019, el **test leve** es la regla general y se aplica, entre otras, en materias económicas y **tributarias**. Basta verificar que el fin y el medio no estén prohibidos y que el medio sea potencialmente adecuado; no se examina la proporcionalidad en sentido estricto.

**Interpretación.** El legislador y, dentro de sus competencias, los concejos, tienen un amplio margen de configuración en materia tributaria. La intensidad sube solo si aparece un criterio sospechoso, un grupo discriminado, una afectación grave a un derecho fundamental o indicios de arbitrariedad.

**En este caso.** El acuerdo diferencia tarifas por actividad económica y con base en la capacidad contributiva. No usa un criterio sospechoso ni afecta un derecho fundamental. El concepto debe aplicar el test leve.

**Las trampas.** Activar el test estricto solo porque se invoca la igualdad; llamar acción afirmativa a una diferencia tributaria; sostener que los tributos territoriales escapan al control de igualdad.''',
'M31q11': '''**La regla.** El juicio de proporcionalidad se recorre en orden: **fin legítimo**, **adecuación** (el medio contribuye al fin), **necesidad** (no hay otro medio igual de eficaz y menos lesivo) y **proporcionalidad en sentido estricto** (el beneficio compensa el sacrificio). Si un paso falla, no se sigue al siguiente.

**Interpretación.** La necesidad compara medios: no pregunta si la medida sirve, sino si existe una alternativa que logre lo mismo con menor costo para los derechos. La prueba de esa alternativa en el expediente es decisiva.

**En este caso.** El fin (recuperar el espacio público) es legítimo y la prohibición sirve para lograrlo. Pero un estudio no controvertido muestra que regular zonas y horarios lograría lo mismo con menor afectación. El primer paso que falla es la necesidad.

**Las trampas.** Negar la adecuación contra los hechos del caso; negar la legitimidad de un fin constitucional; saltar a la proporcionalidad estricta antes de resolver la necesidad.''',
'M31q12': '''**La regla.** La Constitución es norma de normas: en todo caso de incompatibilidad entre la Constitución y la ley u otra norma jurídica, se aplican las disposiciones constitucionales (CP, art. 4). La Corte Constitucional ejerce el control de constitucionalidad en los estrictos términos del art. 241, que no incluye los decretos departamentales.

**Interpretación.** La **excepción de inconstitucionalidad** permite al juez, en un caso concreto, dejar de aplicar la norma incompatible. Su efecto es solo entre las partes; la norma sigue vigente hasta que sea anulada por el medio de control correspondiente.

**En este caso.** El procurador puede pedir que el juez inaplique el artículo del decreto que contradice abiertamente la Constitución y que, sin él, examine la legalidad de la sanción.

**Las trampas.** Pedir una declaración de inexequibilidad que el juez no puede dictar; confundir la excepción con la nulidad, que exige demanda contra el decreto; aplicar ciegamente la presunción de legalidad cuando hay una incompatibilidad clara con la Constitución.''',
'M31q13': '''**La regla.** Los fallos de la Corte en ejercicio del control jurisdiccional hacen tránsito a cosa juzgada constitucional, y **ninguna autoridad** puede reproducir el contenido material del acto declarado inexequible **por razones de fondo**, mientras subsistan las normas de la Carta que sirvieron de parámetro (CP, art. 243).

**Interpretación.** La prohibición mira el **contenido**, no el tipo de acto ni la autoridad que lo expide. Un acuerdo que reproduce lo declarado inexequible por razones de fondo infringe una norma superior en que debía fundarse y es nulo (CPACA, art. 137).

**En este caso.** La Corte retiró por razones de fondo la tasa para motociclistas y la Constitución no cambió. El acuerdo de Villavicencio reproduce ese contenido. El concepto debe pedir la nulidad.

**Las trampas.** Creer que el art. 243 solo obliga al Congreso; sostener que la cosa juzgada no alcanza a las entidades territoriales; remitir el asunto a la Corte, cuando el juez administrativo es el competente para anular acuerdos.''',
'M31q14': '''**La regla.** La prohibición del art. 243 superior se refiere al contenido material de lo declarado inexequible **por razones de fondo**. Cuando la inexequibilidad se declara por un vicio de procedimiento en la formación de la ley, la Corte no se pronuncia sobre el contenido.

**Interpretación.** Sin juicio sobre el contenido no hay cosa juzgada material que impida reproducirlo. El acto que lo reproduce debe examinarse por sus propios vicios: competencia, trámite, conformidad con normas superiores.

**En este caso.** El único cargo de la demanda es la violación del art. 243, y la inexequibilidad fue por omitirse un debate en el Congreso. El cargo no prospera, sin perjuicio de que la ordenanza pudiera ser nula por otras razones que no se plantearon.

**Las trampas.** Omitir la condición «por razones de fondo»; trasladar el vicio de trámite de la ley a la ordenanza, que tiene su propio trámite; acertar la conclusión con la falsa idea de que las ordenanzas no se controlan en lo contencioso.''',
'M31q15': '''**La regla.** Cuando el sentido de la ley es claro, no se desatiende su tenor literal a pretexto de consultar su espíritu (Código Civil, art. 27). Lo favorable u odioso de una disposición no se toma en cuenta para ampliar o restringir su interpretación (art. 31). La equidad natural es criterio residual (art. 32).

**Interpretación.** Las reglas del Código Civil tienen un orden: primero el texto; el espíritu sirve para la expresión oscura; la equidad, solo si las reglas anteriores no se pueden aplicar.

**En este caso.** «Exclusivamente residencial» es una expresión clara que excluye los predios de uso mixto. La secretaría amplía el beneficio por el espíritu y por favorabilidad: ambas razones están vedadas. La interpretación es errada.

**Las trampas.** Invertir la relación entre texto y espíritu; sostener que los beneficios tributarios se interpretan siempre ampliamente; saltar directamente a la equidad.''',
'M31q16': '''**La regla.** Las palabras de la ley se entienden en su sentido natural y obvio según el uso general; pero si el legislador las ha definido expresamente para ciertas materias, se les da en estas su significado legal (Código Civil, art. 28). Las palabras técnicas se toman en el sentido de quienes profesan la ciencia o arte (art. 29).

**Interpretación.** La definición expresa desplaza al diccionario y al sentido técnico dentro de la materia para la que se dio. Es una regla de especialidad semántica.

**En este caso.** El decreto definió «hogar», para efectos del subsidio, como grupo que comparte vivienda y presupuesto de alimentación. Una persona que vive sola no encaja en esa definición. Prevalece el significado legal.

**Las trampas.** Acudir al diccionario cuando la norma definió la palabra; acudir al sentido técnico de otra disciplina; ampliar el beneficio por ser favorable, que el art. 31 prohíbe.''',
'M31q17': '''**La regla.** Una disposición legal se estima insubsistente por declaración expresa del legislador, por incompatibilidad con disposiciones especiales posteriores, o por existir una ley nueva que **regule íntegramente** la materia a que la anterior se refería (Ley 153 de 1887, art. 3). La ley posterior prevalece sobre la anterior (art. 2).

**Interpretación.** La derogatoria no necesita una cláusula expresa. Cuando el legislador regula de manera completa y sistemática una materia, se entiende que quiso reemplazar el régimen anterior en su totalidad, aun en lo que no contradice la nueva ley.

**En este caso.** La ley posterior reguló toda la materia sin reproducir el requisito. El requisito de la ley anterior es insubsistente y no puede exigirse.

**Las trampas.** Exigir derogatoria expresa; invocar la especialidad de la ley anterior frente a una regulación integral posterior; acertar la conclusión con la razón de la incompatibilidad, cuando lo que muestran los hechos es la regulación integral.''',
'M31q18': '''**La regla.** Cualquier vacío en las disposiciones del CGP se llena con las normas que regulen **casos análogos**; a falta de estas, el juez determina la forma de realizar los actos procesales con observancia de los **principios** constitucionales y generales del derecho procesal (CGP, art. 12). La costumbre no tiene fuerza contra la ley (Código Civil, art. 8).

**Interpretación.** El art. 12 fija un orden de fuentes para el vacío procesal, coherente con el art. 8 de la Ley 153 de 1887: primero la analogía y, en su defecto, los principios.

**En este caso.** Existe una regulación análoga en el mismo código. El procurador debe pedir que se aplique y que se descarte la práctica del despacho que se aparta de ella.

**Las trampas.** Dar valor de fuente a la costumbre del despacho; saltar la analogía e ir directamente a los principios; inventar una consulta a una autoridad administrativa de la Rama.''',
'M31q19': '''**La regla.** El art. 25 del Código Civil atribuía «sólo» al legislador la interpretación «con autoridad» de la ley oscura de manera general. La sentencia C-820 de 2006 declaró inexequibles esas dos expresiones.

**Interpretación.** Tras la C-820, el legislador conserva su facultad de interpretar la ley por vía general, pero no tiene el monopolio: la interpretación que la Corte Constitucional fija en el control abstracto también tiene alcance general y es vinculante.

**En este caso.** El argumento del apoderado se apoya en un texto que ya no existe. El concepto debe responder que la interpretación de la Corte en la sentencia de control abstracto obliga.

**Las trampas.** Repetir el texto original del art. 25; afirmar que las sentencias de control abstracto solo tienen efectos entre partes; acertar la conclusión con la falsa idea de que el artículo fue derogado completamente.''',
'M31q20': '''**La regla.** El art. 230 superior somete al juez al imperio de la ley y menciona la jurisprudencia como criterio auxiliar. La C-836 de 2001 reconoció fuerza normativa a la jurisprudencia de los órganos de cierre y precisó que su ratio vincula: el juez que se aparta debe exponer clara y razonadamente sus fundamentos. El art. 7 del CGP recoge esa carga.

**Interpretación.** El precedente vertical no es un mandato ciego, pero sí una carga argumentativa. Una fórmula genérica («la jurisprudencia no obliga») no cumple ni la transparencia ni la suficiencia.

**En este caso.** El juez conocía la línea uniforme de la Sala Laboral, aplicable por identidad de hechos, y la descartó con una frase. El recurso del procurador debe atacar ese incumplimiento de la carga.

**Las trampas.** Afirmar que el precedente no admite excepciones; aceptar que la jurisprudencia es solo auxiliar y apoyarse en la favorabilidad; inventar una consulta previa a la Corte Suprema.''',
'M31q21': '''**La regla.** Los jueces deben exponer clara y razonadamente los fundamentos jurídicos cuando cambien de criterio en relación con sus decisiones en casos análogos (CGP, art. 7, aplicable en lo contencioso por remisión del CPACA). La C-836 de 2001 reconoce el **precedente horizontal**, fundado en la igualdad y la seguridad jurídica.

**Interpretación.** El juez no está atado para siempre a su criterio: puede corregirlo. Lo que no puede es tratar distinto un caso igual sin decir por qué, porque eso rompe la igualdad de trato y la confianza legítima.

**En este caso.** Cinco casos iguales se fallaron de un modo y el sexto de otro, sin mención de los anteriores. El recurso debe sostener que el cambio de criterio inmotivado desconoce el art. 7 del CGP.

**Las trampas.** Creer que el juez nunca puede variar su criterio; negar fuerza al precedente horizontal; confundir independencia judicial con libertad para decidir casos iguales de forma distinta sin explicación.''',
'M31q22': '''**La regla.** Según la C-836 de 2001, el juez puede apartarse del precedente exponiendo sus razones, entre otras cuando hay un **cambio en el ordenamiento jurídico** que sirvió de base a la decisión, un cambio social, político o económico que afecte el principio que la sustentó, un error en la doctrina anterior o diferencias relevantes entre los casos.

**Interpretación.** Las razones válidas se refieren a los **fundamentos** del precedente, no a circunstancias ajenas a él. Si los fundamentos siguen intactos, la igualdad exige seguir la regla.

**En este caso.** La modificación posterior de la ley que sustentaba la regla, en el punto decisivo, es una razón válida, siempre que la sala la explique.

**Las trampas.** El cambio de integración de la sala no toca los fundamentos; la antigüedad, por sí sola, no hace caducar un precedente; el impacto fiscal para una parte no justifica tratar desigual a quien está en la misma situación.''',
'M31q23': '''**La regla.** El concepto del Ministerio Público debe apoyarse en razones referidas a los hechos, las pruebas y las normas, como toda decisión motivada (CPACA, art. 187). Las falacias son argumentos que parecen válidos pero no lo son.

**Interpretación.** El **argumento contra la persona** (ad hominem) descalifica una tesis por las características o antecedentes de quien la sostiene. La **petición de principio** presupone la conclusión; la **falsa analogía** traslada una regla entre casos que difieren en lo relevante; el **argumento de autoridad** se apoya solo en quién dijo algo.

**En este caso.** El párrafo rechaza la demanda por las sanciones disciplinarias anteriores del demandante, no por el contenido de sus pretensiones. Es un argumento contra la persona y debe suprimirse.

**Las trampas.** Confundirlo con una petición de principio (no hay circularidad), con una falsa analogía (no se comparan casos para aplicar una regla) o con un argumento de autoridad (no se invoca la opinión de un experto sobre la tesis).''',
'M31q24': '''**La regla.** El precedente se aplica a casos con los mismos **hechos jurídicamente relevantes**: los que determinaron la regla de decisión. Las diferencias relevantes autorizan a no aplicarlo (C-836 de 2001).

**Interpretación.** La **falsa analogía** consiste en trasladar una regla a partir de una semejanza que no es la que la hizo relevante. Para detectarla, se pregunta qué hecho fue determinante en el precedente y si está presente en el nuevo caso.

**En este caso.** La sentencia de unificación se fundó en la pertenencia del pensionado a un régimen distinto, con fuentes propias. El docente pertenece al régimen del magisterio. Ser «pensionado del sector público» es una semejanza irrelevante: el argumento es una falsa analogía.

**Las trampas.** Aceptar cualquier semejanza como suficiente; usar la favorabilidad para unir casos distintos; etiquetar el defecto como ad hominem, cuando el problema está en la comparación de casos.''',
'M31q25': '''**La regla.** La sentencia debe analizar las pruebas y los fundamentos (CPACA, art. 187). Las sentencias de primera instancia son apelables (art. 243), y el Ministerio Público puede interponer recursos. La tutela contra providencias exige agotar los medios ordinarios (C-590 de 2005, lit. b).

**Interpretación.** La falta de análisis probatorio es un vicio real que puede llegar a configurar una decisión sin motivación, pero mientras el proceso ofrezca la apelación, el remedio es ese recurso: el superior puede valorar las pruebas omitidas.

**En este caso.** La sentencia ignoró el dictamen y cuatro testimonios. El procurador debe apelar, sustentando la omisión probatoria; la tutela sería improcedente porque el recurso está disponible.

**Las trampas.** Acudir a la tutela saltándose la subsidiariedad; buscar una nulidad procesal que no corresponde a este vicio; invocar la revisión, que procede contra sentencias ejecutoriadas por causales taxativas.''',
'M31q26': '''**La regla.** La **proporcionalidad en sentido estricto**, último paso del juicio, compara el beneficio que la medida produce para el fin con el sacrificio que impone a los derechos. Si el sacrificio es claramente mayor, la medida es desproporcionada aunque sea adecuada y necesaria (C-345 de 2019).

**Interpretación.** Cada paso responde una pregunta distinta. La adecuación pregunta si el medio contribuye al fin, aunque sea poco; la necesidad, si hay otro igual de eficaz y menos lesivo; la estricta, si vale la pena.

**En este caso.** La medida es adecuada (el hurto bajó) y necesaria (no había alternativa igual de eficaz), pero una reducción del 2 % en un sector no compensa la afectación de la movilidad y el trabajo de unas 40.000 personas en toda la ciudad. Falla la proporcionalidad estricta.

**Las trampas.** Confundir un beneficio pequeño con falta de adecuación; afirmar la existencia de una alternativa que los datos descartan; detener el juicio en la necesidad y olvidar el tercer paso.''',
'M31q27': '''**La regla.** El art. 270 del CPACA enumera las sentencias de unificación: las que el Consejo de Estado profiere por importancia jurídica, trascendencia económica o social o necesidad de unificar o sentar jurisprudencia; las que deciden los recursos extraordinarios, y las del mecanismo eventual de revisión. Solo de esas sentencias se predica el deber del art. 10 y la extensión del art. 102.

**Interpretación.** «Unificación» es una categoría legal, no un elogio a la importancia del fallo. Una sentencia ordinaria de una subsección, al resolver una apelación, puede ser un precedente relevante del órgano de cierre, pero no es sentencia de unificación.

**En este caso.** La providencia que adjunta el convocante no se dictó por ninguna de las vías del art. 270. El procurador debe advertir que no es de unificación y que no habilita la extensión del art. 102.

**Las trampas.** Confundir la condición de órgano de cierre con la categoría de unificación; dar ese carácter a la reiteración de una tesis; creer que la publicación en la relatoría basta. Nota: el art. 270 se leyó en una versión anterior a la Ley 2080 de 2021, que lo reformó; conviene verificar la redacción vigente.''',
'M31q28': '''**La regla.** La C-634 de 2011 condicionó el art. 10 del CPACA: las autoridades tendrán en cuenta, junto con las sentencias de unificación del Consejo de Estado y **de manera preferente**, las decisiones de la Corte Constitucional que interpreten las normas constitucionales aplicables. La C-816 de 2011 hizo lo mismo con el art. 102.

**Interpretación.** La preferencia se funda en la supremacía de la Constitución (CP, art. 4) y en la función de la Corte como guardiana de su integridad (art. 241). La administración, además, no tiene autonomía funcional para apartarse del precedente (C-539 de 2011).

**En este caso.** La discrepancia versa sobre la interpretación de una norma constitucional. La alcaldía debe seguir la interpretación de la Corte Constitucional.

**Las trampas.** Preferir al Consejo de Estado por su especialidad, cuando el punto es constitucional; creer que la discrepancia libera a la administración; aplicar a la jurisprudencia la regla de la ley posterior de la Ley 153 de 1887.''',
}

ENSAYOS = [E('P31', 'g2', 'Del expediente al concepto: cómo razona el procurador judicial', ['M31'], 8, '''
Casi todo lo que hace un procurador judicial termina en un texto que pide algo a un juez o a una autoridad: un concepto, un alegato, un recurso, una intervención en conciliación. El examen evalúa si el aspirante sabe **razonar** ese texto: formular el problema, escoger la norma, leerla bien, usar el precedente y, cuando hay derechos en tensión, ponderar. Esta lectura recorre esos pasos con un mismo expediente imaginario.

## Primero, la pregunta correcta

Una docente demanda en nulidad y restablecimiento el acto que le negó incluir una prima en sus cesantías. Antes de opinar sobre el fondo, el procurador se hace las preguntas de **procedibilidad**: ¿la demanda está a tiempo?, ¿se agotó lo que había que agotar?, ¿el juez es competente? Si la resolución se le notificó el 3 de noviembre de 2026, los cuatro meses (CPACA, art. 164, num. 2, lit. d) se cuentan desde el día siguiente y por calendario (Ley 4 de 1913, art. 62). Una solicitud de conciliación presentada con el término vigente lo suspende una sola vez (Ley 2220, art. 56); presentada después, no lo revive, y el asunto ni siquiera es conciliable (art. 90, num. 3).

Superada esa puerta, el problema de fondo se escribe como una pregunta concreta: ¿tiene derecho la docente a que la prima se compute en sus cesantías, a la luz de la regla de la sentencia de unificación que invoca y de la defensa de la entidad? Una buena pregunta une **hechos relevantes, regla y defensa**. Las malas preguntas son demasiado generales («¿responde el Estado por sus actos?») o dan por resuelto lo que se discute (petición de principio).

## Leer la norma: el orden de las reglas

El Código Civil ofrece un método con orden propio:

1. Si el sentido es claro, **no se desatiende el texto** a pretexto de su espíritu (art. 27).
2. Las palabras se entienden en su sentido natural y obvio, salvo que la norma las haya **definido** para la materia (art. 28); las técnicas, en el sentido de su ciencia (art. 29).
3. El **contexto** ilustra cada parte (art. 30), y **lo favorable u odioso** no amplía ni restringe (art. 31).
4. Solo si nada de lo anterior sirve, se acude al espíritu general de la legislación y a la **equidad natural** (art. 32).

Cuando dos leyes chocan, la Ley 153 de 1887 da las reglas: prevalece la **posterior** (art. 2), y la anterior queda insubsistente por derogatoria expresa, por incompatibilidad con disposiciones especiales posteriores o porque la nueva **regula íntegramente** la materia (art. 3). Si no hay ley exactamente aplicable, se aplican las de casos semejantes (art. 8). En lo procesal, el art. 12 del CGP repite el orden: **analogía primero, principios después**. La costumbre nunca vale contra la ley (Código Civil, art. 8).

Y por encima de todo está la Constitución: si una norma es incompatible con ella, el juez la **inaplica** en el caso concreto (CP, art. 4). Esa excepción de inconstitucionalidad no retira la norma; retirarla exige el medio de control respectivo o, para las leyes, la decisión de la Corte Constitucional, cuyos fallos de fondo impiden a cualquier autoridad reproducir el contenido declarado inexequible (art. 243).

## Usar el precedente sin convertirlo en dogma

La docente invoca una sentencia de unificación. El procurador separa lo que obliga de lo que ilustra: obligan el **decisum** y la **ratio decidendi**; los dichos de paso son criterio auxiliar (C-836 de 2001; C-539 de 2011). Después compara **hechos relevantes**: el precedente gobierna si el hecho que fue decisivo para la regla está presente. Si no lo está, aplicarlo sería una **falsa analogía**.

Las cargas cambian según quién decide:

| Quién decide | Qué le exige el precedente | Fuente |
|---|---|---|
| Juez | Puede apartarse si lo menciona (transparencia) y da razones válidas (suficiencia) | C-836 de 2001; CGP, art. 7 |
| Mismo juez frente a sí mismo | Puede cambiar de criterio, explicando por qué | CGP, art. 7 |
| Autoridad administrativa | Acatamiento estricto; sin autonomía para apartarse | C-539 y C-634 de 2011; CPACA, art. 10 |
| Choque de interpretaciones constitucionales | Prefiere la de la Corte Constitucional | C-634 y C-816 de 2011 |

Son razones válidas para apartarse un cambio legislativo relevante, un cambio social que afecte el principio que sustentó la regla, un error de la doctrina anterior o diferencias relevantes entre los casos. No lo son el cambio de magistrados, la antigüedad del fallo ni el costo fiscal para una parte.

Para la administración existe además una vía rápida: la **extensión de la jurisprudencia** (CPACA, art. 102, modificado por la Ley 2080 de 2021). La entidad decide en 30 días y solo puede negar por necesidad de periodo probatorio o por situación distinta del solicitante; el desacuerdo con la sentencia dejó de ser causal. Negada o en silencio, el interesado acude al Consejo de Estado dentro de los 30 días siguientes. Solo sirven para este mecanismo las sentencias de unificación en sentido legal (art. 270), no cualquier fallo de una subsección.

## Ponderar cuando hay derechos en tensión

Si el problema es una diferencia de trato, el procurador elige primero la **intensidad** del test de igualdad (C-345 de 2019): leve en lo económico y tributario; intermedio ante derechos no fundamentales, indicios de arbitrariedad o acciones afirmativas; estricto ante criterios sospechosos, sujetos de especial protección o afectaciones graves de derechos fundamentales. Luego recorre los pasos en orden: fin, **adecuación**, **necesidad** y **proporcionalidad estricta**. El primer paso que falla decide el caso; no se salta al último ni se omite el tercero.

## Cuando el problema es la providencia misma

Si la docente perdió y quiere una tutela, el procurador revisa primero la **puerta**: los requisitos generales de la C-590 de 2005, en especial el agotamiento de los recursos y la inmediatez. Si no apeló, la tutela es improcedente aunque el juez haya ignorado la unificación. Solo si la puerta se abre examina el **defecto**: desconocimiento del precedente, decisión sin motivación u otro. Y si todavía hay recurso, como la apelación de una sentencia que no analizó las pruebas (CPACA, arts. 187 y 243), el procurador usa el recurso.

## Escribir sin falacias

El concepto se cae si descalifica al demandante en lugar de examinar su tesis (**ad hominem**), si da por probado lo que discute (**petición de principio**), si traslada una regla por una semejanza irrelevante (**falsa analogía**) o si se apoya solo en quién dijo algo (**autoridad**).

> Para recordarlo: **pregunta concreta, puerta antes que fondo, texto antes que espíritu, ratio antes que obiter, intensidad antes que pasos, y razones, nunca etiquetas.**
''')]
