# -*- coding: utf-8 -*-
"""Módulo M33 · Acción de tutela: procedencia, intervención y cumplimiento. Fuentes leídas el 15 dic. 2026:
https://cancilleria.gov.co/normograma/compilacion/docs/decreto_2591_1991.htm (arts. 5 a 10, 13, 15, 23, 25 a 27, 29, 31 a 36, 42 y 52, con notas de inexequibilidad);
https://cancilleria.gov.co/normograma/compilacion/docs/decreto_0306_1992.htm;
https://cancilleria.gov.co/normograma/compilacion/docs/decreto_0262_2000.htm (arts. 7 num. 12, 26 num. 10, 28 par. y 38);
https://cancilleria.gov.co/normograma/compilacion/docs/ley_0004_1913.htm (arts. 59 y 62);
https://www.corteconstitucional.gov.co/relatoria/2005/C-590-05.htm;
https://www.corteconstitucional.gov.co/relatoria/2004/T-025-04.htm (consideraciones; la parte resolutiva no se pudo leer);
https://www.corteconstitucional.gov.co/relatoria/autos/2004/A185-04.htm;
https://www.corteconstitucional.gov.co/relatoria/1999/SU961-99.htm;
https://www.corteconstitucional.gov.co/relatoria/1993/T-225-93.htm;
https://www.corteconstitucional.gov.co/relatoria/2019/SU522-19.htm;
https://www.corteconstitucional.gov.co/relatoria/2014/C-367-14.htm;
https://www.corteconstitucional.gov.co/relatoria/2018/SU034-18.htm;
https://www.corteconstitucional.gov.co/relatoria/2013/T-293-13.htm.
Casos y textos propios. Fechas calculadas con tools/festivos.py."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

CC = "Corte Constitucional · Relatoría"
LIB = [
 LB("D2591C", "Decreto 2591 de 1991 (reglamento de la acción de tutela)", "Procedencia, legitimación, trámite y cumplimiento de la tutela", "Cancillería · Normograma",
    "https://cancilleria.gov.co/normograma/compilacion/docs/decreto_2591_1991.htm",
    [("Art. 5", "La tutela procede contra toda acción u omisión de las autoridades públicas que viole o amenace un derecho fundamental, y contra particulares en los casos del capítulo III; no se requiere que la acción conste en un acto escrito."),
     ("Art. 6, inciso del num. 1", "La existencia de otros medios de defensa judicial se aprecia en concreto, en cuanto a su eficacia, atendiendo a las circunstancias en que se encuentra el solicitante. Num. 5: no procede contra actos de carácter general, impersonal y abstracto."),
     ("Art. 7 (alcance)", "Desde la presentación de la solicitud, cuando el juez lo considere expresamente necesario y urgente, suspende la aplicación del acto que amenaza o vulnera el derecho; en todo caso puede ordenar lo que considere procedente para proteger los derechos y no hacer ilusorio el fallo, y dictar medidas de conservación o seguridad, que puede revocar en cualquier momento."),
     ("Art. 8 (alcance)", "En la tutela transitoria el juez señala que su orden permanece vigente solo durante el término que tarde la autoridad competente en decidir de fondo; el afectado debe ejercer la acción en un máximo de cuatro meses desde el fallo, o cesan sus efectos. Puede ejercerse junto con la acción de nulidad, y el juez puede ordenar que no se aplique el acto particular mientras dure el proceso."),
     ("Art. 13", "La acción se dirige contra la autoridad o el representante del órgano que presuntamente violó el derecho; si actuó por orden de un superior, contra ambos. Quien tenga interés legítimo puede intervenir como coadyuvante."),
     ("Art. 23", "Si hubo una acción de la autoridad, el fallo restablece el pleno goce del derecho y vuelve las cosas al estado anterior cuando sea posible; si hubo omisión, ordena realizar el acto en un plazo perentorio; si hubo una conducta material o una amenaza, ordena su cesación y evitar toda nueva violación."),
     ("Art. 25", "Si no hay otro medio judicial y la violación es manifiesta y consecuencia de una acción arbitraria, el juez puede condenar en abstracto a la indemnización del daño emergente y a las costas; la liquidación corresponde a la jurisdicción competente."),
     ("Art. 26", "Si durante el trámite una resolución administrativa o judicial revoca, detiene o suspende la actuación impugnada, la solicitud se declara fundada solo para efectos de indemnización y costas. Si el solicitante desistió por una satisfacción extraprocesal que luego resulta incumplida o tardía, el expediente puede reabrirse en cualquier tiempo."),
     ("Art. 27 (alcance)", "Si la autoridad no cumple en 48 horas, el juez se dirige al superior para que lo haga cumplir y abra proceso disciplinario; pasadas otras 48 horas, ordena abrir proceso contra el superior y adopta directamente las medidas para el cumplimiento. Puede sancionar por desacato al responsable y al superior hasta que cumplan, y mantiene la competencia hasta que esté completamente restablecido el derecho o eliminadas las causas de la amenaza."),
     ("Art. 29 (contenido)", "El fallo se dicta dentro de los diez días siguientes a la solicitud; identifica al solicitante y al sujeto, determina el derecho tutelado, ordena la conducta y fija un plazo que no puede exceder de 48 horas; si la vulneración proviene de una norma incompatible con los derechos fundamentales, ordena inaplicarla. Parágrafo: el fallo no puede ser inhibitorio."),
     ("Art. 31 (alcance)", "Pueden impugnar dentro de los tres días siguientes a la notificación el Defensor del Pueblo, el solicitante y la autoridad pública o el representante del órgano; la impugnación no suspende el cumplimiento inmediato. Los fallos no impugnados se envían al día siguiente a la Corte Constitucional."),
     ("Art. 32", "El juez remite el expediente al superior dentro de los dos días siguientes; este falla dentro de los 20 días siguientes a su recibo y luego lo envía a la Corte Constitucional para su eventual revisión."),
     ("Art. 33", "Dos magistrados seleccionan, sin motivación expresa, los fallos que se revisan. Cualquier magistrado o el Defensor del Pueblo puede solicitar la revisión de un fallo excluido cuando aclare el alcance de un derecho o evite un perjuicio grave."),
     ("Art. 52 (trámite)", "El desacato se sanciona con arresto hasta de seis meses y multa hasta de 20 salarios mínimos mensuales; la impone el mismo juez mediante trámite incidental y se consulta al superior, que decide en tres días si la revoca. La expresión sobre el efecto devolutivo de la consulta fue declarada inexequible; el inciso primero fue declarado condicionalmente exequible (C-367 de 2014).")],
    vig="El normograma marca inexequibles el inciso 2 del num. 1 del art. 6, varios apartes del art. 42 y un aparte del inciso 2 del art. 52; el inciso 1 del art. 52 es condicionalmente exequible.", v=True),
 LB("D262J", "Decreto Ley 262 de 2000, funciones de tutela de la Procuraduría", "Interponer e intervenir en tutela; revisión ante la Corte", "Cancillería · Normograma",
    "https://cancilleria.gov.co/normograma/compilacion/docs/decreto_0262_2000.htm",
    [("Art. 7, num. 12", "Es función del Procurador General solicitar ante la Corte Constitucional la revisión de fallos de tutela cuando lo considere necesario en defensa del orden jurídico, el patrimonio público o los derechos y garantías fundamentales."),
     ("Art. 28, par.", "Los procuradores delegados pueden intervenir en el trámite especial de tutela ante cualquier autoridad judicial cuando sea necesario en defensa del orden jurídico, del patrimonio público o de los derechos y garantías fundamentales (CP, art. 277, num. 7)."),
     ("Art. 38", "Funciones preventivas y de control de gestión de los procuradores judiciales: (1) interponer las acciones populares, de tutela, de cumplimiento, de nulidad de actos administrativos y de nulidad absoluta de contratos estatales, y las demás conducentes para defender el orden jurídico, en especial los derechos fundamentales, sociales, económicos, culturales, colectivos o del ambiente o el patrimonio público; (2) intervenir en el trámite especial de tutela que adelanten las autoridades judiciales ante quienes actúan, cuando sea necesario en defensa del orden jurídico, del patrimonio público o de los derechos y garantías fundamentales, conforme al art. 277, num. 7, de la Constitución; (3) las demás que les asigne o delegue el Procurador General.")], v=True),
 LB("L4", "Ley 4 de 1913 (Código de Régimen Político y Municipal)", "Cómputo de plazos legales", "Cancillería · Normograma",
    "https://cancilleria.gov.co/normograma/compilacion/docs/ley_0004_1913.htm",
    [("Art. 59", "Los plazos de días, meses o años de que se haga mención legal terminan a la medianoche del último día; por año y por mes se entienden los del calendario común."),
     ("Art. 62", "En los plazos de días que se señalen en las leyes y actos oficiales se entienden suprimidos los feriados y de vacancia, salvo disposición en contrario; los de meses y años se computan según el calendario, y si el último día es feriado o de vacancia, el plazo se extiende hasta el primer día hábil.")], v=True),
 LB("C590", "Corte Constitucional, sentencia C-590 de 2005 (8 de junio)", "Tutela contra providencias judiciales: requisitos generales y causales específicas", CC,
    "https://www.corteconstitucional.gov.co/relatoria/2005/C-590-05.htm",
    [("Requisitos generales", "(a) evidente relevancia constitucional; (b) que se hayan agotado todos los medios de defensa judicial, salvo perjuicio irremediable; (c) inmediatez: plazo razonable; (d) si es una irregularidad procesal, que tenga efecto decisivo en la sentencia; (e) que el actor identifique de manera razonable los hechos y los derechos vulnerados; (f) que no se trate de sentencias de tutela."),
     ("Causales específicas", "Defecto orgánico (carencia absoluta de competencia), procedimental absoluto (actuar completamente al margen del procedimiento), fáctico (carece del apoyo probatorio), material o sustantivo (normas inexistentes o inconstitucionales), error inducido (engaño de terceros), decisión sin motivación, desconocimiento del precedente y violación directa de la Constitución."),
     ("Decisión", "Declaró inexequible la expresión «ni acción» del art. 185 de la Ley 906 de 2004, que excluía la tutela contra la sentencia de casación penal.")], v=True),
 LB("SU961", "Corte Constitucional, sentencia SU-961 de 1999 (1 de diciembre)", "Inmediatez de la tutela", CC,
    "https://www.corteconstitucional.gov.co/relatoria/1999/SU961-99.htm",
    [("Regla", "La tutela no tiene término de caducidad y el juez no puede rechazarla por el solo paso del tiempo, pero debe interponerse en un plazo razonable; el juez valora si hay un motivo válido para la inactividad, si esta vulnera derechos de terceros y el nexo con ese daño. En el caso se negó la tutela presentada casi tres años después de una elección, sin excusa y con afectación de quienes ocupaban los cargos.")], v=True),
 LB("T225", "Corte Constitucional, sentencia T-225 de 1993", "Elementos del perjuicio irremediable", CC,
    "https://www.corteconstitucional.gov.co/relatoria/1993/T-225-93.htm",
    [("Regla", "El perjuicio irremediable exige que concurran: inminencia (amenaza que está por suceder prontamente), urgencia de las medidas para conjurarlo, gravedad (no basta cualquier perjuicio: debe afectar intensamente un bien de gran importancia) e impostergabilidad de la protección.")], v=True),
 LB("SU522", "Corte Constitucional, sentencia SU-522 de 2019 (5 de noviembre)", "Carencia actual de objeto", CC,
    "https://www.corteconstitucional.gov.co/relatoria/2019/SU522-19.htm",
    [("Categorías", "Hecho superado: lo pedido se satisface por completo, por acción voluntaria del demandado, antes de la orden; daño consumado: se produjo la afectación que se quería evitar y la orden no puede restablecerla; situación sobreviniente: otra circunstancia hace inocua la orden (un tercero satisface, el actor asume la carga, pierde interés o la orden se vuelve imposible)."),
     ("Deberes del juez", "En el daño consumado ocurrido durante el trámite, el pronunciamiento de fondo es perentorio: el juez precisa si hubo vulneración y puede advertir para que no se repita, informar al afectado de las vías de reparación y compulsar copias. En el hecho superado y la situación sobreviniente no es perentorio, aunque la Corte puede pronunciarse para fines como llamar la atención o advertir sobre la repetición.")], v=True),
 LB("C367", "Corte Constitucional, sentencia C-367 de 2014 (11 de junio)", "Término para resolver el incidente de desacato", CC,
    "https://www.corteconstitucional.gov.co/relatoria/2014/C-367-14.htm",
    [("Decisión", "Declaró exequible el inciso 1 del art. 52 del Decreto 2591 de 1991, en el entendido de que el incidente de desacato debe resolverse en el término del art. 86 de la Constitución; en la motivación precisó que no deben transcurrir más de diez días desde su apertura.")], v=True),
 LB("SU034", "Corte Constitucional, sentencia SU-034 de 2018 (3 de mayo)", "Incidente de desacato y cumplimiento", CC,
    "https://www.corteconstitucional.gov.co/relatoria/2018/SU034-18.htm",
    [("Reglas", "El desacato busca el cumplimiento efectivo de la orden y no el castigo en sí; exige valorar la responsabilidad subjetiva (dolo o culpa, gestiones de cumplimiento) y factores objetivos como la imposibilidad o la complejidad de la orden; no se sanciona si la orden era imprecisa o si el obligado actuó de buena fe sin oportunidad real de cumplir. En la consulta el superior puede adoptar medidas complementarias dentro de la parte resolutiva, sin reabrir el fondo; la tutela contra la decisión de desacato exige que esté en firme, incluida la consulta.")], v=True),
 LB("T025", "Corte Constitucional, sentencia T-025 de 2004 y Auto 185 de 2004 (seguimiento)", "Estado de cosas inconstitucional y seguimiento de órdenes complejas", CC,
    "https://www.corteconstitucional.gov.co/relatoria/2004/T-025-04.htm",
    [("Factores (T-025)", "Vulneración masiva y generalizada de varios derechos; omisión prolongada de las autoridades; prácticas inconstitucionales, como exigir la tutela para acceder a la protección; no expedición de medidas legislativas, administrativas o presupuestales; un problema social que exige la intervención de varias entidades y un esfuerzo presupuestal adicional; congestión judicial si todos los afectados acudieran a la tutela. La Corte declaró el estado de cosas inconstitucional sobre la población desplazada."),
     ("Auto 185 de 2004 (10 de diciembre)", "Auto de seguimiento: la Corte conserva la competencia para verificar el cumplimiento (Decreto 2591, art. 27) y pidió a la Procuraduría y a la Defensoría analizar la información del Gobierno y conceptuar si el cumplimiento era bajo, medio o alto, como elemento de juicio para que la Sala decidiera.")],
    nota="No se pudo leer la parte resolutiva de la T-025 en la página de la Corte (texto truncado); la declaración del estado de cosas se toma de las consideraciones.", v=True),
 LB("T293", "Corte Constitucional, sentencia T-293 de 2013 (21 de mayo)", "Legitimación de la Procuraduría para interponer tutela", CC,
    "https://www.corteconstitucional.gov.co/relatoria/2013/T-293-13.htm",
    [("Regla", "La Procuraduría y sus agentes están legitimados para interponer tutelas cuando sea necesario para el cumplimiento de sus funciones constitucionales (CP, art. 277), aunque el art. 10 del Decreto 2591 no los mencione; no pueden hacerlo para defender derechos de una entidad que tiene apoderado propio y no está en incapacidad de actuar.")], v=True),
]

PACK = MOD('M33', '33', 'Acción de tutela: procedencia, intervención y cumplimiento',
  'Legitimación, subsidiariedad, inmediatez, perjuicio irremediable, medidas provisionales, fallo, carencia actual de objeto, impugnación, revisión, tutela contra providencias, desacato, estado de cosas inconstitucional y el papel del agente del Ministerio Público',
  '#FBE3E3', 'oficial', [4, 6, 8],
  'Función 4 (intervenir en tutela), función 6 (acciones constitucionales) y función 8 (seguimiento al cumplimiento de sentencias)', 4,
  [L('M33l1', 'Procedencia: legitimación, subsidiariedad, inmediatez y perjuicio irremediable', '''
La tutela (CP, art. 86) protege **derechos fundamentales** frente a la acción u omisión de autoridades y, en los casos de la ley, de particulares (Decreto 2591, art. 5). Antes del fondo, el agente del Ministerio Público revisa cuatro filtros.

| Filtro | Regla | Fuente |
|---|---|---|
| **Legitimación** | El afectado, por sí o por representante (poderes presumidos auténticos); **agencia oficiosa** si el titular no puede promover su defensa y así se **manifiesta en la solicitud**; también el Defensor del Pueblo y los personeros | D. 2591, art. 10 |
| **Subsidiariedad** | No procede si hay otro medio judicial, salvo como **transitoria** ante perjuicio irremediable; el otro medio se aprecia **en concreto, en cuanto a su eficacia**, según las circunstancias del solicitante | CP, art. 86; D. 2591, art. 6, num. 1 |
| **Inmediatez** | No hay caducidad, pero sí **plazo razonable**: motivo válido de la demora, afectación de terceros, nexo | SU-961 de 1999 |
| **Objeto** | Improcedente: habeas corpus, derechos colectivos (salvo perjuicio irremediable del titular), daño consumado (salvo que la violación continúe), actos generales, impersonales y abstractos | D. 2591, art. 6 |

**Perjuicio irremediable (T-225 de 1993):** inminente, urgente, grave e impostergable; deben concurrir los cuatro. Una pérdida económica eventual no lo es.

**Tutela transitoria (art. 8):** la orden rige mientras el juez competente decide de fondo; el afectado debe ejercer la acción ordinaria **en un máximo de cuatro meses desde el fallo** o cesan sus efectos. Puede ejercerse junto con la nulidad, y el juez puede ordenar inaplicar el acto particular mientras dure el proceso. Los plazos de meses se cuentan por el calendario; si el último día es inhábil, se corre al siguiente hábil (Ley 4 de 1913, arts. 59 y 62).

**La Procuraduría como accionante:** el procurador judicial puede **interponer** tutelas (Decreto Ley 262 de 2000, art. 38, num. 1). La Corte lo admitió cuando es necesario para sus funciones constitucionales, pero no para sustituir a una entidad que tiene apoderado y puede defenderse (T-293 de 2013).

> Para recordarlo: **¿quién?, ¿hay otro medio eficaz en concreto?, ¿a tiempo?, ¿es fundamental e individual?**
''', rec='Legitimación (art. 10), subsidiariedad apreciada en concreto (art. 6), inmediatez sin caducidad (SU-961/99), perjuicio irremediable con cuatro elementos (T-225/93), transitoria con cuatro meses (art. 8).', trampa='Tratar la inmediatez como caducidad de cuatro meses, o declarar improcedente la tutela por la sola existencia de un proceso ordinario sin mirar su eficacia en concreto.', fuentes=['CPDER', 'D2591C', 'SU961', 'T225', 'T293', 'D262J', 'L4']),
   L('M33l2', 'Trámite: medidas provisionales, fallo, carencia actual de objeto, impugnación y revisión', '''
**Medidas provisionales (art. 7).** Desde la presentación de la solicitud, si el juez lo considera **expresamente necesario y urgente**, suspende el acto que amenaza el derecho; **en todo caso** puede ordenar lo que considere procedente para que el fallo no sea ilusorio (no solo suspender: también ordenar conductas). El agente puede pedirlas cuando la espera de diez días haría inútil el amparo.

**El fallo (arts. 23 y 29).** Se dicta dentro de **diez días** desde la solicitud (CP, art. 86). Identifica a las partes, el derecho tutelado y **la orden concreta**, con un plazo que **no excede de 48 horas**; si la vulneración viene de una norma incompatible, ordena inaplicarla. **No puede ser inhibitorio.** Ante una omisión, ordena realizar el acto en un plazo perentorio.

**Carencia actual de objeto (SU-522 de 2019; art. 26):**

| Figura | Qué pasó | Qué hace el juez |
|---|---|---|
| Hecho superado | El demandado satisfizo **por completo** lo pedido | Lo declara; verificar que la satisfacción sea completa |
| Daño consumado | Ocurrió el daño que se quería evitar | **Pronunciamiento de fondo perentorio**: si hubo vulneración, advertencias, compulsa de copias, información sobre reparación |
| Situación sobreviniente | Otra causa vuelve inocua la orden | Lo declara |

Si el solicitante **desistió** por una satisfacción extraprocesal que luego se incumple, el expediente **puede reabrirse en cualquier tiempo** (art. 26).

**Impugnación (arts. 31 y 32).** Dentro de los **tres días** siguientes a la notificación (días hábiles: Ley 4 de 1913, art. 62). **No suspende el cumplimiento.** El superior falla en 20 días. El texto del art. 31 menciona al Defensor del Pueblo, al solicitante y a la autoridad.

**Revisión (art. 33).** Dos magistrados seleccionan sin motivación. Un magistrado o el **Defensor del Pueblo** pueden pedir la revisión de un fallo excluido; en la Procuraduría, esa solicitud es función del **Procurador General** (Decreto Ley 262, art. 7, num. 12). El procurador judicial le remite un informe sustentado; no insiste directamente.

> Para recordarlo: **medida desde el día uno; fallo en diez días con orden de 48 horas; impugnar en tres días no frena el cumplimiento.**
''', rec='Medidas provisionales desde la solicitud; fallo en diez días, orden concreta en 48 horas, nunca inhibitorio; hecho superado solo si es completo; daño consumado obliga a fallar de fondo; impugnación sin efecto suspensivo.', trampa='Declarar hecho superado ante una satisfacción parcial, o creer que la impugnación suspende la orden de tutela.', fuentes=['D2591C', 'SU522', 'L4', 'D262J']),
   L('M33l3', 'Tutela contra providencias judiciales (C-590 de 2005)', '''
La tutela contra decisiones judiciales es **excepcional**: el juez de tutela no es una instancia más. La sentencia C-590 de 2005 ordenó el examen en dos pasos.

**Paso 1. Requisitos generales (todos deben cumplirse):**

| Letra | Requisito |
|---|---|
| a | **Relevancia constitucional** evidente (no una discusión legal o económica) |
| b | **Agotamiento** de todos los medios de defensa judicial, salvo perjuicio irremediable |
| c | **Inmediatez**: plazo razonable |
| d | Si es una irregularidad procesal, que tenga **efecto decisivo** en la sentencia |
| e | Que el actor **identifique** razonablemente los hechos y los derechos vulnerados |
| f | Que **no se trate de sentencias de tutela** |

**Paso 2. Al menos una causal específica:**

| Defecto | Pista en el caso |
|---|---|
| Orgánico | El funcionario carecía **absolutamente** de competencia |
| Procedimental absoluto | Actuó **completamente al margen** del procedimiento |
| Fáctico | La decisión **carece del apoyo probatorio**: omitió o valoró arbitrariamente una prueba determinante |
| Material o sustantivo | Decidió con normas **inexistentes o inconstitucionales** (p. ej., declaradas inexequibles) |
| Error inducido | El juez fue **engañado** por terceros |
| Sin motivación | No da cuenta de los fundamentos |
| Desconocimiento del precedente | Se aparta sin justificación de la jurisprudencia constitucional |
| Violación directa de la Constitución | Desconoce un mandato constitucional aplicable |

**Cómo lo usa el procurador judicial.** En su concepto separa primero los requisitos generales; si falta uno (por ejemplo, no se apeló sin justificación), la tutela es improcedente **aunque** el defecto parezca evidente. Luego encuadra el defecto con precisión: omitir una prueba decisiva es defecto **fáctico**, no orgánico ni procedimental; aplicar una norma inexequible es defecto **sustantivo**. Contra fallos de tutela el control es la **eventual revisión** de la Corte, no otra tutela.

> Para recordarlo: **primero las seis puertas generales; luego un defecto bien nombrado.**
''', rec='Requisitos generales: relevancia, agotamiento, inmediatez, irregularidad decisiva, identificación, no tutela contra tutela. Causales: orgánico, procedimental, fáctico, sustantivo, error inducido, sin motivación, precedente, violación directa.', trampa='Pasar directo al defecto sin revisar el agotamiento de recursos, o llamar «orgánico» o «procedimental» a lo que es un defecto fáctico.', fuentes=['C590', 'D2591C']),
   L('M33l4', 'Cumplimiento, desacato, estado de cosas inconstitucional y el agente del Ministerio Público', '''
**Cumplimiento (art. 27).** La autoridad cumple **sin demora**. Si no lo hace en **48 horas**, el juez se dirige al **superior** para que haga cumplir y abra proceso disciplinario; pasadas otras 48 horas, ordena abrir proceso contra el superior y adopta **directamente** las medidas. El juez **mantiene la competencia** hasta que el derecho esté completamente restablecido.

**Desacato (art. 52).** Arresto hasta de seis meses y multa hasta de 20 salarios mínimos mensuales. Lo impone el mismo juez por **trámite incidental**, y la sanción se **consulta** al superior, que decide en **tres días**. Debe resolverse en el término del art. 86 (**C-367 de 2014**: no más de diez días desde la apertura).

**SU-034 de 2018:** el desacato busca **el cumplimiento**, no el castigo; exige **responsabilidad subjetiva** (dolo o culpa, gestiones realizadas) y valorar factores objetivos (imposibilidad, complejidad de la orden). No se sanciona si la orden era imprecisa. En la consulta caben medidas complementarias sin reabrir el fondo. La sanción **no reemplaza** la obligación de cumplir.

**Estado de cosas inconstitucional (T-025 de 2004).** Factores: vulneración masiva y generalizada de varios derechos; omisión prolongada; prácticas inconstitucionales (como exigir tutela para acceder a la protección); falta de medidas legislativas, administrativas o presupuestales; problema social que requiere varias entidades y esfuerzo presupuestal; congestión judicial si todos acudieran a la tutela. En el **seguimiento** (Auto 185 de 2004) la Corte conservó la competencia y pidió a la Procuraduría y a la Defensoría evaluar el grado de cumplimiento (bajo, medio, alto) como elemento de juicio para su decisión.

**El procurador judicial en la tutela:**

| Qué hace | Base |
|---|---|
| **Interpone** tutelas cuando lo exige la defensa del orden jurídico, los derechos o el patrimonio | D. L. 262, art. 38, num. 1; T-293 de 2013 |
| **Interviene** en el trámite **cuando sea necesario** (prioriza) | D. L. 262, art. 38, num. 2; CP, art. 277, num. 7 |
| **Pide al Procurador General** que solicite la revisión ante la Corte | D. L. 262, art. 7, num. 12 |
| **Vigila el cumplimiento**: informa al juez, pide aplicar el art. 27, aporta al seguimiento de órdenes complejas | Función 8 de la OPEC; D. 2591, art. 27 |

El agente **no** ejecuta el fallo ni impone sanciones: eso es del juez.

> Para recordarlo: **48 + 48 horas, luego desacato en diez días; se sanciona la culpa, no el resultado; el agente informa y pide, el juez ordena.**
''', rec='Art. 27: superior a las 48 horas, medidas directas a las 96; desacato incidental, consulta en tres días, decidido en diez días; responsabilidad subjetiva; ECI por vulneración masiva y omisión estructural.', trampa='Pensar que el desacato es objetivo o que la sanción libera de cumplir; o que el procurador judicial puede ordenar el cumplimiento o insistir él mismo ante la Corte.', fuentes=['D2591C', 'C367', 'SU034', 'T025', 'D262J', 'CPDER'])],
  T('Acción de tutela', T('!Procedencia', 'legitimación (art. 10)', 'subsidiariedad en concreto (art. 6)', 'inmediatez (SU-961/99)', 'perjuicio irremediable y transitoria (art. 8; T-225/93)'),
    T('!Trámite', 'medidas provisionales (art. 7)', 'fallo en 10 días, orden en 48 horas (art. 29)', 'carencia actual de objeto (SU-522/19)', 'impugnación y revisión (arts. 31 a 33)'),
    T('!Contra providencias', 'requisitos generales (C-590/05)', 'causales específicas', 'no contra fallos de tutela'),
    T('!Cumplimiento', 'superior y medidas directas (art. 27)', 'desacato (art. 52; C-367/14; SU-034/18)', 'estado de cosas y seguimiento (T-025/04)'),
    T('!Ministerio Público', 'interponer (D. L. 262, art. 38.1)', 'intervenir cuando sea necesario (art. 38.2)', 'revisión vía Procurador General (art. 7.12)')),
  [
 MQ('M33q01', 'En el Juzgado Promiscuo del Circuito de Leticia se tramita una tutela que presentó Dayana Pinto a favor de su madre, de 71 años, internada en cuidados intensivos tras un accidente cerebrovascular. La EPS no autoriza un traslado aéreo a Bogotá que ordenó el médico tratante. En el escrito Dayana dice que su madre está sedada y no puede comunicarse; no trae poder. La EPS contesta que la hija carece de legitimación. El hospital informa que el ascensor de la UCI está dañado.',
   'Al rendir concepto como agente del Ministerio Público, y de acuerdo con el artículo 10 del Decreto 2591 de 1991, el procurador judicial debe sostener que la tutela',
  ('es procedente por agencia oficiosa, porque la titular no puede promover su propia defensa y esa circunstancia se manifestó en la solicitud', 'Correcto. Art. 10: se pueden agenciar derechos ajenos cuando el titular no está en condiciones de defenderse, lo que debe manifestarse en la solicitud.'),
  [('es improcedente por falta de poder, porque solo el titular o un abogado con poder especial presumido auténtico pueden pedir el amparo', 'Desconoce la agencia oficiosa del mismo art. 10.'),
   ('debe ser ratificada por el Defensor del Pueblo, porque cuando el titular está incapacitado solo esa entidad puede actuar válidamente en su nombre ante el juez', 'El Defensor es un legitimado adicional, no exclusivo.'),
   ('debe suspenderse hasta que un juez de familia designe curador, porque sin representación legal la agencia oficiosa no tiene validez', 'Exige un trámite que la ley no pide y frustra una protección urgente.')],
  'Decreto 2591 de 1991, art. 10; Constitución, art. 86', lib='D2591C', d=3, b=4, f='quien', r='Titular que no puede defenderse + manifestación en la solicitud = agencia oficiosa válida.'),

 MQ('M33q02', 'En Pereira, Julián Ospina presentó una tutela «a nombre» de su hermano Andrés, de 38 años, a quien un fondo de pensiones le negó la devolución de saldos. Andrés vive en la misma ciudad, trabaja como contador y está sano; Julián explica que su hermano «no tiene tiempo» para el trámite. No hay poder ni ratificación de Andrés. El juez pide concepto a la Procuraduría Judicial I para Asuntos Laborales. El fondo adjunta un extracto de 14 páginas.',
   'Comparado con el caso de una titular sedada en una UCI, y conforme al artículo 10 del Decreto 2591 de 1991, el procurador judicial debe conceptuar que la tutela',
  ('es improcedente por falta de legitimación en la causa por activa, porque el titular puede promover su propia defensa y nada indica lo contrario', 'Correcto. Sin poder y sin imposibilidad del titular no hay agencia oficiosa.'),
  [('es procedente por agencia oficiosa, porque basta el parentesco cercano para actuar a nombre de otro cuando se discuten prestaciones económicas del titular', 'El parentesco no reemplaza la imposibilidad del titular.'),
   ('es procedente porque los poderes se presumen auténticos, de modo que el escrito del hermano equivale a un mandato del titular', 'La presunción de autenticidad recae sobre un poder que exista; aquí no lo hay.'),
   ('debe fallarse de fondo y negarse, porque la devolución de saldos es un asunto legal que nunca compromete derechos fundamentales', 'El problema es de legitimación, y la afirmación «nunca» es falsa.')],
  'Decreto 2591 de 1991, art. 10', lib='D2591C', d=3, b=5, f='contrastado', r='Titular capaz, sin poder y sin imposibilidad: no hay agencia oficiosa.'),

 MQ('M33q03', 'La gerente de una empresa municipal de servicios públicos de Turbo pide al procurador judicial que presente una tutela a favor de la empresa contra un auto de un juez civil que embargó sus cuentas. La empresa tiene oficina jurídica y apoderado reconocido en ese proceso, que no ha interpuesto recursos. El procurador revisa sus funciones: puede interponer tutelas en defensa del orden jurídico y del patrimonio público. La gerente adjunta el organigrama de la empresa.',
   'Conforme al artículo 277 de la Constitución, al artículo 38 del Decreto Ley 262 de 2000 y a la sentencia T-293 de 2013, la decisión más ajustada del procurador judicial es',
  ('no presentar la tutela a nombre de la empresa, porque esta tiene apoderado y capacidad para defenderse, y la Procuraduría no la sustituye', 'Correcto. La legitimación de la Procuraduría existe cuando lo exigen sus funciones, no para reemplazar a una entidad que puede actuar.'),
  [('presentar la tutela de inmediato, porque cualquier embargo de cuentas de una entidad pública lo legitima sin necesidad de otro análisis', 'Omite el límite fijado en la T-293 de 2013 y la subsidiariedad (no se usaron recursos).'),
   ('presentar la tutela como agente oficioso de la empresa, porque el Ministerio Público representa judicialmente a las entidades municipales', 'La Procuraduría no es apoderada de las entidades.'),
   ('abstenerse porque la Procuraduría nunca puede interponer tutelas, ya que el artículo 10 del Decreto 2591 solo legitima a Defensor y personeros', 'Misma conclusión, razón falsa: el D. L. 262 y la T-293 la legitiman.')],
  'Constitución, art. 277; Decreto Ley 262 de 2000, art. 38, num. 1; Corte Constitucional, T-293 de 2013', lib='T293', d=3, b=5, f='mejor', r='La Procuraduría tutela para cumplir sus funciones, no para sustituir a quien tiene apoderado.'),

 MQ('M33q04', 'En Montería, Eulalia Romero, de 82 años y con diagnóstico de cáncer, recibía una pensión de sobrevivientes que la administradora pública suspendió hace tres semanas sin decisión motivada. Es su único ingreso y vive sola. Al contestar la tutela, la administradora alega que la accionante tiene el proceso ordinario laboral. El procurador judicial para asuntos laborales interviene. En el expediente consta que Eulalia votó en las últimas elecciones.',
   'De acuerdo con el artículo 86 de la Constitución y el artículo 6, numeral 1, del Decreto 2591 de 1991, el procurador judicial debe sostener que la tutela',
  ('procede, porque el otro medio se aprecia en concreto en cuanto a su eficacia, y la edad, la enfermedad y la pérdida del único ingreso lo hacen ineficaz', 'Correcto. Art. 6, num. 1: la eficacia del otro medio se valora según las circunstancias del solicitante.'),
  [('es improcedente, porque la existencia del proceso ordinario laboral excluye siempre la tutela, sin importar las circunstancias personales y particulares de la actora', 'Aplica la regla general sin la apreciación en concreto.'),
   ('debe remitirse al juez laboral por competencia, porque las controversias pensionales solo puede decidirlas la jurisdicción ordinaria', 'Confunde la improcedencia con la competencia; el juez de tutela no remite.'),
   ('procede solo si la accionante presta caución, porque la orden de reanudar la mesada compromete recursos públicos de la seguridad social', 'La tutela no exige caución.')],
  'Constitución, art. 86; Decreto 2591 de 1991, art. 6, num. 1', lib='D2591C', d=3, b=5, f='mejor', r='Subsidiariedad: el otro medio se mira en concreto; si es ineficaz para el solicitante, procede la tutela.'),

 MQ('M33q05', 'En Valledupar, el concejo municipal eligió en marzo de 2024 a los integrantes de una junta y los posesionó. Dos aspirantes excluidos presentan tutela en enero de 2027, casi dos años y diez meses después, alegando violación del debido proceso. No explican por qué esperaron, y los elegidos llevan casi tres años en sus cargos. La Procuraduría Judicial I interviene. Los accionantes anexan sus títulos de posgrado.',
   'Según la sentencia SU-961 de 1999 sobre el requisito de inmediatez, el concepto del procurador judicial debe ser que la tutela',
  ('es improcedente, porque no se presentó en un plazo razonable, no hay motivo válido para la demora y el amparo afectaría a quienes ocupan los cargos', 'Correcto. SU-961/99: sin caducidad, pero con plazo razonable valorado con esos criterios.'),
  [('es improcedente por caducidad, porque la tutela debe presentarse dentro de los cuatro meses siguientes al hecho, según el Decreto 2591', 'La tutela no tiene caducidad; los cuatro meses son de la tutela transitoria (art. 8).'),
   ('procede, porque la tutela puede interponerse en cualquier tiempo y el juez no puede valorar el tiempo transcurrido para declararla improcedente por tardía', 'Ignora el plazo razonable que exige la inmediatez.'),
   ('procede, porque los títulos de posgrado prueban un mejor derecho y la violación del debido proceso no se sanea con el paso del tiempo', 'Los títulos son relleno; el problema es la inmediatez.')],
  'Constitución, art. 86; Corte Constitucional, SU-961 de 1999', lib='SU961', d=3, b=5, f='quepasa', r='Inmediatez: no es caducidad, es plazo razonable (motivo, terceros, nexo).'),

 MQ('M33q06', 'En Arauca, a Ramiro Pérez lo excluyeron en abril de 2025 de un programa de atención en salud para víctimas. Presentó tutela en diciembre de 2026. Prueba con historia clínica y certificación oficial que estuvo secuestrado desde mayo de 2025 hasta octubre de 2026 y que, al ser liberado, pasó un mes hospitalizado. La exclusión no benefició a ningún tercero. El procurador judicial prepara el concepto. La entidad alega que el programa tiene nueva directora.',
   'A diferencia de quien deja pasar el tiempo sin justificación, y según la sentencia SU-961 de 1999, el procurador judicial debe conceptuar que la inmediatez',
  ('se cumple, porque un motivo válido explica la inactividad y la demora no afecta derechos de terceros, de modo que el plazo es razonable', 'Correcto. Los criterios de la SU-961/99 conducen a un plazo razonable.'),
  [('no se cumple, porque más de un año y medio es un plazo objetivamente excesivo que la jurisprudencia equipara a la caducidad', 'La inmediatez no es un plazo fijo ni una caducidad.'),
   ('no es exigible, porque las víctimas del conflicto están exentas de cualquier requisito de procedencia de la acción de tutela', 'Regla inventada; los requisitos se flexibilizan, no desaparecen.'),
   ('se cumple solo si el accionante demanda ante la jurisdicción en cuatro meses, porque el Decreto 2591 lo exige a toda tutela presentada de manera tardía', 'Los cuatro meses son de la tutela transitoria, no de la inmediatez.')],
  'Corte Constitucional, SU-961 de 1999', lib='SU961', d=3, b=5, f='contrastado', r='Demora con motivo válido y sin daño a terceros: plazo razonable.'),

 MQ('M33q07', 'El viernes 12 de marzo de 2027 el Juzgado Segundo Administrativo de Tunja concedió como mecanismo transitorio una tutela contra la resolución que retiró del servicio a una docente embarazada, y ordenó su reintegro mientras se decide de fondo. La resolución aún puede demandarse ante la jurisdicción. El procurador judicial para asuntos administrativos hace seguimiento del fallo. La docente tiene otro hijo de tres años.',
   'De acuerdo con el artículo 8 del Decreto 2591 de 1991 y con las reglas de cómputo de los plazos de meses, el procurador judicial le advierte que los efectos del fallo',
  ('cesan si no ejerce la acción ordinaria a más tardar el lunes 12 de julio de 2027, porque el término máximo es de cuatro meses desde el fallo', 'Correcto. Cuatro meses calendario desde el 12 de marzo vencen el 12 de julio, día hábil.'),
  [('cesan si no demanda dentro de los diez días hábiles siguientes, porque la tutela transitoria obliga a acudir de inmediato al juez natural del asunto', 'El plazo legal es de cuatro meses, no de diez días.'),
   ('se mantienen hasta que la Corte revise el fallo, porque la tutela transitoria no depende de que se ejerza otra acción judicial', 'La transitoria depende precisamente de la acción ordinaria.'),
   ('cesan el 12 de mayo de 2027, porque el plazo para ejercer la acción principal es de dos meses contados desde la notificación del fallo', 'Plazo y punto de partida equivocados.')],
  'Decreto 2591 de 1991, art. 8; Ley 4 de 1913, arts. 59 y 62', lib='D2591C', d=3, b=3, f='calculo', r='Transitoria: acción ordinaria en máximo cuatro meses desde el fallo, o cesan sus efectos.'),

 MQ('M33q08', 'Un comerciante de Garzón presenta tutela transitoria contra la alcaldía porque le negaron un permiso para ampliar el horario de su establecimiento. Alega que perderá «algunas ventas» en las fiestas de fin de año, pero conserva su negocio abierto en horario normal y puede demandar el acto ante la jurisdicción administrativa. No aporta prueba de otra afectación. El procurador judicial analiza si existe un perjuicio irremediable.',
   'Según los elementos del perjuicio irremediable fijados en la sentencia T-225 de 1993, el procurador judicial debe conceptuar que',
  ('no hay perjuicio irremediable, porque una merma eventual de ventas no es un daño grave e inminente que exija medidas urgentes e impostergables', 'Correcto. Los cuatro elementos deben concurrir y aquí no se prueban.'),
  [('hay perjuicio irremediable, porque toda pérdida económica de un comerciante es irreparable si ocurre antes de que decida el juez administrativo', 'No basta cualquier perjuicio; debe ser grave.'),
   ('hay perjuicio irremediable, porque las fiestas están próximas y la sola cercanía de la fecha basta para cumplir todos los elementos', 'La inminencia sola no completa los cuatro elementos.'),
   ('no hay perjuicio irremediable, porque la tutela transitoria solo protege la vida y nunca derechos con contenido económico', 'Misma conclusión con una razón falsa.')],
  'Corte Constitucional, T-225 de 1993; Decreto 2591 de 1991, art. 8', lib='T225', d=2, b=4, f='comprension', r='Perjuicio irremediable: inminente, urgente, grave e impostergable, todo a la vez.'),

 MQ('M33q09', 'En Mocoa, un niño de seis años con una cardiopatía necesita una cirugía que su cardiólogo ordenó realizar «en el menor tiempo posible»; la EPS no la autoriza porque el prestador no tiene contrato vigente. La madre presenta tutela el lunes y el juzgado la admite el martes. El procurador judicial de familia, que interviene, recibe copia de la historia clínica. El juzgado anuncia que fallará dentro del término de diez días.',
   'Conforme al artículo 7 del Decreto 2591 de 1991, la actuación más ajustada del procurador judicial en ese momento es',
  ('pedir una medida provisional que ordene autorizar la cirugía, porque desde la solicitud el juez puede ordenar lo procedente si es necesario y urgente', 'Correcto. Art. 7: el juez puede ordenar lo que considere procedente para que el fallo no sea ilusorio.'),
  [('esperar el fallo, porque las medidas provisionales solo pueden decretarse después de que la EPS conteste y se practique alguna prueba', 'Proceden desde la presentación de la solicitud.'),
   ('pedir que se suspenda el contrato de la EPS, porque la medida provisional solo permite suspender actos y no ordenar conductas positivas a la entidad demandada', 'El art. 7 permite ordenar lo procedente, no solo suspender.'),
   ('presentar una nueva tutela a favor del niño, porque como agente del Ministerio Público no puede pedir medidas en la acción ya admitida', 'Inacción disfrazada; además sería una tutela repetida.')],
  'Decreto 2591 de 1991, art. 7; Decreto Ley 262 de 2000, art. 38, num. 2', lib='D2591C', d=3, b=5, f='mejor', r='Medida provisional: desde la solicitud, si es necesaria y urgente, y puede ordenar conductas.'),

 MQ('M33q10', 'La junta de acción comunal de un barrio de Barrancabermeja presenta tutela para que el municipio y una empresa limpien un caño contaminado con hidrocarburos y construyan un muro de contención para todo el barrio. No menciona a ningún habitante con una afectación individual de salud; pide proteger el ambiente sano de la comunidad. El juez pide concepto al procurador judicial ambiental. La junta adjunta fotografías tomadas con dron.',
   'De acuerdo con el artículo 6, numeral 3, del Decreto 2591 de 1991 y con las funciones de los procuradores judiciales, la intervención más ajustada es',
  ('conceptuar la improcedencia por tratarse de un derecho colectivo y evaluar la acción popular, que el procurador judicial puede interponer', 'Correcto. Sin perjuicio irremediable de un titular, el derecho colectivo va por acción popular (D. L. 262, art. 38, num. 1).'),
  [('conceptuar la procedencia, porque el ambiente sano está en la Constitución y toda vulneración constitucional puede ampararse por tutela sin excepción', 'La tutela no protege derechos colectivos, salvo la excepción del titular.'),
   ('conceptuar la improcedencia y archivar, porque la Procuraduría no puede promover acciones en defensa de intereses de una comunidad', 'Inacción: la ley lo habilita para la acción popular.'),
   ('pedir que se tramite como acción de grupo, porque la comunidad supera las veinte personas y busca reparar el daño ambiental', 'La acción de grupo es indemnizatoria; aquí se pide prevenir y restablecer.')],
  'Decreto 2591 de 1991, art. 6, num. 3; Decreto Ley 262 de 2000, art. 38, num. 1; Ley 472 de 1998, art. 2', lib='D2591C', d=3, b=5, f='mejor', r='Derecho colectivo sin perjuicio irremediable individual: acción popular, no tutela.'),

 MQ('M33q11', 'En Santa Marta, Luis Arrieta presentó tutela para que su EPS autorizara un trasplante. Durante el trámite, y antes del fallo, falleció. Su esposa informa al juzgado y pide que se archive. En el expediente consta que la EPS demoró la autorización 40 días sin justificación médica. La procuradora judicial interviene en el trámite. La EPS informa que cambió de representante legal.',
   'Según la sentencia SU-522 de 2019 sobre la carencia actual de objeto, el concepto de la procuradora judicial debe pedir al juez que',
  ('declare el daño consumado y se pronuncie de fondo sobre la vulneración, con advertencias a la EPS y compulsa de copias si hay mérito', 'Correcto. Ante el daño consumado durante el trámite, el pronunciamiento de fondo es perentorio.'),
  [('declare un hecho superado y archive, porque la muerte del accionante satisfizo por otra vía lo que se pedía en la tutela', 'El hecho superado supone satisfacer lo pedido, no la muerte del titular.'),
   ('rechace la tutela sin examinar la conducta de la EPS, porque el daño consumado impide cualquier pronunciamiento del juez', 'La SU-522/19 exige el pronunciamiento de fondo.'),
   ('ordene a la EPS indemnizar integralmente a la familia, porque la tutela por daño consumado tiene como fin principal la reparación', 'La tutela no es una acción de reparación integral; a lo sumo, art. 25 en abstracto.')],
  'Corte Constitucional, SU-522 de 2019; Decreto 2591 de 1991, art. 6, num. 4', lib='SU522', d=3, b=5, f='quepasa', r='Daño consumado durante el trámite: el juez falla de fondo, advierte y compulsa copias.'),

 MQ('M33q12', 'En Cúcuta, Marta Gélvez pidió por tutela tres medicamentos para su artritis. Durante el trámite la EPS entregó uno y pidió declarar el hecho superado. Los otros dos siguen sin autorizarse y el médico tratante insiste en que deben suministrarse juntos. La procuradora judicial interviene. La EPS anexa la factura del medicamento entregado y una carta de felicitación de otra usuaria.',
   'A diferencia de una entrega completa durante el trámite, y según la sentencia SU-522 de 2019, la procuradora judicial debe conceptuar que',
  ('no hay hecho superado, porque la satisfacción de lo pedido no es completa, de modo que el juez debe fallar de fondo y ordenar lo que falta', 'Correcto. El hecho superado exige una satisfacción completa de la pretensión.'),
  [('hay hecho superado, porque basta que la EPS demuestre voluntad de cumplir para que la tutela pierda su objeto y deba archivarse', 'La voluntad no basta; se requiere satisfacción completa.'),
   ('hay daño consumado, porque la demora en dos medicamentos ya produjo una afectación irreversible que ninguna orden judicial posterior puede revertir', 'No se prueba un daño irreversible; la orden aún es útil.'),
   ('hay una situación sobreviniente, porque la entrega de un medicamento cambió los hechos y obliga a presentar una nueva tutela', 'La orden sigue siendo útil para lo que falta.')],
  'Corte Constitucional, SU-522 de 2019', lib='SU522', d=3, b=4, f='contrastado', r='Hecho superado solo con satisfacción completa; si falta algo, se falla de fondo.'),

 MQ('M33q13', 'En Ibagué, una familia desplazada presentó tutela porque la alcaldía no le entregaba la ayuda humanitaria. En la segunda semana desistió, pues la secretaria de gobierno le prometió por escrito entregarla en cinco días; el juzgado archivó. Dos meses después la ayuda no ha llegado. La familia pregunta al procurador judicial si debe presentar otra tutela. Tienen cuatro hijos en un colegio público.',
   'De acuerdo con el artículo 26 del Decreto 2591 de 1991, la orientación más ajustada del procurador judicial es que',
  ('pidan reabrir el expediente archivado, porque el desistimiento obedeció a una satisfacción extraprocesal que resultó incumplida', 'Correcto. Art. 26: el expediente puede reabrirse en cualquier tiempo en ese supuesto.'),
  [('presenten una nueva tutela por los mismos hechos ante otro juez, porque el desistimiento extinguió la primera y no admite reapertura', 'Ignora el art. 26 y expone a la familia a la temeridad (art. 38).'),
   ('esperen a que la alcaldía cumpla, porque el desistimiento aceptado hace tránsito a cosa juzgada y les impide reclamar judicialmente', 'Inacción; la ley prevé la reapertura.'),
   ('promuevan incidente de desacato en el expediente archivado, porque la promesa escrita de la secretaria equivale a una orden de tutela', 'No hubo orden judicial que pueda desacatarse.')],
  'Decreto 2591 de 1991, arts. 26 y 38', lib='D2591C', d=3, b=4, f='quesigue', r='Desistimiento por promesa incumplida: se reabre el mismo expediente.'),

 MQ('M33q14', 'En Sogamoso, un pensionado presentó hace cinco meses un derecho de petición a una empresa departamental para que le certificara los tiempos laborados, y no ha recibido respuesta. Presentó tutela. La empresa contesta que tiene «alto volumen de solicitudes». El procurador judicial elabora el concepto y propone el contenido de la orden. El pensionado necesita la certificación para completar su historia laboral.',
   'Conforme a los artículos 23 y 29 del Decreto 2591 de 1991, la orden que el procurador judicial propone al juez consiste en',
  ('ordenar a la empresa responder de fondo la petición en un plazo que no exceda de 48 horas, porque el fallo debe precisar la conducta y el plazo', 'Correcto. Art. 29: orden concreta con plazo no mayor de 48 horas; art. 23: ante la omisión, se ordena realizar el acto.'),
  [('exhortar a la empresa a estudiar la posibilidad de responder, porque el juez de tutela no puede imponer el sentido de la respuesta', 'Una exhortación no es una orden; además confunde el sentido con el deber de responder.'),
   ('ordenar a la empresa responder dentro de los 30 días siguientes, porque es el término que la ley concede a las entidades con alto volumen de solicitudes', 'El plazo de la orden de tutela no puede exceder de 48 horas.'),
   ('declararse inhibido para decidir, porque la omisión de responder una petición se discute ante la jurisdicción contencioso administrativa', 'El fallo de tutela no puede ser inhibitorio.')],
  'Decreto 2591 de 1991, arts. 23 y 29', lib='D2591C', d=2, b=3, f='comprension', r='Orden de tutela: conducta concreta, plazo de hasta 48 horas, nunca inhibitoria.'),

 MQ('M33q15', 'El martes 23 de marzo de 2027 se notificó a una EPS de Barranquilla el fallo de tutela que le ordenó autorizar una terapia en 48 horas. El martes 30 de marzo la EPS presentó impugnación y, mientras tanto, no ha autorizado la terapia porque, según dice, «espera la segunda instancia». La procuradora judicial que intervino revisa el expediente; el 25 y el 26 de marzo fueron jueves y viernes santos.',
   'De acuerdo con el artículo 31 del Decreto 2591 de 1991 y con el cómputo legal de los plazos de días, la procuradora judicial concluye que la impugnación',
  ('es oportuna porque se presentó el tercer día hábil, pero no suspende el cumplimiento del fallo, que la EPS debía acatar dentro de 48 horas', 'Correcto. Tres días hábiles: 24, 29 y 30 de marzo; la impugnación no suspende el cumplimiento.'),
  [('es extemporánea porque se presentó siete días calendario después de la notificación, de modo que el fallo quedó en firme', 'Los plazos legales de días excluyen feriados y días de vacancia (Ley 4 de 1913, art. 62).'),
   ('es oportuna y suspende la orden hasta que el superior decida, porque el efecto de la impugnación en la tutela es siempre el suspensivo según el Decreto 2591', 'El art. 31 dice lo contrario: no suspende el cumplimiento.'),
   ('es oportuna, pero el cumplimiento queda a discreción de la EPS hasta que la Corte decida si selecciona el fallo para revisión', 'El fallo es de cumplimiento inmediato (CP, art. 86).')],
  'Decreto 2591 de 1991, arts. 29 y 31; Constitución, art. 86; Ley 4 de 1913, art. 62', lib='D2591C', d=3, b=3, f='calculo', r='Impugnar en tres días hábiles; la impugnación no frena el cumplimiento.'),

 MQ('M33q16', 'Un procurador judicial de Popayán intervino en una tutela sobre la consulta previa de un resguardo indígena. El fallo de segunda instancia se remitió a la Corte Constitucional y no fue seleccionado para revisión. El procurador considera que contradice la jurisprudencia y que la revisión aclararía el alcance del derecho. El resguardo le pide que «insista» ante la Corte. El resguardo agrupa a unas 400 familias.',
   'De acuerdo con el artículo 33 del Decreto 2591 de 1991 y el artículo 7, numeral 12, del Decreto Ley 262 de 2000, lo más ajustado es que el procurador judicial',
  ('remita un informe sustentado al Procurador General, porque a él le corresponde solicitar a la Corte la revisión de fallos de tutela', 'Correcto. La solicitud de revisión es función del Procurador General; el art. 33 menciona además a los magistrados y al Defensor del Pueblo.'),
  [('presente él mismo la insistencia ante la Corte, porque todo agente del Ministerio Público que intervino puede pedir la revisión', 'Ni el art. 33 ni el D. L. 262 le dan esa facultad al procurador judicial.'),
   ('presente una tutela contra el fallo de segunda instancia, porque la exclusión de revisión abre la vía de la tutela contra providencias', 'No procede tutela contra sentencias de tutela (C-590 de 2005).'),
   ('apele la exclusión ante la Sala Plena de la Corte, porque la decisión de no seleccionar un fallo admite recurso de quien intervino', 'La selección se hace sin motivación y no tiene ese recurso.')],
  'Decreto 2591 de 1991, art. 33; Decreto Ley 262 de 2000, art. 7, num. 12', lib='D262J', d=3, b=4, f='quien', r='Revisión de un fallo excluido: la pide el Procurador General (o un magistrado o el Defensor).'),

 MQ('M33q17', 'En Medellín, un juez laboral del circuito negó en primera instancia la pensión de invalidez de Gloria Restrepo, y su apoderado no apeló. Cuatro meses después Gloria presenta tutela contra la sentencia alegando defecto fáctico, porque el juez no valoró un dictamen. No explica por qué no apeló ni alega una situación de urgencia. El procurador judicial para asuntos laborales interviene ante el tribunal. El dictamen tiene firma digital.',
   'De acuerdo con los requisitos generales de procedencia de la tutela contra providencias judiciales de la sentencia C-590 de 2005, el procurador judicial debe conceptuar que',
  ('es improcedente, porque no se agotaron los medios de defensa judicial disponibles y no se alegó ni probó un perjuicio irremediable', 'Correcto. Requisito general (b): agotar los medios, salvo perjuicio irremediable.'),
  [('procede, porque el defecto fáctico es una causal específica y su sola invocación basta para que el juez estudie el fondo del asunto', 'Salta los requisitos generales, que deben cumplirse primero.'),
   ('procede, porque se presentó en un plazo razonable y la inmediatez es el único requisito exigido frente a sentencias de primera instancia', 'La inmediatez es uno de seis requisitos generales.'),
   ('es improcedente, porque la tutela nunca procede contra sentencias en firme, en virtud de la cosa juzgada y la autonomía judicial', 'Misma conclusión, razón falsa: la tutela contra providencias procede excepcionalmente.')],
  'Corte Constitucional, C-590 de 2005', lib='C590', d=3, b=4, f='quepasa', r='Sin agotar recursos y sin perjuicio irremediable, la tutela contra la sentencia no procede.'),

 MQ('M33q18', 'En Cartagena, la Sala Laboral del Tribunal confirmó en segunda instancia la negativa de una pensión de vejez porque, según la providencia, el demandante no probó las semanas exigidas. En el expediente obraba una certificación del empleador, no tachada, que acreditaba las semanas faltantes y que la sentencia nunca mencionó. Por la cuantía no procedía casación. El afectado presentó tutela un mes después de la ejecutoria. El accionante es mecánico jubilado.',
   'Según la sentencia C-590 de 2005, el procurador judicial que interviene debe conceptuar que la tutela contra la sentencia',
  ('procede por defecto fáctico, porque se cumplen los requisitos generales y la decisión carece del apoyo probatorio que daba la prueba omitida', 'Correcto. Agotados los medios, en plazo razonable y con relevancia constitucional, omitir una prueba decisiva es defecto fáctico.'),
  [('procede por defecto orgánico, porque la Sala que ignora una prueba decisiva pierde la competencia para pronunciarse sobre el asunto', 'El defecto orgánico es la carencia absoluta de competencia, que aquí no existe.'),
   ('es improcedente, porque la valoración de las pruebas es autónoma del juez y nunca puede discutirse mediante una acción de tutela', 'El defecto fáctico es precisamente una causal específica.'),
   ('procede por defecto procedimental absoluto, porque omitir una prueba equivale a actuar completamente al margen del procedimiento establecido', 'El trámite se siguió; el error está en la valoración probatoria.')],
  'Corte Constitucional, C-590 de 2005', lib='C590', d=3, b=5, f='mejor', r='Prueba decisiva omitida = defecto fáctico, si se cumplen los requisitos generales.'),

 MQ('M33q19', 'En Yopal, un juez civil del circuito resolvió un proceso aplicando un artículo de una ley que la Corte Constitucional había declarado inexequible seis meses antes de la sentencia. Contra la decisión no procedía ningún recurso. La parte vencida presentó tutela tres semanas después, invocó el debido proceso y explicó el error. El procurador judicial I para asuntos civiles interviene. La sentencia atacada tiene 32 páginas.',
   'De acuerdo con las causales específicas de procedibilidad de la sentencia C-590 de 2005, el defecto que el procurador judicial identifica es',
  ('el defecto material o sustantivo, porque el juez decidió con base en una norma declarada inexequible, que ya no hacía parte del ordenamiento', 'Correcto. Decidir con normas inexistentes o inconstitucionales es defecto material o sustantivo.'),
  [('el error inducido, porque el juez fue engañado por la parte que invocó la norma, lo que basta para dejar sin efectos la providencia', 'No hay engaño de terceros; el error es del juez al aplicar la norma.'),
   ('el defecto fáctico, porque aplicar una norma inexistente equivale a decidir sin el apoyo probatorio que exige la sentencia judicial que se cuestiona', 'El defecto fáctico es probatorio, no normativo.'),
   ('el defecto orgánico, porque un juez que aplica una ley inexequible carece absolutamente de competencia para decidir el proceso', 'El juez era competente; el vicio está en la norma aplicada.')],
  'Corte Constitucional, C-590 de 2005', lib='C590', d=3, b=4, f='comprension', r='Norma inexequible aplicada = defecto material o sustantivo.'),

 MQ('M33q20', 'En Santander de Quilichao, una cooperativa perdió en primera y segunda instancia una tutela que había presentado contra un banco. Inconforme, presenta una nueva tutela contra el fallo de segunda instancia, alegando defecto sustantivo. La nueva acción se reparte a otro juzgado, que pide concepto al procurador judicial. El fallo cuestionado ya fue remitido a la Corte Constitucional para su eventual revisión.',
   'Conforme a los requisitos generales de la sentencia C-590 de 2005, el procurador judicial debe conceptuar que la nueva tutela',
  ('es improcedente, porque no procede la tutela contra sentencias de tutela, cuyo control corresponde a la eventual revisión de la Corte', 'Correcto. Requisito general (f) de la C-590 de 2005.'),
  [('procede, porque el defecto sustantivo es una causal específica aplicable a toda providencia judicial, incluidas las dictadas en tutela', 'Ignora el requisito general que excluye las sentencias de tutela.'),
   ('procede, porque la cooperativa ya agotó la impugnación y no tiene otro medio judicial para controvertir el fallo de segunda instancia', 'El control es la revisión eventual, no otra tutela.'),
   ('debe acumularse a la primera, porque el juez de segunda instancia conserva la competencia mientras la Corte decide la selección', 'Figura inexistente; la primera tutela ya terminó en las instancias.')],
  'Corte Constitucional, C-590 de 2005; Decreto 2591 de 1991, arts. 32 y 33', lib='C590', d=2, b=3, f='quepasa', r='No hay tutela contra tutela; el control es la revisión de la Corte.'),

 MQ('M33q21', 'En Riohacha, un juez ordenó a la secretaría de educación departamental garantizar en 48 horas el transporte escolar de 30 niños wayuu. Pasó una semana sin cumplimiento. El procurador judicial de familia, que intervino en el trámite, recibe la queja de los padres. La secretaria de educación dice que «el contrato está en estudios previos». El gobernador es su superior jerárquico.',
   'De acuerdo con el artículo 27 del Decreto 2591 de 1991 y con la función de seguimiento al cumplimiento de sentencias, lo más ajustado es que el procurador judicial',
  ('informe al juez el incumplimiento para que requiera al gobernador, le exija hacer cumplir y abrir proceso disciplinario, y adopte las demás medidas', 'Correcto. Art. 27: vencidas las 48 horas, el juez se dirige al superior; el juez conserva la competencia.'),
  [('presente una nueva tutela por los mismos hechos, porque el incumplimiento del fallo constituye una vulneración distinta de la original', 'El incumplimiento se resuelve en el mismo trámite (arts. 27 y 52).'),
   ('espere a que concluyan los estudios previos, porque el juez no puede exigir el cumplimiento mientras la entidad adelanta la contratación', 'Inacción; el fallo es de cumplimiento inmediato.'),
   ('ordene él mismo a la secretaría contratar el transporte, porque el agente del Ministerio Público asume la ejecución directa de los fallos de tutela incumplidos', 'Silla equivocada: hacer cumplir el fallo es del juez.')],
  'Decreto 2591 de 1991, art. 27; Decreto Ley 262 de 2000, art. 38', lib='D2591C', d=3, b=5, f='quesigue', r='Incumplimiento a las 48 horas: el juez va al superior; el agente informa y pide.'),

 MQ('M33q22', 'En Caucasia, el lunes 1 de marzo de 2027 un juzgado abrió incidente de desacato contra el gerente de un hospital público que no cumplió un fallo de tutela sobre la entrega de una silla de ruedas. El lunes 5 de abril el incidente sigue sin decidirse y la silla no se ha entregado. La procuradora judicial que hace seguimiento revisa el expediente. El 22 de marzo fue festivo.',
   'De acuerdo con la sentencia C-367 de 2014, que condicionó el artículo 52 del Decreto 2591 de 1991, la procuradora judicial debe advertir al juez que',
  ('el incidente debía resolverse en el término del artículo 86 de la Constitución, diez días desde la apertura, vencido el 15 de marzo', 'Correcto. Diez días hábiles desde el 1 de marzo: del 2 al 15 de marzo.'),
  [('el incidente no tiene término legal, de modo que el juez puede decidirlo cuando termine de recaudar todas las pruebas que considere pertinentes', 'La C-367 de 2014 condicionó la norma precisamente para fijar el término.'),
   ('el incidente debía resolverse dentro de los 30 días hábiles siguientes a su apertura, como cualquier incidente del proceso civil', 'Plazo inventado; rige el término del art. 86.'),
   ('el incidente debía resolverse en 48 horas desde su apertura, porque ese es el plazo que el artículo 27 fija para cumplir el fallo', 'Confunde el plazo de cumplimiento con el de decisión del incidente.')],
  'Decreto 2591 de 1991, art. 52; Corte Constitucional, C-367 de 2014; Ley 4 de 1913, art. 62', lib='C367', d=3, b=3, f='calculo', r='Desacato: se decide en diez días desde la apertura (C-367/14).'),

 MQ('M33q23', 'En Quibdó, un juez sancionó por desacato al director de una entidad departamental porque no había terminado de reubicar a 120 familias en riesgo, orden compleja que exigía recursos de tres entidades. El director probó que gestionó el presupuesto, contrató los estudios y reubicó a 70 familias. La sanción subió en consulta al superior, que pidió concepto al procurador judicial. El director lleva dos meses en el cargo.',
   'Según la sentencia SU-034 de 2018 sobre el incidente de desacato, el concepto del procurador judicial en la consulta debe ser que',
  ('se revoque la sanción y se ajusten las medidas para el cumplimiento, porque no se valoró la responsabilidad subjetiva ante una orden compleja', 'Correcto. El desacato exige culpa; la complejidad y las gestiones probadas cuentan, y caben medidas complementarias.'),
  [('se confirme la sanción, porque el desacato es objetivo y basta constatar que la orden no se ha cumplido por completo para imponerla al responsable', 'La SU-034/18 exige responsabilidad subjetiva.'),
   ('se revoque la sanción y se declare cumplido el fallo, porque reubicar a la mayoría de las familias equivale al cumplimiento total', 'Faltan 50 familias: no hay cumplimiento total.'),
   ('se confirme la sanción y se reabra el fondo del fallo, porque en la consulta el superior puede cambiar las órdenes de la tutela', 'En la consulta no se reabre el fondo.')],
  'Decreto 2591 de 1991, arts. 27 y 52; Corte Constitucional, SU-034 de 2018', lib='SU034', d=3, b=5, f='mejor', r='Sin culpa probada ante una orden compleja, no hay desacato; se ajustan las medidas.'),

 MQ('M33q24', 'En Florencia, un juez sancionó por desacato a la gerente de una EPS que debía entregar pañales y un suplemento a una adulta mayor en 48 horas. Pasaron tres meses: la EPS no hizo gestión alguna, no contestó los requerimientos del juez ni alegó imposibilidad. La orden identificaba a la obligada y su contenido era claro. En la consulta, el superior pide concepto al procurador judicial. La EPS cambió su logotipo.',
   'A diferencia de una orden compleja cumplida en parte, y según la sentencia SU-034 de 2018, el procurador judicial debe conceptuar que',
  ('se confirme la sanción, porque la orden era precisa y la gerente no mostró ninguna gestión, lo que evidencia su responsabilidad subjetiva', 'Correcto. Orden clara, sin gestiones ni imposibilidad: hay culpa.'),
  [('se revoque la sanción, porque el desacato solo procede cuando la orden es compleja y exige la intervención de varias entidades públicas del Estado', 'Regla inventada; la complejidad es un factor, no un requisito.'),
   ('se revoque la sanción, porque el juez debió sancionar a la EPS como persona jurídica y no a la gerente como persona natural', 'El arresto y la multa recaen en la persona responsable del cumplimiento.'),
   ('se confirme la sanción y se libere a la EPS de entregar los insumos, porque la sanción reemplaza la obligación de cumplir la orden', 'La sanción busca el cumplimiento; no lo sustituye.')],
  'Decreto 2591 de 1991, art. 52; Corte Constitucional, SU-034 de 2018', lib='SU034', d=3, b=5, f='contrastado', r='Orden clara + ninguna gestión = desacato; la obligación de cumplir subsiste.'),

 MQ('M33q25', 'La Procuraduría Delegada pide a los procuradores judiciales de Buenaventura un informe para evaluar si la situación de las personas detenidas en estaciones de policía podría encuadrar en un estado de cosas inconstitucional. Uno propone basar el informe en el número de tutelas falladas a favor de los internos en el último año. Otro advierte que ese criterio es incompleto. El informe tiene plazo de un mes.',
   'De acuerdo con los factores que la Corte Constitucional valoró en la sentencia T-025 de 2004, el informe de los procuradores judiciales debe centrarse en',
  ('la vulneración masiva de varios derechos, la omisión prolongada de las autoridades y la falta de medidas que exigen el concurso de varias entidades', 'Correcto. Son factores de la T-025 de 2004; el número de tutelas es solo un indicio (congestión).'),
  [('el número de tutelas falladas a favor de los internos, porque el estado de cosas inconstitucional se declara al superar cierto número de fallos en un año', 'No hay un umbral numérico de fallos.'),
   ('la conducta de cada funcionario responsable, porque el estado de cosas inconstitucional es una forma de responsabilidad disciplinaria', 'Es una constatación estructural, no una imputación disciplinaria.'),
   ('la existencia de una ley que regule la materia, porque si la ley existe la Corte no puede declarar un estado de cosas inconstitucional', 'La falta de medidas es un factor, pero la existencia de una ley no lo excluye.')],
  'Corte Constitucional, T-025 de 2004', lib='T025', d=3, b=4, f='comprension', r='Estado de cosas: vulneración masiva, omisión prolongada, falta de medidas, varias entidades.'),

 MQ('M33q26', 'En el seguimiento de una sentencia estructural sobre población desplazada, la Corte Constitucional pidió a la Procuraduría analizar los informes del Gobierno y conceptuar sobre el grado de cumplimiento de una orden. La delegada encarga a la procuradora judicial de Magangué un aporte territorial. El alcalde le dice que, como la Corte «ya conoce el caso», la Procuraduría no puede pedirle información. El municipio tiene doce corregimientos.',
   'Teniendo en cuenta el artículo 27 del Decreto 2591 de 1991 y el Auto 185 de 2004 de seguimiento a la sentencia T-025 de 2004, la procuradora judicial debe',
  ('recaudar la información y valorar con criterios verificables si el cumplimiento es bajo, medio o alto, para que la Corte decida sobre el incumplimiento', 'Correcto. La Corte conserva la competencia y usa el concepto de la Procuraduría como elemento de juicio; el art. 277 de la Constitución le permite exigir información.'),
  [('abstenerse de actuar, porque cuando la Corte conserva la competencia ningún órgano de control puede pedir información a la administración', 'Inacción; la Corte pidió el concepto y la Procuraduría puede exigir información.'),
   ('declarar el incumplimiento y sancionar al alcalde por desacato, porque la Procuraduría ejerce el seguimiento con poder sancionatorio propio sobre los alcaldes', 'Silla equivocada: decide la Corte.'),
   ('limitarse a reenviar a la Corte el informe del alcalde, porque la Procuraduría no puede valorar el cumplimiento de órdenes estructurales', 'El auto le pidió precisamente valorar el grado de cumplimiento.')],
  'Decreto 2591 de 1991, art. 27; Corte Constitucional, T-025 de 2004 y Auto 185 de 2004; Constitución, art. 277', lib='T025', d=3, b=5, f='mejor', r='Seguimiento de órdenes complejas: la Procuraduría evalúa y conceptúa; la Corte decide.'),

 MQ('M33q27', 'Un procurador judicial administrativo de Armenia recibe en una semana la notificación de 35 tutelas. Una pide que el municipio pague a un contratista, por vía de tutela, 900 millones por obras sin acta de recibo; las demás son peticiones sin respuesta de baja complejidad en las que las entidades ya contestaron. El procurador debe priorizar sus intervenciones. Su despacho tiene dos sustanciadores.',
   'Conforme al artículo 38, numeral 2, del Decreto Ley 262 de 2000 y al artículo 277, numeral 7, de la Constitución, el procurador judicial debe',
  ('intervenir en la tutela del contratista, porque compromete el patrimonio público y el orden jurídico, y debe intervenir cuando sea necesario', 'Correcto. La intervención procede cuando es necesaria en defensa del orden jurídico, el patrimonio público o los derechos fundamentales.'),
  [('intervenir en las 35 tutelas con igual intensidad, porque la ley le impone actuar en todo trámite de tutela que se le notifique, sin distinción', 'La norma dice «cuando sea necesario»: exige priorizar.'),
   ('abstenerse en la tutela del contratista, porque las controversias contractuales nunca comprometen el patrimonio público', 'Una orden de pago sin soporte compromete el patrimonio público.'),
   ('intervenir solo en las tutelas de petición, porque son las únicas en que el Ministerio Público defiende derechos fundamentales', 'Prioriza al revés y desconoce la defensa del patrimonio público.')],
  'Decreto Ley 262 de 2000, art. 38, num. 2; Constitución, art. 277, num. 7', lib='D262J', d=3, b=5, f='mejor', r='El agente interviene cuando es necesario: orden jurídico, patrimonio público, derechos.'),

 MQ('M33q28', 'En Zipaquirá, un grupo de comerciantes presenta tutela contra un decreto municipal que, para todo el municipio, restringe la venta de bebidas alcohólicas después de las 10 p. m. No señalan ningún acto de aplicación concreto contra ellos ni una situación de urgencia. El juez pide concepto a la procuradora judicial. Los comerciantes anexan las ventas del último trimestre y un estudio de mercado.',
   'De acuerdo con el artículo 6, numeral 5, del Decreto 2591 de 1991, la procuradora judicial debe conceptuar que la tutela',
  ('es improcedente, porque se dirige contra un acto de carácter general, impersonal y abstracto, que se controla por la vía de la nulidad', 'Correcto. Art. 6, num. 5; el control del acto general es el medio de nulidad (CPACA, art. 137).'),
  [('procede, porque todo decreto municipal que restringe una actividad económica vulnera derechos fundamentales de quienes la ejercen', 'Generalización falsa y contraria al art. 6, num. 5.'),
   ('procede como mecanismo transitorio, porque la caída de ventas que acredita el estudio de mercado constituye un perjuicio irremediable', 'Una merma de ventas no reúne los elementos del perjuicio irremediable.'),
   ('es improcedente, porque contra los decretos municipales solo procede la acción de cumplimiento para exigir su correcta aplicación', 'Misma conclusión, razón falsa: el control de legalidad es la nulidad.')],
  'Decreto 2591 de 1991, art. 6, num. 5; Ley 1437 de 2011, art. 137', lib='D2591C', d=3, b=4, f='quepasa', r='Acto general, impersonal y abstracto: no hay tutela; hay nulidad.'),
  ],
  [C('¿En cuánto tiempo se falla la tutela?', 'Dentro de los diez días siguientes a la solicitud.', 'CP, art. 86; D. 2591, art. 29'),
   C('¿Qué plazo máximo puede dar la orden de tutela?', '48 horas; el fallo nunca es inhibitorio.', 'D. 2591, art. 29'),
   C('¿Cuándo hay agencia oficiosa?', 'Cuando el titular no puede promover su defensa y así se manifiesta en la solicitud.', 'D. 2591, art. 10'),
   C('¿Cómo se valora el otro medio de defensa?', 'En concreto, en cuanto a su eficacia, según las circunstancias del solicitante.', 'D. 2591, art. 6, num. 1'),
   C('¿La tutela tiene caducidad?', 'No; exige plazo razonable (inmediatez).', 'SU-961 de 1999'),
   C('¿Elementos del perjuicio irremediable?', 'Inminente, urgente, grave e impostergable.', 'T-225 de 1993'),
   C('¿Plazo en la tutela transitoria?', 'Ejercer la acción ordinaria en máximo cuatro meses desde el fallo.', 'D. 2591, art. 8'),
   C('¿La impugnación suspende el fallo?', 'No. Se presenta en tres días hábiles y no suspende el cumplimiento.', 'D. 2591, art. 31; Ley 4 de 1913, art. 62'),
   C('¿Qué exige el hecho superado?', 'Satisfacción completa de lo pedido antes de la orden.', 'SU-522 de 2019'),
   C('¿Qué hace el juez ante un daño consumado durante el trámite?', 'Pronunciarse de fondo; puede advertir y compulsar copias.', 'SU-522 de 2019'),
   C('¿Requisitos generales contra providencias?', 'Relevancia, agotamiento, inmediatez, irregularidad decisiva, identificación, no tutela contra tutela.', 'C-590 de 2005'),
   C('¿En cuánto se decide el desacato?', 'En el término del art. 86: diez días desde la apertura; consulta en tres días.', 'D. 2591, art. 52; C-367 de 2014'),
   C('¿Qué exige sancionar por desacato?', 'Responsabilidad subjetiva; la sanción busca el cumplimiento.', 'SU-034 de 2018'),
   C('¿Quién pide en la Procuraduría la revisión de un fallo de tutela?', 'El Procurador General.', 'D. L. 262, art. 7, num. 12')])

EX = {
'M33q01': '''**La regla.** La tutela la ejerce el afectado por sí o por representante; también se pueden agenciar derechos ajenos cuando el titular no está en condiciones de promover su propia defensa, circunstancia que debe manifestarse en la solicitud (Decreto 2591 de 1991, art. 10). El Defensor del Pueblo y los personeros son legitimados adicionales.

**Interpretación.** La agencia oficiosa tiene dos elementos verificables: la imposibilidad real del titular y la manifestación de esa imposibilidad en el escrito. El parentesco ayuda, pero no es el requisito.

**En este caso.** La madre está sedada en una UCI y la hija lo dijo en la solicitud. Se cumplen ambos elementos: el procurador debe pedir que se estudie el fondo.

**Las trampas.** Exigir poder desconoce la agencia; el Defensor no es el único que puede actuar; pedir curador es un trámite que la ley no exige y que frustra la urgencia. El ascensor dañado es relleno.''',
'M33q02': '''**La regla.** El art. 10 del Decreto 2591 permite actuar a nombre de otro solo si el titular no está en condiciones de promover su defensa, lo que debe manifestarse en la solicitud; de lo contrario se requiere poder.

**Interpretación.** La falta de tiempo o la comodidad del titular no es una imposibilidad. Sin poder y sin agencia válida hay falta de legitimación en la causa por activa, y la tutela es improcedente sin entrar al fondo, lo que no impide que el titular la presente después.

**En este caso.** Andrés es un adulto sano, trabaja y vive en la ciudad. El hermano no acredita ninguna imposibilidad. El concepto es de improcedencia por falta de legitimación.

**Las trampas.** El parentesco no basta. La presunción de autenticidad de los poderes supone que el poder exista. La opción de negar de fondo llega a otra conclusión con una afirmación absoluta («nunca») que es falsa. El extracto de 14 páginas es relleno. Compare con el caso de la titular sedada: allí cambia el hecho decisivo.''',
'M33q03': '''**La regla.** Los procuradores judiciales pueden interponer acciones de tutela para asegurar la defensa del orden jurídico, los derechos fundamentales y el patrimonio público (Decreto Ley 262 de 2000, art. 38, num. 1; CP, art. 277). La sentencia T-293 de 2013 reconoció esa legitimación cuando es necesaria para cumplir sus funciones constitucionales, pero negó que la Procuraduría pueda tutelar derechos de una entidad que tiene apoderado propio y no está en incapacidad de actuar.

**Interpretación.** La legitimación del Ministerio Público no lo convierte en apoderado de las entidades. Además, cualquier tutela contra el auto de embargo enfrentaría la subsidiariedad, porque el apoderado no ha usado los recursos.

**En este caso.** La empresa tiene oficina jurídica y abogado en el proceso. El procurador no debe sustituirla; puede, en cambio, vigilar la actuación si advierte una afectación al patrimonio público.

**Las trampas.** «Todo embargo legitima» ignora el límite jurisprudencial. La Procuraduría no representa judicialmente a las entidades. La opción que dice que «nunca» puede tutelar acierta en abstenerse por una razón falsa. El organigrama es relleno.''',
'M33q04': '''**La regla.** La tutela solo procede cuando el afectado no dispone de otro medio de defensa judicial, salvo como mecanismo transitorio (CP, art. 86). Pero la existencia de ese medio se aprecia en concreto, en cuanto a su eficacia, atendiendo a las circunstancias del solicitante (Decreto 2591, art. 6, num. 1).

**Interpretación.** Un proceso ordinario idóneo en abstracto puede ser ineficaz para una persona de 82 años, enferma de cáncer y sin otro ingreso, porque la decisión llegaría tarde para proteger su mínimo vital. Esa valoración la hace el juez con las pruebas del expediente.

**En este caso.** La suspensión sin decisión motivada, la edad, la enfermedad y la pérdida del único ingreso están probadas. El procurador debe sostener la procedencia.

**Las trampas.** Decir que el proceso ordinario «excluye siempre» la tutela aplica la regla sin su apreciación en concreto. El juez de tutela no remite por competencia al juez laboral: decide si la tutela procede. La caución no es requisito de la tutela. Que haya votado es relleno.''',
'M33q05': '''**La regla.** La tutela no tiene término de caducidad, pero debe presentarse en un plazo razonable: el requisito de inmediatez es consustancial a la protección urgente. El juez valora si hay un motivo válido para la inactividad, si esta vulnera derechos de terceros y si existe nexo con ese daño (Corte Constitucional, SU-961 de 1999).

**Interpretación.** En la SU-961 la Corte negó una tutela presentada casi tres años después de una elección, sin excusa y con afectación de quienes ya ocupaban los cargos. El caso del examen reproduce esas variables.

**En este caso.** Casi dos años y diez meses, ninguna explicación y elegidos con tres años de ejercicio: la tutela es improcedente por falta de inmediatez.

**Las trampas.** Los cuatro meses del art. 8 son el plazo para acudir a la vía ordinaria tras una tutela transitoria, no una caducidad de la tutela. Decir que el tiempo nunca se valora ignora la SU-961. Los títulos de posgrado son relleno: no deciden la procedencia.''',
'M33q06': '''**La regla.** Según la SU-961 de 1999, la inmediatez se mide con un plazo razonable y no con un término fijo: el juez examina el motivo de la demora, la afectación de terceros y el nexo entre la inactividad y ese daño.

**Interpretación.** El mismo lapso puede ser razonable o no según las circunstancias. Un motivo válido y probado (secuestro, hospitalización) explica la inactividad; si además nadie resulta afectado por la demora, el plazo es razonable.

**En este caso.** Ramiro estuvo secuestrado más de un año y luego hospitalizado; presentó la tutela poco después. La exclusión no benefició a terceros. La inmediatez se cumple. Compárelo con el caso de los aspirantes excluidos que esperaron casi tres años sin explicación.

**Las trampas.** No existe un plazo objetivo equivalente a caducidad. Las víctimas no están exentas de los requisitos, aunque el juez los aprecie con flexibilidad. Los cuatro meses son de la tutela transitoria. La nueva directora es relleno.''',
'M33q07': '''**La regla.** En la tutela transitoria la orden permanece vigente solo durante el término que tarde el juez competente en decidir de fondo; el afectado debe ejercer la acción ordinaria en un término máximo de cuatro meses a partir del fallo de tutela, o cesan sus efectos (Decreto 2591, art. 8). Los plazos de meses se cuentan según el calendario y, si el último día es feriado o de vacancia, se extienden al primer día hábil (Ley 4 de 1913, arts. 59 y 62).

**Interpretación.** Los cuatro meses corren desde el fallo de tutela, no desde la notificación del acto. Además, la docente debe cuidar la caducidad propia del medio de control (nulidad y restablecimiento: cuatro meses desde la comunicación o notificación del acto, CPACA, art. 164), que es un plazo distinto.

**Paso a paso.** Fallo: viernes 12 de marzo de 2027. Cuatro meses calendario: 12 de abril, 12 de mayo, 12 de junio, **12 de julio de 2027**, que es lunes hábil (el 5 y el 20 de julio son festivos, no el 12).

**En este caso.** El procurador le advierte que debe demandar a más tardar el 12 de julio de 2027.

**Las trampas.** Diez días hábiles, dos meses o «hasta la revisión de la Corte» no tienen sustento en el art. 8. El otro hijo es relleno.''',
'M33q08': '''**La regla.** La tutela transitoria exige un perjuicio irremediable (Decreto 2591, art. 8). La sentencia T-225 de 1993 fijó sus elementos, que deben concurrir: inminencia (está por suceder prontamente), urgencia de las medidas, gravedad (no basta cualquier perjuicio: debe afectar con intensidad un bien de gran importancia) e impostergabilidad de la protección.

**Interpretación.** Un perjuicio económico eventual, que el juez ordinario puede reparar después, rara vez es grave e impostergable. El análisis se hace con pruebas, no con afirmaciones.

**En este caso.** El negocio sigue funcionando en horario normal; solo se alegan «algunas ventas» y existe la vía administrativa. No hay perjuicio irremediable.

**Las trampas.** No toda pérdida económica es irreparable. La inminencia sola no completa los cuatro elementos. La opción que limita la tutela transitoria a la vida llega a la conclusión correcta con una razón falsa: la tutela transitoria protege cualquier derecho fundamental amenazado por un perjuicio irremediable.''',
'M33q09': '''**La regla.** Desde la presentación de la solicitud, cuando el juez lo considere expresamente necesario y urgente para proteger el derecho, suspende la aplicación del acto que lo amenaza; en todo caso puede ordenar lo que considere procedente para proteger los derechos y no hacer ilusorio el efecto del fallo (Decreto 2591, art. 7).

**Interpretación.** La medida provisional no se limita a suspender actos: permite ordenar conductas, como autorizar un procedimiento. El procurador judicial, que interviene en el trámite (D. L. 262, art. 38, num. 2), puede pedirla y sustentarla con la prueba médica.

**En este caso.** Un niño con cardiopatía y una orden médica de cirugía «en el menor tiempo posible»: esperar diez días puede volver inútil el fallo. Lo ajustado es pedir la medida provisional.

**Las trampas.** No hay que esperar la contestación ni pruebas adicionales. «Solo suspender» desconoce la cláusula «en todo caso». Presentar otra tutela es innecesario y riesgoso por temeridad. El anuncio del juzgado sobre el término de fallo es un dato que no resuelve la urgencia.''',
'M33q10': '''**La regla.** La tutela no procede cuando se pretende proteger derechos colectivos, salvo que el titular la pida para impedir un perjuicio irremediable (Decreto 2591, art. 6, num. 3). Los derechos colectivos se protegen con la acción popular (Ley 472 de 1998, art. 2), que los procuradores judiciales pueden interponer (D. L. 262, art. 38, num. 1).

**Interpretación.** La pregunta clave es si alguien alega una afectación individual de un derecho fundamental con perjuicio irremediable. Si no, la vía es la acción popular. La acción de grupo, en cambio, busca indemnizar perjuicios individuales.

**En este caso.** La junta pide proteger el ambiente sano de todo el barrio, sin afectación individual. El procurador conceptúa la improcedencia y, como el asunto es de su resorte, evalúa promover la acción popular.

**Las trampas.** No toda vulneración constitucional se tutela. Archivar sin más es inacción. La acción de grupo es indemnizatoria. Las fotografías con dron son relleno.''',
'M33q11': '''**La regla.** Hay carencia actual de objeto por daño consumado cuando se produjo la afectación que la tutela buscaba evitar y ninguna orden puede restablecerla. Si el daño ocurre durante el trámite, el pronunciamiento de fondo es perentorio: el juez precisa si hubo vulneración y puede advertir para que no se repita, informar sobre las vías de reparación y compulsar copias (Corte Constitucional, SU-522 de 2019).

**Interpretación.** El daño consumado no equivale a archivo. La dimensión objetiva del derecho exige que el juez diga si la EPS vulneró el derecho.

**En este caso.** Hay prueba de una demora de 40 días sin justificación médica. La procuradora pide declarar el daño consumado, pronunciarse de fondo, advertir a la EPS y compulsar copias si hay mérito.

**Las trampas.** No hay hecho superado: nadie satisfizo lo pedido. Rechazar sin examen contradice la SU-522. La tutela no es acción de reparación integral; el art. 25 solo permite una condena en abstracto en supuestos estrictos. El cambio de representante legal es relleno.''',
'M33q12': '''**La regla.** El hecho superado ocurre cuando lo pedido se satisface por completo, por acción voluntaria del demandado, antes de la orden; el juez debe verificar que la satisfacción sea completa (Corte Constitucional, SU-522 de 2019).

**Interpretación.** Una satisfacción parcial no hace inocua la orden respecto de lo que falta. Tampoco es daño consumado mientras la orden aún pueda proteger el derecho, ni situación sobreviniente si la pretensión sigue viva.

**En este caso.** Se pidieron tres medicamentos, se entregó uno y el médico exige los tres juntos. El juez debe fallar de fondo y ordenar la entrega de los dos restantes.

**Las trampas.** La «voluntad de cumplir» no reemplaza la satisfacción completa. No hay prueba de un daño irreversible. La entrega parcial no obliga a presentar otra tutela. La factura y la carta de otra usuaria son relleno. Compárelo con una entrega completa durante el trámite, donde sí habría hecho superado.''',
'M33q13': '''**La regla.** Si el solicitante desistió por haber obtenido una satisfacción extraprocesal de sus derechos que luego resulta incumplida o tardía, el expediente puede reabrirse en cualquier tiempo (Decreto 2591, art. 26). Presentar la misma tutela ante varios jueces sin motivo expresamente justificado es temeridad (art. 38).

**Interpretación.** La ley protege al accionante que confió en una promesa de la autoridad: no lo obliga a empezar de nuevo ni lo deja sin remedio.

**En este caso.** La familia desistió por una promesa escrita que no se cumplió en dos meses. El procurador la orienta a pedir la reapertura del expediente.

**Las trampas.** Una nueva tutela ante otro juez desconoce el art. 26 y puede ser temeraria. El desistimiento no impide reclamar, porque la ley prevé expresamente la reapertura. No hay desacato sin orden judicial: la promesa de la secretaria no es un fallo. Los hijos escolarizados son relleno.''',
'M33q14': '''**La regla.** El fallo que concede la tutela determina el derecho tutelado y ordena la conducta, con un plazo perentorio que no puede exceder de 48 horas; su contenido no puede ser inhibitorio (Decreto 2591, art. 29). Si la vulneración es una omisión, se ordena realizar el acto (art. 23).

**Interpretación.** En el derecho de petición el juez no impone el sentido de la respuesta, pero sí ordena responder de fondo, de forma clara y oportuna. Una «exhortación» no es una orden.

**En este caso.** Cinco meses sin respuesta: la orden que propone el procurador es responder de fondo en un plazo no mayor de 48 horas.

**Las trampas.** «Estudiar la posibilidad» no ordena nada. El plazo de 30 días no rige para la orden de tutela. El juez de tutela no se declara inhibido. La excusa del «alto volumen» no justifica la omisión.''',
'M33q15': '''**La regla.** El fallo puede impugnarse dentro de los tres días siguientes a su notificación, sin perjuicio de su cumplimiento inmediato (Decreto 2591, art. 31; CP, art. 86). En los plazos de días señalados en la ley no se cuentan los feriados ni los de vacancia (Ley 4 de 1913, art. 62).

**Interpretación.** Oportunidad y efecto son preguntas distintas: un recurso oportuno no suspende la orden, que debía cumplirse en las 48 horas fijadas.

**Paso a paso.** Notificación: martes 23 de marzo de 2027. Día 1: miércoles 24. Jueves 25 y viernes 26: festivos (Semana Santa). Sábado 27 y domingo 28: inhábiles. Día 2: lunes 29. Día 3: **martes 30 de marzo**. La impugnación es oportuna.

**En este caso.** La impugnación está en término, pero la EPS incumple el fallo al no autorizar la terapia. La procuradora debe ponerlo en conocimiento del juez para que aplique el art. 27.

**Las trampas.** Contar días calendario lleva a la extemporaneidad. La impugnación no tiene efecto suspensivo. La revisión de la Corte tampoco suspende el cumplimiento.''',
'M33q16': '''**La regla.** La Corte selecciona sin motivación los fallos que revisa; cualquier magistrado o el Defensor del Pueblo puede solicitar la revisión de un fallo excluido cuando aclare el alcance de un derecho o evite un perjuicio grave (Decreto 2591, art. 33). En la Procuraduría, solicitar ante la Corte la revisión de fallos de tutela es función del Procurador General (D. L. 262 de 2000, art. 7, num. 12).

**Interpretación.** El procurador judicial no tiene facultad propia de insistencia: su vía es un informe sustentado al Procurador General (y puede orientar al resguardo hacia la Defensoría).

**En este caso.** El fallo fue excluido y el procurador cree que la revisión aclararía el alcance de la consulta previa: lo ajustado es remitir el informe al Procurador General.

**Las trampas.** Insistir directamente excede su competencia. No procede tutela contra fallos de tutela (C-590 de 2005). La exclusión no tiene recurso de apelación. El número de familias es relleno.''',
'M33q17': '''**La regla.** La tutela contra providencias judiciales exige, antes de cualquier defecto, los requisitos generales de la C-590 de 2005, entre ellos que se hayan agotado todos los medios de defensa judicial al alcance del afectado, salvo que se trate de evitar un perjuicio irremediable.

**Interpretación.** La tutela no remedia la negligencia procesal: quien no apela sin justificación no puede usar la tutela como tercera instancia. Solo después de superar los requisitos generales se examinan las causales específicas.

**En este caso.** El apoderado no apeló, no hay explicación ni perjuicio irremediable. La tutela es improcedente, aunque el defecto fáctico alegado pudiera existir.

**Las trampas.** Invocar un defecto no basta. La inmediatez es solo uno de seis requisitos. Decir que la tutela «nunca» procede contra sentencias es falso: procede de manera excepcional. La firma digital del dictamen es relleno.''',
'M33q18': '''**La regla.** La C-590 de 2005 exige requisitos generales (relevancia constitucional, agotamiento de los medios, inmediatez, efecto decisivo de la irregularidad, identificación de hechos y derechos, que no sea un fallo de tutela) y al menos una causal específica. El defecto fáctico se presenta cuando el juez carece del apoyo probatorio que permita aplicar el supuesto legal en que sustenta la decisión.

**Interpretación.** Omitir una prueba legalmente aportada y decisiva, sin explicación, es un defecto fáctico típico. No es defecto orgánico, porque el juez era competente, ni procedimental absoluto, porque el trámite se siguió.

**En este caso.** No procedía casación (medios agotados), la tutela se presentó un mes después (plazo razonable), el derecho a la seguridad social tiene relevancia constitucional y la prueba omitida acreditaba las semanas faltantes. Procede por defecto fáctico.

**Las trampas.** La autonomía judicial no impide el control del defecto fáctico. Las etiquetas «orgánico» y «procedimental» son equivocadas. El oficio del accionante es relleno.''',
'M33q19': '''**La regla.** Entre las causales específicas de la C-590 de 2005 está el defecto material o sustantivo: el juez decide con base en normas inexistentes o inconstitucionales. Una norma declarada inexequible sale del ordenamiento.

**Interpretación.** El defecto se nombra por la naturaleza del error. Si el problema es la norma aplicada, es sustantivo; si es la prueba, fáctico; si es la competencia, orgánico; si hubo engaño de terceros, error inducido.

**En este caso.** El juez aplicó un artículo declarado inexequible seis meses antes. No había recursos, la tutela se presentó en tres semanas y el actor identificó el derecho y el error. El defecto es material o sustantivo.

**Las trampas.** No hubo engaño de la contraparte que explique el error. El defecto fáctico se refiere a las pruebas. El juez era competente, de modo que no hay defecto orgánico. El número de páginas es relleno.''',
'M33q20': '''**La regla.** Uno de los requisitos generales de la tutela contra providencias judiciales es que no se trate de sentencias de tutela (C-590 de 2005). Los fallos de tutela se impugnan ante el superior y luego se remiten a la Corte Constitucional para su eventual revisión (Decreto 2591, arts. 31 a 33).

**Interpretación.** El sistema cierra el debate de tutela con la revisión de la Corte. Permitir tutela contra tutela crearía cadenas interminables de procesos.

**En este caso.** La cooperativa ya tuvo dos instancias y el fallo está en la Corte para eventual revisión. La nueva tutela es improcedente.

**Las trampas.** Las causales específicas no se examinan si falla un requisito general. Haber agotado la impugnación no abre una tutela: el control es la revisión. La «acumulación» propuesta no existe en este escenario.''',
'M33q21': '''**La regla.** La autoridad debe cumplir el fallo sin demora. Si no lo hace dentro de las 48 horas, el juez se dirige al superior para que lo haga cumplir y abra proceso disciplinario; pasadas otras 48 horas, ordena abrir proceso contra el superior y adopta directamente las medidas. Puede sancionar por desacato al responsable y al superior, y mantiene la competencia hasta restablecer el derecho (Decreto 2591, art. 27).

**Interpretación.** El agente del Ministerio Público hace seguimiento al cumplimiento (función 8 de la OPEC) e interviene en el trámite (D. L. 262, art. 38, num. 2), pero la ejecución del fallo es del juez. Su papel es informar con pruebas y pedir que se aplique el art. 27 y, si procede, el incidente de desacato.

**En este caso.** Una semana sin transporte para 30 niños: el procurador informa al juez para que requiera al gobernador como superior.

**Las trampas.** Otra tutela por los mismos hechos es innecesaria y puede ser temeraria. Los estudios previos no suspenden el fallo. El procurador no ordena a la entidad: silla equivocada.''',
'M33q22': '''**La regla.** El desacato se sanciona por el mismo juez mediante trámite incidental (Decreto 2591, art. 52). La C-367 de 2014 declaró exequible el inciso primero en el entendido de que el incidente debe resolverse en el término del art. 86 de la Constitución, y en la motivación precisó que no deben transcurrir más de diez días desde su apertura. Los plazos legales de días excluyen feriados (Ley 4 de 1913, art. 62).

**Interpretación.** El incidente se rige por la misma urgencia de la tutela; su dilación prolonga la vulneración.

**Paso a paso.** Apertura: lunes 1 de marzo de 2027. Días hábiles: 2, 3, 4, 5, 8, 9, 10, 11, 12 y **15 de marzo** (décimo día). El 22 de marzo, festivo, cae después del vencimiento.

**En este caso.** El 5 de abril el término está vencido; la procuradora advierte al juez y pide decidir el incidente.

**Las trampas.** Sí hay término. Los 30 días y las 48 horas no son el plazo del incidente: las 48 horas son para cumplir el fallo (art. 27).''',
'M33q23': '''**La regla.** La SU-034 de 2018 precisó que el incidente de desacato busca el cumplimiento efectivo de la orden, no la sanción en sí; exige valorar la responsabilidad subjetiva (dolo o culpa, gestiones de cumplimiento) y factores objetivos como la complejidad de la orden o la imposibilidad. En la consulta, el superior puede adoptar medidas complementarias dentro de la parte resolutiva, sin reabrir el fondo.

**Interpretación.** El desacato no es responsabilidad objetiva. Ante una orden compleja que exige recursos de varias entidades, las gestiones serias y los avances probados pesan.

**En este caso.** El director gestionó presupuesto, contrató estudios y reubicó a 70 de 120 familias. El juez no valoró esa conducta. El procurador conceptúa revocar la sanción y ajustar las medidas para el cumplimiento.

**Las trampas.** Confirmar por el solo incumplimiento ignora la SU-034. Reubicar 70 de 120 no es cumplimiento total. En la consulta no se reabre el fondo del fallo. El tiempo en el cargo puede incidir en la culpa, pero no basta por sí solo.''',
'M33q24': '''**La regla.** Según la SU-034 de 2018, no hay desacato si la orden era imprecisa o si el obligado actuó de buena fe sin oportunidad real de cumplir; sí lo hay cuando la orden es clara, identifica al obligado y este no despliega gestión alguna sin justificación. La sanción busca el cumplimiento y no lo sustituye.

**Interpretación.** El mismo criterio que protege al director diligente frente a una orden compleja sanciona a quien, con una orden simple y precisa, simplemente no actúa.

**En este caso.** Tres meses, ninguna gestión, ninguna respuesta a los requerimientos y ninguna imposibilidad alegada. Hay responsabilidad subjetiva: se confirma la sanción y la EPS sigue obligada a entregar los insumos.

**Las trampas.** El desacato no está reservado a órdenes complejas. Las sanciones de arresto y multa recaen en la persona responsable del cumplimiento. La sanción no libera de cumplir. El logotipo es relleno. Compare con el caso de la orden compleja cumplida en parte.''',
'M33q25': '''**La regla.** En la T-025 de 2004 la Corte valoró, para declarar un estado de cosas inconstitucional: la vulneración masiva y generalizada de varios derechos que afecta a un número significativo de personas; la omisión prolongada de las autoridades; prácticas inconstitucionales, como exigir la tutela para acceder a la protección; la no expedición de medidas legislativas, administrativas o presupuestales; un problema social que exige la intervención de varias entidades y un esfuerzo presupuestal adicional, y la congestión judicial que causaría que todos acudieran a la tutela.

**Interpretación.** Es una constatación estructural, no una suma de fallos ni una imputación individual. El número de tutelas es solo un indicio relacionado con la congestión.

**En este caso.** El informe debe documentar la magnitud de la vulneración, la omisión prolongada y la falta de medidas coordinadas.

**Las trampas.** No existe un umbral de fallos. No es un juicio disciplinario. La existencia de una ley no impide el estado de cosas si persisten la omisión y la falta de medidas eficaces. El plazo del informe es relleno.''',
'M33q26': '''**La regla.** El juez de tutela mantiene la competencia hasta que esté completamente restablecido el derecho (Decreto 2591, art. 27). En el Auto 185 de 2004, de seguimiento a la T-025 de 2004, la Corte reafirmó esa competencia y pidió a la Procuraduría y a la Defensoría analizar la información del Gobierno y conceptuar si el cumplimiento era bajo, medio o alto, como elemento de juicio para que la Sala decidiera. La Procuraduría puede exigir información a los servidores públicos (CP, art. 277, num. 9).

**Interpretación.** En las órdenes complejas el órgano de control aporta evaluación técnica y verificable; la decisión sobre el incumplimiento es del juez.

**En este caso.** La procuradora recauda información del municipio y valora el grado de cumplimiento con criterios verificables para el informe que la delegada enviará a la Corte.

**Las trampas.** La competencia de la Corte no impide pedir información; al contrario, la Corte pidió el concepto. La Procuraduría no sanciona por desacato. Reenviar el informe del alcalde sin valorarlo no cumple lo pedido. Los corregimientos son relleno.''',
'M33q27': '''**La regla.** Los procuradores judiciales intervienen en el trámite especial de tutela cuando sea necesario en defensa del orden jurídico, del patrimonio público o de los derechos y garantías fundamentales (D. L. 262 de 2000, art. 38, num. 2; CP, art. 277, num. 7).

**Interpretación.** «Cuando sea necesario» obliga a priorizar con criterio: el agente concentra su intervención donde está en juego el patrimonio público, el orden jurídico o derechos fundamentales en riesgo serio.

**En este caso.** Una tutela que pretende un pago de 900 millones sin acta de recibo amenaza el patrimonio público y usa la tutela para una controversia contractual. Allí la intervención es necesaria; las peticiones ya contestadas pueden quedar sin intervención activa.

**Las trampas.** No hay deber de intervenir con igual intensidad en todo. Decir que lo contractual «nunca» compromete el patrimonio es falso. Intervenir solo en las peticiones invierte la prioridad. El número de sustanciadores es relleno.''',
'M33q28': '''**La regla.** La tutela no procede contra actos de carácter general, impersonal y abstracto (Decreto 2591, art. 6, num. 5). El control de legalidad de esos actos es la nulidad (CPACA, art. 137). Si hubiera un acto de aplicación concreto y un perjuicio irremediable, el análisis sería distinto.

**Interpretación.** El decreto rige para todo el municipio, no se dirige a personas determinadas y los comerciantes no señalan ningún acto concreto en su contra ni una situación de urgencia.

**En este caso.** La procuradora conceptúa la improcedencia; los comerciantes pueden demandar la nulidad del decreto.

**Las trampas.** Restringir una actividad no vulnera por sí mismo derechos fundamentales. Una caída de ventas no es un perjuicio irremediable. La acción de cumplimiento no sirve para controlar la legalidad de un decreto: busca hacer cumplir normas. Las cifras de ventas y el estudio son relleno.''',
}

ENSAYOS = [E('P33', 'g2', 'Una tutela de principio a fin: del escrito de la madre al incidente de desacato', ['M33'], 8, '''
La tutela llega al despacho del procurador judicial como un expediente que se mueve rápido: diez días para fallar, tres para impugnar, 48 horas para cumplir. El agente del Ministerio Público no es parte ni juez; interviene **cuando es necesario** para defender el orden jurídico, el patrimonio público o los derechos fundamentales (Decreto Ley 262 de 2000, art. 38, num. 2; CP, art. 277, num. 7). Esta lectura sigue un caso completo con el método **hechos → problema jurídico → norma y jurisprudencia → valoración probatoria → decisión**.

## Los hechos

En Valledupar, Rosa Mendoza presenta el lunes 1 de febrero de 2027 una tutela a favor de su hija Sara, de nueve años, con parálisis cerebral. La EPS niega una silla de ruedas a la medida y sesiones de fisioterapia que ordenó la fisiatra tratante, con el argumento de que «no están en el plan». La madre anexa la orden médica, la historia clínica y una carta de la escuela que informa que Sara no ha podido asistir desde hace un mes porque la silla anterior se rompió. El juzgado admite la tutela y notifica a la Procuraduría Judicial I de familia.

## Primer problema: ¿procede la tutela?

**Legitimación.** Sara es menor de edad; la madre actúa como su representante legal (Decreto 2591, art. 10). No hay discusión.

**Subsidiariedad.** La EPS dirá que existen otros mecanismos. Pero el otro medio se aprecia en concreto, en cuanto a su eficacia, atendiendo a las circunstancias del solicitante (art. 6, num. 1). Una niña con discapacidad que no puede ir a la escuela no puede esperar un proceso ordinario: el medio es ineficaz para ella.

**Inmediatez.** La silla se rompió hace un mes y la negativa es reciente: el plazo es razonable (SU-961 de 1999).

**Objeto.** Se trata de derechos fundamentales individuales (salud, educación, dignidad de una niña), no de un derecho colectivo, y el daño no se ha consumado: la protección aún es útil (art. 6, nums. 3 y 4).

**Conclusión parcial:** la tutela procede como mecanismo definitivo.

## Segundo problema: ¿hay que esperar diez días?

El juez falla dentro de los diez días siguientes a la solicitud (CP, art. 86; Decreto 2591, art. 29). Pero el art. 7 permite, desde la presentación de la solicitud, cuando el juez lo considere necesario y urgente, ordenar lo que considere procedente para que el fallo no sea ilusorio. La procuradora valora la prueba: la carta de la escuela muestra una afectación actual y continua. Pide como medida provisional que la EPS entregue en préstamo una silla estándar mientras se decide. El juez la decreta el miércoles 3 de febrero.

## Tercer problema: la entrega parcial

El 8 de febrero la EPS autoriza las fisioterapias, pero no la silla a la medida, y pide declarar **hecho superado**. La procuradora responde con la SU-522 de 2019: el hecho superado exige satisfacción **completa** de lo pedido. La silla sigue pendiente, de modo que el juez debe fallar de fondo. Si Sara hubiera sufrido una lesión irreversible por la falta de la silla durante el trámite, la figura sería el daño consumado, y aun así el juez tendría que pronunciarse de fondo.

## La intervención en el fallo

La procuradora propone una orden con contenido concreto (art. 29): entregar la silla a la medida según la prescripción, en un plazo que no exceda de 48 horas para iniciar el trámite de suministro, con informe al juzgado. El fallo no puede ser inhibitorio ni limitarse a «exhortar». El juez concede la tutela el jueves 11 de febrero de 2027 y lo notifica ese mismo día.

## Cuarto problema: la impugnación

La EPS impugna el martes 16 de febrero. Los plazos de días que señala la ley excluyen feriados y días de vacancia (Ley 4 de 1913, art. 62). Desde la notificación del jueves 11, los tres días hábiles son el viernes 12, el lunes 15 y el martes 16: la impugnación es **oportuna**. Pero la impugnación **no suspende el cumplimiento** (art. 31). La EPS anuncia que esperará la segunda instancia: eso es incumplir.

## Quinto problema: el incumplimiento

Vencidas las 48 horas sin entrega, la procuradora informa al juez con pruebas (la madre aporta un acta de visita a la EPS). El art. 27 traza la ruta: el juez se dirige al superior del responsable para que haga cumplir y abra proceso disciplinario; pasadas otras 48 horas, ordena abrir proceso contra el superior y adopta directamente las medidas. Además puede sancionar por desacato.

El juez abre el incidente el lunes 1 de marzo. Por la C-367 de 2014 debe resolverlo en el término del art. 86, diez días desde la apertura: a más tardar el 15 de marzo.

## Sexto problema: ¿sancionar?

La SU-034 de 2018 exige valorar la **responsabilidad subjetiva**. Aquí la orden es simple y precisa, identifica a la obligada y la EPS no acreditó ninguna gestión ni imposibilidad. La procuradora conceptúa que hay desacato. Si, en cambio, la orden hubiera sido compleja y la EPS hubiera probado gestiones serias y avances, el concepto sería revocar la sanción y ajustar las medidas. La sanción (arresto hasta de seis meses y multa hasta de 20 salarios mínimos mensuales, art. 52) se consulta al superior, que decide en tres días, y **no libera** de cumplir.

## Lo que el agente no hace

No ordena a la EPS, no ejecuta el fallo, no presenta una tutela nueva por los mismos hechos (sería temeraria, art. 38) y, si la Corte no selecciona el fallo y cree que la revisión es necesaria, no insiste por sí mismo: remite un informe al Procurador General, a quien corresponde solicitar la revisión (D. L. 262, art. 7, num. 12).

## La decisión, en una línea

**Procedencia apreciada en concreto, medida provisional pedida a tiempo, orden precisa de 48 horas, vigilancia del cumplimiento por la ruta del art. 27 y concepto en el desacato con base en la culpa: esa es la intervención del Ministerio Público en la tutela.**
''')]
