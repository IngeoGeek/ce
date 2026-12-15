# -*- coding: utf-8 -*-
"""Módulo M34 · Acciones populares, de grupo y de cumplimiento. Fuentes leídas el 15 dic. 2026:
https://cancilleria.gov.co/normograma/compilacion/docs/ley_0472_1998.htm (arts. 2 a 5, 9 a 30, 33 a 42, 44, 46 a 56, 61, 65, 66 y 70, con notas de inexequibilidad y derogatoria);
https://cancilleria.gov.co/normograma/compilacion/docs/ley_1425_2010.htm;
https://www.corteconstitucional.gov.co/relatoria/2008/C-116-08.htm;
https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr003.htm (arts. 144, 145, 146 y 161, nums. 3 y 4);
https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr004.htm (art. 164, num. 2, lit. h);
https://apps.procuraduria.gov.co/Normograma/compilacion/docs/ley_0393_1997.htm (arts. 1 a 30);
https://cancilleria.gov.co/normograma/compilacion/docs/decreto_0262_2000.htm (art. 38);
https://cancilleria.gov.co/normograma/compilacion/docs/ley_0004_1913.htm (arts. 59 y 62).
Casos y textos propios. Fechas calculadas con tools/festivos.py."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

LIB = [
 LB("L472", "Ley 472 de 1998 (acciones populares y de grupo)", "Procedencia, trámite, pacto de cumplimiento, sentencia, desacato y acción de grupo", "Cancillería · Normograma",
    "https://cancilleria.gov.co/normograma/compilacion/docs/ley_0472_1998.htm",
    [("Art. 3", "Acciones de grupo: las interpuestas por un número plural o un conjunto de personas que reúnen condiciones uniformes respecto de una misma causa que originó perjuicios individuales; se ejercen exclusivamente para obtener el reconocimiento y pago de la indemnización de perjuicios (la frase sobre los elementos de la responsabilidad fue declarada inexequible)."),
     ("Art. 9", "Las acciones populares proceden contra toda acción u omisión de las autoridades públicas o de los particulares que hayan violado o amenacen violar los derechos e intereses colectivos."),
     ("Art. 10", "Cuando la amenaza proviene de la administración, no es necesario interponer previamente los recursos administrativos para presentar la acción popular."),
     ("Arts. 15 y 16", "Conoce la jurisdicción de lo contencioso administrativo de las acciones originadas en actos, acciones u omisiones de entidades públicas y de particulares que desempeñen funciones administrativas; en los demás casos, la jurisdicción ordinaria civil. En primera instancia conocen los jueces administrativos y los jueces civiles del circuito; es competente el del lugar de los hechos o el del domicilio del demandado, a elección del actor."),
     ("Art. 20", "El juez decide sobre la admisión dentro de los tres días hábiles siguientes; si la demanda tiene defectos, la inadmite para que se corrija en tres días, y si no se corrige, la rechaza."),
     ("Art. 21 (Ministerio Público)", "Si la demanda no la promovió el Ministerio Público, se le comunica el auto admisorio para que intervenga como parte pública en defensa de los derechos e intereses colectivos; también se comunica a la entidad administrativa encargada de proteger el derecho afectado."),
     ("Arts. 22 y 23", "Traslado de diez días al demandado, con la advertencia de que la decisión se proferirá en los 30 días siguientes al vencimiento del traslado. Solo pueden proponerse excepciones de mérito y las previas de falta de jurisdicción y cosa juzgada, que se resuelven en la sentencia."),
     ("Art. 25", "Antes de notificar la demanda o en cualquier estado del proceso, el juez puede decretar medidas previas: ordenar la inmediata cesación de las actividades que puedan originar o hayan causado el daño; ordenar los actos necesarios cuando la conducta sea omisiva; exigir caución al demandado; ordenar con cargo al Fondo los estudios necesarios. Si la amenaza viene de una omisión, ordena el cumplimiento inmediato de la acción necesaria y, ante peligro inminente, puede ordenar que la ejecute el actor o la comunidad a costa del demandado. Las medidas no suspenden el proceso."),
     ("Art. 26", "Contra el auto que decreta medidas proceden reposición y apelación, en efecto devolutivo, que se resuelven en cinco días; la oposición solo procede para evitar mayores perjuicios al derecho colectivo, perjuicios ciertos e inminentes al interés público o perjuicios al demandado que le hagan prácticamente imposible cumplir un fallo desfavorable, y quien la alega debe probarla."),
     ("Art. 27 (detalle)", "El juez cita a las partes y al Ministerio Público a audiencia especial dentro de los tres días siguientes al vencimiento del traslado; la intervención del Ministerio Público y de la entidad responsable es obligatoria; la inasistencia de los funcionarios competentes es causal de mala conducta sancionable con destitución; con justa causa probada se fija nueva fecha entre el quinto y el décimo día, sin otro aplazamiento. El pacto determina la forma de protección y, de ser posible, el restablecimiento de las cosas a su estado anterior; el juez lo revisa en cinco días y corrige los vicios de ilegalidad con el consentimiento de las partes. La audiencia es fallida si no comparece la totalidad de las partes, si no se formula proyecto o si las partes no aceptan las correcciones; en ese caso se ordenan pruebas. La aprobación es por sentencia, cuya parte resolutiva se publica en un diario de amplia circulación a costa de las partes; el juez conserva la competencia y puede designar un auditor."),
     ("Art. 28", "Sin acuerdo en la audiencia, o no efectuada por ausencia de las partes, el juez decreta las pruebas, que se practican en 20 días prorrogables por otros 20."),
     ("Art. 34", "La sentencia que acoge las pretensiones puede contener una orden de hacer o de no hacer, condenar al pago de perjuicios a favor de la entidad pública no culpable que tenga a su cargo el derecho colectivo y exigir las conductas necesarias para volver las cosas al estado anterior; señala un plazo prudencial para iniciar y culminar el cumplimiento; el juez conserva la competencia y puede conformar un comité de verificación con el juez, las partes, la entidad encargada de velar por el derecho, el Ministerio Público y una organización no gubernamental."),
     ("Arts. 37 y 38", "La sentencia de primera instancia es apelable. Solo se condena al demandante a sufragar honorarios, gastos y costos cuando la acción sea temeraria o de mala fe; por mala fe de cualquier parte puede imponerse multa hasta de 20 salarios mínimos mensuales."),
     ("Arts. 39 y 40", "Regulaban el incentivo económico para el actor popular; fueron derogados por el art. 1 de la Ley 1425 de 2010."),
     ("Art. 41", "Desacato: multa hasta de 50 salarios mínimos mensuales, conmutable en arresto hasta de seis meses; la impone la misma autoridad que profirió la orden, mediante trámite incidental, y se consulta al superior jerárquico, que decide en tres días si la revoca; la consulta se hace en efecto devolutivo."),
     ("Arts. 46 y 47", "El grupo debe estar integrado al menos por 20 personas (exequible en el entendido de que no se requiere que 20 personas instauren la demanda, C-116 de 2008). La acción de grupo se promueve dentro de los dos años siguientes a la fecha en que se causó el daño o cesó la acción vulnerante causante del mismo."),
     ("Arts. 48 y 49", "Son titulares las personas que hubieren sufrido un perjuicio individual; el Defensor del Pueblo y los personeros pueden interponerla en nombre de cualquier persona que se lo solicite o que se encuentre en desamparo o indefensión, y son parte con los agraviados. El actor representa a las demás personas sin necesidad de poder. Las acciones de grupo se ejercen por conducto de abogado."),
     ("Arts. 50 a 53", "Jurisdicción contencioso administrativa si la causa proviene de entidades públicas o particulares con funciones administrativas; si no, la civil. Conocen en primera instancia los jueces administrativos y los civiles del circuito. La demanda incluye el estimativo del valor de los perjuicios. El juez decide la admisión en diez días hábiles; si no la presentó el Defensor del Pueblo, se le notifica personalmente el auto admisorio para que intervenga cuando lo considere conveniente."),
     ("Arts. 55, 56, 61, 65 y 66", "Los afectados pueden integrarse al grupo antes de la apertura a pruebas o dentro de los 20 días siguientes a la publicación de la sentencia; la exclusión se pide dentro de los cinco días siguientes al vencimiento del traslado; el juez convoca de oficio a conciliación; la sentencia fija una indemnización colectiva que se entrega al Fondo para la Defensa de los Derechos e Intereses Colectivos; la sentencia hace cosa juzgada para las partes y para quienes no se excluyeron.")],
    vig="Art. 11: el término de cinco años fue declarado inexequible; arts. 39 y 40 derogados por la Ley 1425 de 2010; arts. 27 y 35 condicionalmente exequibles; art. 46 condicionado por la C-116 de 2008.", v=True),
 LB("L1425", "Ley 1425 de 2010 (29 de diciembre)", "Deroga los incentivos de la acción popular", "Cancillería · Normograma",
    "https://cancilleria.gov.co/normograma/compilacion/docs/ley_1425_2010.htm",
    [("Art. 1", "Deróguense los artículos 39 y 40 de la Ley 472 de 1998."),
     ("Art. 2", "Rige a partir de su promulgación (Diario Oficial 47.937 del 29 de diciembre de 2010).")], v=True),
 LB("C116", "Corte Constitucional, sentencia C-116 de 2008 (13 de febrero)", "Número mínimo del grupo en la acción de grupo", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2008/C-116-08.htm",
    [("Decisión", "Declaró exequible el inciso del art. 46 de la Ley 472 de 1998 sobre el grupo de al menos veinte personas, en el entendido de que no se requiere conformar un número de veinte personas que instauren la demanda: basta que un integrante actúe a nombre del grupo y señale los criterios que permitan identificarlo; el número es un requisito de admisión de la demanda.")], v=True),
 LB("L1437P2", "Ley 1437 de 2011 (CPACA), medios de control colectivos", "Arts. 144, 145 y 164, num. 2, lit. h", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr003.htm",
    [("Art. 144 (alcance)", "Cuando la vulneración de los derechos colectivos proviene de un acto administrativo o de un contrato, el juez puede adoptar las medidas que hagan cesar la amenaza o la vulneración, sin que en uno u otro evento pueda anular el acto o el contrato."),
     ("Art. 145", "Reparación de los perjuicios causados a un grupo: cualquier persona perteneciente a un número plural o a un conjunto de personas que reúnan condiciones uniformes respecto de una misma causa que les originó perjuicios individuales puede solicitar la declaratoria de responsabilidad patrimonial del Estado y el reconocimiento de la indemnización. Si el daño proviene de un acto administrativo de carácter particular que afecte a veinte o más personas individualmente determinadas, puede solicitarse su nulidad si es necesaria para determinar la responsabilidad, siempre que algún integrante del grupo haya agotado el recurso administrativo obligatorio."),
     ("Art. 164, num. 2, lit. h", "La reparación de perjuicios causados a un grupo debe demandarse dentro de los dos años siguientes a la fecha en que se causó el daño; si el daño proviene de un acto administrativo y se pretende su nulidad, la demanda con esa solicitud debe presentarse dentro de los cuatro meses siguientes a la comunicación, notificación, ejecución o publicación del acto.")],
    nota="Partes pr003 y pr004 del normograma de la Cancillería (última actualización de la página: 31 de julio de 2019; la Ley 2080 de 2021 no modificó los arts. 144 y 145).", v=True),
 LB("L393", "Ley 393 de 1997 (acción de cumplimiento)", "Objeto, competencia, trámite y fallo", "Procuraduría · Normograma",
    "https://apps.procuraduria.gov.co/Normograma/compilacion/docs/ley_0393_1997.htm",
    [("Art. 1", "Toda persona puede acudir ante la autoridad judicial para hacer efectivo el cumplimiento de normas aplicables con fuerza material de ley o de actos administrativos."),
     ("Art. 3", "Conocen en primera instancia los jueces administrativos del domicilio del accionante y en segunda instancia el tribunal del departamento."),
     ("Arts. 5 y 6", "La acción se dirige contra la autoridad a la que corresponda el cumplimiento; también procede contra particulares que actúen o deban actuar en ejercicio de funciones públicas, solo para el cumplimiento de estas."),
     ("Art. 7", "La acción de cumplimiento puede ejercitarse en cualquier tiempo, como regla general."),
     ("Art. 8 (excepción)", "Se puede prescindir de la reclamación previa cuando cumplirla genere el inminente peligro de sufrir un perjuicio irremediable, lo que debe sustentarse en la demanda."),
     ("Art. 10", "La solicitud contiene, entre otros, la norma incumplida, los hechos, la autoridad renuente, la prueba de la renuencia y la manifestación bajo juramento de no haber presentado otra solicitud respecto de los mismos hechos ante otra autoridad."),
     ("Arts. 15 y 19", "Si hay prueba del incumplimiento y de la violación grave o inminente de un derecho, el juez puede ordenar el cumplimiento prescindiendo de consideraciones formales. Si el demandado cumple durante el trámite, este se da por terminado, con condena en costas."),
     ("Art. 21", "El fallo identifica al solicitante, determina la obligación incumplida y la autoridad renuente, y ordena cumplir en un plazo que no puede exceder de diez días hábiles desde la ejecutoria, salvo que se motive uno mayor; ordena investigar las responsabilidades a que haya lugar y, si procede, condena en costas."),
     ("Art. 24", "La acción de cumplimiento no tiene fines indemnizatorios; los perjuicios se reclaman por las vías ordinarias, y la acción no revive los términos para ello."),
     ("Arts. 25, 27 y 29", "La autoridad renuente debe cumplir el fallo sin demora; si no, el juez se dirige al superior y puede sancionar por desacato, que impone el mismo juez por trámite incidental. El superior decide la impugnación en diez días.")],
    vig="El normograma marca inexequibles apartes de los arts. 2, 3, 5, 8 («para el accionante») y 28.", v=True),
]

PACK = MOD('M34', '34', 'Acciones populares, de grupo y de cumplimiento',
  'Derechos colectivos, reclamación previa, legitimación del Ministerio Público, medidas cautelares, pacto de cumplimiento, sentencia y comité de verificación, desacato, acción de grupo (20 personas, dos años) y acción de cumplimiento (renuencia, improcedencia y fallo)',
  '#E3F4F7', 'oficial', [3, 6, 8],
  'Función 3 (interponer acciones en defensa del orden jurídico, los derechos, el ambiente y el patrimonio público), función 6 (acciones constitucionales) y función 8 (seguimiento al cumplimiento de sentencias)', 4,
  [L('M34l1', 'Acción popular: qué protege, quién demanda y qué se exige antes', '''
La acción popular protege **derechos e intereses colectivos**: evita el daño contingente, hace cesar el peligro o la amenaza y restituye las cosas a su estado anterior cuando es posible (Ley 472 de 1998, art. 2). Procede contra acciones u omisiones de autoridades **o de particulares** (art. 9).

**Derechos colectivos (art. 4, entre otros):** ambiente sano, moralidad administrativa, equilibrio ecológico, espacio público, patrimonio público y cultural, seguridad y salubridad públicas, acceso a infraestructura y a servicios públicos, libre competencia, prevención de desastres, desarrollo urbano ordenado y derechos de consumidores y usuarios.

| Punto | Regla |
|---|---|
| **Titulares (art. 12)** | Toda persona; ONG y organizaciones cívicas; entidades públicas de control, intervención o vigilancia **siempre que la amenaza no se haya originado en su acción u omisión**; el Procurador General, el Defensor y los personeros, en lo de su competencia; alcaldes y servidores con ese deber |
| **El procurador judicial** | Puede **interponer** la acción popular (D. L. 262 de 2000, art. 38, num. 1) |
| **Caducidad (art. 11)** | Mientras **subsista la amenaza** (los cinco años fueron declarados inexequibles) |
| **Recursos administrativos (art. 10)** | No hay que agotarlos |
| **Reclamación previa (CPACA, arts. 144 y 161, num. 4)** | Antes de demandar se pide a la autoridad o al particular que adopte las medidas; si no responde en **15 días** o se niega, se demanda. Se omite ante el **inminente peligro de un perjuicio irremediable**, que se sustenta en la demanda |
| **Jurisdicción (arts. 15 y 16)** | Administrativa si hay entidad pública o particular con funciones administrativas; si no, **civil**. Juez del lugar de los hechos o del domicilio del demandado, a elección del actor |
| **Límite (CPACA, art. 144)** | El juez adopta medidas para hacer cesar la amenaza, **sin poder anular el acto o el contrato** |
| **Incentivo** | **Derogado** (Ley 1425 de 2010, que derogó los arts. 39 y 40) |

**Cómo decide el procurador.** Primero identifica el derecho colectivo y quién lo amenaza; luego, si debe hacer la reclamación o si hay perjuicio irremediable que sustentar; si lo que se busca es anular un contrato o un acto, combina la acción popular con el medio de control que corresponda (nulidad absoluta del contrato, nulidad del acto), que el art. 38 del D. L. 262 también le permite.

> Para recordarlo: **colectivo + reclamación de 15 días (salvo perjuicio irremediable) + juez sin poder anular + sin incentivo.**
''', rec='Art. 4: derechos colectivos. Art. 12: la entidad de control que causó la amenaza no demanda. Art. 11: mientras subsista la amenaza. CPACA 144: reclamación de 15 días y no se anulan actos ni contratos. Ley 1425: sin incentivo.', trampa='Pedir en la acción popular la nulidad de un contrato, o aplicar la caducidad de cinco años que la Corte retiró.', fuentes=['L472', 'L1437P2', 'L1425', 'D262J', 'CPDER']),
   L('M34l2', 'Trámite de la acción popular: el Ministerio Público, el pacto de cumplimiento y la sentencia', '''
**Admisión y notificación.** El juez decide en tres días hábiles; si hay defectos, tres días para corregir (art. 20). Si el Ministerio Público no es el actor, **se le comunica el auto admisorio para que intervenga como parte pública** en defensa de los derechos colectivos (art. 21). Traslado de diez días; solo excepciones de mérito y las previas de falta de jurisdicción y cosa juzgada, que se resuelven en la sentencia (arts. 22 y 23).

**Medidas cautelares (art. 25).** Antes de notificar la demanda o en cualquier estado: cesación inmediata de actividades, ejecución de actos necesarios frente a omisiones, caución, estudios con cargo al Fondo. Ante omisión y peligro inminente, el juez puede ordenar que el actor o la comunidad ejecuten la acción **a costa del demandado**. Los recursos contra las medidas van en **efecto devolutivo** (art. 26).

**Pacto de cumplimiento (art. 27):**

| Punto | Regla |
|---|---|
| Asistencia | Del **Ministerio Público y de la entidad responsable: obligatoria**; la inasistencia de los funcionarios competentes es causal de mala conducta |
| Contenido | La forma de protección del derecho y el restablecimiento de las cosas, de ser posible |
| Control | El juez lo revisa en **cinco días** y corrige los vicios de ilegalidad con el consentimiento de las partes |
| Fallida | Si no comparece la totalidad de las partes, si no hay proyecto o si no se aceptan las correcciones: se decretan pruebas (art. 28) |
| Aprobación | Por sentencia publicada; el juez conserva competencia y puede designar un **auditor** |

**Qué controla el agente en el pacto:** que haya obligaciones concretas, plazos y responsables verificables; que proteja de verdad el derecho colectivo; que no incluya pagos al actor (el incentivo está derogado) ni renuncias ilegales; que la entidad responsable tenga competencia para lo que promete.

**Sentencia (art. 34).** Órdenes de hacer o no hacer; perjuicios **a favor de la entidad pública no culpable** que tenga a su cargo el derecho; conductas para volver las cosas al estado anterior; **plazo prudencial**; **comité de verificación** con el juez, las partes, la entidad encargada, el **Ministerio Público** y una ONG.

**Desacato (art. 41).** Multa hasta de **50 salarios mínimos mensuales**, conmutable en arresto hasta de seis meses; trámite incidental ante el mismo juez; consulta al superior en tres días, **en efecto devolutivo**. Costas al actor solo si fue temerario o de mala fe (art. 38).

> Para recordarlo: **parte pública desde el admisorio, asistencia obligatoria al pacto, cinco días para revisarlo, comité con el Ministerio Público, desacato de 50 salarios.**
''', rec='Art. 21: el MP interviene como parte pública. Art. 27: asistencia obligatoria; fallida sin todas las partes; revisión en cinco días. Art. 34: comité de verificación con el MP. Art. 41: 50 SMLMV, consulta en efecto devolutivo.', trampa='Confundir el desacato popular (50 salarios, consulta en efecto devolutivo) con el de la tutela (20 salarios), o aceptar un pacto sin plazos ni responsables.', fuentes=['L472', 'L1425']),
   L('M34l3', 'Acción de grupo (reparación de los perjuicios causados a un grupo)', '''
La acción de grupo la ejercen personas que reúnen **condiciones uniformes respecto de una misma causa** que les originó **perjuicios individuales**, y su objeto es **exclusivamente indemnizatorio** (Ley 472, art. 3). En el CPACA se llama **reparación de los perjuicios causados a un grupo** (art. 145).

| Punto | Regla | Fuente |
|---|---|---|
| Número | Al menos **20 personas**; no tienen que demandar las 20: basta que un integrante actúe a nombre del grupo y dé los criterios para identificarlo | Art. 46; C-116 de 2008 |
| Caducidad | **Dos años** desde que se causó el daño **o cesó la acción vulnerante** | Art. 47 |
| CPACA | Dos años desde que se causó el daño; si se pide la **nulidad del acto** que causó el daño, **cuatro meses** | CPACA, art. 164, num. 2, lit. h |
| Nulidad del acto | Si el daño proviene de un acto particular que afecta a 20 o más personas determinadas, puede pedirse su nulidad si es necesaria, **siempre que algún integrante haya agotado el recurso obligatorio** | CPACA, art. 145 |
| Titulares | Los afectados; el **Defensor del Pueblo y los personeros** en nombre de quien lo solicite o esté en desamparo | Art. 48 |
| Abogado | Obligatorio | Art. 49 |
| Admisión | Diez días hábiles; se notifica al **Defensor del Pueblo** si no es el actor | Art. 53 |
| Integración y exclusión | Integrarse antes de la apertura a pruebas o en los 20 días siguientes a la publicación de la sentencia; excluirse en cinco días tras el traslado | Arts. 55 y 56 |
| Sentencia | Indemnización **colectiva** entregada al Fondo para la Defensa de los Derechos e Intereses Colectivos; cosa juzgada para quienes no se excluyeron | Arts. 65 y 66 |

**¿Y el procurador judicial?** La Ley 472 no lo enumera entre quienes pueden **presentar** la acción de grupo (art. 48), y el art. 38 del D. L. 262 le atribuye interponer acciones populares, de tutela y de cumplimiento, entre otras, no la de grupo. Su papel es **orientar** a los afectados (abogado, Defensoría, personería) e **intervenir** en el proceso como sujeto procesal especial en defensa del orden jurídico y del patrimonio público (CPACA, art. 303).

**Popular o grupo.** Si se pide **prevenir, hacer cesar o restablecer** un derecho colectivo, es popular; si se pide **pagar perjuicios individuales**, es grupo. El mismo hecho puede dar lugar a ambas.

> Para recordarlo: **grupo = 20, dos años, abogado, indemnización; la nulidad del acto, en cuatro meses.**
''', rec='Grupo: perjuicios individuales de 20 o más, uno puede demandar por todos (C-116/08), dos años desde el daño o la cesación, abogado, Defensor y personeros como actores, indemnización colectiva al Fondo.', trampa='Creer que deben firmar 20 demandantes, o que el procurador judicial puede presentar la acción de grupo a nombre de las víctimas.', fuentes=['L472', 'C116', 'L1437P2', 'D262J']),
   L('M34l4', 'Acción de cumplimiento (Ley 393 de 1997)', '''
La acción de cumplimiento (CP, art. 87) permite pedir al juez que haga efectivo el cumplimiento de **normas con fuerza material de ley o de actos administrativos** (Ley 393, art. 1; CPACA, art. 146).

| Punto | Regla | Ley 393 |
|---|---|---|
| Titulares | Cualquier persona; también servidores públicos, en especial el Procurador General, el Defensor del Pueblo y los contralores, y organizaciones sociales y ONG | Art. 4 |
| Contra quién | La autoridad a la que corresponde el cumplimiento; particulares solo en ejercicio de funciones públicas | Arts. 5 y 6 |
| Caducidad | En cualquier tiempo, como regla general | Art. 7 |
| **Renuencia** | Pedir antes el cumplimiento y que la autoridad se ratifique en el incumplimiento o **no conteste en diez días**; se omite si cumplir el requisito genera el **inminente peligro de un perjuicio irremediable**, que se sustenta en la demanda | Art. 8 |
| **Improcedencia** | Si el derecho puede garantizarse por **tutela** (el juez le da ese trámite); si hay o hubo **otro instrumento judicial**, salvo perjuicio grave e inminente; para normas que **establezcan gastos** | Art. 9 |
| Admisión | Tres días; corrección en dos; **sin prueba de la renuencia se rechaza de plano** | Art. 12 |
| Fallo | Dentro de los 20 días siguientes a la admisión; orden de cumplir en un plazo que **no exceda de diez días hábiles** desde la ejecutoria, salvo motivación | Arts. 13 y 21 |
| Sin indemnización | No tiene fines indemnizatorios | Art. 24 |
| Cumplimiento durante el trámite | Terminación con costas | Art. 19 |
| Impugnación | Tres días; **efecto suspensivo**, salvo perjuicio irremediable; el superior decide en diez días | Arts. 26 y 27 |
| Desacato | Trámite incidental ante el mismo juez | Art. 29 |

**Cómputo.** Los «diez días» de la renuencia son días hábiles (Ley 4 de 1913, art. 62). Si la autoridad responde negando antes del vencimiento, la renuencia queda constituida en ese momento.

**El agente del Ministerio Público.** Puede ser **actor** (art. 4; D. L. 262, art. 38, num. 1), y entonces también debe constituir la renuencia; o **intervenir** cuando la acción la presenta otro. Antes de demandar revisa tres filtros: ¿hay un deber concreto en una norma o acto?, ¿se pidió el cumplimiento y pasaron diez días hábiles?, ¿es un gasto, un asunto de tutela o hay otro medio?

> Para recordarlo: **norma + renuencia de diez días hábiles − gastos − tutela − otro medio = cumplimiento; fallo de diez días hábiles, sin indemnización.**
''', rec='Renuencia: solicitud y diez días hábiles (salvo perjuicio irremediable). No procede para gastos, ni si cabe tutela (se tramita como tal), ni si hay otro medio. Fallo: plazo de hasta diez días hábiles; sin indemnización; impugnación con efecto suspensivo.', trampa='Exigir con acción de cumplimiento la ejecución de una partida presupuestal, o demandar antes de que venzan los diez días sin respuesta.', fuentes=['L393', 'L1437P2', 'CPDER', 'D262J'])],
  T('Acciones populares, de grupo y de cumplimiento',
    T('!Popular', 'derechos colectivos (art. 4)', 'reclamación de 15 días (CPACA 144)', 'mientras subsista la amenaza (art. 11)', 'no anula actos ni contratos'),
    T('!Trámite popular', 'MP como parte pública (art. 21)', 'medidas cautelares (art. 25)', 'pacto de cumplimiento (art. 27)', 'comité de verificación y desacato (arts. 34 y 41)'),
    T('!Grupo', '20 personas (C-116/08)', 'dos años (art. 47)', 'abogado; Defensor y personeros', 'nulidad del acto en cuatro meses (CPACA 145 y 164)'),
    T('!Cumplimiento', 'renuencia de diez días (art. 8)', 'no para gastos ni tutela (art. 9)', 'fallo de diez días hábiles (art. 21)', 'sin indemnización (art. 24)'),
    T('!Ministerio Público', 'actor en popular y cumplimiento (D. L. 262, art. 38)', 'interviniente obligatorio en el pacto', 'vigilancia del cumplimiento')),
  [
 MQ('M34q01', 'Vecinos del barrio Cooperativo de Riohacha informan a la Procuraduría Judicial I Ambiental y Agraria que una empresa particular cerró con rejas y convirtió en parqueadero pago una zona verde que el plan de ordenamiento señala como espacio público. La alcaldía conoce la queja desde hace meses y no ha actuado. El procurador decide promover una acción popular. Nadie ha presentado petición alguna a la alcaldía ni a la empresa. Los vecinos adjuntan fotografías y un recibo del parqueadero.',
   'Antes de radicar la demanda, y de acuerdo con los artículos 144 y 161, numeral 4, de la Ley 1437 de 2011 y el artículo 10 de la Ley 472 de 1998, el procurador judicial debe',
  ('pedir a la alcaldía y a la empresa que adopten las medidas para proteger el espacio público, y demandar si no atienden la solicitud en quince días o la niegan', 'Correcto. La reclamación previa es requisito de la acción popular ante la jurisdicción administrativa, salvo perjuicio irremediable sustentado.'),
  [('agotar los recursos de reposición y apelación contra la omisión de la alcaldía, porque sin agotarlos la demanda popular resulta inadmisible ante el juez administrativo', 'El art. 10 de la Ley 472 dispensa de interponer recursos administrativos.'),
   ('convocar una conciliación extrajudicial ante la Procuraduría, porque es requisito de procedibilidad de toda demanda que se dirige contra un municipio o sus entidades', 'La conciliación no es requisito de la acción popular; el requisito es la reclamación del art. 144.'),
   ('demandar de inmediato sin ningún trámite previo, porque el Ministerio Público está exento de los requisitos que la ley impone al actor popular', 'Ninguna norma exime al Ministerio Público de la reclamación previa.')],
  'Ley 1437 de 2011, arts. 144 y 161, num. 4; Ley 472 de 1998, art. 10', lib='L1437P2', d=3, b=3, f='quesigue', r='Popular ante lo administrativo: reclamación previa de 15 días, sin recursos ni conciliación.'),

 MQ('M34q02', 'En Riohacha colapsó una tubería del alcantarillado operado por la empresa municipal de servicios públicos. Las aguas residuales inundaron 26 viviendas del barrio Los Almendros: dañaron muebles, electrodomésticos y mercancía de tiendas de barrio. La empresa ya reparó la tubería y el servicio funciona con normalidad. Las familias piden a la Procuraduría que «se haga algo» para que les paguen lo perdido. Una de ellas trae facturas; otras, solo fotografías. La empresa ofrece bonos de descuento en la factura.',
   'Comparado con el caso de una zona verde ocupada que sigue cerrada, y según los artículos 2, 3 y 46 de la Ley 472 de 1998, la acción adecuada para lo que piden las familias es',
  ('la acción de grupo, porque buscan indemnizar perjuicios individuales de más de veinte personas que tienen una causa común, ya cesada', 'Correcto. La acción de grupo es indemnizatoria; la amenaza al derecho colectivo ya no existe.'),
  [('la acción popular, porque la salubridad pública es un derecho colectivo y la sentencia puede ordenar indemnizar a cada familia afectada', 'La condena en perjuicios de la popular va a la entidad pública no culpable, no a los afectados (art. 34).'),
   ('la acción de cumplimiento, porque la empresa incumplió las normas técnicas de alcantarillado que la obligan a mantener las redes en buen estado', 'La acción de cumplimiento no tiene fines indemnizatorios (Ley 393, art. 24).'),
   ('la acción de tutela colectiva, porque la inundación afectó la vivienda digna de las familias y ese derecho prevalece sobre los patrimoniales', 'La tutela no es el medio para obtener indemnización de perjuicios ya causados y ya cesó la amenaza.')],
  'Ley 472 de 1998, arts. 2, 3 y 46', lib='L472', d=3, b=4, f='contrastado', r='Prevenir o cesar la amenaza: popular. Pagar perjuicios individuales de 20 o más: grupo.'),

 MQ('M34q03', 'En Florencia, el laboratorio de la empresa de acueducto detecta lixiviados de un botadero a cielo abierto en la quebrada que abastece la bocatoma. El informe técnico advierte que, con las lluvias anunciadas para los próximos días, la carga contaminante superará la capacidad de la planta de tratamiento y habría que suspender el suministro a la ciudad. El procurador judicial ambiental prepara una acción popular contra el municipio y el operador del botadero. Ninguno ha recibido reclamación previa. El informe trae 12 anexos.',
   'Según los artículos 144 y 161, numeral 4, de la Ley 1437 de 2011, la decisión más ajustada del procurador judicial frente a la reclamación previa es',
  ('presentar la demanda sin reclamación previa y sustentar en ella el inminente peligro de un perjuicio irremediable para los derechos colectivos', 'Correcto. El art. 144 permite prescindir del requisito cuando hay inminente peligro de perjuicio irremediable, que debe sustentarse en la demanda.'),
  [('radicar la reclamación y esperar los quince días, porque es un requisito previo de la demanda popular que no admite excepción alguna', 'Desconoce la excepción expresa del art. 144.'),
   ('presentar la demanda junto con la reclamación, para que el juez suspenda el proceso hasta que venzan los quince días de respuesta', 'La ley no prevé esa suspensión; o se agota la reclamación o se sustenta el perjuicio irremediable.'),
   ('presentar una tutela en lugar de la acción popular, porque el requisito de reclamación hace ineficaz la acción popular en los casos urgentes como este', 'La acción popular tiene su propia excepción y medidas cautelares; no se desplaza por la tutela.')],
  'Ley 1437 de 2011, arts. 144 y 161, num. 4', lib='L1437P2', d=3, b=5, f='mejor', r='Perjuicio irremediable inminente: se demanda sin reclamación y se sustenta en la demanda.'),

 MQ('M34q04', 'En Sogamoso, un conjunto residencial cerró con muro el acceso a un parque que el plan de ordenamiento clasifica como espacio público. El procurador judicial radicó la reclamación previa ante la alcaldía y el conjunto el lunes 2 de agosto de 2027. No hay riesgo para la vida ni la salud: solo impide el uso del parque. Ninguno contestó. Entre esa fecha y el vencimiento hay un festivo: el lunes 16 de agosto (el 7 de agosto de 2027 cae en sábado). El procurador quiere demandar lo antes posible.',
   'Comparado con el caso de la bocatoma contaminada, y según el artículo 144 de la Ley 1437 de 2011 y el artículo 62 de la Ley 4 de 1913, el primer día en que puede presentarse la demanda popular es',
  ('el miércoles 25 de agosto de 2027, porque los quince días hábiles corren desde el 3 de agosto y vencen el martes 24', 'Correcto. Quince días hábiles desde el día siguiente, excluido el festivo del 16 de agosto, vencen el 24.'),
  [('el miércoles 18 de agosto de 2027, porque los quince días son calendario y vencen el martes 17 de agosto de 2027', 'Los plazos legales de días excluyen los inhábiles (Ley 4 de 1913, art. 62).'),
   ('el martes 24 de agosto de 2027, porque el día de radicación cuenta como primero y el plazo vence el lunes 23', 'El plazo corre desde el día siguiente a la presentación.'),
   ('el lunes 2 de agosto de 2027, porque la reclamación solo es exigible cuando se demanda a una entidad pública y no a particulares', 'La reclamación se dirige a la autoridad o al particular (art. 144), y aquí no hay perjuicio irremediable.')],
  'Ley 1437 de 2011, art. 144; Ley 4 de 1913, art. 62', lib='L1437P2', d=3, b=3, f='calculo', r='Quince días hábiles desde el día siguiente; se demanda el día hábil después del vencimiento.'),

 MQ('M34q05', 'Una corporación autónoma regional presenta acción popular contra una curtiembre de Melgar por vertimientos al río Sumapaz. El expediente muestra que la propia corporación otorgó el permiso de vertimientos, recibió durante tres años informes de laboratorio que mostraban el incumplimiento y nunca abrió proceso sancionatorio ni hizo visitas de control. La curtiembre propone excepción de falta de legitimación. El procurador judicial interviene como parte pública. El río tiene 290 kilómetros de longitud.',
   'Al conceptuar sobre la legitimación por activa, y de acuerdo con el artículo 12, numeral 3, de la Ley 472 de 1998, el procurador judicial debe sostener que la corporación',
  ('no está legitimada como entidad de control, porque la amenaza al derecho colectivo se originó en su propia omisión de vigilar los vertimientos', 'Correcto. Las entidades de control demandan siempre que la amenaza no se haya originado en su acción u omisión.'),
  [('está legitimada, porque toda entidad pública que ejerce funciones de control ambiental puede promover la acción popular en cualquier circunstancia', 'Omite la condición del art. 12, num. 3.'),
   ('está legitimada solo si demanda junto con el Ministerio Público, porque así se suple la omisión que originó la amenaza al derecho colectivo afectado', 'La ley no prevé esa forma de sanear la falta de legitimación.'),
   ('no está legitimada, porque las acciones populares solo pueden ser presentadas por personas naturales u organizaciones no gubernamentales', 'Misma conclusión, razón falsa: el art. 12 legitima a entidades públicas.')],
  'Ley 472 de 1998, art. 12, num. 3', lib='L472', d=3, b=4, f='quien', r='La entidad de control que causó la amenaza por acción u omisión no puede demandar.'),

 MQ('M34q06', 'Un ciudadano de Funza presentó acción popular contra una empresa de asfaltos por emisiones. El juzgado administrativo admitió la demanda y comunicó el auto admisorio a la Procuraduría Judicial I Administrativa. Cuando el procurador pide pruebas técnicas sobre las emisiones, la empresa se opone: alega que el Ministerio Público no es demandante, que solo puede emitir un concepto al final y que su intervención desequilibra el proceso. El actor no ha vuelto a presentar escritos. El auto admisorio tiene tres páginas.',
   'Según el artículo 21 de la Ley 472 de 1998, la respuesta jurídicamente correcta a la oposición de la empresa es que el Ministerio Público',
  ('interviene como parte pública en defensa de los derechos colectivos, de modo que actúa en el proceso y no se limita a dar un concepto final', 'Correcto. El art. 21 ordena comunicarle el auto admisorio para que intervenga como parte pública.'),
  [('solo puede intervenir si el actor desiste, porque mientras el demandante impulse el proceso el Ministerio Público carece de interés', 'Su intervención no depende de la actividad del actor.'),
   ('debe limitarse a vigilar la conducta del juez, porque su función en las acciones populares es disciplinaria y preventiva, no procesal', 'Confunde la función disciplinaria con la intervención judicial.'),
   ('solo puede rendir concepto antes del fallo, porque así lo dispone la ley para todos los procesos judiciales en que interviene el Ministerio Público', 'El art. 21 le da la condición de parte pública, no de simple conceptuante.')],
  'Ley 472 de 1998, art. 21', lib='L472', d=3, b=4, f='quepasa', r='En la acción popular el Ministerio Público es parte pública desde el auto admisorio.'),

 MQ('M34q07', 'En una acción popular de Aguachica por el mal estado de la red de acueducto, el juez citó a la audiencia de pacto de cumplimiento. El alcalde, cuya administración es la entidad responsable del servicio, envía a un contratista de prensa sin facultades. El procurador judicial, que tenía otra diligencia a la misma hora, piensa no asistir porque «el pacto es asunto de las partes». El actor popular llega con un proyecto de pacto. La audiencia es a las 9:00 de la mañana.',
   'Según el artículo 27 de la Ley 472 de 1998, la regla que debe tener en cuenta el procurador judicial sobre la asistencia a esa audiencia es que',
  ('la intervención del Ministerio Público y de la entidad responsable es obligatoria, y la inasistencia de los funcionarios competentes es causal de mala conducta', 'Correcto. Así lo dispone el art. 27, que añade que la falta es sancionable con destitución.'),
  [('la asistencia es voluntaria para el Ministerio Público, porque la audiencia de pacto solo busca un acuerdo voluntario entre el actor popular y el demandado', 'El art. 27 hace obligatoria su intervención.'),
   ('basta con que la entidad responsable envíe a cualquier delegado, porque la ley solo exige que alguien la represente físicamente en la audiencia de pacto', 'Deben asistir los funcionarios competentes; un contratista sin facultades no puede comprometer a la entidad.'),
   ('si falta el Ministerio Público el juez debe suspender la audiencia y compulsar copias, sin que el procurador incurra en falta alguna', 'La inasistencia del funcionario competente es causal de mala conducta.')],
  'Ley 472 de 1998, art. 27', lib='L472', d=3, b=3, f='comprension', r='Pacto de cumplimiento: asistencia obligatoria del Ministerio Público y de la entidad responsable.'),

 MQ('M34q08', 'En Magangué, el actor popular y una empresa de transporte fluvial presentan en audiencia un proyecto de pacto por la contaminación con combustible en el puerto. La empresa se compromete a «adelantar gestiones para mejorar sus prácticas ambientales», sin fechas ni responsables, y a pagar al actor diez salarios mínimos «a título de incentivo». El actor y la empresa piden al juez que lo apruebe de inmediato. El procurador judicial asiste. El documento está firmado en dos ejemplares.',
   'Para proteger los derechos colectivos, y según el artículo 27 de la Ley 472 de 1998 y la Ley 1425 de 2010, la actuación más ajustada del procurador judicial en la audiencia es',
  ('oponerse al proyecto y pedir obligaciones concretas con plazos y responsables, sin el pago al actor, porque el incentivo fue derogado', 'Correcto. El pacto debe proteger efectivamente el derecho; el incentivo fue derogado por la Ley 1425 de 2010.'),
  [('avalar el proyecto, porque el pacto es un acuerdo de voluntades y el Ministerio Público no puede oponerse a lo que las partes acepten', 'El juez revisa el pacto y corrige sus vicios; el Ministerio Público interviene en defensa de los derechos colectivos.'),
   ('avalar el compromiso ambiental y pedir que el incentivo se reduzca a cinco salarios, porque la ley lo limita a ese valor en los pactos', 'El incentivo no existe desde la Ley 1425 de 2010.'),
   ('pedir que el proceso se convierta en acción de grupo, porque el pago de una suma de dinero al actor solo cabe en el trámite indemnizatorio', 'No hay conversión prevista y el pago al actor no es indemnización de un grupo.')],
  'Ley 472 de 1998, art. 27; Ley 1425 de 2010', lib='L1425', d=3, b=5, f='mejor', r='En el pacto: obligaciones concretas, plazos, responsables y ningún incentivo.'),

 MQ('M34q09', 'En una acción popular en Turbo contra el municipio y una comercializadora de banano por el uso del espacio público del muelle, el juez fijó la audiencia de pacto de cumplimiento. Asisten el actor, el municipio y el procurador judicial; la comercializadora no comparece ni excusa su ausencia. Los asistentes tienen listo un proyecto de pacto y piden al juez aprobarlo entre los presentes. El municipio dice que la comercializadora «se adhiere después». Llovió durante toda la audiencia.',
   'Frente a la petición de los asistentes, y según los artículos 27 y 28 de la Ley 472 de 1998, lo que sigue en el proceso es que el juez',
  ('declare fallida la audiencia porque no compareció la totalidad de las partes, y continúe con el decreto y la práctica de pruebas', 'Correcto. Art. 27, lit. a: la audiencia es fallida si no comparecen todas las partes; luego siguen las pruebas (art. 28).'),
  [('apruebe el pacto entre los asistentes y ordene notificarlo a la comercializadora, que podrá adherir dentro de los cinco días siguientes', 'La ley no prevé adhesiones posteriores; exige la comparecencia de todas las partes.'),
   ('aplace la audiencia por una sola vez y advierta a la comercializadora que su nueva inasistencia la hará responsable de los perjuicios', 'Ese aplazamiento no está previsto en el art. 27; la consecuencia es la audiencia fallida.'),
   ('dicte sentencia de inmediato acogiendo las pretensiones, porque la inasistencia del demandado equivale a una confesión de los hechos', 'No hay fallo anticipado por inasistencia; siguen las pruebas.')],
  'Ley 472 de 1998, arts. 27 y 28', lib='L472', d=3, b=3, f='quesigue', r='Si falta una parte, la audiencia de pacto es fallida y se pasa a pruebas.'),

 MQ('M34q10', 'En Leticia, el muro de contención de la ribera del río Amazonas frente a un barrio presenta una grieta que, según el informe de la unidad de gestión del riesgo, puede ceder con la próxima creciente, prevista en tres semanas. El municipio, responsable de la obra, no ha hecho nada en seis meses. El procurador judicial presenta acción popular y pide una medida cautelar antes de que se notifique la demanda. El municipio dirá que «primero debe contestar». El barrio tiene 140 viviendas.',
   'De acuerdo con el artículo 25 de la Ley 472 de 1998, frente a la petición de medida cautelar que presenta el procurador judicial, el juez',
  ('puede decretar la medida antes de notificar la demanda y ordenar al municipio ejecutar las obras en un término perentorio', 'Correcto. Art. 25 y su par. 2: medidas antes de la notificación; ante omisión, orden de cumplir en término perentorio.'),
  [('debe esperar la contestación de la demanda, porque las medidas cautelares solo proceden después de trabada la relación procesal', 'El art. 25 permite medidas antes de notificar la demanda.'),
   ('solo puede ordenar la cesación de actividades, porque las medidas de la acción popular no imponen obligaciones de hacer a la autoridad', 'El art. 25 incluye ordenar los actos necesarios frente a omisiones.'),
   ('debe exigir al procurador una caución para garantizar los perjuicios, como condición previa para decretar cualquier medida en el proceso', 'La caución del art. 25 la presta el demandado; no se exige al actor.')],
  'Ley 472 de 1998, art. 25', lib='L472', d=3, b=4, f='quepasa', r='Medidas antes de notificar; ante omisión, orden de hacer en término perentorio.'),

 MQ('M34q11', 'En Mocoa, el juez administrativo ordenó como medida cautelar a una empresa minera suspender el uso de maquinaria en el cauce del río Mulato. La empresa interpuso apelación y pide que, mientras el tribunal decide, se le permita seguir operando porque «la medida no está en firme». El procurador judicial debe pronunciarse sobre el efecto del recurso. La empresa anexa contratos de compraventa de material. El recurso fue presentado dentro del término.',
   'Según el artículo 26 de la Ley 472 de 1998, frente a la pretensión de la empresa el procurador judicial debe señalar que',
  ('la apelación se concede en el efecto devolutivo, de modo que la medida se cumple mientras se resuelve el recurso, en cinco días', 'Correcto. Art. 26: recursos en efecto devolutivo, resueltos en cinco días.'),
  [('la apelación se concede en el efecto suspensivo, por lo que la empresa puede operar hasta que el tribunal decida el recurso', 'El art. 26 dispone el efecto devolutivo.'),
   ('contra las medidas cautelares populares no procede apelación, por lo que el recurso debe rechazarse por improcedente de plano', 'El art. 26 admite reposición y apelación.'),
   ('la medida queda suspendida si la empresa presta caución, porque así se garantiza el derecho colectivo mientras decide el tribunal', 'La caución no suspende la medida; el efecto es devolutivo.')],
  'Ley 472 de 1998, art. 26', lib='L472', d=2, b=3, f='quepasa', r='Recursos contra medidas populares: efecto devolutivo, cinco días.'),

 MQ('M34q12', 'En Popayán, un ciudadano presenta acción popular por moralidad administrativa y patrimonio público contra un contrato de obra que el departamento adjudicó a un proponente que no cumplía los requisitos del pliego. Pide que el juez «declare la nulidad absoluta del contrato». El contrato está en ejecución, con un anticipo girado. El procurador judicial interviene y analiza qué puede lograrse en ese proceso y qué no. El pliego tiene 230 páginas.',
   'Según el artículo 144 de la Ley 1437 de 2011 y el artículo 38, numeral 1, del Decreto Ley 262 de 2000, la actuación más ajustada del procurador judicial es',
  ('advertir que el juez popular no puede anular el contrato pero sí adoptar medidas, y promover él mismo la nulidad absoluta por el medio contractual', 'Correcto. El art. 144 impide anular actos o contratos en la popular; el procurador puede demandar la nulidad absoluta del contrato.'),
  [('apoyar la pretensión de nulidad, porque la protección de la moralidad administrativa permite al juez popular anular el contrato que la vulnera', 'El art. 144 prohíbe expresamente anular el acto o el contrato.'),
   ('pedir el rechazo de la demanda, porque la acción popular nunca procede cuando la amenaza a los derechos colectivos proviene de un contrato estatal en ejecución', 'La acción procede; lo que no cabe es la anulación del contrato.'),
   ('pedir que el juez popular remita el expediente al juez del contrato, porque la nulidad absoluta solo la puede alegar la entidad contratante', 'No hay remisión prevista y el Ministerio Público sí puede pedir la nulidad absoluta.')],
  'Ley 1437 de 2011, art. 144; Decreto Ley 262 de 2000, art. 38, num. 1', lib='L1437P2', d=3, b=5, f='mejor', r='La popular protege, pero no anula; la nulidad del contrato va por el medio contractual.'),

 MQ('M34q13', 'En Ibagué, una planta de concretos descarga desde 2019 sedimentos al río Combeima, según informes que se repiten cada año, el último de octubre de 2026. Un ciudadano presentó acción popular en noviembre de 2026. La empresa propone la excepción de caducidad: dice que la acción debía presentarse dentro de los cinco años siguientes al primer vertimiento. El procurador judicial debe conceptuar. La planta tiene 60 trabajadores.',
   'Según el artículo 11 de la Ley 472 de 1998 y su control de constitucionalidad, el procurador judicial debe conceptuar que la acción',
  ('es oportuna, porque la acción popular puede promoverse mientras subsista la amenaza al derecho colectivo', 'Correcto. El término de cinco años fue declarado inexequible; la acción procede mientras subsista la amenaza.'),
  [('caducó en 2024, porque los cinco años se cuentan desde el primer vertimiento, aunque la conducta continúe', 'Aplica un término retirado del ordenamiento.'),
   ('caducó, porque las acciones populares tienen el mismo término de dos años de la acción de grupo', 'Los dos años son de la acción de grupo (art. 47).'),
   ('es oportuna solo frente al vertimiento de 2026, porque cada descarga anterior caducó a los cinco años', 'No hay caducidad mientras subsista la amenaza.')],
  'Ley 472 de 1998, art. 11', lib='L472', d=2, b=3, f='cuando', r='Acción popular: mientras subsista la amenaza.'),

 MQ('M34q14', 'Consumidores de Santa Marta denuncian que una sociedad comercial privada, con domicilio en Barranquilla, vende en la ciudad agua embotellada sin registro sanitario y con resultados microbiológicos adversos. La sociedad no ejerce funciones administrativas. El procurador judicial, que defiende los derechos de los consumidores, prepara una acción popular y debe escoger juez. El último lote se vendió hace una semana. La sociedad tiene página web.',
   'Según los artículos 15 y 16 de la Ley 472 de 1998, que fijan la jurisdicción y la competencia en las acciones populares, la demanda debe presentarse ante',
  ('el juez civil del circuito de Santa Marta o el de Barranquilla, a elección del actor, porque la demandada es un particular sin funciones administrativas', 'Correcto. Sin entidad pública ni funciones administrativas conoce la jurisdicción civil; competente el juez del lugar de los hechos o del domicilio.'),
  [('el juez administrativo de Santa Marta, porque toda acción popular que presenta el Ministerio Público es de conocimiento de esa jurisdicción especializada', 'La jurisdicción depende del demandado, no del actor.'),
   ('el juez administrativo de Barranquilla, porque la competencia en las acciones populares se fija siempre por el domicilio del demandado', 'Ni es la jurisdicción administrativa ni el domicilio es el único factor.'),
   ('el juez civil municipal de Santa Marta, porque la protección del consumidor corresponde en primera instancia a la jurisdicción civil municipal del lugar de venta', 'El art. 16 asigna la primera instancia a los jueces civiles del circuito.')],
  'Ley 472 de 1998, arts. 15 y 16', lib='L472', d=3, b=3, f='quien', r='Particular sin funciones administrativas: juez civil del circuito del lugar de los hechos o del domicilio.'),

 MQ('M34q15', 'En una acción popular en Valledupar se probó que una empresa privada de aseo, contratista del municipio, dejó de recoger residuos en tres barrios y causó daño al ambiente y a la salubridad, que el municipio tuvo que remediar con recursos propios. En los alegatos, el actor pide que la sentencia condene a la empresa a pagarle a él los perjuicios y un incentivo. El procurador judicial presenta alegatos como parte pública. El municipio no tuvo culpa en el incumplimiento.',
   'Según el artículo 34 de la Ley 472 de 1998 y la Ley 1425 de 2010, lo que debe pedir el procurador judicial para el contenido de la sentencia es',
  ('órdenes de hacer con plazo prudencial, perjuicios a favor del municipio no culpable y un comité de verificación con el Ministerio Público', 'Correcto. Art. 34: perjuicios para la entidad pública no culpable, plazo prudencial y comité de verificación.'),
  [('perjuicios a favor del actor popular y de los vecinos afectados, porque son quienes soportaron la falta de recolección de los residuos', 'La condena del art. 34 se dicta a favor de la entidad pública no culpable que tenga a su cargo el derecho.'),
   ('el reconocimiento del incentivo al actor y órdenes de hacer, porque la sentencia favorable siempre debe premiar la iniciativa ciudadana de quien demandó', 'El incentivo fue derogado por la Ley 1425 de 2010.'),
   ('solo una declaración de vulneración, porque la sentencia popular no impone plazos y el cumplimiento queda a cargo de la empresa demandada', 'El art. 34 exige plazo prudencial y el juez conserva la competencia.')],
  'Ley 472 de 1998, art. 34; Ley 1425 de 2010', lib='L472', d=3, b=5, f='mejor', r='Sentencia popular: hacer o no hacer, plazo, perjuicios para la entidad no culpable, comité.'),

 MQ('M34q16', 'En Arauca, una sentencia popular ordenó a una empresa de hidrocarburos instalar en seis meses un sistema de tratamiento de aguas. Vencido el plazo, el comité de verificación informa que no se ha iniciado la obra. El actor pide abrir incidente de desacato y que se imponga «la multa de veinte salarios mínimos de la tutela». El procurador judicial integra el comité. La empresa envía un cronograma nuevo sin firmas.',
   'Según el artículo 41 de la Ley 472 de 1998, frente al incumplimiento el procurador judicial debe señalar que',
  ('procede el incidente ante el mismo juez, con multa hasta de 50 salarios mínimos conmutables en arresto y consulta en efecto devolutivo', 'Correcto. Art. 41: multa hasta de 50 SMLMV, trámite incidental, consulta en tres días y en efecto devolutivo.'),
  [('procede el incidente con multa hasta de 20 salarios mínimos, porque se aplica por analogía el régimen de desacato del Decreto 2591 de 1991', 'La Ley 472 tiene su propio régimen de desacato.'),
   ('no procede desacato, porque el incumplimiento de la sentencia popular solo se ejecuta mediante proceso ejecutivo ante otro juez de la misma jurisdicción', 'El art. 41 prevé el desacato ante la misma autoridad que dio la orden.'),
   ('procede el incidente, pero la sanción solo queda en firme si el superior la confirma en apelación interpuesta por el sancionado', 'La sanción se consulta; la consulta se hace en efecto devolutivo.')],
  'Ley 472 de 1998, art. 41', lib='L472', d=3, b=4, f='contrastado', r='Desacato popular: 50 SMLMV, arresto hasta seis meses, consulta devolutiva.'),

 MQ('M34q17', 'En Montería, una acción popular contra una constructora por supuesta ocupación de una ronda hídrica terminó con sentencia que negó las pretensiones: el peritaje demostró que la obra está fuera de la ronda. El actor actuó con base en un informe de la autoridad ambiental que luego se corrigió. La constructora pide que se condene al actor a pagarle honorarios y costos. El procurador judicial presentó alegatos. La obra tiene licencia vigente.',
   'Según el artículo 38 de la Ley 472 de 1998, el concepto del procurador judicial sobre la petición de la constructora debe ser que',
  ('solo procede condenar al actor a pagar honorarios y costos del demandado si la acción fue temeraria o de mala fe, lo que no se probó', 'Correcto. Art. 38: el actor solo responde por esos costos si su acción fue temeraria o de mala fe.'),
  [('procede la condena, porque en todo proceso la parte vencida debe pagar los honorarios y costos que causó a la parte vencedora', 'El art. 38 limita la condena al actor popular a la temeridad o la mala fe.'),
   ('procede la condena, pero debe pagarla el Fondo para la Defensa de los Derechos e Intereses Colectivos en nombre del actor vencido', 'No hay tal subrogación del Fondo en el art. 38.'),
   ('no procede porque el actor popular nunca puede ser condenado, ni siquiera cuando actúa de mala fe o en forma temeraria contra el demandado', 'Sí puede serlo por temeridad o mala fe, y además cabe multa.')],
  'Ley 472 de 1998, art. 38', lib='L472', d=3, b=4, f='quepasa', r='Actor popular vencido: paga costos del demandado solo si fue temerario o de mala fe.'),

 MQ('M34q18', 'En Pereira, la explosión de una red de gas de una empresa privada dañó 34 viviendas de una misma manzana. Solo una propietaria, por medio de abogado, presenta acción de grupo; en la demanda identifica las 34 viviendas, sus propietarios y el criterio común del daño. La empresa pide el rechazo porque «la acción de grupo debe ser presentada por al menos 20 personas». El procurador judicial interviene. La manzana tiene un parque en el centro.',
   'Según el artículo 46 de la Ley 472 de 1998 y la sentencia C-116 de 2008, el procurador judicial debe conceptuar que la demanda',
  ('es admisible, porque basta que un integrante actúe a nombre del grupo y dé en la demanda los criterios para identificar a sus miembros', 'Correcto. La C-116 de 2008 condicionó el art. 46: no se exige que veinte personas presenten la demanda.'),
  [('debe rechazarse, porque el número mínimo de veinte se refiere a quienes firman la demanda y otorgan poder al abogado del grupo', 'Interpretación descartada por la C-116 de 2008.'),
   ('debe inadmitirse para que en diez días se adhieran otros diecinueve propietarios con poder, so pena de rechazo de la demanda', 'No se exige esa adhesión para admitir la demanda.'),
   ('es admisible solo si la presenta el Defensor del Pueblo, porque un particular no puede actuar a nombre de personas que no le dieron poder', 'Un integrante del grupo puede actuar a su nombre.')],
  'Ley 472 de 1998, art. 46; Corte Constitucional, C-116 de 2008', lib='C116', d=3, b=4, f='quepasa', r='Grupo de 20 o más; puede demandar uno solo a nombre de todos.'),

 MQ('M34q19', 'En Yopal, una extractora privada de aceite de palma vertió efluentes a un caño desde el 5 de febrero de 2024; los vertimientos dañaron cultivos de 28 familias que regaban con esa agua. La autoridad ambiental verificó que la extractora cesó los vertimientos el martes 10 de marzo de 2026. Las familias, con abogado, presentan acción de grupo el martes 20 de abril de 2027 ante el juez civil del circuito. La extractora alega caducidad. El procurador judicial interviene. El caño desemboca en el río Cravo Sur.',
   'Al resolver la excepción de caducidad, y según el artículo 47 de la Ley 472 de 1998, el procurador judicial debe conceptuar que la demanda',
  ('es oportuna, porque los dos años pueden contarse desde que cesó la acción vulnerante y vencen el 10 de marzo de 2028', 'Correcto. Art. 47: dos años desde el daño o desde que cesó la acción vulnerante.'),
  [('es extemporánea, porque los dos años se cuentan desde el primer vertimiento y vencieron el 5 de febrero de 2026', 'Omite la regla de la cesación de la acción vulnerante.'),
   ('es oportuna, porque la acción de grupo puede presentarse mientras subsista el daño, como ocurre con la acción popular', 'La acción de grupo sí tiene término de caducidad.'),
   ('es extemporánea, porque cuando el daño es ambiental la demanda debe presentarse dentro de los cuatro meses siguientes a la cesación', 'Los cuatro meses son para pedir la nulidad del acto en la jurisdicción administrativa.')],
  'Ley 472 de 1998, art. 47', lib='L472', d=3, b=3, f='calculo', r='Grupo: dos años desde el daño o desde que cesó la acción vulnerante.'),

 MQ('M34q20', 'En Tunja, una resolución de la gobernación excluyó a 45 familias de un subsidio de vivienda. Una de ellas interpuso el recurso obligatorio, que fue resuelto y notificado el lunes 1 de marzo de 2027. El miércoles 21 de julio de 2027 las 45 familias, con abogado, presentan demanda de reparación de los perjuicios causados a un grupo y piden también la nulidad de la resolución. El procurador judicial interviene. La gobernación alega caducidad. El subsidio era de 30 salarios mínimos.',
   'Según los artículos 145 y 164, numeral 2, literal h, de la Ley 1437 de 2011, el concepto del procurador judicial sobre la pretensión de nulidad debe ser que',
  ('está caducada, porque al pedirse la nulidad del acto que causó el daño la demanda debía presentarse en los cuatro meses siguientes a la notificación', 'Correcto. Los cuatro meses corrieron desde el 2 de marzo y vencieron el 2 de julio de 2027.'),
  [('es oportuna, porque la reparación de perjuicios de un grupo tiene dos años desde el daño, término que se aplica por igual a todas las pretensiones de la demanda', 'Cuando se pide la nulidad del acto rige el término especial de cuatro meses.'),
   ('es improcedente, porque cada una de las 45 familias debía agotar el recurso obligatorio antes de pedir la nulidad del acto particular que las excluyó del subsidio', 'Basta que algún integrante del grupo lo haya agotado (art. 145).'),
   ('es oportuna, porque el término de cuatro meses empieza a correr cuando las familias dejaron de recibir efectivamente el subsidio', 'El término se cuenta desde la comunicación, notificación, ejecución o publicación del acto; aquí, la notificación de marzo.')],
  'Ley 1437 de 2011, arts. 145 y 164, num. 2, lit. h', lib='L1437P2', d=3, b=4, f='calculo', r='Grupo con nulidad del acto: cuatro meses; basta que uno haya agotado el recurso.'),

 MQ('M34q21', 'En Bogotá, 40 familias de un barrio de Bosa sufrieron pérdidas por el desbordamiento de un canal que el Distrito no limpió. Acuden a la Procuraduría Judicial I Administrativa con fotos y facturas; no tienen recursos para un abogado y piden que «la Procuraduría las demande por ellas». El procurador revisa quién puede presentar la acción de grupo y cuál es su propio papel. Una de las familias es de una madre cabeza de hogar con tres hijos.',
   'Según los artículos 48 y 49 de la Ley 472 de 1998 y el artículo 38 del Decreto Ley 262 de 2000, la actuación más ajustada del procurador judicial es',
  ('orientarlas a pedir al Defensor del Pueblo o al personero que presente la acción en su nombre, e intervenir luego en el proceso como Ministerio Público', 'Correcto. Art. 48: Defensor y personeros pueden presentar la acción de grupo por quien lo solicite; el procurador interviene.'),
  [('presentar él mismo la acción de grupo en nombre de las familias, porque el Ministerio Público está legitimado para todas las acciones constitucionales sin distinción', 'La Ley 472 no lo incluye entre quienes presentan la acción de grupo.'),
   ('presentar una acción popular en su lugar, porque mediante ella el juez puede ordenar al Distrito indemnizar a cada una de las familias afectadas', 'La popular no indemniza perjuicios individuales.'),
   ('indicarles que pueden demandar sin abogado, porque la acción de grupo, como la popular, puede presentarse directamente por los afectados ante el juez', 'La acción de grupo exige abogado (art. 49).')],
  'Ley 472 de 1998, arts. 48 y 49; Decreto Ley 262 de 2000, art. 38', lib='L472', d=3, b=5, f='quien', r='Grupo sin abogado: Defensor o personero presentan; el procurador interviene.'),

 MQ('M34q22', 'El procurador judicial de Cúcuta pidió por escrito a la secretaría de tránsito el lunes 1 de febrero de 2027 que cumpla un acuerdo municipal que le ordena señalizar zonas escolares. Al no recibir respuesta, presentó acción de cumplimiento el martes 9 de febrero de 2027 y aportó copia de la solicitud. No alegó perjuicio irremediable. No hubo festivos en ese periodo. El juez revisa la admisión. El acuerdo es de 2025.',
   'Al estudiar la admisión, y según los artículos 8 y 12 de la Ley 393 de 1997 y el artículo 62 de la Ley 4 de 1913, el juez debe',
  ('rechazar la demanda, porque no se probó la renuencia: los diez días hábiles para responder vencían el lunes 15 de febrero de 2027', 'Correcto. Sin renuencia constituida la demanda se rechaza de plano (art. 12).'),
  [('admitir la demanda, porque los diez días para responder son calendario y vencieron el jueves 11 de febrero de 2027', 'Los días de un plazo legal son hábiles.'),
   ('inadmitir la demanda y conceder dos días para que el procurador aporte la respuesta de la secretaría de tránsito', 'No hay respuesta que aportar; la falta de renuencia lleva al rechazo de plano.'),
   ('admitir la demanda, porque el Ministerio Público está exento del requisito de renuencia cuando actúa en defensa del orden jurídico', 'El art. 8 no exceptúa al Ministerio Público.')],
  'Ley 393 de 1997, arts. 8 y 12; Ley 4 de 1913, art. 62', lib='L393', d=3, b=3, f='calculo', r='Renuencia: solicitud y diez días hábiles; sin ella, rechazo de plano.'),

 MQ('M34q23', 'Un acuerdo de la corporación autónoma regional del Quindío ordena suspender las captaciones de agua de la quebrada Hojas Anchas cuando el caudal baje de un mínimo. La medición de hoy muestra un caudal inferior, la corporación no ha suspendido las captaciones y el acueducto veredal que surte a 600 familias informa que la quebrada se secará en días. El procurador judicial presentará acción de cumplimiento. No ha pedido antes el cumplimiento a la corporación. La quebrada nace en un páramo.',
   'Comparado con el caso de la señalización escolar de Cúcuta, y según el artículo 8 de la Ley 393 de 1997, el procurador judicial puede',
  ('demandar sin constituir la renuencia, sustentando en la demanda el inminente peligro de un perjuicio irremediable', 'Correcto. El art. 8 permite prescindir de la renuencia en ese supuesto, que debe sustentarse en la demanda.'),
  [('demandar solo después de pedir el cumplimiento y esperar diez días, porque la renuencia es un requisito que no admite excepción', 'Desconoce la excepción del art. 8.'),
   ('demandar sin renuencia, porque basta que el demandante sea el Ministerio Público para que el juez la tenga por constituida', 'La excepción depende del perjuicio irremediable, no de quién demanda.'),
   ('presentar en su lugar una acción popular, porque la acción de cumplimiento no procede para hacer cumplir actos de una corporación', 'Procede frente a actos administrativos (art. 1).')],
  'Ley 393 de 1997, arts. 1 y 8', lib='L393', d=3, b=5, f='contrastado', r='Perjuicio irremediable inminente: cumplimiento sin renuencia, sustentado en la demanda.'),

 MQ('M34q24', 'Un acuerdo del concejo de Garzón ordena construir un centro de atención para adultos mayores y dispone que «la administración apropiará los recursos necesarios». Dos años después nada se ha hecho. Un concejal pidió por escrito el cumplimiento y la alcaldía respondió que no hay recursos. El concejal presenta acción de cumplimiento para que se ordene ejecutar la obra. El procurador judicial interviene. El lote previsto es de propiedad municipal.',
   'Según el artículo 9 de la Ley 393 de 1997, el concepto del procurador judicial sobre la procedencia de la acción debe ser que',
  ('es improcedente, porque persigue el cumplimiento de una norma que establece gastos, aunque la renuencia esté constituida', 'Correcto. El parágrafo del art. 9 excluye las normas que establezcan gastos.'),
  [('es procedente, porque la renuencia está probada y el acuerdo contiene un mandato claro de construir el centro de atención', 'Omite la exclusión de las normas que establecen gastos.'),
   ('es procedente, pero el juez debe dar a la alcaldía un plazo de un año para apropiar los recursos y construir la obra', 'La acción no procede para normas que establezcan gastos.'),
   ('es improcedente, porque el concejal no puede presentar acciones de cumplimiento contra la administración de su municipio', 'Misma conclusión, razón falsa: cualquier persona puede presentarla (art. 4).')],
  'Ley 393 de 1997, arts. 4 y 9', lib='L393', d=3, b=4, f='quepasa', r='La acción de cumplimiento no procede para normas que establezcan gastos.'),

 MQ('M34q25', 'En Medellín, a un señor de 79 años la administradora pública de pensiones le reconoció la pensión de vejez mediante resolución en firme, pero lleva siete meses sin incluirlo en nómina. No tiene otros ingresos y vive con una hija desempleada. Presenta acción de cumplimiento de la resolución, previa solicitud no respondida. El juez pide concepto al procurador judicial. El señor aporta su historia clínica.',
   'Según el artículo 9 de la Ley 393 de 1997, sobre el trámite que corresponde a esa solicitud, el procurador judicial debe conceptuar que el juez',
  ('debe dar a la solicitud el trámite de la tutela, porque se trata de derechos que pueden garantizarse mediante esa acción', 'Correcto. El art. 9 ordena tramitar como tutela lo que puede garantizarse por esa vía.'),
  [('debe tramitarla como acción de cumplimiento, porque la renuencia está probada y la resolución en firme impone un deber claro', 'El art. 9 excluye la acción de cumplimiento cuando cabe la tutela.'),
   ('debe rechazarla de plano, porque la acción de cumplimiento no procede contra resoluciones de reconocimiento pensional', 'No se rechaza: se le da el trámite de tutela.'),
   ('debe remitirla al juez laboral, porque el pago de pensiones reconocidas solo puede exigirse mediante proceso ejecutivo', 'La ley ordena darle el trámite de tutela.')],
  'Ley 393 de 1997, art. 9', lib='L393', d=3, b=4, f='quesigue', r='Si cabe tutela, la acción de cumplimiento se tramita como tutela.'),

 MQ('M34q26', 'En Caucasia, el juez administrativo proyecta una sentencia favorable en una acción de cumplimiento: ordena al municipio expedir el reglamento que le exige un acuerdo, «dentro de los tres meses siguientes», y lo condena a pagar al demandante los perjuicios que le causó la demora. El proyecto no explica por qué necesita tres meses. El procurador judicial revisa el borrador antes del fallo. El demandante es una junta de acción comunal.',
   'Antes de que se dicte el fallo, y según los artículos 21 y 24 de la Ley 393 de 1997, el procurador judicial debe advertir que',
  ('el plazo no puede exceder diez días hábiles desde la ejecutoria salvo que se sustente uno mayor, y no cabe condenar a pagar perjuicios', 'Correcto. Art. 21: hasta diez días hábiles salvo sustentación; art. 24: la acción no tiene fines indemnizatorios.'),
  [('el plazo de tres meses es válido porque el juez lo fija libremente, y la condena en perjuicios procede si el demandante probó el daño', 'El art. 21 fija un máximo, y el art. 24 excluye la indemnización.'),
   ('el plazo debe ser de 48 horas, como en la tutela, y los perjuicios deben liquidarse en un incidente posterior al fallo', 'Confunde el régimen de tutela; tampoco caben perjuicios.'),
   ('el plazo es válido, pero los perjuicios deben pagarse al Fondo para la Defensa de los Derechos e Intereses Colectivos del distrito', 'Esa regla no existe en la acción de cumplimiento, que no indemniza.')],
  'Ley 393 de 1997, arts. 21 y 24', lib='L393', d=3, b=4, f='comprension', r='Fallo de cumplimiento: hasta diez días hábiles salvo sustentación; sin indemnización.'),

 MQ('M34q27', 'En Quibdó, una sentencia de acción de cumplimiento ordenó a la secretaría de salud departamental expedir un acto de habilitación que una norma le exige. La secretaría impugnó dentro del término. El actor pide que la orden se cumpla de inmediato, «como en la tutela», aunque no alega ni prueba ningún perjuicio por la espera. El procurador judicial debe conceptuar sobre el efecto de la impugnación. La sentencia tiene ocho páginas.',
   'Según el artículo 26 de la Ley 393 de 1997, el concepto del procurador judicial debe ser que la impugnación',
  ('se concede en el efecto suspensivo, porque no se acreditó que la suspensión del cumplimiento genere un perjuicio irremediable al demandante', 'Correcto. Art. 26: efecto suspensivo, salvo perjuicio irremediable del demandante.'),
  [('no suspende el cumplimiento, porque, como ocurre en la tutela, la impugnación de la sentencia de cumplimiento se concede en efecto devolutivo', 'Esa es la regla de la tutela (Decreto 2591, art. 31), no la de la Ley 393.'),
   ('es improcedente, porque las sentencias de acción de cumplimiento son de única instancia y solo admiten la revisión eventual del Consejo de Estado', 'El art. 26 permite impugnar dentro de tres días.'),
   ('suspende el cumplimiento solo si la autoridad presta caución, porque así se protege al demandante mientras se decide el recurso', 'La ley no condiciona el efecto suspensivo a una caución.')],
  'Ley 393 de 1997, arts. 26 y 27', lib='L393', d=3, b=4, f='contrastado', r='Impugnación de cumplimiento: suspensiva, salvo perjuicio irremediable.'),

 MQ('M34q28', 'El procurador judicial de Buenaventura advierte que un acuerdo del concejo distrital ordena a la secretaría de movilidad expedir, dentro de los seis meses siguientes, el reglamento de zonas de cargue y descargue en el puerto. Pasó un año y no se ha expedido. El acuerdo no ordena gastos y ningún derecho fundamental está en juego. El procurador quiere que se cumpla. La secretaría tiene nuevo titular.',
   'Según los artículos 4 y 8 de la Ley 393 de 1997 y el artículo 38, numeral 1, del Decreto Ley 262 de 2000, la actuación más ajustada del procurador judicial es',
  ('pedir por escrito el cumplimiento a la secretaría y, si se ratifica o no contesta en diez días, presentar él mismo la acción de cumplimiento', 'Correcto. Puede ser actor, pero debe constituir la renuencia como cualquier demandante.'),
  [('presentar de inmediato la acción de cumplimiento, porque el Ministerio Público está exento de constituir la renuencia de la autoridad que incumple', 'El art. 8 no exime al Ministerio Público.'),
   ('pedir al Defensor del Pueblo que presente la acción, porque los procuradores judiciales no figuran entre quienes pueden ejercerla ante el juez administrativo', 'El art. 4 y el D. L. 262 lo legitiman.'),
   ('presentar una acción popular, porque la omisión de expedir un reglamento no puede exigirse mediante la acción de cumplimiento', 'El deber omitido está en un acuerdo con fuerza de acto administrativo; procede la acción de cumplimiento.')],
  'Ley 393 de 1997, arts. 4 y 8; Decreto Ley 262 de 2000, art. 38, num. 1', lib='L393', d=3, b=5, f='mejor', r='El procurador puede demandar cumplimiento, previa renuencia.'),
  ],
  [C('¿Qué protege la acción popular?', 'Derechos e intereses colectivos: prevenir, hacer cesar la amenaza y restituir.', 'Ley 472, arts. 2 y 4'),
   C('¿Qué requisito previo tiene la acción popular ante lo administrativo?', 'Reclamación a la autoridad o al particular; 15 días; salvo perjuicio irremediable sustentado.', 'CPACA, arts. 144 y 161, num. 4'),
   C('¿Cuándo caduca la acción popular?', 'No caduca mientras subsista la amenaza.', 'Ley 472, art. 11'),
   C('¿Qué entidad de control no puede demandar?', 'La que originó la amenaza por su acción u omisión.', 'Ley 472, art. 12, num. 3'),
   C('¿Puede el juez popular anular un contrato?', 'No; adopta medidas para hacer cesar la amenaza.', 'CPACA, art. 144'),
   C('¿Qué papel tiene el Ministerio Público en la acción popular?', 'Parte pública desde el auto admisorio; asistencia obligatoria al pacto.', 'Ley 472, arts. 21 y 27'),
   C('¿Cuándo es fallida la audiencia de pacto?', 'Si no comparecen todas las partes, si no hay proyecto o si no se aceptan las correcciones.', 'Ley 472, art. 27'),
   C('¿Sigue vigente el incentivo del actor popular?', 'No; los arts. 39 y 40 fueron derogados.', 'Ley 1425 de 2010'),
   C('¿Sanción por desacato en la acción popular?', 'Multa hasta de 50 SMLMV conmutable en arresto hasta de seis meses; consulta en efecto devolutivo.', 'Ley 472, art. 41'),
   C('¿Caducidad de la acción de grupo?', 'Dos años desde el daño o desde que cesó la acción vulnerante.', 'Ley 472, art. 47'),
   C('¿Deben demandar 20 personas en la acción de grupo?', 'No; basta un integrante que identifique al grupo.', 'C-116 de 2008'),
   C('¿Qué es la renuencia?', 'Pedir el cumplimiento y que la autoridad se ratifique o no conteste en diez días.', 'Ley 393, art. 8'),
   C('¿Cuándo no procede la acción de cumplimiento?', 'Si cabe tutela, si hay otro medio judicial (salvo perjuicio grave e inminente) o si la norma establece gastos.', 'Ley 393, art. 9'),
   C('¿Qué plazo da el fallo de cumplimiento?', 'Hasta diez días hábiles desde la ejecutoria, salvo sustentación de uno mayor.', 'Ley 393, art. 21')])

EX = {
'M34q01': '''**La regla.** Cuando la acción popular se dirige a la jurisdicción de lo contencioso administrativo, el demandante debe pedir antes a la autoridad o al particular que ejerza funciones administrativas que adopte las medidas necesarias para proteger el derecho; si no atiende la solicitud en los **quince días** siguientes o se niega, puede demandar (Ley 1437 de 2011, arts. 144 y 161, num. 4). No es necesario interponer recursos administrativos (Ley 472, art. 10).

**Interpretación.** Son dos reglas distintas que conviven: la ley dispensa de los recursos contra actos, pero exige una reclamación previa que le da a la autoridad la oportunidad de corregir. La conciliación extrajudicial no es requisito de este medio de control.

**En este caso.** No hay perjuicio irremediable alegado: se trata de la ocupación de una zona verde. El procurador debe radicar la reclamación ante la alcaldía y la empresa, esperar quince días hábiles o la negativa y luego demandar.

**Las trampas.** Exigir recursos (los dispensa el art. 10), exigir conciliación, o creer que el Ministerio Público está exento de la reclamación.''',
'M34q02': '''**La regla.** La acción popular busca evitar el daño contingente, hacer cesar el peligro o la amenaza y restituir las cosas a su estado anterior (Ley 472, art. 2). La acción de grupo la ejercen personas en condiciones uniformes respecto de una misma causa que les originó perjuicios individuales, y su objeto es exclusivamente la indemnización (arts. 3 y 46); el grupo es de al menos veinte personas.

**Interpretación.** La pregunta clave es qué se pide: proteger el derecho colectivo o pagar a cada afectado. En la popular, la condena en perjuicios va a la entidad pública no culpable que tenga a su cargo el derecho (art. 34), no a los vecinos.

**En este caso.** La tubería ya fue reparada: no hay amenaza que hacer cesar. Lo que quieren 26 familias es el pago de sus pérdidas, con una causa común. La vía es la acción de grupo.

**Las trampas.** Pensar que la popular indemniza a los afectados, o que la acción de cumplimiento o la tutela sirven para cobrar perjuicios ya causados.''',
'M34q03': '''**La regla.** La reclamación previa del art. 144 de la Ley 1437 de 2011 puede omitirse cuando exista **inminente peligro de ocurrir un perjuicio irremediable** en contra de los derechos colectivos, circunstancia que debe sustentarse en la demanda.

**Interpretación.** La excepción no es automática: el demandante debe explicar en la demanda por qué esperar los quince días haría irreparable el daño. Se apoya en pruebas técnicas que muestren la inminencia.

**En este caso.** El informe del laboratorio anuncia que, con las lluvias de los próximos días, habrá que suspender el agua a la ciudad. El procurador debe demandar sin reclamación, sustentar el perjuicio irremediable con ese informe y, de paso, pedir medidas cautelares (Ley 472, art. 25).

**Las trampas.** Tratar la reclamación como requisito absoluto; inventar una suspensión del proceso; o pasarse a la tutela, que no es necesaria porque la acción popular tiene su propia excepción y sus medidas cautelares.''',
'M34q04': '''**La regla.** La reclamación previa da a la autoridad o al particular **quince días** para atender la solicitud (Ley 1437 de 2011, art. 144). Los plazos legales de días se entienden hábiles y excluyen los feriados (Ley 4 de 1913, art. 62), y corren desde el día siguiente a la presentación.

**Interpretación.** El término es para que la entidad actúe; solo cuando vence sin respuesta (o antes, si hay negativa) queda habilitada la demanda.

**Paso a paso.** 1) Radicación: lunes 2 de agosto de 2027. 2) Primer día del término: martes 3 de agosto. 3) Se excluyen sábados, domingos y el festivo del lunes 16 de agosto (el 7 de agosto cae en sábado). 4) Día 15 hábil: martes 24 de agosto de 2027. 5) Primer día para demandar: miércoles 25 de agosto de 2027.

**En este caso.** No hay riesgo para la vida ni la salud que permita prescindir del requisito. La demanda puede presentarse desde el 25 de agosto.

**Las trampas.** Contar días calendario (vencería el 17), contar el día de radicación o creer que la reclamación no se dirige a particulares.''',
'M34q05': '''**La regla.** Pueden ejercer la acción popular las entidades públicas que cumplan funciones de control, intervención o vigilancia, **siempre que la amenaza o vulneración no se haya originado en su acción u omisión** (Ley 472, art. 12, num. 3).

**Interpretación.** La condición evita que la entidad que causó el problema se presente como su defensora. No impide que otros titulares (cualquier persona, el Ministerio Público, el Defensor) promuevan la acción contra la curtiembre y la propia corporación.

**En este caso.** La corporación otorgó el permiso, conoció durante tres años el incumplimiento y no ejerció control. La amenaza se originó en su omisión: carece de legitimación como entidad de control. El procurador, como parte pública, debe decirlo y velar por que el derecho colectivo siga protegido en el proceso.

**Las trampas.** Afirmar que toda entidad de control está siempre legitimada, inventar un saneamiento con el Ministerio Público, o negar la legitimación con el falso argumento de que solo demandan particulares.''',
'M34q06': '''**La regla.** Cuando el Ministerio Público no es el demandante, se le comunica el auto admisorio **para que intervenga como parte pública en defensa de los derechos e intereses colectivos** (Ley 472, art. 21). Además, el procurador judicial tiene la función de intervenir en los procesos para defender el orden jurídico (D. L. 262 de 2000, art. 38).

**Interpretación.** «Parte pública» significa que actúa en el proceso con autonomía frente al actor y al demandado: puede pedir y aportar pruebas, alegar e impugnar en lo que la ley permita. No es un simple conceptuante final.

**En este caso.** La oposición de la empresa no tiene fundamento. La petición de pruebas técnicas es un acto propio de la parte pública, y resulta especialmente útil cuando el actor ha dejado de impulsar el proceso.

**Las trampas.** Reducir el papel del Ministerio Público a un concepto final, hacerlo depender del desistimiento del actor, o confundirlo con la función disciplinaria.''',
'M34q07': '''**La regla.** En la audiencia especial de pacto de cumplimiento, «la intervención del Ministerio Público y de la entidad responsable de velar por el derecho o interés colectivo será obligatoria», y la inasistencia de los funcionarios competentes es **causal de mala conducta, sancionable con destitución** (Ley 472, art. 27).

**Interpretación.** La ley quiere que en la audiencia esté quien puede comprometer a la entidad y quien defiende el interés público. Un delegado sin facultades no cumple el propósito del pacto.

**En este caso.** El procurador no puede dejar de asistir por otra diligencia: debe reorganizar su agenda o pedir con tiempo el reemplazo previsto por la Procuraduría. Además, debe advertir al juez que el alcalde envió a un contratista sin facultades, lo que impide un pacto válido.

**Las trampas.** Creer que el pacto solo interesa al actor y al demandado, aceptar a cualquier delegado o suponer que la inasistencia no tiene consecuencia disciplinaria.''',
'M34q08': '''**La regla.** En el pacto de cumplimiento las partes acuerdan la forma de protección de los derechos colectivos y el restablecimiento de las cosas; el juez lo revisa en cinco días y corrige sus vicios de ilegalidad con el consentimiento de las partes (Ley 472, art. 27). El incentivo económico de los arts. 39 y 40 fue **derogado** por la Ley 1425 de 2010.

**Interpretación.** El Ministerio Público asiste para verificar que el pacto proteja de verdad el derecho: obligaciones concretas, plazos, responsables y forma de verificación. Un compromiso de «adelantar gestiones» no protege nada.

**En este caso.** El proyecto es vago y contiene un pago al actor sin fundamento legal. El procurador debe oponerse y proponer obligaciones verificables, y pedir que se excluya el pago.

**Las trampas.** Avalar el pacto por respeto a la voluntad de las partes, intentar «reducir» un incentivo que ya no existe, o proponer una conversión a acción de grupo que la ley no contempla.''',
'M34q09': '''**La regla.** La audiencia de pacto se declara **fallida** cuando no comparece la totalidad de las partes interesadas, cuando no se formula proyecto de pacto o cuando las partes no consienten las correcciones del juez (Ley 472, art. 27). Fallida la audiencia, el juez decreta y practica las pruebas (art. 28).

**Interpretación.** El pacto es un acuerdo de todas las partes; no puede imponerse a un demandado ausente ni completarse con una adhesión posterior que la ley no prevé.

**En este caso.** La comercializadora no compareció. El juez debe declarar fallida la audiencia y continuar con la etapa probatoria. El procurador puede pedir allí las pruebas que acrediten el uso indebido del muelle.

**Las trampas.** Aprobar un pacto parcial, aplazar la audiencia por una regla que no existe, o dictar sentencia como si la inasistencia fuera confesión.''',
'M34q10': '''**La regla.** Antes de ser notificada la demanda y en cualquier estado del proceso, el juez puede decretar las medidas previas necesarias para prevenir un daño inminente; entre ellas, ordenar los actos necesarios cuando la conducta dañina es una omisión. Si la amenaza se debe a una omisión, el juez ordena el cumplimiento inmediato de la acción necesaria con un **término perentorio**, y si el peligro es inminente puede ordenar que la ejecute el actor o la comunidad **a costa del demandado** (Ley 472, art. 25 y par. 2).

**Interpretación.** La medida no espera a la contestación porque su finalidad es evitar el daño. La caución que menciona la norma es una garantía a cargo del demandado.

**En este caso.** Hay un informe técnico de riesgo, una creciente en tres semanas y una omisión de seis meses. El juez puede ordenar ya al municipio las obras en un término perentorio.

**Las trampas.** Exigir la contestación previa, limitar las medidas a la cesación de actividades o pedir caución al actor.''',
'M34q11': '''**La regla.** El auto que decreta medidas previas puede ser objeto de reposición y apelación; los recursos se conceden en el **efecto devolutivo** y deben resolverse en **cinco días** (Ley 472, art. 26). La oposición a las medidas solo procede por las causales que el mismo artículo señala.

**Interpretación.** El efecto devolutivo significa que la decisión se cumple mientras el superior resuelve. Es coherente con la finalidad preventiva de las medidas.

**En este caso.** La empresa debe suspender la maquinaria en el cauce mientras el tribunal decide. El procurador debe pedir al juez que haga cumplir la medida y vigilar que el recurso se resuelva en el término legal.

**Las trampas.** Afirmar el efecto suspensivo, negar la procedencia de la apelación o suponer que una caución suspende la medida.''',
'M34q12': '''**La regla.** Cuando la acción popular se dirige a proteger derechos colectivos amenazados por un acto administrativo o un contrato, el juez puede adoptar las medidas necesarias para hacer cesar la amenaza, **sin que pueda anular el acto o el contrato** (Ley 1437 de 2011, art. 144). El procurador judicial puede interponer acciones de nulidad absoluta de contratos estatales (D. L. 262 de 2000, art. 38, num. 1).

**Interpretación.** La acción popular y el medio de control de controversias contractuales tienen objetos distintos: la primera protege y ordena; el segundo declara la nulidad.

**En este caso.** El procurador debe advertir que la pretensión de nulidad no prospera en la popular, apoyar las medidas útiles (por ejemplo, frente al anticipo) y presentar él mismo la demanda de nulidad absoluta del contrato si encuentra la causal.

**Las trampas.** Creer que la moralidad administrativa autoriza al juez popular a anular, pedir el rechazo de la acción o suponer que solo la entidad puede alegar la nulidad absoluta.''',
'M34q13': '''**La regla.** El art. 11 de la Ley 472 de 1998 establecía que la acción popular podía promoverse durante el tiempo que subsistiera la amenaza o el peligro y fijaba cinco años cuando la acción se dirigía a volver las cosas a su estado anterior; esa parte fue declarada **inexequible**, de modo que la acción procede mientras subsista la amenaza.

**Interpretación.** La acción popular no está sometida a caducidad mientras persista la afectación del derecho colectivo. Los dos años son de la acción de grupo (art. 47).

**En este caso.** Los vertimientos se repiten desde 2019 y el último informe es de octubre de 2026: la amenaza subsiste. La excepción de caducidad debe negarse.

**Las trampas.** Aplicar los cinco años retirados del ordenamiento, trasladar los dos años de la acción de grupo o fraccionar la conducta continuada en hechos separados.''',
'M34q14': '''**La regla.** La jurisdicción de lo contencioso administrativo conoce de las acciones populares originadas en actos, acciones u omisiones de entidades públicas y de particulares que desempeñen funciones administrativas; **en los demás casos conoce la jurisdicción ordinaria civil** (Ley 472, art. 15). En primera instancia conocen los jueces administrativos y los **jueces civiles del circuito**; es competente el juez del lugar de ocurrencia de los hechos o el del domicilio del demandado, **a elección del actor** (art. 16).

**Interpretación.** La jurisdicción se define por el demandado y la función que ejerce, no por quién demanda.

**En este caso.** La demandada es una sociedad privada sin funciones administrativas: conoce el juez civil del circuito. El procurador puede elegir entre Santa Marta (lugar de los hechos) y Barranquilla (domicilio).

**Las trampas.** Llevarla a lo administrativo porque demanda el Ministerio Público, limitar la competencia al domicilio o asignarla a los jueces civiles municipales.''',
'M34q15': '''**La regla.** La sentencia que acoge la acción popular puede contener órdenes de hacer o no hacer, condenar al pago de perjuicios **en favor de la entidad pública no culpable** que tenga a su cargo el derecho, y exigir conductas para volver las cosas al estado anterior. Debe señalar un **plazo prudencial**, y el juez conserva competencia y **puede** conformar un comité de verificación con las partes, la entidad encargada, el **Ministerio Público** y una organización no gubernamental (Ley 472, art. 34). El incentivo fue derogado (Ley 1425 de 2010).

**Interpretación.** Los perjuicios en la popular reparan el daño al derecho colectivo, no el de los individuos.

**En este caso.** El municipio no culpable asumió el costo de la remediación: a él deben ir los perjuicios. El procurador debe pedir también plazo prudencial y el comité.

**Las trampas.** Pedir perjuicios para el actor o los vecinos, pedir el incentivo derogado o aceptar una sentencia meramente declarativa.''',
'M34q16': '''**La regla.** Quien incumple una orden judicial dictada en una acción popular incurre en **multa hasta de 50 salarios mínimos mensuales**, con destino al Fondo para la Defensa de los Derechos e Intereses Colectivos, **conmutable en arresto hasta de seis meses**. La impone la misma autoridad que dio la orden, mediante trámite incidental, y se consulta al superior, que decide en **tres días**; la consulta es en **efecto devolutivo** (Ley 472, art. 41).

**Interpretación.** El régimen de la tutela (Decreto 2591, art. 52: hasta 20 salarios) no se aplica a la acción popular, que tiene regla propia.

**En este caso.** El comité de verificación, del que hace parte el procurador, constató el incumplimiento. Procede el incidente ante el mismo juez, y el procurador debe apoyarlo con el informe del comité.

**Las trampas.** Importar los 20 salarios de la tutela, remitir a un proceso ejecutivo o pensar que la sanción solo queda en firme si el sancionado apela.''',
'M34q17': '''**La regla.** En la acción popular se aplican las normas procesales sobre costas, pero el juez **solo puede condenar al demandante** a sufragar los honorarios, gastos y costos del demandado **cuando la acción sea temeraria o de mala fe**; en caso de mala fe de cualquiera de las partes puede imponer multa hasta de veinte salarios mínimos (Ley 472, art. 38).

**Interpretación.** La regla protege la participación ciudadana: perder no significa abusar.

**En este caso.** El actor se apoyó en un informe oficial que luego se corrigió. No hay temeridad ni mala fe. El procurador debe conceptuar que no procede la condena pedida.

**Las trampas.** Aplicar la regla general de que el vencido paga, inventar un pago del Fondo o afirmar que el actor nunca responde, ni siquiera de mala fe.''',
'M34q18': '''**La regla.** La acción de grupo la ejerce un número plural de personas, **no inferior a veinte**, que reúnen condiciones uniformes respecto de una misma causa (Ley 472, art. 46). La Corte Constitucional, en la **C-116 de 2008**, condicionó la norma: no se requiere que veinte personas instauren la demanda; basta que un miembro del grupo actúe a su nombre y establezca en la demanda los criterios para identificar a los integrantes del grupo afectado.

**Interpretación.** El número de veinte se refiere al grupo afectado, no a los firmantes.

**En este caso.** La propietaria demanda con abogado e identifica las 34 viviendas y el criterio común. La demanda es admisible en ese punto, y los demás pueden integrarse en la oportunidad legal (arts. 55 y 56).

**Las trampas.** Exigir veinte firmantes, pedir una adhesión previa a la admisión o reservar la acción al Defensor del Pueblo.''',
'M34q19': '''**La regla.** La acción de grupo debe promoverse dentro de los **dos años** siguientes a la fecha en que se causó el daño **o cesó la acción vulnerante** causante del mismo (Ley 472, art. 47).

**Interpretación.** La ley da dos referencias; ante un daño continuado, la cesación permite contar desde el último momento de la conducta. Como la demandada es una empresa privada sin funciones administrativas, el proceso es civil y se rige por la Ley 472.

**Paso a paso.** 1) Inicio de los vertimientos: 5 de febrero de 2024. 2) Cesación verificada: martes 10 de marzo de 2026. 3) Dos años desde la cesación: viernes 10 de marzo de 2028. 4) Demanda: martes 20 de abril de 2027. 5) Conclusión: oportuna.

**En este caso.** La excepción de caducidad debe negarse.

**Las trampas.** Contar solo desde el primer vertimiento, trasladar la regla de la acción popular o aplicar los cuatro meses que el CPACA fija para pedir la nulidad de un acto administrativo.''',
'M34q20': '''**La regla.** En la reparación de los perjuicios causados a un grupo puede pedirse la nulidad del acto particular que afecta a veinte o más personas, **siempre que algún integrante del grupo haya agotado el recurso administrativo obligatorio** (Ley 1437 de 2011, art. 145). El término es de dos años, pero **cuando se pretenda la nulidad del acto** que causó el daño la demanda debe presentarse **dentro de los cuatro meses** siguientes a la comunicación, notificación, ejecución o publicación del acto (art. 164, num. 2, lit. h).

**Interpretación.** El término especial de cuatro meses opera para la pretensión de nulidad.

**Paso a paso.** 1) Notificación de la decisión del recurso: lunes 1 de marzo de 2027. 2) El término corre desde el 2 de marzo. 3) Cuatro meses: viernes 2 de julio de 2027. 4) Demanda: miércoles 21 de julio de 2027. 5) Conclusión: la pretensión de nulidad es extemporánea.

**En este caso.** El requisito del recurso está cumplido (lo agotó una familia), pero la nulidad se pidió tarde.

**Las trampas.** Aplicar los dos años a la nulidad, exigir que cada familia agote el recurso o contar desde que se dejó de recibir el subsidio.''',
'M34q21': '''**La regla.** Pueden presentar acciones de grupo las personas que sufrieron un perjuicio individual; el **Defensor del Pueblo y los personeros** pueden, sin perjuicio del derecho de los interesados, interponerlas en nombre de cualquier persona que se lo solicite o que esté en situación de desamparo o indefensión (Ley 472, art. 48). La acción exige **abogado** (art. 49).

**Interpretación.** La Ley 472 no enumera al Procurador General ni a sus delegados entre quienes presentan la acción de grupo, y el art. 38 del D. L. 262 atribuye al procurador judicial interponer acciones populares, de tutela, de cumplimiento y de nulidad, entre otras. Su papel aquí es orientar e intervenir en el proceso como Ministerio Público.

**En este caso.** Las 40 familias no tienen abogado. El procurador debe orientarlas a solicitar a la Defensoría o a la personería que presente la demanda y, una vez admitida, intervenir.

**Las trampas.** Presentar la acción a nombre propio, sustituirla por una popular que no indemniza o decir que no se necesita abogado.''',
'M34q22': '''**La regla.** La acción de cumplimiento exige la **renuencia**: que el accionante haya reclamado el cumplimiento y la autoridad se haya ratificado en el incumplimiento o **no haya contestado dentro de los diez días** siguientes (Ley 393 de 1997, art. 8). Si no se acompaña la prueba de la renuencia, salvo la excepción del perjuicio irremediable, **la demanda se rechaza de plano** (art. 12). Los días del plazo legal son hábiles (Ley 4 de 1913, art. 62).

**Interpretación.** Si la demanda se presenta antes de que venza el término sin respuesta, la renuencia no existe todavía.

**Paso a paso.** 1) Solicitud: lunes 1 de febrero de 2027. 2) El término corre desde el martes 2 de febrero. 3) Diez días hábiles, sin festivos: lunes 15 de febrero de 2027. 4) Demanda: martes 9 de febrero, antes del vencimiento. 5) Conclusión: no hay renuencia; rechazo de plano.

**En este caso.** No se alegó perjuicio irremediable. El procurador deberá presentar de nuevo la demanda después del 15 de febrero.

**Las trampas.** Contar días calendario, pensar que se puede inadmitir para «aportar» una renuencia inexistente o eximir al Ministerio Público.''',
'M34q23': '''**La regla.** La renuencia es requisito de procedibilidad, pero puede prescindirse de ella cuando cumplirla genere el **inminente peligro de sufrir un perjuicio irremediable**, caso en el cual debe ser sustentado en la demanda (Ley 393 de 1997, art. 8). La acción procede para el cumplimiento de normas con fuerza material de ley o de actos administrativos (art. 1).

**Interpretación.** La excepción depende del riesgo concreto, no de la calidad del demandante.

**En este caso.** El acuerdo de la corporación es un acto administrativo que impone un deber claro (suspender captaciones bajo cierto caudal). La quebrada que abastece a 600 familias se secará en días: esperar diez días haría irreparable el daño. El procurador puede demandar sin renuencia, sustentando el perjuicio con la medición y el informe del acueducto.

**Las trampas.** Tratar la renuencia como requisito absoluto, creer que basta ser Ministerio Público para omitirla o negar que la acción procede frente a actos de una corporación.''',
'M34q24': '''**La regla.** La acción de cumplimiento **no puede perseguir el cumplimiento de normas que establezcan gastos** (Ley 393 de 1997, art. 9, par.). Cualquier persona puede ejercerla (art. 4).

**Interpretación.** La exclusión protege la programación presupuestal: el juez no ordena gastos por esta vía. La renuencia constituida no supera esa causal de improcedencia, que opera por el contenido de la norma.

**En este caso.** El acuerdo ordena construir un centro de atención y apropiar los recursos: su cumplimiento exige ejecutar gasto. La acción es improcedente. El procurador puede explorar otras vías si se compromete un derecho colectivo o fundamental concreto.

**Las trampas.** Creer que la renuencia basta, conceder un plazo para gastar que la ley no permite o negar la legitimación del concejal, que como cualquier persona puede demandar.''',
'M34q25': '''**La regla.** La acción de cumplimiento no procede para la protección de derechos que puedan garantizarse mediante la acción de tutela; **en esos eventos, el juez le da a la solicitud el trámite de la tutela** (Ley 393 de 1997, art. 9).

**Interpretación.** La norma no ordena rechazar: reconduce el trámite para que la persona obtenga protección rápida de sus derechos fundamentales.

**En este caso.** Se trata de un adulto mayor de 79 años sin ingresos, con una pensión reconocida y no pagada durante siete meses: están en juego el mínimo vital y la seguridad social. El juez debe tramitar la solicitud como tutela, y el procurador debe conceptuar en ese sentido.

**Las trampas.** Tramitarla como cumplimiento porque la renuencia está probada, rechazarla de plano o remitirla a un ejecutivo laboral.''',
'M34q26': '''**La regla.** Si el fallo es favorable, ordena a la autoridad renuente cumplir el deber omitido en un término que **no puede exceder de diez días hábiles** contados desde la ejecutoria; si se requiere un plazo mayor, el juez lo determina previa sustentación (Ley 393 de 1997, art. 21). La acción **no tiene fines indemnizatorios** (art. 24).

**Interpretación.** El juez puede dar un plazo mayor, pero debe motivarlo en razones concretas (complejidad, trámites previos). Sin motivación rige el máximo legal.

**En este caso.** El proyecto fija tres meses sin explicación y condena en perjuicios. El procurador debe advertir ambas irregularidades para que el fallo se ajuste: plazo legal o sustentado, y sin condena indemnizatoria.

**Las trampas.** Creer que el juez fija libremente el plazo, trasladar las 48 horas de la tutela o enviar los perjuicios al Fondo de los derechos colectivos.''',
'M34q27': '''**La regla.** Dentro de los tres días siguientes a su notificación, la sentencia puede ser impugnada por el solicitante, la autoridad renuente o su representante y el Defensor del Pueblo. **La impugnación se concede en el efecto suspensivo, salvo que la suspensión genere un perjuicio irremediable del demandante** (Ley 393 de 1997, art. 26). El superior decide en diez días (art. 27).

**Interpretación.** La acción de cumplimiento se aparta de la tutela, donde la impugnación no suspende el fallo (Decreto 2591, art. 31). La excepción exige acreditar el perjuicio irremediable.

**En este caso.** El actor no alega ni prueba perjuicio alguno por la espera. La impugnación debe concederse en el efecto suspensivo.

**Las trampas.** Trasladar la regla de la tutela, negar la procedencia de la impugnación o inventar una caución.''',
'M34q28': '''**La regla.** Cualquier persona puede ejercer la acción de cumplimiento, y la ley menciona en especial al Procurador General, el Defensor del Pueblo y los contralores (Ley 393 de 1997, art. 4). El procurador judicial tiene la función de interponer acciones de cumplimiento (D. L. 262 de 2000, art. 38, num. 1). Todo demandante debe constituir la **renuencia**, salvo perjuicio irremediable (art. 8).

**Interpretación.** La legitimación especial del Ministerio Público no lo exime de los requisitos de procedibilidad.

**En este caso.** Hay un deber concreto (expedir un reglamento en seis meses), no hay gasto ni derecho fundamental en juego y no hay urgencia. El procurador debe pedir por escrito el cumplimiento y, si la secretaría se ratifica o guarda silencio diez días hábiles, demandar.

**Las trampas.** Demandar de inmediato por ser Ministerio Público, delegar en el Defensor por una supuesta falta de legitimación o acudir a la acción popular para exigir un deber reglamentario.''',
}

ENSAYOS = [E('P34', 'g2', 'Un caño contaminado, tres acciones: cómo escoge y conduce el procurador judicial', ['M34'], 8, '''
Las acciones populares, de grupo y de cumplimiento se parecen en el nombre y en que todas nacen de la Constitución (arts. 87 y 88), pero responden a preguntas diferentes. La popular pregunta **cómo se protege un derecho colectivo**; la de grupo, **cómo se paga a muchos afectados por una misma causa**; la de cumplimiento, **cómo se obliga a una autoridad a cumplir una norma**. El procurador judicial puede ser actor en la primera y en la tercera (D. L. 262 de 2000, art. 38, num. 1) e interviene en las tres. Esta lectura sigue un caso con el método **hechos → problema jurídico → norma → valoración → decisión**.

## Los hechos

En un municipio ribereño del Magdalena Medio, la empresa municipal de servicios públicos descarga sin tratamiento las aguas residuales de cuatro barrios a un caño que desemboca en una ciénaga. A la misma ciénaga vierte sus efluentes una planta privada de procesamiento de pescado. Un acuerdo del concejo ordenó a la secretaría de ambiente expedir, en seis meses, el reglamento de control de vertimientos a cuerpos de agua del municipio; han pasado dos años. Treinta y dos familias de pescadores perdieron su faena durante la mortandad de peces de marzo. La autoridad ambiental informa que, con el verano, el oxígeno disuelto puede caer a niveles que causen una nueva mortandad en pocas semanas.

## El problema jurídico

Hay tres problemas, y cada uno tiene su vía:

1. ¿Cómo se hace cesar la contaminación de la ciénaga? Es un problema de **derechos colectivos** (ambiente sano, equilibrio ecológico, salubridad pública: Ley 472, art. 4).
2. ¿Cómo se indemniza a las 32 familias? Es un problema de **perjuicios individuales con causa común** (art. 3).
3. ¿Cómo se obliga a la secretaría a expedir el reglamento? Es un problema de **cumplimiento de un acto administrativo** (Ley 393 de 1997, art. 1).

## La norma

**Acción popular.** Procede contra autoridades y particulares (Ley 472, art. 9). Ante la jurisdicción administrativa exige reclamación previa de quince días, salvo inminente peligro de perjuicio irremediable sustentado en la demanda (CPACA, arts. 144 y 161, num. 4). No caduca mientras subsista la amenaza (art. 11). El juez puede decretar medidas antes de notificar la demanda (art. 25), y no puede anular actos ni contratos (CPACA, art. 144).

**Acción de grupo.** Grupo de al menos veinte personas; basta que un integrante demande a nombre de todos (art. 46; C-116 de 2008). Caduca a los dos años desde el daño o desde que cesó la acción vulnerante (art. 47). Exige abogado (art. 49); el Defensor y los personeros pueden presentarla a nombre de quien lo solicite (art. 48).

**Acción de cumplimiento.** Exige renuencia: solicitud previa y diez días hábiles sin respuesta o con negativa, salvo perjuicio irremediable (Ley 393, art. 8). No procede para normas que establezcan gastos, ni cuando cabe tutela, ni cuando hay otro instrumento judicial, salvo perjuicio grave e inminente (art. 9). El fallo da hasta diez días hábiles para cumplir, salvo que se sustente un plazo mayor (art. 21), y no indemniza (art. 24).

## La valoración

**Sobre la urgencia.** El informe de la autoridad ambiental es la prueba central. Si anuncia una nueva mortandad en semanas, el procurador puede presentar la acción popular **sin reclamación previa**, pero debe sustentar el perjuicio irremediable con ese informe, no con afirmaciones generales. Si la urgencia no está probada, lo prudente es radicar la reclamación ante la empresa municipal y la planta y contar quince días hábiles.

**Sobre los demandados.** La empresa municipal es entidad pública y la planta un particular; como hay una entidad pública, conoce la jurisdicción administrativa (art. 15). El procurador demanda a ambos, porque las dos fuentes contaminan la misma ciénaga.

**Sobre la autoridad ambiental.** Si la corporación conocía los vertimientos y no hizo nada, no podría ser actora popular (art. 12, num. 3), pero sí puede ser vinculada como demandada por su omisión.

**Sobre los pescadores.** Su pretensión es pagar lo que perdieron, y eso no lo da la acción popular: en esta, los perjuicios se reconocen a la entidad pública no culpable (art. 34). La vía es la acción de grupo, con abogado o por medio de la Defensoría o la personería. El procurador no la presenta a nombre de ellos; los orienta e interviene luego.

**Sobre el reglamento.** El acuerdo impone un deber concreto, no ordena gasto y no compromete un derecho fundamental que deba tutelarse: es materia de acción de cumplimiento. Antes de demandar, el procurador debe pedir por escrito el cumplimiento y esperar diez días hábiles. Que la popular esté en curso no lo impide, pero conviene revisar que la orden pedida en cumplimiento no sea la misma que se busca en la popular, para no duplicar instrumentos (art. 9).

## La decisión y el seguimiento

1. **Acción popular** con medida cautelar: cesación de los vertimientos sin tratamiento de la planta y orden a la empresa municipal de ejecutar obras provisionales en un término perentorio (art. 25, par. 2).
2. En la **audiencia de pacto** (asistencia obligatoria del Ministerio Público y de la entidad responsable: art. 27), el procurador solo avala obligaciones concretas, con plazos, responsables e indicadores, y sin pagos al actor, porque el incentivo fue derogado (Ley 1425 de 2010). Si alguna parte no comparece, la audiencia es fallida y se pasa a pruebas.
3. En la **sentencia** pide órdenes de hacer con plazo prudencial y un **comité de verificación** del que forme parte el Ministerio Público (art. 34). Ante el incumplimiento, promueve el **desacato**: multa hasta de 50 salarios mínimos, conmutable en arresto, con consulta en efecto devolutivo (art. 41).
4. Orientación a los pescadores para la **acción de grupo**, que deben presentar dentro de los dos años, e intervención en ese proceso.
5. **Solicitud de cumplimiento** a la secretaría y, vencidos diez días hábiles sin respuesta, acción de cumplimiento con fallo de hasta diez días hábiles.

## Lo que se lleva al examen

- Primero pregunte **qué se pide**: proteger, indemnizar o hacer cumplir. Esa respuesta escoge la acción.
- Después, **qué requisito previo** hay: reclamación de quince días (popular ante lo administrativo) o renuencia de diez días (cumplimiento), y si hay perjuicio irremediable que permita omitirlo.
- Luego, **quién demanda**: el procurador sí en popular y cumplimiento; en grupo, los afectados con abogado, el Defensor o los personeros.
- Por último, **qué controla el Ministerio Público**: pacto concreto, sentencia con plazo y comité, desacato cuando no se cumple.
''')]
