# -*- coding: utf-8 -*-
"""Paquete B · Sustanciador 4SU-11 (PGN, Convocatoria 234-2026).
M21 lo contencioso administrativo (medios de control, caducidad y etapas del proceso)
· M22 la intervención del Ministerio Público y la sustanciación de conceptos y providencias.
Normas leídas el 15 dic. 2026 en el normograma de la Cancillería (CPACA por partes, Ley 2080 de 2021,
Ley 2220 de 2022, CGP, Ley 906 de 2004 y Decreto Ley 262 de 2000). Fechas calculadas con Python,
con los festivos de 2026 y 2027; se evitaron la vacancia judicial colectiva y la Semana Santa."""
from _h import MOD, MQ, L, C, T

# ---------------------------------------------------------------- M21
M21 = MOD('M21', '8', 'Lo contencioso administrativo: medios de control, caducidad y etapas del proceso',
 'Qué conoce la jurisdicción, qué se pide con cada medio de control, qué se exige antes de demandar, cuándo caduca, y el camino de la demanda a la sentencia con sus recursos y medidas cautelares',
 '#D9E7F5', 'oficial', [1, 4, 5, 7],
 'Conocimiento esencial específico: CPACA (Ley 1437 de 2011, parte segunda) · propósito del empleo: sustanciar e impulsar los procesos en lo contencioso administrativo', 3,
 [L('M21l1', 'Qué conoce la jurisdicción y con qué medio se pide', '''
**El objeto.** Los procesos contencioso administrativos buscan la **efectividad de los derechos** reconocidos en la Constitución y la ley y la **preservación del orden jurídico** (CPACA, art. 103).

**Lo que sí conoce (art. 104):** controversias por **actos, contratos, hechos, omisiones y operaciones** sujetos al derecho administrativo en los que estén involucradas entidades públicas o particulares con función administrativa.

**Lo que no conoce (art. 105):**
| Asunto | Va a |
|---|---|
| Contratos y daños de entidades públicas financieras o aseguradoras vigiladas por la Superfinanciera, en el **giro ordinario** de sus negocios | Jurisdicción ordinaria |
| Decisiones de autoridades administrativas **en función jurisdiccional** | Su propio régimen (salvo los recursos asignados a lo contencioso) |
| Decisiones en **juicios de policía** regulados por la ley | No son controlables aquí |
| Conflictos **laborales** entre entidades y sus **trabajadores oficiales** | Jurisdicción ordinaria laboral |

**Los medios de control que más ve un procurador judicial:**
| Medio | Qué se pide | Ojo |
|---|---|---|
| Nulidad (art. 137) | Anular un acto **general** | Causales: infracción de normas superiores, falta de competencia, forma irregular, violación de audiencia y defensa, falsa motivación, desviación de poder |
| Nulidad y restablecimiento (art. 138) | Anular un acto **particular** (expreso o presunto) y restablecer el derecho | También contra un acto **general** que lesionó directamente al demandante, si se demanda en **4 meses** desde su publicación |
| Electoral (art. 139) | Anular elecciones, **nombramientos** y llamamientos a corporaciones | Caduca en 30 días |
| Reparación directa (art. 140) | Indemnizar un daño por **hecho, omisión, operación** u ocupación de inmueble | No sirve para anular actos |
| Controversias contractuales (art. 141) | Existencia, nulidad, revisión, incumplimiento, nulidad de actos contractuales, **liquidación judicial** | Lo puede pedir cualquiera de las partes |
| Repetición (art. 142) | Que el servidor que con **dolo o culpa grave** causó una condena devuelva lo pagado | Exige haber pagado antes |
| Colectivos (art. 144) y cumplimiento (art. 146) | Proteger derechos colectivos; hacer cumplir una norma o un acto | Reclamación previa (15 días) y renuencia |

> Para recordarlo: **acto general = nulidad · acto particular = nulidad y restablecimiento · hecho u omisión = reparación directa · contrato = controversias contractuales · condena por culpa grave de un servidor = repetición.**
''', rec='La jurisdicción conoce actos, contratos, hechos, omisiones y operaciones administrativas (art. 104), menos lo del art. 105: financieras en su giro ordinario, función jurisdiccional, juicios de policía y trabajadores oficiales.', trampa='Llevar a lo contencioso el reclamo laboral de un trabajador oficial o la decisión de un juicio de policía.', fuentes=['L1437P2']),
  L('M21l2', 'Antes de demandar: requisitos previos y caducidad', '''
**Requisitos previos (art. 161):**
| Medio | Qué debe hacerse antes |
|---|---|
| Nulidad y restablecimiento, reparación directa, contractuales (si es conciliable) | **Conciliación extrajudicial** ante el agente del Ministerio Público (num. 1, mod. Ley 2080, art. 34) |
| Nulidad y restablecimiento contra acto particular | Haber ejercido y decidido los **recursos obligatorios** (la apelación; la reposición no lo es). Si la autoridad **no dio oportunidad** de recurrir, no se exige. Si hubo **silencio negativo** frente a la primera petición, se demanda directo el acto presunto (num. 2) |
| Cumplimiento | Constituir en **renuencia** (num. 3) |
| Derechos colectivos | **Reclamación** previa del art. 144 (num. 4) |
| Repetición | Haber **pagado** (num. 5) |

**La conciliación es facultativa** en asuntos laborales y pensionales, en ejecutivos (salvo los de la Ley 1551 de 2012), cuando el demandante pide **medidas cautelares patrimoniales**, en **repetición** y cuando demanda **una entidad pública**.

**La solicitud de conciliación suspende la caducidad** hasta que se firme el acta, se expida la constancia o venzan **tres meses**, lo que ocurra primero, y **una sola vez** (Ley 2220 de 2022, arts. 56 y 96). Las partes pueden prorrogar el trámite tres meses más (art. 60), pero ante el Ministerio Público esa prórroga **no** suspende la caducidad (art. 96, parágrafo).

**Caducidad (art. 164):**
| Medio | Término | Desde |
|---|---|---|
| Nulidad; prestaciones periódicas; silencio; cumplimiento (si el acto conserva fuerza ejecutoria) | **En cualquier tiempo** | — |
| Nulidad y restablecimiento | **4 meses** | Día siguiente a la notificación, comunicación, ejecución o publicación |
| Electoral | **30 días** | Día siguiente a la declaración en audiencia o a la publicación del nombramiento |
| Reparación directa | **2 años** | Día siguiente al hecho u omisión, o al conocimiento posterior si se prueba que no pudo conocerse antes |
| Contractual | **2 años** | Según el caso: perfeccionamiento (nulidad del contrato; la absoluta, mientras esté vigente), firma del acta o ejecutoria del acto de liquidación, o el fin del plazo para liquidar |
| Repetición | **2 años** | Día siguiente al pago |

**Cómo se cuentan meses y años (CGP, art. 118):** vencen el **mismo día** del mes o año en que empezaron a correr; si ese día es **inhábil**, se pasa al **primer día hábil** siguiente. No se cuentan en días hábiles.

> Para recordarlo: **antes de demandar: conciliar, apelar, constituir en renuencia, reclamar o pagar, según el medio. Después: 4 meses para el acto, 2 años para el hecho, el contrato y la repetición, 30 días para lo electoral.**
''', rec='Conciliación obligatoria en nulidad y restablecimiento, reparación directa y contractuales; facultativa en laborales, pensionales, repetición, con medidas cautelares patrimoniales o si demanda una entidad. La solicitud suspende la caducidad una sola vez y hasta tres meses.', trampa='Contar los cuatro meses de caducidad como si fueran días hábiles, o creer que cada nueva solicitud de conciliación vuelve a suspender el término.', fuentes=['L1437P2', 'L2220', 'L1564']),
  L('M21l3', 'De la demanda a la sentencia', '''
**1. La demanda.** Se presenta por abogado (art. 160) y debe indicar el **canal digital** de las partes y del apoderado (art. 162, num. 7). Al radicarla, el demandante **envía copia** de la demanda y sus anexos al demandado por medio electrónico, salvo que pida **medidas cautelares previas** o no sepa dónde notificarlo (num. 8).

**2. El juez decide sobre ella:**
| Decisión | Cuándo | Qué sigue |
|---|---|---|
| **Inadmitir** (art. 170) | Le falta un requisito | Auto con reposición que señala los defectos; **10 días** para corregir. Si no corrige, se rechaza |
| **Rechazar** (art. 169) | Operó la **caducidad**; no se corrigió a tiempo; el asunto **no es controlable** | Devuelve anexos; el auto es apelable (art. 243, num. 1) |
| **Admitir** (art. 171) | Cumple | Notificación personal al demandado, al **Ministerio Público** y a terceros con interés directo; por estado al actor |

**3. Notificación y traslado.** El auto admisorio se envía al buzón judicial; el traslado de **30 días** (art. 172) empieza a contarse **a los dos días hábiles siguientes al envío** y corre desde el día siguiente (art. 199). La demanda puede **reformarse una vez** hasta **10 días** después del traslado (art. 173).

**4. Las tres etapas (art. 179):**
| Audiencia | Plazo | Qué pasa |
|---|---|---|
| **Inicial** (art. 180) | Dentro del **mes** siguiente al vencimiento del traslado | Apoderados obligados (multa de 2 salarios mínimos si faltan sin justificación); saneamiento, excepciones previas pendientes, fijación del litigio, invitación a conciliar, medidas cautelares, decreto de pruebas |
| **De pruebas** (art. 181) | Hasta **15 días** | Al cerrarla, cita a alegaciones en máximo **20 días**, o pide **alegatos escritos en 10 días** y dicta sentencia en 20 |
| **Alegaciones y juzgamiento** (art. 182) | — | Hasta 20 minutos por parte; puede intervenir el Ministerio Público; sentencia oral o anuncio del sentido |

**Sentencia anticipada (art. 182A):** asuntos de puro derecho o sin pruebas por practicar, petición conjunta de las partes, o cuando está probada la **cosa juzgada, caducidad, transacción, conciliación, falta manifiesta de legitimación o prescripción**. Se corre traslado para alegar por escrito y la sentencia se expide por escrito. La sentencia siempre es **motivada** (art. 187).

> Para recordarlo: **inadmitir es dar 10 días para corregir; rechazar es cerrar la puerta. Traslado de 30 días que arranca dos días hábiles después del envío. Inicial al mes, pruebas en 15, alegaciones en 20.**
''', rec='Inadmisión: 10 días para corregir. Rechazo: caducidad, no corregir o asunto no controlable. Traslado: 30 días, contados tras dos días hábiles del envío. Inicial dentro del mes; pruebas hasta 15 días; alegatos escritos en 10.', trampa='Inadmitir una demanda caducada para que la «corrijan», o contar el traslado desde el mismo día en que se envió el mensaje.', fuentes=['L1437P2', 'L2080R']),
  L('M21l4', 'Recursos y medidas cautelares', '''
**Recursos ordinarios contra autos y sentencias (mod. Ley 2080):**
| Recurso | Procede contra | Plazo y forma |
|---|---|---|
| **Reposición** (art. 242) | Todos los autos, salvo norma en contrario | Según el CGP |
| **Apelación de autos** (arts. 243 y 244) | Los que rechazan la demanda, ponen fin al proceso, aprueban o imprueban conciliaciones, liquidan condenas, deciden medidas cautelares, niegan terceros o **niegan pruebas** | En audiencia: **oral, enseguida**. Por estado: **escrito, 3 días** |
| **Apelación de sentencias** (art. 247) | Sentencias de primera instancia | **10 días** desde la notificación, sustentada ante quien la dictó |
| **Queja** (art. 245) | Cuando se niega, rechaza o declara desierta la apelación, o se concede en otro efecto | Ante el superior |
| **Súplica** (art. 246) | Autos del **magistrado ponente** que serían apelables, dictados en única instancia o durante la apelación, y los que declaran falta de competencia o rechazan la apelación | Escrito, 3 días; la deciden los demás magistrados de la sala |

**Efecto:** sentencias y autos de los nums. 1 a 4 del art. 243, **suspensivo**; los demás, **devolutivo** (par. 1). **Sin recursos ordinarios** (art. 243A): sentencias de única y segunda instancia, lo que decide una reposición (salvo puntos nuevos), una apelación, una queja o una súplica.

**Extraordinarios, en lo básico:** **revisión** contra sentencias ejecutoriadas, dentro del **año** siguiente a la ejecutoria (art. 251), y **unificación de jurisprudencia** contra sentencias de única y segunda instancia de los tribunales (art. 257).

**Medidas cautelares (arts. 229 a 236):**
- Se piden en los procesos declarativos, **sustentadas**, antes de notificar el admisorio o en cualquier estado. **No son prejuzgamiento.**
- Pueden ser preventivas, conservativas, anticipativas o de **suspensión** provisional de un acto, que procede por violación de las normas invocadas que surja del análisis del acto o de las pruebas.
- **Caución**: no se exige en la suspensión provisional de actos, en derechos colectivos, en tutela ni cuando la pide una entidad pública.
- Trámite: traslado de **5 días** y decisión en los **10** siguientes; si hay **urgencia**, se decreta sin notificar antes a la otra parte. Los recursos contra lo que se decida se resuelven en máximo **20 días**.

> Para recordarlo: **auto en audiencia: se apela ya y de viva voz; por estado: 3 días. Sentencia: 10 días. Se niega la apelación: queja. Auto del ponente: súplica.**
''', rec='Reposición: todos los autos. Apelación de autos: oral en audiencia o 3 días por estado. Sentencia: 10 días. Queja: niegan la apelación. Súplica: autos del ponente. Suspensión provisional sin caución.', trampa='Dejar para «los tres días siguientes» la apelación de un auto que se dictó y notificó en audiencia.', fuentes=['L1437P2', 'L2080R']),
 ],
 T('Lo contencioso administrativo', T('!Qué conoce', 'Actos, contratos, hechos, omisiones, operaciones', 'No: financieras en su giro, función jurisdiccional, policía, trabajadores oficiales'),
   T('!Medios de control', 'Nulidad: acto general', 'N y R: acto particular (o general que lesiona)', 'Electoral: 30 días', 'Reparación directa: hecho u omisión', 'Contractual', 'Repetición: pago previo'),
   T('!Antes y a tiempo', 'Conciliar (salvo facultativa)', 'Recursos obligatorios', 'Suspensión: una vez, hasta 3 meses', '4 meses · 2 años · cualquier tiempo'),
   T('!El proceso', 'Inadmitir (10 días) · rechazar · admitir', 'Traslado 30 días tras dos días hábiles', 'Inicial · pruebas · alegaciones', 'Sentencia anticipada'),
   T('!Recursos y cautelas', 'Reposición · apelación · queja · súplica', 'Apelar auto en audiencia: oral', 'Sentencia: 10 días', 'Cautelares: 5 + 10 días; urgencia')),
 [
 MQ('M21q01', 'En la Procuraduría 17 Judicial II para Asuntos Administrativos de Bucaramanga, el sustanciador revisa una solicitud de conciliación que presentó un operario de mantenimiento de la licorera departamental, empresa industrial y comercial del Estado, vinculado como trabajador oficial. Reclama horas extras de 2025. En la solicitud adjunta 40 folios de planillas y pide que la audiencia sea virtual. El procurador le pide un primer análisis de jurisdicción.',
   'Según el artículo 105 del CPACA, el sustanciador debe advertir que el conflicto del operario corresponde a',
   ('la jurisdicción ordinaria laboral, porque el CPACA excluye de lo contencioso los conflictos laborales con trabajadores oficiales', 'Correcto. CPACA, art. 105, num. 4.'),
   [('la jurisdicción contencioso administrativa, porque el empleador es una entidad pública y toda controversia con ella se tramita allí', 'Que el empleador sea público no basta: el art. 105 excluye este conflicto.'),
    ('la jurisdicción contencioso administrativa por reparación directa, porque las horas no pagadas son un daño causado por una omisión', 'Reparación directa para un salario es una calificación forzada; además no hay jurisdicción.'),
    ('la propia empresa, que debe resolverlo como recurso de apelación antes de que intervenga cualquier juez o el procurador judicial', 'Inventa una vía administrativa previa obligatoria.')],
   'Ley 1437 de 2011, art. 105, num. 4', lib='L1437P2', d=1, b=2, f='quien', r='Trabajador oficial contra su entidad: jurisdicción ordinaria laboral.'),
 MQ('M21q02', 'Un inspector de policía de San Gil resolvió una querella por perturbación a la posesión de un predio rural y ordenó al querellado retirar una cerca. El querellado acude a la Procuraduría Provincial y luego a la Procuraduría Judicial para Asuntos Administrativos, convencido de que puede pedir ante el juez administrativo la nulidad de esa orden. Trae copia del acta de la diligencia y fotografías de la cerca. El sustanciador revisa el CPACA.',
   'De acuerdo con el artículo 105 del CPACA, la orientación correcta para el querellado es que la decisión del inspector',
   ('no es controlable ante lo contencioso administrativo, porque se profirió en un juicio de policía regulado por la ley', 'Correcto. CPACA, art. 105, num. 3.'),
   [('puede demandarse en nulidad simple en cualquier tiempo, porque toda decisión de una autoridad municipal es un acto administrativo', 'El art. 105 excluye expresamente los juicios de policía.'),
    ('puede demandarse en nulidad y restablecimiento dentro de los cuatro meses, porque le impuso una obligación particular', 'La exclusión del art. 105 impide acudir a cualquier medio de control.'),
    ('debe demandarse en reparación directa, porque retirar la cerca le causa un daño material que el municipio debe pagar', 'Cambia la orden policiva por un hecho dañoso; tampoco procede.')],
   'Ley 1437 de 2011, art. 105, num. 3', lib='L1437P2', d=2, b=3, f='quien', r='Juicio de policía regulado por la ley: fuera de lo contencioso.'),
 MQ('M21q03', 'Al Procurador 9 Judicial II Administrativo le llegan dos asuntos el mismo día. En el primero, un cliente demanda a un banco de propiedad estatal, vigilado por la Superintendencia Financiera, por un cobro indebido en su cuenta de ahorros. En el segundo, un contratista discute el incumplimiento de un contrato de obra con el Ministerio de Transporte. Ambos expedientes tienen más de 200 folios. El sustanciador debe clasificar la jurisdicción.',
   'Al aplicar los artículos 104 y 105 del CPACA, el sustanciador concluye que el asunto del Ministerio es contencioso y que el del banco',
   ('es de la jurisdicción ordinaria, porque se trata del giro ordinario de los negocios de una entidad financiera vigilada por la Superfinanciera', 'Correcto. CPACA, art. 105, num. 1, frente al art. 104.'),
   [('también es contencioso, porque basta que el banco sea de propiedad estatal para que conozca siempre la jurisdicción administrativa', 'El art. 105 hace la excepción para las financieras en su giro ordinario.'),
    ('es contencioso solo si el cliente pide la nulidad del cobro, porque en ese caso habría un acto administrativo de por medio', 'Un débito en una cuenta no es un acto administrativo controlable.'),
    ('debe enviarse a la Superintendencia Financiera como juez, porque cualquier queja sobre bancos públicos es de su competencia', 'Atribuye a la Superintendencia una competencia general que el caso no muestra.')],
   'Ley 1437 de 2011, arts. 104 y 105, num. 1', lib='L1437P2', d=3, b=4, f='contrastado', r='Entidad financiera estatal en su giro ordinario: jurisdicción ordinaria.'),
 MQ('M21q04', 'El 2 de febrero de 2026 un concejo municipal publicó un acuerdo general que suprimió el auxilio de transporte para los contratistas de prestación de servicios de la alcaldía. Una contratista, a quien ese acuerdo dejó de pagarle el auxilio desde marzo, quiere que lo anulen y le devuelvan lo dejado de recibir. Consulta el 10 de abril de 2026 en la procuraduría judicial. Es la primera vez que acude a la entidad y viene acompañada de su hija.',
   'De acuerdo con el artículo 138 del CPACA, la contratista puede pedir la nulidad del acuerdo y el restablecimiento de su derecho',
   ('si demanda dentro de los cuatro meses siguientes a la publicación, porque la ley lo permite frente al acto general que la lesionó', 'Correcto. CPACA, art. 138, inciso segundo.'),
   [('en cualquier tiempo, porque el acto es de carácter general y contra estos la demanda nunca caduca, aunque se pida el restablecimiento', 'En cualquier tiempo solo la nulidad simple; con restablecimiento hay cuatro meses.'),
    ('solo después de pedir al concejo un acto particular que la excluya, porque contra un acuerdo general no cabe restablecimiento', 'El art. 138 sí admite el restablecimiento frente al acto general.'),
    ('dentro de los dos años siguientes al primer mes sin pago, porque el auxilio dejado de recibir es un daño por omisión', 'Mezcla la caducidad de la reparación directa con un daño que viene de un acto.')],
   'Ley 1437 de 2011, arts. 137, 138 y 164', lib='L1437P2', d=3, b=4, f='cuando', r='Acto general que lesiona directamente: nulidad y restablecimiento en 4 meses desde la publicación.'),
 MQ('M21q05', 'Una alcaldía publicó en la forma legal el decreto de nombramiento de un jefe de oficina que, según un veedor, no cumple el requisito de experiencia. El veedor no tiene interés personal en el cargo. Lleva el decreto impreso y el manual de funciones a la Procuraduría Judicial para Asuntos Administrativos de Tunja y pregunta qué medio de control usar y desde cuándo cuenta el plazo.',
   'Conforme a los artículos 139 y 164 del CPACA, el sustanciador le explica que procede la nulidad electoral y que el plazo',
   ('es de treinta días y se cuenta desde el día siguiente a la publicación del acto de nombramiento hecha en la forma legal', 'Correcto. CPACA, arts. 139 y 164, num. 2, lit. a.'),
   [('es de cuatro meses desde la posesión del jefe de oficina, porque el nombramiento solo produce efectos cuando este se posesiona', 'Ese término es el de la nulidad y restablecimiento; el electoral es de 30 días.'),
    ('no existe, porque quien demanda sin interés personal solo busca la legalidad y la nulidad puede pedirse en cualquier tiempo', 'Los actos de nombramiento tienen su medio y su caducidad propios.'),
    ('es de treinta días contados desde que el veedor conoció el decreto, sin importar la fecha en que la alcaldía lo publicó', 'La ley cuenta desde la publicación, no desde el conocimiento de cada interesado.')],
   'Ley 1437 de 2011, arts. 139 y 164, num. 2, lit. a', lib='L1437P2', d=2, b=3, f='cuando', r='Nombramiento: nulidad electoral, 30 días desde el día siguiente a la publicación.'),
 MQ('M21q06', 'Un contratista de interventoría de una gobernación no estuvo de acuerdo con la liquidación unilateral de su contrato. La resolución que aprobó esa liquidación quedó ejecutoriada el 6 de mayo de 2025, después de resolverse la reposición. Hoy, el contratista presenta solicitud de conciliación y el sustanciador de la procuraduría judicial administrativa debe registrar en el sistema el término de caducidad del asunto.',
   'Según el artículo 164 del CPACA, en una controversia contractual de un contrato liquidado unilateralmente, el término de dos años se cuenta',
   ('desde el día siguiente a la ejecutoria del acto administrativo que aprobó la liquidación unilateral del contrato', 'Correcto. CPACA, art. 164, num. 2, lit. j, ord. iv.'),
   [('desde el día siguiente a la terminación del contrato, porque desde ese momento ya existían los motivos para demandar', 'Esa es la regla de los contratos que no requieren liquidación.'),
    ('desde el día siguiente al perfeccionamiento del contrato, porque así se cuenta en toda controversia contractual', 'Esa es la regla cuando se pide la nulidad del contrato.'),
    ('desde la fecha en que el contratista presente la solicitud de conciliación, porque solo entonces se fija el litigio', 'La solicitud suspende el término; no lo hace empezar.')],
   'Ley 1437 de 2011, art. 164, num. 2, lit. j', lib='L1437P2', d=2, b=3, f='cuando', r='Liquidación unilateral: dos años desde la ejecutoria del acto que la aprueba.'),
 MQ('M21q07', 'Un contrato de suministro de un hospital público terminó por vencimiento del plazo el 15 de marzo de 2025. Requería liquidación, el contrato no fijó plazo para hacerla de común acuerdo y la entidad nunca la hizo, ni bilateral ni unilateralmente. El proveedor reclama saldos y pregunta en la procuraduría judicial hasta cuándo puede demandar. La auxiliar que lo atendió anotó mal su número de cédula en la ficha.',
   'Al aplicar el artículo 164 del CPACA a un contrato que no se liquidó, el sustanciador concluye que el plazo de dos años para demandar',
   ('vence en septiembre de 2027, porque corre desde que pasan dos meses después de los cuatro meses siguientes a la terminación', 'Correcto. 15 mar. + 4 meses = 15 jul. 2025; + 2 meses = 15 sep. 2025; + 2 años: septiembre de 2027.'),
   [('vence en marzo de 2027, porque los dos años de las controversias contractuales se cuentan desde la terminación del contrato', 'Esa regla es para los contratos que no requieren liquidación.'),
    ('vence en julio de 2027, porque los dos años empiezan a contar apenas pasan los cuatro meses siguientes a la terminación', 'Omite los dos meses que la ley suma para la liquidación unilateral.'),
    ('no ha empezado a correr, porque mientras el contrato no se liquide no existe una fecha cierta desde la cual contar la caducidad', 'La ley fija el punto de partida aunque la liquidación nunca ocurra.')],
   'Ley 1437 de 2011, art. 164, num. 2, lit. j, ord. v', lib='L1437P2', d=3, b=4, f='calculo', r='Sin liquidar: 4 meses + 2 meses desde la terminación, y desde ahí dos años.'),
 MQ('M21q08', 'El procurador judicial administrativo de Neiva recibe de una veeduría la copia de un contrato de arrendamiento firmado en 2022 por un municipio, aún en ejecución, con una sociedad cuyo representante legal es concejal en ejercicio. La veeduría cree que «ya pasaron más de dos años y nada se puede hacer». El sustanciador debe proyectar la respuesta. El contrato tiene un otrosí de 2024 que solo cambió el canon.',
   'De acuerdo con el artículo 164 del CPACA, frente a la nulidad absoluta de ese contrato la respuesta debe señalar que',
   ('todavía puede demandarse, porque la nulidad absoluta del contrato puede pedirse mientras este se encuentre vigente', 'Correcto. CPACA, art. 164, num. 2, lit. j.'),
   [('ya caducó, porque la nulidad del contrato debía demandarse dentro de los dos años siguientes a su perfeccionamiento, sin excepción', 'Olvida la regla especial de la nulidad absoluta mientras el contrato está vigente.'),
    ('puede demandarse dentro de los dos años siguientes al otrosí de 2024, porque toda modificación reinicia el término de caducidad', 'El otrosí no reinicia nada; la regla es la vigencia del contrato.'),
    ('solo puede discutirse mediante una acción popular, porque la nulidad de los contratos no es un medio de control contencioso', 'La nulidad del contrato es pretensión de las controversias contractuales.')],
   'Ley 1437 de 2011, arts. 141 y 164, num. 2, lit. j; art. 303, num. 3', lib='L1437P2', d=2, b=3, f='cuando', r='Nulidad absoluta del contrato: mientras esté vigente.'),
 MQ('M21q09', 'Un municipio pagó el 20 de abril de 2026 una condena por la muerte de un motociclista en una vía sin señalizar, y el comité de conciliación decidió repetir contra el secretario de obras que, según el fallo, omitió la señalización con culpa grave. La abogada externa del municipio pregunta en la procuraduría judicial cuál es el plazo. El secretario ya no trabaja en la alcaldía.',
   'Según el artículo 164 del CPACA, la demanda de repetición que el municipio prepara contra el exsecretario debe presentarse',
   ('dentro de los dos años contados desde el día siguiente al pago, o a más tardar desde que venció el plazo legal para pagar', 'Correcto. CPACA, art. 164, num. 2, lit. l.'),
   [('dentro de los dos años siguientes al accidente del motociclista, porque la repetición nace del mismo hecho que originó la condena', 'La repetición se cuenta desde el pago, no desde el hecho.'),
    ('dentro de los cuatro meses siguientes a la decisión del comité, porque esa decisión es el acto administrativo que se demanda', 'La decisión del comité no es el acto demandado ni marca la caducidad.'),
    ('en cualquier tiempo, porque el exsecretario dejó el cargo y la acción contra exservidores no caduca mientras viva', 'Regla inventada.')],
   'Ley 1437 de 2011, arts. 142 y 164, num. 2, lit. l', lib='L1437P2', d=2, b=3, f='cuando', r='Repetición: dos años desde el día siguiente al pago.'),
 MQ('M21q10', 'Una gobernación fue condenada a pagar perjuicios por un despido que el juez consideró arbitrario. Antes de pagar, porque la tesorería no tiene recursos este año, el comité de conciliación quiere demandar de una vez en repetición al exdirector que firmó el retiro, «para no perder tiempo». El apoderado presenta el borrador a la procuraduría judicial para que el procurador lo conozca. El borrador tiene 18 páginas.',
   'Conforme al artículo 161 del CPACA, la observación que debe proyectar el sustanciador sobre el borrador de repetición es que',
   ('la repetición exige que la entidad haya pagado antes la condena, y sin ese pago la demanda no cumple el requisito previo', 'Correcto. CPACA, art. 161, num. 5.'),
   [('la demanda es viable sin pagar, porque la repetición protege el patrimonio público y la urgencia justifica adelantarla', 'El requisito del pago previo no cede por urgencia.'),
    ('primero debe adelantarse la conciliación extrajudicial con el exdirector, porque es obligatoria en todos los medios de control', 'En repetición la conciliación es facultativa (art. 161, num. 1).'),
    ('la entidad debe pedir antes a la Contraloría un fallo de responsabilidad fiscal, porque sin él no hay culpa grave que probar', 'Mezcla el proceso fiscal con un requisito que la ley no exige.')],
   'Ley 1437 de 2011, arts. 142 y 161, nums. 1 y 5', lib='L1437P2', d=2, b=3, f='quesigue', r='Repetición: primero pagar; la conciliación es facultativa.'),
 MQ('M21q11', 'En agosto de 2023 una empresa de servicios públicos municipal rellenó una zanja junto a un predio rural sin avisar al dueño, que vive en otra ciudad. Al visitar la finca en junio de 2025, el dueño encontró que el relleno había tapado el nacimiento de agua del que tomaba el ganado. Prueba con certificado médico que estuvo incapacitado y sin poder viajar todo ese tiempo. En diciembre de 2026 pide conciliación.',
   'Según el artículo 164 del CPACA, en la reparación directa los dos años pueden contarse desde junio de 2025',
   ('si el dueño prueba que no pudo conocer el daño cuando ocurrió, porque entonces el término corre desde que lo conoció', 'Correcto. CPACA, art. 164, num. 2, lit. i.'),
   [('en todos los casos, porque el término de la reparación directa siempre se cuenta desde que la víctima conoce el daño, sin más requisito', 'La ley exige probar la imposibilidad de conocerlo antes.'),
    ('solo si la empresa reconoce por escrito que no le avisó, porque la caducidad depende de la confesión de la entidad', 'Regla inventada.'),
    ('nunca, porque la reparación directa caduca a los dos años del hecho y en agosto de 2025 ya había vencido el término', 'Desconoce la excepción del conocimiento posterior.')],
   'Ley 1437 de 2011, arts. 140 y 164, num. 2, lit. i', lib='L1437P2', d=3, b=4, f='cuando', r='Reparación directa: desde el conocimiento posterior solo si se prueba que no pudo conocerse antes.'),
 MQ('M21q12', 'Una resolución de una corporación autónoma regional, en firme desde enero de 2020, ordenó a un municipio construir una planta de tratamiento. El municipio nunca la construyó y la corporación no hizo nada para ejecutarla. En noviembre de 2026 una junta de acción comunal constituye en renuencia al municipio y quiere presentar acción de cumplimiento. El sustanciador revisa la caducidad y, de paso, la fuerza del acto.',
   'De acuerdo con el artículo 164 del CPACA, la acción de cumplimiento que la junta de acción comunal quiere presentar contra esa resolución',
   ('puede no proceder, porque solo va en cualquier tiempo si el acto conserva su fuerza ejecutoria, y lleva más de cinco años sin ejecutarse', 'Correcto. CPACA, art. 164, num. 1, lit. e, en relación con el art. 91, num. 3.'),
   [('procede sin problema, porque la acción de cumplimiento de actos administrativos se presenta en cualquier tiempo, sin ninguna condición', 'El lit. e condiciona: que el acto no haya perdido fuerza ejecutoria.'),
    ('caducó a los cuatro meses de la firmeza de la resolución, porque el cumplimiento de un acto particular sigue ese término', 'Confunde el cumplimiento con la nulidad y restablecimiento.'),
    ('procede porque la renuencia reciente revive la fuerza ejecutoria del acto, aunque hayan pasado más de cinco años', 'La renuencia es un requisito previo; no revive la ejecutoriedad.')],
   'Ley 1437 de 2011, arts. 91, 146, 161, num. 3, y 164, num. 1, lit. e', lib='L1437P2', d=3, b=5, f='quepasa', r='Cumplimiento: en cualquier tiempo, salvo que el acto haya perdido fuerza ejecutoria.'),
 MQ('M21q13', 'Un docente pidió a la secretaría de educación departamental el reconocimiento de una prima en junio de 2025, y nunca le respondieron. No interpuso recursos. Su abogado presenta en noviembre de 2026 la solicitud de conciliación ante la procuraduría judicial administrativa, y la entidad alega que «faltan los recursos obligatorios y la demanda ya caducó». El sustanciador prepara la ficha del caso.',
   'Según los artículos 161 y 164 del CPACA, frente al acto presunto por silencio negativo de la primera petición, la ficha debe registrar que',
   ('puede demandarse directamente y en cualquier tiempo, porque el silencio ante la primera petición releva de los recursos', 'Correcto. CPACA, art. 161, num. 2, y art. 164, num. 1, lit. d.'),
   [('la demanda caducó, porque los cuatro meses se cuentan desde que se cumplieron los tres meses del silencio administrativo', 'Los actos producto del silencio se demandan en cualquier tiempo.'),
    ('el docente debe interponer primero la apelación contra el acto presunto, porque sin ella no se agota el requisito previo', 'El num. 2 del art. 161 permite demandar directamente el acto presunto.'),
    ('el docente debe presentar una nueva petición y esperar la respuesta expresa, porque el silencio no puede demandarse', 'El acto presunto sí es demandable (art. 138).')],
   'Ley 1437 de 2011, arts. 138, 161, num. 2, y 164, num. 1, lit. d', lib='L1437P2', d=2, b=3, f='quepasa', r='Silencio frente a la primera petición: demanda directa y sin caducidad.'),
 MQ('M21q14', 'Una exservidora de un instituto descentralizado recibió en 2019 una resolución que le negó la reliquidación de su pensión. Hoy, siete años después, quiere demandar. En la ventanilla de la procuraduría judicial le dijeron que «después de cuatro meses no hay nada que hacer». La exservidora trae la resolución, el último desprendible de pago y una carta de su nieto pidiendo que la atiendan pronto.',
   'De acuerdo con el artículo 164 del CPACA, la información correcta que debe recibir la exservidora es que esa resolución',
   ('puede demandarse en cualquier tiempo, porque niega una prestación periódica, aunque no se recupere lo pagado de buena fe', 'Correcto. CPACA, art. 164, num. 1, lit. c.'),
   [('ya no puede demandarse, porque contra todo acto particular corren cuatro meses desde la notificación, sin ninguna excepción legal', 'Desconoce la excepción de las prestaciones periódicas.'),
    ('solo puede demandarse si la exservidora presenta una nueva petición y obtiene un acto nuevo que reviva el término', 'No hace falta reabrir: la ley permite demandar en cualquier tiempo.'),
    ('puede demandarse en los dos años siguientes al último pago, porque la mesada es un hecho que se repite cada mes', 'Mezcla la reparación directa con un asunto que viene de un acto.')],
   'Ley 1437 de 2011, art. 164, num. 1, lit. c', lib='L1437P2', d=1, b=2, f='cuando', r='Prestaciones periódicas: demanda en cualquier tiempo.'),
 MQ('M21q15', 'Una alcaldía sancionó a un contratista con una multa por resolución en la que escribió: «Contra la presente no procede recurso alguno». En realidad, la ley sí daba recursos. El contratista no recurrió, pidió conciliación dentro del término de caducidad y la entidad alega en la audiencia que «no agotó los recursos obligatorios». El procurador le pide al sustanciador un análisis para su intervención. La multa equivale a dos salarios mínimos.',
   'Según el artículo 161 del CPACA, en el análisis para la intervención del procurador el sustanciador debe concluir que la falta de recursos',
   ('no impide demandar, porque si la autoridad no dio oportunidad de interponer los recursos, ese requisito no es exigible', 'Correcto. CPACA, art. 161, num. 2, inciso final.'),
   [('impide demandar, porque la apelación es obligatoria y el contratista debió interponerla aunque la resolución dijera otra cosa', 'La ley releva del requisito cuando la autoridad no dio la oportunidad.'),
    ('obliga a pedir primero la revocatoria directa, porque es el único remedio cuando no se interpusieron los recursos', 'La revocatoria no es requisito previo para demandar.'),
    ('solo se supera si el contratista demuestra que no sabía de la multa, porque el desconocimiento es lo que releva del requisito', 'El hecho decisivo es la conducta de la autoridad, no la ignorancia del contratista.')],
   'Ley 1437 de 2011, art. 161, num. 2', lib='L1437P2', d=3, b=4, f='quepasa', r='Si la autoridad no dio oportunidad de recurrir, no se exigen los recursos.'),
 MQ('M21q16', 'Un servidor de una superintendencia fue sancionado con suspensión en un proceso de personal. Contra la resolución procedían reposición y apelación, y así se lo indicaron. Solo interpuso reposición, que fue negada, y dejó pasar el término para apelar. Ahora pide conciliación en la procuraduría judicial con el fin de demandar en nulidad y restablecimiento. El sustanciador revisa los requisitos previos.',
   'De acuerdo con el artículo 161 del CPACA, en la revisión de los requisitos previos el sustanciador debe advertir que el servidor',
   ('no cumplió el requisito previo, porque la apelación era obligatoria y no la ejerció, aunque sí interpuso la reposición', 'Correcto. CPACA, art. 161, num. 2; la reposición no es obligatoria, la apelación sí.'),
   [('cumplió el requisito, porque basta interponer cualquier recurso para que la administración tenga la oportunidad de corregirse', 'La ley exige los recursos obligatorios, y ese es la apelación.'),
    ('cumplió el requisito, porque la reposición es el recurso obligatorio y la apelación siempre es opcional para el interesado', 'Invierte la regla: obligatoria es la apelación.'),
    ('no necesita requisito alguno, porque en los asuntos de personal la conciliación y los recursos son siempre facultativos', 'Lo facultativo en lo laboral es la conciliación, no los recursos.')],
   'Ley 1437 de 2011, art. 161, nums. 1 y 2; art. 76', lib='L1437P2', d=2, b=3, f='quepasa', r='Recurso obligatorio para demandar: la apelación, no la reposición.'),
 MQ('M21q17', 'Un instituto departamental de deportes quiere demandar en nulidad y restablecimiento una resolución de la contraloría departamental que le ordenó reintegrar unos recursos. Su abogada radica en la procuraduría judicial una solicitud de conciliación «porque es obligatoria». El sustanciador nota que el instituto es una entidad pública y que no pidió medidas cautelares. La solicitud llegó con la firma escaneada.',
   'Conforme al artículo 161 del CPACA, modificado por la Ley 2080 de 2021, el sustanciador debe tener en cuenta que en este caso la conciliación',
   ('es facultativa, porque quien demanda es una entidad pública, aunque el asunto sea conciliable y de nulidad y restablecimiento', 'Correcto. CPACA, art. 161, num. 1, inciso segundo.'),
   [('es obligatoria, porque en todo asunto de nulidad y restablecimiento la conciliación extrajudicial es requisito de procedibilidad', 'La ley la vuelve facultativa cuando demanda una entidad pública.'),
    ('está prohibida, porque una entidad pública nunca puede conciliar con otra sobre recursos públicos ni ante la Procuraduría', 'No hay tal prohibición general.'),
    ('es facultativa solo si el instituto pide medidas cautelares patrimoniales, porque esa es la única excepción que trae la ley', 'Esa es otra de las excepciones; aquí basta que demande una entidad.')],
   'Ley 1437 de 2011, art. 161, num. 1 (mod. Ley 2080 de 2021, art. 34)', lib='L1437P2', d=2, b=3, f='quien', r='Demanda una entidad pública: la conciliación es facultativa.'),
 MQ('M21q18', 'La Procuraduría Judicial Administrativa de Villavicencio recibe dos consultas. Un exempleado de una ESE pregunta si debe conciliar antes de demandar la negativa de su reliquidación salarial. Un contratista de la misma ESE pregunta lo mismo frente a la multa que le impusieron por un acto contractual. El hospital tiene comité de conciliación activo. El sustanciador debe dar una orientación general a cada uno.',
   'Al aplicar el artículo 161 del CPACA, modificado por la Ley 2080 de 2021, la orientación correcta es que la conciliación',
   ('es facultativa para el exempleado, por ser un asunto laboral, y es requisito de procedibilidad para el contratista', 'Correcto. CPACA, art. 161, num. 1.'),
   [('es requisito de procedibilidad para ambos, porque los dos asuntos son conciliables y se dirigen contra la misma entidad pública', 'En lo laboral es facultativa.'),
    ('es facultativa para ambos, porque desde la Ley 2080 la conciliación dejó de ser requisito en todos los medios de control', 'Sigue siendo requisito en nulidad y restablecimiento, reparación directa y contractuales.'),
    ('es obligatoria para el exempleado y facultativa para el contratista, porque las multas contractuales no se pueden conciliar', 'Invierte la regla del num. 1.')],
   'Ley 1437 de 2011, art. 161, num. 1 (mod. Ley 2080 de 2021, art. 34)', lib='L1437P2', d=3, b=4, f='contrastado', r='Laboral: conciliación facultativa. Contractual: requisito de procedibilidad.'),
 MQ('M21q19', 'El 2 de febrero de 2026 una ciudadana radicó solicitud de conciliación extrajudicial ante la procuraduría judicial administrativa, cuando le faltaban 20 días para que caducara su nulidad y restablecimiento. Por reprogramaciones de la entidad, la audiencia no se ha celebrado, no hay acta ni constancia, y las partes nunca acordaron prorrogar el trámite. El 15 de mayo de 2026 el sustanciador revisa el tablero de términos.',
   'Según los artículos 56 y 96 de la Ley 2220 de 2022, el sustanciador debe registrar que la suspensión de la caducidad',
   ('terminó al vencer los tres meses desde la solicitud, aunque no haya constancia, y el término restante volvió a correr', 'Correcto. Ley 2220 de 2022, arts. 56 y 96: lo que ocurra primero.'),
   [('sigue vigente hasta que se celebre la audiencia y se firme el acta o se expida la constancia, sin importar el tiempo que pase', 'La ley pone un tope de tres meses, prorrogable solo por acuerdo.'),
    ('se prorrogó automáticamente por otros tres meses, porque la audiencia no pudo celebrarse por causas atribuibles a la entidad', 'La prórroga del art. 60 exige acuerdo de las partes.'),
    ('nunca operó, porque la caducidad solo se suspende cuando la solicitud se presenta con más de un mes de anticipación', 'Regla inventada.')],
   'Ley 2220 de 2022, arts. 56, 60 y 96', lib='L2220', d=3, b=4, f='quepasa', r='Suspensión de la caducidad: hasta el acta, la constancia o los tres meses, lo primero.'),
 MQ('M21q20', 'Un contratista pidió conciliación en abril de 2026; no hubo acuerdo y la procuraduría expidió la constancia. Sin demandar, en septiembre de 2026 radica una segunda solicitud sobre el mismo asunto, con un apoderado nuevo, y afirma en el escrito que «con esta solicitud la caducidad se suspende de nuevo». El sustanciador debe dejar la anotación correcta en el sistema de información.',
   'De acuerdo con el artículo 56 de la Ley 2220 de 2022, la anotación debe indicar que la segunda solicitud',
   ('no suspende otra vez la caducidad, porque la suspensión que produce la solicitud opera por una sola vez y es improrrogable por ley', 'Correcto. Ley 2220 de 2022, art. 56, inciso final.'),
   [('suspende otra vez la caducidad, porque cada solicitud nueva que se presente ante la Procuraduría produce ese mismo efecto', 'La suspensión opera una sola vez.'),
    ('suspende la caducidad solo si la presenta un apoderado distinto, porque se trata de una nueva representación del interesado', 'El cambio de apoderado no cambia la regla.'),
    ('suspende la caducidad conforme a la Ley 640 de 2001, que regula la conciliación en lo contencioso administrativo', 'La Ley 640 fue derogada por la Ley 2220 de 2022.')],
   'Ley 2220 de 2022, art. 56', lib='L2220', d=2, b=3, f='quepasa', r='La solicitud suspende la caducidad una sola vez.'),
 MQ('M21q21', 'A un servidor le notificaron personalmente el jueves 4 de marzo de 2027 la resolución que resolvió su apelación y lo dejó sin el encargo que ejercía. No se pidió conciliación porque el asunto es laboral y su abogado decidió no hacerlo. El sustanciador de la procuraduría judicial, que vigila otros procesos del mismo servidor, debe anotar el último día para presentar la demanda de nulidad y restablecimiento.',
   'Al contar los cuatro meses del artículo 164 del CPACA con la regla de los meses del artículo 118 del CGP y los festivos de 2027, el último día es',
   ('el martes 6 de julio de 2027, porque los meses vencen el mismo día del mes final y el lunes 5 de julio es festivo', 'Correcto. Desde el 5 de marzo, cuatro meses: 5 de julio, festivo; se corre al martes 6.'),
   [('el lunes 5 de julio de 2027, porque los cuatro meses se cuentan de fecha a fecha y el vencimiento no se corre por ser festivo', 'Si vence en día inhábil, se extiende al primer día hábil siguiente.'),
    ('el viernes 2 de julio de 2027, porque el último día debe ser hábil y se toma el anterior al festivo del lunes 5 de julio', 'La ley extiende al día hábil siguiente, no al anterior.'),
    ('el miércoles 4 de agosto de 2027, porque los cuatro meses se cuentan desde la firmeza del acto, que llega un mes después de la notificación', 'Regla inventada: el término corre desde el día siguiente a la notificación.')],
   'Ley 1437 de 2011, art. 164, num. 2, lit. d; Ley 1564 de 2012, art. 118', lib='L1437P2', d=3, b=4, f='calculo', r='Meses: vencen el mismo día; si es inhábil, al hábil siguiente.'),
 MQ('M21q22', 'El jueves 14 de agosto de 2025 una volqueta de una gobernación destruyó la portada y la cerca de una finca, y el dueño lo supo ese mismo día. Nunca pidió conciliación. Hoy el sustanciador de la procuraduría judicial administrativa organiza el expediente de la solicitud que el dueño piensa radicar, y debe anotar en el tablero hasta cuándo puede demandar en reparación directa. El dueño trae tres fotografías del daño.',
   'Al aplicar el término del artículo 164 del CPACA, la regla del artículo 118 del CGP y los festivos de 2027, el último día para demandar es',
   ('el martes 17 de agosto de 2027, porque los dos años vencen el domingo 15 y el lunes 16 es festivo, así que pasa al hábil', 'Correcto. Desde el 15 de agosto de 2025, dos años; el 15 de agosto de 2027 es domingo y el 16, festivo.'),
   [('el sábado 14 de agosto de 2027, porque la reparación directa caduca exactamente a los dos años del día en que ocurrió el hecho', 'El término corre desde el día siguiente al hecho, y además ese sábado es inhábil.'),
    ('el lunes 16 de agosto de 2027, porque el domingo 15 es inhábil y el término se extiende al lunes inmediatamente siguiente', 'El lunes 16 de agosto de 2027 es festivo.'),
    ('el viernes 13 de agosto de 2027, porque cuando el vencimiento cae en fin de semana se toma el último día hábil anterior', 'La regla extiende al día hábil siguiente, no al anterior.')],
   'Ley 1437 de 2011, art. 164, num. 2, lit. i; Ley 1564 de 2012, art. 118', lib='L1437P2', d=3, b=4, f='calculo', r='Dos años desde el día siguiente al hecho; vencimiento inhábil, al hábil siguiente.'),
 MQ('M21q23', 'Un abogado radica por la ventanilla virtual del juzgado administrativo una demanda de reparación directa contra un municipio, sin enviarle copia a este y sin pedir medidas cautelares. Conoce el correo de notificaciones judiciales del municipio, que aparece en su página web. El sustanciador de la procuraduría judicial, que vigila el proceso, revisa la demanda antes de que el juez decida si la admite.',
   'De acuerdo con el artículo 162 del CPACA, adicionado por la Ley 2080 de 2021, el sustanciador debe advertir que el demandante',
   ('debió enviar al municipio, por medio electrónico y al mismo tiempo, copia de la demanda y sus anexos, pues no pidió cautelares', 'Correcto. CPACA, art. 162, num. 8.'),
   [('cumplió, porque el envío de la demanda al demandado le corresponde siempre al juzgado cuando notifica el auto admisorio', 'Desde la Ley 2080 el envío simultáneo es carga del demandante.'),
    ('cumplió, porque el envío solo se exige cuando el demandado es un particular que no tiene buzón para notificaciones judiciales', 'La excepción es desconocer el lugar de notificación, no la calidad del demandado.'),
    ('debió entregar la copia en físico en la alcaldía, porque los municipios no pueden ser notificados por medios electrónicos', 'La norma pide precisamente el envío por medio electrónico.')],
   'Ley 1437 de 2011, art. 162, nums. 7 y 8 (adic. Ley 2080 de 2021, art. 35)', lib='L1437P2', d=2, b=3, f='quepasa', r='Al demandar, envío simultáneo al demandado, salvo cautelares previas o dirección desconocida.'),
 MQ('M21q24', 'El juzgado administrativo inadmitió una demanda de nulidad y restablecimiento porque el poder no incluía la resolución que resolvió la apelación. El auto se notificó por estado el lunes 1 de marzo de 2027. El sustanciador de la procuraduría judicial vigila el proceso y debe anotar en el sistema el último día para corregir. En marzo de 2027 no hay festivos antes del día 22.',
   'Al contar el término que da el artículo 170 del CPACA para corregir la demanda, desde el día siguiente a la notificación por estado, el último día es',
   ('el lunes 15 de marzo de 2027, porque son diez días hábiles que empiezan a correr el martes 2 de marzo, día siguiente al estado', 'Correcto. Diez días hábiles del 2 al 15 de marzo.'),
   [('el jueves 11 de marzo de 2027, porque el término de diez días se cuenta en días calendario desde el mismo lunes 1 de marzo', 'Los días procesales son hábiles y corren desde el día siguiente.'),
    ('el viernes 12 de marzo de 2027, porque el lunes de la notificación cuenta como el primero de los diez días hábiles', 'El día de la notificación no se cuenta.'),
    ('el martes 16 de marzo de 2027, porque al término de diez días se suma un día de gracia para la radicación por correo electrónico', 'No existe ese día de gracia.')],
   'Ley 1437 de 2011, art. 170; Ley 1564 de 2012, art. 118', lib='L1437P2', d=2, b=4, f='calculo', r='Inadmisión: diez días hábiles para corregir, desde el día siguiente.'),
 MQ('M21q25', 'Un juez administrativo recibe una demanda de nulidad y restablecimiento contra una resolución notificada hace dos años, sin solicitud de conciliación de por medio y sin ninguna causa de suspensión. La demanda tiene, además, un error en la estimación de la cuantía. El secretario del juzgado le comenta al sustanciador de la procuraduría judicial que el juez «la va a inadmitir para que corrijan».',
   'Según los artículos 169 y 170 del CPACA, lo que corresponde frente a esa demanda, antes de cualquier otro trámite, es',
   ('rechazarla, porque operó la caducidad, y la inadmisión solo procede para defectos que pueden corregirse en diez días', 'Correcto. CPACA, art. 169, num. 1.'),
   [('inadmitirla, porque primero debe darse al demandante la oportunidad de corregir la cuantía y después decidir sobre la caducidad', 'La caducidad no se corrige: se rechaza.'),
    ('admitirla y dejar la caducidad para la sentencia, porque solo el fallo que pone fin al proceso puede declarar que el término venció', 'Cuando la caducidad es evidente, la ley ordena rechazar.'),
    ('remitirla a la Procuraduría para que adelante la conciliación omitida, porque así se suspende y se salva la caducidad', 'La caducidad ya operó; la conciliación no la revive.')],
   'Ley 1437 de 2011, arts. 169 y 170', lib='L1437P2', d=1, b=3, f='mejor', r='Caducidad: se rechaza, no se inadmite.'),
 MQ('M21q26', 'El juzgado administrativo envió el lunes 1 de febrero de 2027 al buzón de notificaciones judiciales de una gobernación el mensaje con el auto admisorio de una demanda y su copia. La gobernación acusó recibo ese mismo día. El sustanciador de la procuraduría judicial, que también fue notificado, debe anotar en el sistema el último día del traslado para contestar.',
   'Al aplicar los artículos 172 y 199 del CPACA, modificados por la Ley 2080 de 2021, con los festivos de 2027, el traslado de treinta días vence',
   ('el miércoles 17 de marzo de 2027, porque se cuenta tras los dos días hábiles siguientes al envío y corre desde el 4 de febrero', 'Correcto. Dos días hábiles: 2 y 3 de febrero; treinta días hábiles del 4 de febrero al 17 de marzo.'),
   [('el lunes 15 de marzo de 2027, porque los treinta días hábiles se cuentan desde el martes 2 de febrero, día siguiente al envío', 'Omite los dos días hábiles que el art. 199 descuenta.'),
    ('el miércoles 3 de marzo de 2027, porque el traslado de treinta días se cuenta en días calendario desde el acuse de recibo', 'Los términos de días son hábiles.'),
    ('el jueves 22 de abril de 2027, porque al traslado se suman los veinticinco días comunes que daba el texto original del artículo 199', 'Ese término común lo eliminó la Ley 2080.')],
   'Ley 1437 de 2011, arts. 172 y 199 (mod. Ley 2080 de 2021, art. 48)', lib='L1437P2', d=3, b=4, f='calculo', r='Traslado: 30 días hábiles, contados tras los dos días hábiles siguientes al envío.'),
 MQ('M21q27', 'En un proceso de reparación directa, el traslado de la demanda venció el 10 de junio de 2026. El 25 de junio, el apoderado del demandante presenta una reforma que cambia a todos los demandados originales por otra entidad, a la que considera la verdadera responsable. Es la primera reforma del proceso. El sustanciador de la procuraduría judicial revisa el escrito para el procurador.',
   'De acuerdo con el artículo 173 del CPACA, en la revisión que prepara para el procurador el sustanciador debe concluir que la reforma',
   ('no procede, porque se presentó después de los diez días siguientes al traslado y además sustituye a todos los demandados', 'Correcto. CPACA, art. 173: oportunidad y límite de contenido.'),
   [('procede, porque la demanda puede reformarse una vez en cualquier momento antes de que se celebre la audiencia inicial del proceso', 'La ley fija el límite de diez días después del traslado.'),
    ('procede, porque cambiar al demandado es una corrección que el juez debe aceptar para evitar una sentencia inhibitoria', 'La reforma no puede sustituir a todos los demandados.'),
    ('no procede solo porque es extemporánea, pero si se hubiera presentado a tiempo podría sustituir a todos los demandados', 'Misma conclusión, razón incompleta: tampoco podía sustituirlos a todos.')],
   'Ley 1437 de 2011, art. 173', lib='L1437P2', d=2, b=4, f='quepasa', r='Reforma: una vez, hasta 10 días después del traslado, sin sustituir a todas las partes.'),
 MQ('M21q28', 'El juez administrativo fijó la audiencia inicial de un proceso de nulidad y restablecimiento para el 3 de septiembre de 2026. El sustanciador de la procuraduría judicial la registra en el control de audiencias del despacho y prepara un recordatorio para el procurador. Un pasante pregunta quién está obligado a asistir. El proceso tiene un tercero interesado que vive en el exterior.',
   'Según el artículo 180 del CPACA, la respuesta correcta para el pasante sobre la asistencia a la audiencia inicial es que',
   ('todos los apoderados deben concurrir, mientras que las partes, los terceros y el Ministerio Público pueden asistir', 'Correcto. CPACA, art. 180, num. 2.'),
   [('el Ministerio Público debe asistir siempre, porque sin su presencia la audiencia inicial no puede instalarse válidamente', 'El art. 180 dice que el Ministerio Público «podrá» asistir.'),
    ('solo deben asistir las partes personalmente, porque los apoderados actúan únicamente en la audiencia de pruebas', 'Los obligados son los apoderados.'),
    ('el tercero interesado debe asistir en persona, porque si no lo hace se le declara en rebeldía y se aplaza la audiencia', 'Los terceros pueden asistir; no hay tal rebeldía.')],
   'Ley 1437 de 2011, art. 180', lib='L1437P2', d=1, b=2, f='quien', r='Audiencia inicial: apoderados obligados; partes, terceros y Ministerio Público pueden asistir.'),
 MQ('M21q29', 'En un proceso de nulidad y restablecimiento, la entidad demandada propuso la excepción de caducidad con la constancia de notificación del acto y la prueba de que la conciliación se pidió cuando el término ya había vencido. No hay más pruebas por practicar sobre ese punto. El procurador judicial le pide al sustanciador revisar qué puede hacer el juez antes de llegar a la sentencia común. El juzgado tiene alta congestión.',
   'De acuerdo con el artículo 182A del CPACA, adicionado por la Ley 2080 de 2021, si la caducidad está probada el juez puede',
   ('dictar sentencia anticipada, previo traslado para alegar por escrito, y decir en la providencia sobre qué excepción va a decidir', 'Correcto. CPACA, art. 182A, num. 3, y parágrafo.'),
   [('rechazar la demanda en cualquier estado del proceso, porque el rechazo por caducidad procede aunque ya se haya admitido', 'Admitida la demanda, la vía que la ley prevé es la sentencia anticipada.'),
    ('declarar la caducidad en un auto de trámite sin oír a las partes, porque la excepción ya fue probada por la entidad', 'Debe correr traslado para alegar y decidir por sentencia.'),
    ('esperar la audiencia de alegaciones y juzgamiento, porque la caducidad solo puede decidirse en la sentencia final del proceso', 'El art. 182A permite anticipar la sentencia.')],
   'Ley 1437 de 2011, art. 182A (adic. Ley 2080 de 2021, art. 42)', lib='L1437P2', d=2, b=4, f='mejor', r='Caducidad probada: sentencia anticipada, con traslado para alegar.'),
 MQ('M21q30', 'En la audiencia inicial de un proceso contractual, el juez negó el decreto de un dictamen pericial que pidió el demandante y notificó la decisión en estrados. El apoderado guardó silencio y, al terminar la audiencia, le dijo al sustanciador de la procuraduría judicial que presentaría la apelación «dentro de los tres días siguientes». La audiencia duró cuatro horas.',
   'Según los artículos 243 y 244 del CPACA, modificados por la Ley 2080 de 2021, la apelación contra ese auto',
   ('debía interponerse y sustentarse oralmente en la misma audiencia, a continuación de la notificación en estrados', 'Correcto. CPACA, art. 244, num. 2.'),
   [('puede presentarse por escrito dentro de los tres días siguientes, porque así se interpone la apelación de todos los autos', 'Los tres días son para los autos notificados por estado.'),
    ('no procede, porque el auto que niega pruebas solo admite reposición y nunca apelación en la jurisdicción contencioso administrativa', 'El auto que niega pruebas es apelable (art. 243, num. 7).'),
    ('puede presentarse dentro de los diez días siguientes, porque es el término para apelar las providencias dictadas en audiencia', 'Diez días es el término de la apelación de sentencias.')],
   'Ley 1437 de 2011, arts. 243, num. 7, y 244, num. 2', lib='L1437P2', d=2, b=3, f='cuando', r='Auto dictado en audiencia: se apela oral y enseguida.'),
 MQ('M21q31', 'El juzgado administrativo envió el viernes 14 de mayo de 2027, por correo electrónico, la sentencia de primera instancia que condenó a un municipio. El sustanciador de la procuraduría judicial vigila el proceso, sabe que el municipio quiere apelar y debe anotar el último día. Con la sentencia llegó un archivo con las firmas del juez y del secretario.',
   'Al aplicar los artículos 205 y 247 del CPACA, modificados por la Ley 2080 de 2021, con los festivos de 2027, el último día para apelar es',
   ('el miércoles 2 de junio de 2027, porque la notificación se entiende hecha el martes 18 de mayo y los diez días corren desde el 19', 'Correcto. Dos días hábiles tras el envío (17 y 18); diez días del 19 de mayo al 2 de junio, sin el 31 de mayo.'),
   [('el viernes 28 de mayo de 2027, porque los diez días hábiles se cuentan desde el lunes 17 de mayo, primer día hábil después del envío', 'Omite los dos días hábiles del art. 205.'),
    ('el martes 1 de junio de 2027, porque los diez días hábiles corren desde el miércoles 19 de mayo y el lunes 31 cuenta como hábil', 'El 31 de mayo de 2027 es festivo.'),
    ('el martes 25 de mayo de 2027, porque el término para apelar sentencias es de cinco días hábiles desde la notificación', 'El término es de diez días.')],
   'Ley 1437 de 2011, arts. 205 y 247 (mod. Ley 2080 de 2021, arts. 52 y 67)', lib='L1437P2', d=3, b=4, f='calculo', r='Sentencia: diez días; la notificación electrónica se entiende hecha dos días hábiles después del envío.'),
 MQ('M21q32', 'Un juez administrativo negó, por extemporáneo, el recurso de apelación que un demandante interpuso contra el auto que rechazó su demanda. El demandante cree que lo presentó a tiempo y le pregunta al sustanciador de la procuraduría judicial qué puede hacer. El demandante trae el pantallazo del correo con la hora de envío.',
   'De acuerdo con el artículo 245 del CPACA, el recurso que procede contra la negativa a conceder la apelación es el de',
   ('queja, que se interpone ante el superior cuando no se concede, se rechaza o se declara desierta la apelación del auto', 'Correcto. CPACA, art. 245.'),
   [('súplica, que procede siempre que un juez niega un recurso y que deciden los demás magistrados de la sala o sección', 'La súplica es contra autos del magistrado ponente.'),
    ('revisión, que procede contra cualquier decisión que impida tramitar un recurso, dentro del año siguiente a su notificación', 'La revisión es extraordinaria y contra sentencias ejecutoriadas.'),
    ('tutela, que es el único camino cuando un juez administrativo niega la apelación de un auto que rechazó una demanda', 'Existe un recurso ordinario idóneo: la queja.')],
   'Ley 1437 de 2011, art. 245 (mod. Ley 2080 de 2021, art. 65)', lib='L1437P2', d=1, b=2, f='quien', r='Le niegan la apelación: queja ante el superior.'),
 MQ('M21q33', 'En un proceso de única instancia ante el Tribunal Administrativo de Santander, el magistrado ponente negó, por auto notificado por estado, la intervención de un tercero que tenía interés en el resultado. El apoderado del tercero quiere controvertirlo y le pregunta al sustanciador de la procuraduría judicial qué recurso cabe. El expediente es electrónico.',
   'Según el artículo 246 del CPACA, modificado por la Ley 2080 de 2021, contra ese auto del ponente procede el recurso de',
   ('súplica, por escrito dentro de los tres días siguientes, que deciden los demás magistrados de la sala, sección o subsección', 'Correcto. CPACA, art. 246.'),
   [('apelación ante el Consejo de Estado, porque el auto que niega la intervención de terceros es apelable en toda clase de procesos', 'En única instancia no hay superior; por eso procede la súplica.'),
    ('queja ante el Consejo de Estado, porque es el recurso contra todo auto que niega una intervención en el proceso', 'La queja es contra la negativa de la apelación.'),
    ('súplica, pero de manera oral en la siguiente audiencia, porque los autos del ponente solo se controvierten en estrados', 'Notificado por estado, se interpone por escrito en tres días.')],
   'Ley 1437 de 2011, arts. 243, num. 6, y 246 (mod. Ley 2080 de 2021, art. 66)', lib='L1437P2', d=2, b=3, f='quien', r='Auto del ponente apelable en única instancia: súplica en tres días.'),
 MQ('M21q34', 'Con la demanda de nulidad de un decreto municipal que cambió el uso del suelo de un humedal, un ciudadano pidió la suspensión provisional y adjuntó el plan de ordenamiento que, según él, el decreto viola. El juez le pidió prestar caución antes de decidir. El sustanciador de la procuraduría judicial, que interviene en el proceso, revisa la exigencia. El humedal aparece en el plan con el código H-07.',
   'De acuerdo con los artículos 231 y 232 del CPACA, frente a la exigencia del juez el sustanciador debe advertir que',
   ('no se exige caución en la suspensión provisional de un acto, que procede si la violación surge del análisis del acto', 'Correcto. CPACA, arts. 231 y 232.'),
   [('la caución es obligatoria en toda medida cautelar, porque garantiza los perjuicios que pueda causar a la entidad demandada', 'La ley exceptúa la suspensión provisional de actos.'),
    ('la suspensión provisional solo procede después de la audiencia inicial, porque antes el juez estaría prejuzgando', 'Puede pedirse desde la demanda y no es prejuzgamiento.'),
    ('no se exige caución, porque el ciudadano demostró ser de escasos recursos, que es la única excepción que prevé la ley', 'La razón es la clase de medida, no la situación económica.')],
   'Ley 1437 de 2011, arts. 229, 231 y 232', lib='L1437P2', d=2, b=4, f='quepasa', r='Suspensión provisional de un acto: sin caución.'),
 MQ('M21q35', 'Un ciudadano demanda la nulidad de una licencia de intervención de un bien de interés cultural y pide como medida cautelar que se ordene detener la demolición, que según las fotografías empezará al día siguiente. El juez estudia si debe correr el traslado de cinco días al demandado antes de decidir. El sustanciador de la procuraduría judicial prepara la intervención del procurador.',
   'Según los artículos 233 y 234 del CPACA, ante la urgencia que muestran las fotografías de la demanda, el juez',
   ('puede adoptar la medida desde la solicitud y sin notificar antes a la otra parte, porque no es posible agotar el traslado', 'Correcto. CPACA, art. 234.'),
   [('debe correr siempre el traslado de cinco días y decidir dentro de los diez siguientes, porque así lo exige el debido proceso', 'Esa es la regla general; la urgencia la exceptúa.'),
    ('debe esperar a la audiencia inicial, porque es allí donde se resuelven todas las medidas cautelares que se hayan pedido', 'La audiencia inicial resuelve las que no se hayan decidido antes; aquí hay urgencia.'),
    ('debe remitir el asunto a la autoridad de patrimonio cultural, porque el juez administrativo no puede ordenar detener obras', 'El juez sí puede adoptar medidas preventivas (art. 230).')],
   'Ley 1437 de 2011, arts. 230, 233 y 234', lib='L1437P2', d=2, b=4, f='mejor', r='Cautelar de urgencia: sin traslado previo a la otra parte.'),
 ],
 [C('Objeto de lo contencioso.', 'La efectividad de los derechos y la preservación del orden jurídico (CPACA, art. 103).', 'L1437P2'),
  C('¿Qué no conoce la jurisdicción contencioso administrativa?', 'Financieras públicas en su giro ordinario, decisiones en función jurisdiccional, juicios de policía y conflictos con trabajadores oficiales (art. 105).', 'L1437P2'),
  C('Acto general que lesiona directamente a alguien.', 'Nulidad y restablecimiento si se demanda en 4 meses desde la publicación (art. 138).', 'L1437P2'),
  C('¿En qué medios la conciliación es requisito?', 'Nulidad y restablecimiento, reparación directa y contractuales, si es conciliable; facultativa en laborales, pensionales, repetición, cautelares patrimoniales o si demanda una entidad (art. 161).', 'L1437P2'),
  C('Suspensión de la caducidad por conciliación.', 'Hasta el acta, la constancia o tres meses, lo primero; una sola vez (Ley 2220, arts. 56 y 96). La prórroga acordada no suspende la caducidad (art. 96, par.).', 'L2220'),
  C('Caducidad: en cualquier tiempo.', 'Nulidad, prestaciones periódicas, actos del silencio, cumplimiento de actos con fuerza ejecutoria (art. 164, num. 1).', 'L1437P2'),
  C('Caducidad: con término.', 'N y R 4 meses; electoral 30 días; reparación directa, contractual y repetición 2 años (art. 164, num. 2).', 'L1437P2'),
  C('Vencimiento de meses y años.', 'El mismo día del mes o año; si es inhábil, el primer día hábil siguiente (CGP, art. 118).', 'L1564'),
  C('Inadmitir o rechazar.', 'Inadmitir: 10 días para corregir. Rechazar: caducidad, no corrigió, asunto no controlable (arts. 169 y 170).', 'L1437P2'),
  C('Traslado de la demanda.', '30 días, que empiezan a contarse a los dos días hábiles siguientes al envío del mensaje (arts. 172 y 199).', 'L1437P2'),
  C('Apelar un auto.', 'En audiencia: oral y enseguida. Por estado: escrito en 3 días (art. 244). Sentencias: 10 días (art. 247).', 'L1437P2'),
  C('Queja y súplica.', 'Queja: niegan, rechazan o declaran desierta la apelación. Súplica: autos del magistrado ponente (arts. 245 y 246).', 'L1437P2'),
 ])

# ---------------------------------------------------------------- M22
M22 = MOD('M22', '9', 'La intervención del Ministerio Público y la sustanciación de conceptos y providencias',
 'Para qué y ante quién interviene el procurador judicial, qué puede hacer en el proceso (pruebas, recursos, concepto, cautelares, conciliación) y cómo el sustanciador proyecta un concepto, una solicitud, un recurso y una constancia',
 '#E7DDF3', 'mixto', [1, 2, 3, 4, 5, 6],
 'Propósito del empleo: sustanciar y dar impulso a los procesos en lo contencioso administrativo y en lo judicial · Conocimientos específicos: Constitución Política y CPACA', 3,
 [L('M22l1', 'Para qué interviene el Ministerio Público y ante quién', '''
**La base constitucional.** El Procurador, por sí o por sus delegados y agentes, debe **intervenir en los procesos y ante las autoridades judiciales o administrativas, cuando sea necesario en defensa del orden jurídico, del patrimonio público o de los derechos y garantías fundamentales** (CP, art. 277, num. 7). No representa a ninguna parte: defiende esos tres bienes.

**Quién actúa y ante quién:**
| Proceso | Agente | Norma |
|---|---|---|
| Contencioso ante el **Consejo de Estado** | Procuradores **delegados** distribuidos entre las secciones | CPACA, art. 300, num. 1 |
| Contencioso ante **tribunales y juzgados administrativos** | Procuradores **judiciales para asuntos administrativos** | CPACA, art. 300, num. 2; D. L. 262 de 2000, art. 44 |
| Civiles | Procuradores judiciales, cuando sea necesario para defender el orden jurídico, el patrimonio público o los derechos fundamentales | D. L. 262, art. 45; CGP, arts. 45 y 46 |
| Agrarios | Procuradores judiciales agrarios, con los mismos fines | D. L. 262, art. 46 |
| Familia | Procuradores judiciales de familia, **especialmente** si pueden resultar afectados la institución familiar o los menores | D. L. 262, art. 47 |
| Laborales | Procuradores judiciales, en defensa del orden jurídico y de los derechos de los trabajadores | D. L. 262, art. 48 |
| Penales | Procuradores judiciales penales, **cuando sea necesario**, en defensa del orden jurídico, del patrimonio público o de los derechos fundamentales | D. L. 262, art. 42; Ley 906 de 2004, art. 109 |

**Los procuradores judiciales** son agentes del Ministerio Público que intervienen ante las autoridades judiciales y participan en la **conciliación** (D. L. 262, arts. 37 y 41). Deben reunir las **mismas calidades** que los miembros de la corporación ante la que actúan, y los designa el Procurador General (CPACA, arts. 301 y 302).

**En lo penal, en lo básico (Ley 906, art. 111):** vigila las actuaciones de la policía judicial que puedan afectar garantías fundamentales y, como Ministerio Público, puede **solicitar condena o absolución** e intervenir en la audiencia de preclusión.

> Para recordarlo: **el procurador no es abogado de nadie: defiende el orden jurídico, el patrimonio público y los derechos fundamentales. Consejo de Estado: delegados; tribunales y juzgados: procuradores judiciales.**
''', rec='CP, art. 277, num. 7: intervenir cuando sea necesario en defensa del orden jurídico, del patrimonio público o de los derechos fundamentales. Ante el Consejo de Estado, delegados; ante tribunales y juzgados, procuradores judiciales (CPACA, art. 300).', trampa='Creer que el procurador judicial debe respaldar siempre a la entidad pública demandada, o que interviene ante el Consejo de Estado.', fuentes=['CP', 'L1437P2', 'D262J', 'L1564', 'L906']),
  L('M22l2', 'Las facultades del agente dentro del proceso', '''
**En lo contencioso (CPACA, art. 303):** el Ministerio Público puede ser **demandante** o **sujeto procesal especial** en todos los procesos e incidentes. Atribuciones especiales:
1. Pedir la **vinculación** de servidores o exservidores cuya conducta **dolosa o gravemente culposa** originó demandas de reparación.
2. Pedir la **nulidad de actos** administrativos.
3. Pedir la **nulidad absoluta de contratos** estatales.
4. **Recurrir** los autos que aprueben o imprueben conciliaciones judiciales. El auto que **aprueba** una conciliación **solo lo puede apelar el Ministerio Público** (art. 243, num. 3).
5. Interponer los **recursos extraordinarios** (por ejemplo, revisión dentro del año siguiente a la ejecutoria, art. 251).
6. Pedir la **extensión de la jurisprudencia** y la revisión eventual.
7. Adelantar las **conciliaciones extrajudiciales**; si hay jurisprudencia unificada aplicable y la entidad se niega, **suspende la audiencia** para que el comité de conciliación reconsidere (parágrafo).

**Los momentos del proceso en que actúa:**
| Momento | Qué recibe o hace | Artículo |
|---|---|---|
| Admisión | Se le **notifica personalmente** el auto admisorio | 171 y 199 |
| Traslado | Recibe el traslado de 30 días | 172 |
| Audiencia inicial | **Puede** asistir (no está obligado; los apoderados sí) | 180 |
| Alegaciones | Interviene en la audiencia o presenta **concepto escrito en el mismo término de los alegatos** | 181 y 182 |
| Segunda instancia | Concepto **desde que se admite el recurso hasta antes de que el expediente pase al despacho** para sentencia | 247, num. 6 |
| Ejecutivos | Se le notifica personalmente el **mandamiento de pago, la sentencia y el primer auto de segunda instancia** | 303 |

**En lo civil y demás (CGP, art. 46):** interviene en toda clase de procesos como **sujeto procesal especial con amplias facultades**: interponer recursos, emitir conceptos, solicitar nulidades, pedir, aportar y controvertir pruebas. Puede pedir **medidas cautelares** cuando se trate de una **función específica** suya, como las acciones para recuperar bienes públicos.

> Para recordarlo: **demandante o sujeto procesal especial. Concepto en el término de los alegatos o, en segunda instancia, hasta que el expediente pase al despacho. La conciliación aprobada solo la apela el Ministerio Público.**
''', rec='Art. 303: demandante o sujeto procesal especial; vincular servidores dolosos, pedir nulidad de actos y contratos, recurrir conciliaciones, recursos extraordinarios, conciliar. Concepto: en el término de alegatos o hasta el paso al despacho en segunda instancia.', trampa='Pensar que el procurador tiene un plazo propio, posterior al de las partes, para su concepto; o que cualquier parte puede apelar el auto que aprueba una conciliación.', fuentes=['L1437P2', 'L1564']),
  L('M22l3', 'Sustanciar: proyectar un concepto, una solicitud, un recurso y una constancia', '''
**La regla de oro:** el **sustanciador proyecta**; el **procurador estudia, decide y firma**. El agente del Ministerio Público es el procurador designado, que debe reunir las calidades de los miembros de la corporación ante la que actúa (CPACA, arts. 301 y 302). Un proyecto sin la firma del procurador no es una actuación del Ministerio Público.

**Estructura sugerida de un concepto** (práctica de despacho, no fórmula legal):
| Parte | Qué lleva |
|---|---|
| Encabezado | Despacho judicial, radicado, medio de control, partes, etapa |
| Antecedentes | Pretensiones, hechos probados y actuación relevante |
| Problema jurídico | La pregunta que el juez debe resolver, en una o dos frases |
| Análisis | Normas, jurisprudencia y pruebas que deciden; por qué |
| Concepto | Petición concreta: acceder, negar, declarar una excepción, aprobar o improbar |
| Firma | Procurador judicial |

**Cuatro documentos, cuatro reglas:**
| Documento | Lo que no puede faltar | Término |
|---|---|---|
| **Concepto** | Problema jurídico, análisis motivado y petición concreta | El de los alegatos (art. 181) o el del art. 247, num. 6 |
| **Solicitud** (pruebas, nulidad, cautelar, vinculación) | Qué se pide, con qué fundamento y, en pruebas, qué hecho prueba cada una | En la oportunidad procesal de cada una |
| **Recurso** | Contra qué providencia, el recurso exacto y su **sustentación** | Auto en audiencia: oral y enseguida; por estado: 3 días; sentencia: 10 días (arts. 244 y 247) |
| **Constancia** | Hechos objetivos verificables: qué, cuándo, quién | Cuando ocurre el hecho que se deja registrado |

**El sustanciador también**: pide información conducente (el Ministerio Público puede **exigir** a funcionarios y particulares la información necesaria, CP, art. 277, num. 9), incorpora la correspondencia al expediente, **verifica términos** y mantiene **actualizado el sistema de información** con cada actuación.

> Para recordarlo: **proyecto del sustanciador, decisión y firma del procurador. Concepto = problema + análisis + petición, dentro del término. Recurso = providencia + recurso exacto + sustentación a tiempo.**
''', rec='El sustanciador proyecta; el procurador decide y firma. Concepto: problema jurídico, análisis y petición concreta, en el término de los alegatos. Recurso: providencia, recurso exacto y sustentación dentro del término.', trampa='Firmar «por ausencia del procurador» un concepto o un recurso, o presentar el concepto después de vencido el término de alegatos.', fuentes=['L1437P2', 'CP', 'L1564'], tipo='inferido'),
 ],
 T('Ministerio Público en los procesos', T('!Para qué', 'Orden jurídico', 'Patrimonio público', 'Derechos y garantías fundamentales'),
   T('!Quién y ante quién', 'Consejo de Estado: delegados', 'Tribunales y juzgados: procuradores judiciales', 'Civil, agrario, familia, laboral, penal: D. L. 262'),
   T('!Qué puede hacer', 'Demandante o sujeto procesal especial', 'Pruebas, nulidades, recursos, concepto', 'Apelar la conciliación aprobada', 'Cautelares en funciones específicas', 'Conciliar y suspender por jurisprudencia unificada'),
   T('!Sustanciar', 'Proyecta el sustanciador; firma el procurador', 'Concepto: problema, análisis, petición', 'Recurso: sustentado y a tiempo', 'Constancia: hechos objetivos')),
 [
 MQ('M22q01', 'En un proceso civil de pertenencia que se adelanta en un juzgado de Socorro sobre un lote urbano, aparecen documentos según los cuales el predio podría ser un bien de uso público del municipio. El procurador judicial asignado decide actuar en el proceso, pedir pruebas y solicitar que se vincule al municipio. El demandante cuenta con 14 testigos. El sustanciador prepara el oficio de intervención.',
   'De acuerdo con el numeral 7 del artículo 277 de la Constitución, esa actuación del procurador corresponde a la función de',
   ('intervención, porque actúa dentro de un proceso judicial en defensa del orden jurídico y del patrimonio público', 'Correcto. CP, art. 277, num. 7.'),
   [('prevención, porque la Procuraduría busca evitar que el municipio pierda el lote antes de que se dicte cualquier decisión', 'La actuación ocurre dentro de un proceso judicial: es intervención.'),
    ('control disciplinario, porque el procurador debe establecer si el alcalde descuidó el inventario de los bienes del municipio', 'Esa es otra función y otro procedimiento; no explica la actuación en el proceso.'),
    ('control fiscal, porque se trata de proteger bienes públicos y esa protección le corresponde a la Procuraduría en el juicio', 'El control fiscal es de la Contraloría.')],
   'Constitución Política, art. 277, num. 7', lib='CP', d=1, b=2, f='comprension', r='Actuar dentro de un proceso por el orden jurídico, el patrimonio o los derechos: intervención.'),
 MQ('M22q02', 'El sustanciador de la Procuraduría 41 Judicial II para Asuntos Administrativos de Bogotá recibe un correo de un ciudadano que pide que «su procurador» presente un concepto en un proceso que está en la Sección Tercera del Consejo de Estado. El ciudadano adjunta el radicado y un resumen de diez páginas. El sustanciador debe responder a quién le corresponde la intervención.',
   'Según el artículo 300 del CPACA, la intervención del Ministerio Público en ese proceso ante el Consejo de Estado corresponde a',
   ('los procuradores delegados distribuidos por el Procurador General entre las secciones de la Sala de lo Contencioso Administrativo', 'Correcto. CPACA, art. 300, num. 1.'),
   [('la procuraduría judicial administrativa de Bogotá, porque el proceso empezó en un juzgado de esa ciudad y conserva el mismo agente', 'Ante el Consejo de Estado actúan los delegados, no los judiciales.'),
    ('cualquier procurador judicial que el ciudadano elija, porque la intervención se asigna según la solicitud del interesado en el proceso', 'La distribución la hace el Procurador General, no el interesado.'),
    ('la Defensoría del Pueblo, porque ante el Consejo de Estado el Ministerio Público lo ejerce el Defensor en defensa de los ciudadanos', 'La intervención ante la jurisdicción es de la Procuraduría (art. 300).')],
   'Ley 1437 de 2011, art. 300', lib='L1437P2', d=1, b=2, f='quien', r='Consejo de Estado: procuradores delegados. Tribunales y juzgados: procuradores judiciales.'),
 MQ('M22q03', 'El sustanciador de una procuraduría judicial administrativa terminó el proyecto de concepto para un proceso cuyo término de alegatos vence mañana. El procurador está en una comisión de servicios fuera de la ciudad y no ha revisado el borrador. La secretaria sugiere que el sustanciador firme «por ausencia del titular» y lo radique, para no perder el término. El borrador tiene 12 páginas y cita dos sentencias.',
   'De acuerdo con los artículos 301 y 302 del CPACA, frente a la sugerencia de la secretaria la actuación correcta del sustanciador es',
   ('enviar el proyecto al procurador para que lo revise y firme por medio electrónico, porque solo el agente designado decide y firma', 'Correcto. El agente del Ministerio Público es el procurador designado (arts. 301 y 302).'),
   [('firmarlo «por ausencia del titular» y radicarlo, porque el término de alegatos es perentorio y prima sobre quién firma el concepto', 'El sustanciador no es agente del Ministerio Público.'),
    ('radicarlo sin firma, porque el juez puede tener como concepto del Ministerio Público cualquier escrito que llegue desde el despacho', 'Un escrito sin la firma del procurador no es su concepto.'),
    ('pedir al juez que amplíe el término de alegatos hasta que regrese el procurador, porque la comisión de servicios suspende los términos', 'La comisión del procurador no suspende los términos del proceso.')],
   'Ley 1437 de 2011, arts. 181, 301 y 302', lib='L1437P2', d=2, b=3, f='quien', r='El sustanciador proyecta; el procurador decide y firma.'),
 MQ('M22q04', 'Un concejo municipal expidió un acuerdo general que crea una tasa por el uso de los andenes sin ley que lo autorice, según el análisis del despacho. Ningún ciudadano lo ha demandado. El procurador judicial administrativo le pide al sustanciador que estudie qué puede hacer el Ministerio Público. El acuerdo fue publicado en la gaceta municipal en agosto de 2026.',
   'De acuerdo con el artículo 303 del CPACA, el sustanciador debe informar al procurador que el Ministerio Público puede',
   ('presentar como demandante la nulidad del acuerdo, porque está facultado para actuar como demandante y para pedir la nulidad de actos', 'Correcto. CPACA, art. 303, inciso primero y num. 2.'),
   [('solo emitir un concepto si algún ciudadano demanda el acuerdo, porque el Ministerio Público nunca puede iniciar un proceso contencioso', 'El art. 303 lo faculta para actuar como demandante.'),
    ('anular directamente el acuerdo mediante resolución motivada, porque la Procuraduría vigila el cumplimiento de la Constitución y la ley', 'Anular actos es tarea del juez; sería extralimitación.'),
    ('demandar el acuerdo después de agotar la conciliación extrajudicial, porque es requisito de procedibilidad en todo medio de control', 'La nulidad simple no está entre los medios que exigen conciliación.')],
   'Ley 1437 de 2011, arts. 137, 161 y 303', lib='L1437P2', d=2, b=3, f='mejor', r='El Ministerio Público puede demandar la nulidad de actos.'),
 MQ('M22q05', 'En un proceso de controversias contractuales en el que un contratista reclama al municipio el pago de unas obras adicionales, el sustanciador encuentra en los anexos que el representante del contratista era cónyuge del alcalde cuando se firmó el contrato. Ninguna de las partes ha alegado ese hecho. El contrato sigue vigente. El procurador le pide un memorando sobre la actuación posible.',
   'Según el artículo 303 del CPACA, en ese proceso de controversias contractuales y frente a lo hallado, el Ministerio Público puede',
   ('pedir que se declare la nulidad absoluta del contrato, porque es una atribución especial suya aunque las partes no la hayan alegado', 'Correcto. CPACA, art. 303, num. 3; art. 164, num. 2, lit. j.'),
   [('limitarse a guardar silencio sobre el contrato, porque en las controversias contractuales solo las partes pueden discutir su validez', 'El Ministerio Público tiene la atribución expresa de pedir la nulidad absoluta.'),
    ('solicitar al juez que se abstenga de fallar hasta que la Procuraduría termine un proceso disciplinario contra el alcalde', 'El disciplinario no suspende el proceso ni sustituye la petición de nulidad.'),
    ('declarar la nulidad absoluta del contrato en el concepto que presente, porque el procurador tiene competencia para declararla', 'El Ministerio Público pide; el juez declara.')],
   'Ley 1437 de 2011, arts. 141, 164 y 303, num. 3', lib='L1437P2', d=2, b=4, f='mejor', r='El Ministerio Público puede pedir la nulidad absoluta del contrato estatal.'),
 MQ('M22q06', 'En una demanda de reparación directa contra un hospital departamental por la muerte de un paciente, las pruebas muestran que un médico especialista abandonó el turno sin avisar y por eso no se atendió la urgencia. La entidad no lo ha llamado al proceso. El procurador judicial administrativo pide al sustanciador estudiar qué solicitud puede presentar. El proceso está en la etapa de pruebas.',
   'De acuerdo con el artículo 303 del CPACA, la solicitud que puede proyectar el sustanciador para el procurador es la de',
   ('pedir que se vincule al médico, porque el Ministerio Público puede hacerlo frente al servidor cuya culpa grave originó la demanda', 'Correcto. CPACA, art. 303, num. 1.'),
   [('demandar en repetición al médico en el mismo proceso, porque así se evita esperar a que el hospital pague una eventual condena', 'La repetición exige el pago previo (art. 161, num. 5).'),
    ('suspender el proceso hasta que el tribunal de ética médica decida la conducta del especialista, porque solo así se prueba la culpa', 'No existe esa prejudicialidad obligatoria.'),
    ('archivar la intervención, porque la responsabilidad del médico es un asunto entre el hospital y su empleado que no afecta el patrimonio', 'La conducta del servidor sí compromete el patrimonio público.')],
   'Ley 1437 de 2011, arts. 142, 161, num. 5, y 303, num. 1', lib='L1437P2', d=2, b=4, f='mejor', r='Conducta dolosa o gravemente culposa del servidor: el Ministerio Público pide su vinculación.'),
 MQ('M22q07', 'En la audiencia inicial de una reparación directa, el municipio y la demandante concilian y el juez aprueba el acuerdo por auto. El procurador judicial considera que el valor pactado supera lo probado y lesiona el patrimonio público. Al día siguiente, el nuevo apoderado del municipio quiere apelar la aprobación porque «el abogado anterior se equivocó». El sustanciador revisa quién puede recurrir.',
   'Según el artículo 243 del CPACA, modificado por la Ley 2080 de 2021, el auto que aprueba la conciliación',
   ('solo puede ser apelado por el Ministerio Público, de modo que el procurador puede recurrirlo y el municipio no', 'Correcto. CPACA, art. 243, num. 3; art. 303, num. 4.'),
   [('puede ser apelado por el municipio, porque su nuevo apoderado no estuvo de acuerdo y toda parte afectada tiene derecho a la segunda instancia', 'La ley reserva la apelación de la aprobación al Ministerio Público.'),
    ('no puede ser apelado por nadie, porque la conciliación aprobada hace tránsito a cosa juzgada desde que el juez la aprueba', 'La ley prevé expresamente la apelación del Ministerio Público.'),
    ('puede ser apelado por cualquiera de las partes y por el Ministerio Público, siempre que se sustente dentro de los diez días siguientes', 'Ni todas las partes pueden, ni el término es ese.')],
   'Ley 1437 de 2011, arts. 243, num. 3, y 303, num. 4', lib='L1437P2', d=3, b=4, f='contrastado', r='El auto que aprueba la conciliación solo lo apela el Ministerio Público.'),
 MQ('M22q08', 'En un proceso de nulidad y restablecimiento, las partes llegaron a un acuerdo en la audiencia inicial, pero el juez lo improbó por considerar que no estaba probado el derecho reclamado. La demandante, que necesita el dinero, quiere apelar el auto. El procurador había conceptuado a favor del acuerdo. El sustanciador revisa si la demandante puede recurrir. La audiencia se grabó en video.',
   'De acuerdo con el artículo 243 del CPACA, modificado por la Ley 2080 de 2021, frente al auto que imprueba la conciliación',
   ('la demandante puede apelar, porque ese auto es apelable y la restricción a favor del Ministerio Público solo cubre el que aprueba', 'Correcto. CPACA, art. 243, num. 3.'),
   [('solo el Ministerio Público puede apelar, porque la ley le reserva la apelación de todos los autos que decidan sobre conciliaciones', 'La reserva es solo para el auto que aprueba.'),
    ('nadie puede apelar, porque la improbación no pone fin al proceso y por eso solo admite el recurso de reposición', 'El num. 3 hace apelable el auto que imprueba.'),
    ('la demandante solo puede interponer súplica, porque las decisiones sobre conciliación en audiencia las revisan los demás magistrados', 'La súplica es para autos del ponente en otras condiciones.')],
   'Ley 1437 de 2011, art. 243, num. 3', lib='L1437P2', d=3, b=4, f='contrastado', r='Improbación de la conciliación: apelable por las partes; aprobación: solo el Ministerio Público.'),
 MQ('M22q09', 'El juez administrativo citó a la audiencia de alegaciones y juzgamiento de una nulidad y restablecimiento. El procurador judicial asistirá y le pide al sustanciador una guía de su intervención oral. Un practicante opina que el Ministerio Público debió radicar su concepto por escrito diez días antes de la audiencia. El juez anunció que dictará sentencia oral si es posible.',
   'Según el artículo 182 del CPACA, en la audiencia de alegaciones y juzgamiento el agente del Ministerio Público',
   ('puede intervenir y rendir su concepto oralmente, después de los alegatos de las partes, cuando lo considere pertinente', 'Correcto. CPACA, art. 182.'),
   [('debió radicar su concepto escrito diez días antes de la audiencia, porque en ella solo alegan las partes y sus apoderados', 'El art. 182 permite la intervención del Ministerio Público en la audiencia.'),
    ('debe intervenir antes que el demandante, porque como sujeto procesal especial abre siempre la etapa de alegaciones del proceso', 'El orden de los alegatos empieza por el demandante.'),
    ('debe intervenir obligatoriamente, porque sin su concepto el juez no puede dictar sentencia en ningún proceso contencioso', 'El concepto es potestativo: «cuando a bien lo tenga».')],
   'Ley 1437 de 2011, art. 182', lib='L1437P2', d=1, b=2, f='quien', r='En la audiencia de alegaciones, el Ministerio Público puede rendir su concepto oral.'),
 MQ('M22q10', 'Un juez administrativo decidió dictar sentencia anticipada en un asunto de puro derecho y corrió traslado para alegar por escrito. El auto se envió por correo electrónico a las partes y al procurador judicial el lunes 8 de febrero de 2027. El procurador quiere presentar concepto escrito y le pide al sustanciador la fecha límite. En febrero de 2027 no hay festivos.',
   'Al aplicar los artículos 181, 182A y 205 del CPACA, el último día para que el Ministerio Público radique su concepto escrito es',
   ('el miércoles 24 de febrero de 2027, porque el concepto va en el mismo término de diez días para alegar, que corre desde el jueves 11 de febrero', 'Correcto. Notificación surtida al pasar el 9 y el 10; diez días hábiles del 11 al 24.'),
   [('el lunes 22 de febrero de 2027, porque los diez días hábiles para alegar corren desde el martes 9 de febrero, día siguiente al envío', 'Omite los dos días hábiles del art. 205.'),
    ('el viernes 26 de febrero de 2027, porque al término de las partes se suman dos días hábiles más para el concepto del Ministerio Público', 'La ley no da días adicionales al Ministerio Público.'),
    ('el miércoles 10 de marzo de 2027, porque el Ministerio Público tiene diez días propios que empiezan cuando vence el término de las partes', 'El concepto se presenta «en las mismas oportunidades señaladas para alegar».')],
   'Ley 1437 de 2011, arts. 181, 182A y 205', lib='L1437P2', d=3, b=4, f='calculo', r='Concepto escrito: en el mismo término de los alegatos.'),
 MQ('M22q11', 'El Tribunal Administrativo admitió el recurso de apelación contra una sentencia de primera instancia que anuló una sanción. El procurador judicial que actúa ante el tribunal quiere rendir concepto. El sustanciador revisa el expediente electrónico y ve que no se decretaron pruebas en la segunda instancia. Le preocupa no saber hasta cuándo puede hacerlo.',
   'De acuerdo con el artículo 247 del CPACA, modificado por la Ley 2080 de 2021, el Ministerio Público puede emitir concepto',
   ('desde que se admite el recurso de apelación y hasta antes de que el expediente pase al despacho para dictar sentencia', 'Correcto. CPACA, art. 247, num. 6.'),
   [('solo dentro de los diez días siguientes a la notificación de la sentencia de primera instancia, junto con los apelantes', 'Ese es el término para apelar, no para el concepto.'),
    ('únicamente si el tribunal decreta pruebas, porque sin pruebas no hay traslado para alegar ni oportunidad para conceptuar', 'La oportunidad del Ministerio Público no depende de que haya pruebas.'),
    ('en cualquier momento, incluso después de que el magistrado registre el proyecto de sentencia, porque defiende el orden jurídico', 'El límite es el paso del expediente al despacho para sentencia.')],
   'Ley 1437 de 2011, art. 247, num. 6 (mod. Ley 2080 de 2021, art. 67)', lib='L1437P2', d=2, b=3, f='cuando', r='Segunda instancia: concepto desde la admisión hasta el paso al despacho.'),
 MQ('M22q12', 'El procurador judicial administrativo tiene el mismo día dos audiencias iniciales en juzgados distintos. El sustanciador, que lleva el control de audiencias, debe preparar el informe para que el procurador decida a cuál asistir. Un compañero le dice que el procurador «será multado si falta a cualquiera». En una de ellas el juez invitará a conciliar una condena de cuantía alta.',
   'Según el artículo 180 del CPACA, el sustanciador debe tener en cuenta que la asistencia del Ministerio Público a la audiencia inicial',
   ('es facultativa, porque la ley dice que podrá asistir, y la multa por inasistencia injustificada se impone a los apoderados', 'Correcto. CPACA, art. 180, nums. 2 y 4.'),
   [('es obligatoria en ambas audiencias, porque sin el Ministerio Público no puede instalarse la audiencia ni decidirse ninguna excepción', 'La ley no la hace obligatoria.'),
    ('es obligatoria solo si hay conciliación, porque en ese caso el juez no puede aprobar el acuerdo sin la firma del procurador presente', 'Regla inventada; la aprobación la decide el juez.'),
    ('es facultativa, pero si falta se le impone la misma multa de dos salarios mínimos que a los apoderados que no asistan', 'La multa del num. 4 no se dirige al Ministerio Público.')],
   'Ley 1437 de 2011, art. 180', lib='L1437P2', d=2, b=3, f='comprension', r='Audiencia inicial: el Ministerio Público puede asistir; los apoderados deben.'),
 MQ('M22q13', 'En un proceso ejecutivo que adelanta un contratista contra un municipio con base en un acta de liquidación, el juzgado administrativo libró mandamiento de pago y lo notificó al procurador judicial solo por estado. El sustanciador lo detecta al revisar el sistema de información. El municipio tampoco ha contestado. El valor ejecutado supera los 300 millones de pesos.',
   'De acuerdo con el artículo 303 del CPACA, en los procesos ejecutivos al Ministerio Público se le debe notificar personalmente',
   ('el mandamiento de pago, la sentencia y el primer auto de la segunda instancia, de modo que el procurador puede pedir que así se le notifique', 'Correcto. CPACA, art. 303, inciso segundo.'),
   [('solo la sentencia, porque en los ejecutivos el Ministerio Público no interviene antes de que se ordene seguir adelante la ejecución', 'La ley incluye el mandamiento de pago.'),
    ('todas las providencias del proceso, porque en los ejecutivos contra entidades públicas su intervención es obligatoria en cada actuación', 'La ley enumera tres providencias, no todas.'),
    ('ninguna providencia, porque en los ejecutivos basta la notificación por estado para todos los sujetos procesales', 'El art. 303 exige notificación personal de tres providencias.')],
   'Ley 1437 de 2011, art. 303', lib='L1437P2', d=2, b=3, f='quepasa', r='Ejecutivos: notificación personal al Ministerio Público del mandamiento, la sentencia y el primer auto de segunda instancia.'),
 MQ('M22q14', 'Un procurador judicial presentó, en ejercicio de sus funciones, una acción ante un juez civil para recuperar un lote que pertenece al departamento y que un particular ocupa. Teme que el ocupante lo venda durante el proceso y quiere pedir la inscripción de la demanda en el folio de matrícula. El apoderado del ocupante sostiene que «el Ministerio Público no puede pedir cautelas porque no es parte».',
   'Según el parágrafo del artículo 46 del Código General del Proceso, el sustanciador debe concluir que el procurador',
   ('puede pedir la medida cautelar, porque actúa en cumplimiento de una función específica suya, la recuperación de bienes públicos', 'Correcto. CGP, art. 46, num. 2 y parágrafo, inciso segundo.'),
   [('no puede pedirla, porque las medidas cautelares solo las piden las partes y el Ministerio Público es un sujeto procesal especial', 'El parágrafo le permite pedirlas cuando cumple una función específica.'),
    ('puede pedirla en cualquier proceso en que intervenga, aunque no cumpla una función específica, porque tiene amplias facultades', 'La facultad de pedir cautelas está condicionada a una función específica.'),
    ('debe pedir al departamento que la solicite, porque solo el titular del bien puede pedir la inscripción de la demanda en el registro', 'La ley habilita directamente al Ministerio Público en este supuesto.')],
   'Ley 1564 de 2012, art. 46', lib='L1564', d=3, b=4, f='contrastado', r='Cautelas del Ministerio Público en lo civil: cuando cumple una función específica.'),
 MQ('M22q15', 'En un proceso civil en el que es parte un municipio, el procurador judicial solicitó la nulidad de lo actuado porque no se citó al municipio en debida forma, y pidió además un dictamen pericial sobre el avalúo del bien. El juez le responde, en auto, que el Ministerio Público «solo puede rendir concepto al final del proceso». El sustanciador prepara el recurso.',
   'De acuerdo con el artículo 46 del Código General del Proceso, el argumento central del recurso es que el Ministerio Público',
   ('interviene como sujeto procesal especial con amplias facultades, entre ellas solicitar nulidades y pedir pruebas, no solo conceptuar', 'Correcto. CGP, art. 46, parágrafo.'),
   [('es parte demandada en el proceso, porque representa judicialmente al municipio y por eso tiene las mismas facultades del apoderado', 'El Ministerio Público no representa al municipio.'),
    ('puede actuar en cualquier momento sin sujeción a los términos del proceso, porque defiende el orden jurídico y el patrimonio', 'Debe actuar dentro de las oportunidades procesales.'),
    ('solo puede pedir pruebas si el juez lo autoriza previamente, porque el decreto de pruebas de oficio es una facultad exclusiva del juez', 'Pedir pruebas es una facultad propia del Ministerio Público.')],
   'Ley 1564 de 2012, art. 46', lib='L1564', d=2, b=3, f='mejor', r='En lo civil: sujeto procesal especial con amplias facultades (recursos, conceptos, nulidades, pruebas).'),
 MQ('M22q16', 'En un juzgado de familia de Barbosa cursa un proceso de custodia de dos niños, de 4 y 7 años, entre sus padres. El juez notificó a la procuraduría judicial para asuntos administrativos de la ciudad, que funciona en el mismo edificio, y el sustanciador de ese despacho no sabe si debe registrar el proceso como suyo. La madre pidió una visita social al hogar paterno.',
   'Según el Decreto Ley 262 de 2000, la intervención del Ministerio Público en ese proceso de custodia de los dos niños le corresponde a',
   ('un procurador judicial de familia, porque actúa especialmente en los procesos en que pueden resultar afectados los menores', 'Correcto. D. L. 262 de 2000, art. 47.'),
   [('la procuraduría judicial administrativa notificada, porque el juez la escogió y la notificación le asigna la intervención', 'La notificación errada no cambia la competencia del agente.'),
    ('ningún agente del Ministerio Público, porque en la custodia los niños ya tienen la defensa de sus padres dentro del proceso', 'La ley prevé la intervención en procesos de familia con menores.'),
    ('el procurador judicial penal, porque cualquier asunto en que se discuta la protección de un niño se rige por el proceso penal', 'Silla equivocada: es un proceso de familia.')],
   'Decreto Ley 262 de 2000, arts. 41 y 47', lib='D262J', d=1, b=2, f='quien', r='Proceso de familia con menores: procurador judicial de familia.'),
 MQ('M22q17', 'Una pensionada de 82 años demanda ante un juez laboral del circuito a la administradora pública de pensiones por la reliquidación de su mesada. El juez remitió copia de la demanda a la procuraduría judicial administrativa y el sustanciador debe orientar el reparto interno. La pensionada actúa con abogado de oficio y aporta su registro civil.',
   'De acuerdo con el Decreto Ley 262 de 2000, la intervención en ese proceso laboral le corresponde al procurador judicial',
   ('con funciones en los procesos laborales, que interviene para defender el orden jurídico y los derechos de los trabajadores', 'Correcto. D. L. 262 de 2000, art. 48.'),
   [('para asuntos administrativos, porque la demandada es una entidad pública y todo proceso contra ella es contencioso administrativo', 'El proceso cursa ante el juez laboral.'),
    ('de familia, porque la pensionada es una persona mayor y la protección de los adultos mayores es materia de los jueces de familia', 'Silla equivocada: es un proceso laboral.'),
    ('penal, porque negar la reliquidación de una mesada a una persona de 82 años puede configurar un delito contra la seguridad social', 'Atribuye un delito sin base y cambia de proceso.')],
   'Decreto Ley 262 de 2000, art. 48', lib='D262J', d=1, b=2, f='quien', r='Proceso laboral: procurador judicial laboral.'),
 MQ('M22q18', 'En un juzgado civil del circuito de San Gil cursa un proceso de pertenencia sobre un predio rural de 40 hectáreas. El folio de matrícula no registra titulares de derecho real y hay indicios de que el terreno puede ser un baldío de la Nación. El sustanciador de la procuraduría judicial debe identificar el agente que interviene y el fin de su intervención.',
   'Según el Decreto Ley 262 de 2000, la intervención en un proceso agrario de esa naturaleza se justifica para',
   ('defender el orden jurídico, el patrimonio público y los derechos fundamentales, porque un baldío de la Nación no puede adquirirse por pertenencia', 'Correcto. D. L. 262 de 2000, art. 46; CP, art. 277, num. 7.'),
   [('respaldar al demandante, porque el Ministerio Público debe favorecer el acceso de los campesinos a la tierra en todos los procesos', 'El agente no es apoderado de ninguna parte.'),
    ('reemplazar a la Agencia Nacional de Tierras, porque el Ministerio Público asume la representación judicial de la Nación en esos casos', 'Intervenir no es representar a la Nación.'),
    ('vigilar la conducta del juez civil, porque toda intervención en procesos judiciales tiene una finalidad disciplinaria', 'La intervención no es control disciplinario del juez.')],
   'Decreto Ley 262 de 2000, art. 46; Constitución Política, art. 277, num. 7', lib='D262J', d=2, b=3, f='comprension', r='Agrario: el procurador interviene por el orden jurídico, el patrimonio público y los derechos.'),
 MQ('M22q19', 'En el juicio oral de un proceso por peculado, la fiscal pide condena del exsecretario de hacienda. El procurador judicial penal que interviene considera que la prueba no demuestra que el acusado tuviera la disponibilidad de los recursos. Un colega le dice que «el Ministerio Público debe apoyar siempre a la Fiscalía». El sustanciador prepara el guion de la intervención.',
   'De acuerdo con los artículos 109 y 111 de la Ley 906 de 2004, frente a la petición de condena de la fiscal el procurador puede',
   ('solicitar la absolución del acusado, porque el Ministerio Público puede pedir condena o absolución en defensa del orden jurídico', 'Correcto. Ley 906 de 2004, arts. 109 y 111, num. 2, lit. a.'),
   [('solo adherir a la petición de condena de la fiscal, porque el Ministerio Público es un acusador más dentro del juicio penal', 'El Ministerio Público no es acusador; actúa con independencia.'),
    ('abstenerse de opinar sobre la responsabilidad, porque en el juicio oral la intervención del Ministerio Público es solo de vigilancia', 'La ley le permite solicitar condena o absolución.'),
    ('pedir al juez que anule el juicio, porque cuando el Ministerio Público discrepa de la Fiscalía el proceso debe reiniciarse', 'La discrepancia no es causal de nulidad.')],
   'Ley 906 de 2004, arts. 109 y 111', lib='L906', d=2, b=4, f='mejor', r='En el juicio penal, el Ministerio Público puede pedir condena o absolución.'),
 MQ('M22q20', 'En la audiencia de legalización de una captura, el procurador judicial penal advierte que los policías que la hicieron registraron el celular del capturado sin orden ni autorización y que esa información ya está en el informe. El sustanciador, que lo acompaña, toma nota para la intervención. El capturado tiene defensor público y la audiencia es virtual.',
   'Según el artículo 111 de la Ley 906 de 2004, frente a esa actuación de la policía judicial el Ministerio Público debe',
   ('ejercer vigilancia sobre ella y pronunciarse en la audiencia, porque puede afectar garantías fundamentales del capturado', 'Correcto. Ley 906 de 2004, art. 111, num. 1, lit. a.'),
   [('guardar silencio, porque controlar la actuación de la policía judicial es tarea exclusiva del defensor público del capturado', 'La vigilancia de la policía judicial es función del Ministerio Público.'),
    ('abrir de inmediato un proceso disciplinario en la audiencia contra los policías, porque es la única reacción que la ley le permite', 'Mezcla la intervención con el disciplinario y actúa fuera de lugar.'),
    ('ordenar que se borre la información del informe, porque el procurador tiene facultades para excluir pruebas en cualquier audiencia', 'Excluir pruebas lo decide el juez, no el procurador.')],
   'Ley 906 de 2004, art. 111', lib='L906', d=2, b=3, f='mejor', r='El Ministerio Público vigila las actuaciones de la policía judicial que afecten garantías.'),
 MQ('M22q21', 'En una audiencia de conciliación extrajudicial ante la procuraduría judicial administrativa, una docente reclama un reajuste que el Consejo de Estado ya reconoció en una sentencia de unificación aplicable a su caso. La apoderada de la secretaría de educación dice que el comité de conciliación decidió no conciliar. El sustanciador verificó la sentencia y se la mostró al procurador.',
   'Según el parágrafo del artículo 303 del CPACA, ante la negativa del comité y la sentencia de unificación, lo que corresponde al procurador es',
   ('suspender la audiencia para que el comité de conciliación reconsidere su posición o explique por qué no aplica esa jurisprudencia', 'Correcto. CPACA, art. 303, parágrafo.'),
   [('declarar fallida la conciliación y expedir la constancia de inmediato, porque la decisión del comité es definitiva y no admite revisión', 'El parágrafo ordena suspender ante la jurisprudencia unificada.'),
    ('aprobar el acuerdo en nombre de la entidad, porque la jurisprudencia unificada obliga y el procurador puede suplir la voluntad del comité', 'El procurador no concilia por la entidad.'),
    ('compulsar copias contra la apoderada por no conciliar, porque desconocer la jurisprudencia unificada es por sí mismo una falta grave', 'El parágrafo prevé otro camino: suspender y pedir reconsideración.')],
   'Ley 1437 de 2011, art. 303, parágrafo', lib='L1437P2', d=3, b=4, f='quesigue', r='Jurisprudencia unificada y negativa a conciliar: se suspende para que el comité reconsidere.'),
 MQ('M22q22', 'Una sentencia de un tribunal administrativo quedó ejecutoriada el 20 de enero de 2026 sin que ninguna parte apelara. En diciembre de 2026 el procurador judicial encuentra que se dictó con base en un documento que hoy se sabe falso, y le pide al sustanciador estudiar el recurso extraordinario de revisión. El demandante ya cobró la condena. El sustanciador revisa los plazos.',
   'De acuerdo con los artículos 251 y 303 del CPACA, frente a la sentencia ejecutoriada el 20 de enero de 2026, el Ministerio Público',
   ('puede interponer el recurso de revisión, porque es una atribución suya y aún no ha pasado el año siguiente a la ejecutoria', 'Correcto. CPACA, arts. 251 y 303, num. 5.'),
   [('no puede interponerlo, porque ninguna parte apeló y la falta de apelación impide acudir a cualquier recurso posterior contra la sentencia', 'La revisión procede contra sentencias ejecutoriadas, se hayan apelado o no.'),
    ('no puede interponerlo, porque la revisión caduca a los cuatro meses de la ejecutoria, como la nulidad y restablecimiento del derecho', 'El término es de un año.'),
    ('puede interponerlo en cualquier tiempo, porque cuando hay un documento falso el término del recurso extraordinario no corre', 'El año corre desde la ejecutoria; la ley no trae esa excepción.')],
   'Ley 1437 de 2011, arts. 248, 251 y 303, num. 5', lib='L1437P2', d=3, b=4, f='cuando', r='Revisión: dentro del año siguiente a la ejecutoria; el Ministerio Público puede interponerla.'),
 MQ('M22q23', 'Al terminar la audiencia de pruebas, el juez ordenó alegatos por escrito en diez días. El término venció el viernes. El lunes siguiente, el procurador, que estuvo incapacitado, pide al sustanciador radicar el concepto porque, según él, «el Ministerio Público tiene un plazo propio que empieza cuando vence el de las partes». El juez dictará sentencia dentro de los veinte días siguientes.',
   'Según el artículo 181 del CPACA, frente a la petición del procurador de radicar el concepto ese lunes, el sustanciador debe advertir al procurador que',
   ('el concepto debía radicarse en el mismo término de los alegatos, porque la ley no le da al Ministerio Público un plazo posterior', 'Correcto. CPACA, art. 181, inciso final.'),
   [('tiene razón, porque el Ministerio Público dispone de diez días propios para su concepto, que se cuentan desde que vence el de las partes', 'No existe ese término propio.'),
    ('tiene razón solo si el juez aún no ha dictado sentencia, porque mientras no exista fallo el concepto siempre es oportuno', 'La oportunidad está fijada por la ley, no por la fecha del fallo.'),
    ('la incapacidad del procurador suspendió el término de alegatos para todos, de modo que el concepto se puede radicar sin problema', 'La incapacidad del agente no suspende los términos del proceso.')],
   'Ley 1437 de 2011, art. 181; Ley 1564 de 2012, art. 117', lib='L1437P2', d=3, b=4, f='quepasa', r='El concepto escrito va en el mismo término de los alegatos.'),
 MQ('M22q24', 'El sustanciador entrega al procurador judicial un proyecto de concepto de seis páginas sobre una nulidad y restablecimiento. El texto narra en detalle los hechos y transcribe tres artículos del estatuto de personal, pero no formula el problema jurídico ni dice al final qué le pide al juez. El procurador lo devuelve con una nota. El proyecto tiene buena ortografía y cita bien el radicado.',
   'Para que el concepto cumpla su función en el proceso, la corrección más importante que debe hacer el sustanciador es',
   ('formular el problema jurídico y cerrar con una petición concreta y motivada al juez, para que el concepto oriente la decisión', 'Correcto. El concepto del Ministerio Público defiende el orden jurídico con una posición clara (CPACA, art. 303).'),
   [('ampliar la narración de los hechos y transcribir más artículos, porque un concepto más extenso demuestra mayor rigor del despacho', 'La extensión no suple la falta de problema jurídico y de petición.'),
    ('eliminar la parte de análisis y dejar solo los hechos, porque el Ministerio Público no debe opinar sobre cómo decidir el caso', 'Conceptuar es precisamente dar una posición motivada.'),
    ('cambiar el formato por el de un memorando interno, porque los conceptos se envían al juez sin estructura ni solicitud alguna', 'El concepto va dirigido al juez y debe concluir en una petición.')],
   'Ley 1437 de 2011, arts. 182 y 303', lib='L1437P2', d=2, b=4, f='mejor', r='Concepto: problema jurídico, análisis y petición concreta.'),
 MQ('M22q25', 'El procurador judicial decidió pedir pruebas en una reparación directa por la inundación de un barrio. El sustanciador proyecta la solicitud con doce testimonios de vecinos, sin decir qué hecho pretende probar cada uno, y una inspección judicial al canal. El procurador teme que el juez niegue la solicitud. En el expediente ya hay un informe técnico de la alcaldía.',
   'De acuerdo con el artículo 46 del CGP y el artículo 182A del CPACA, la mejor forma de proyectar la solicitud es',
   ('indicar el hecho que prueba cada medio y su utilidad, porque el juez puede negar las pruebas impertinentes, inconducentes o inútiles', 'Correcto. CGP, art. 46, parágrafo; CPACA, art. 182A, num. 1.'),
   [('mantener los doce testimonios sin explicación, porque como sujeto procesal especial al Ministerio Público no se le pueden negar pruebas', 'Las pruebas del Ministerio Público también se valoran por su pertinencia y utilidad.'),
    ('suprimir la inspección judicial, porque el Ministerio Público solo puede pedir pruebas documentales y nunca diligencias en el terreno', 'Regla inventada.'),
    ('pedir al juez que decrete de oficio todas las pruebas, porque solicitarlas directamente no está dentro de las facultades del procurador', 'Pedir pruebas es una facultad propia del Ministerio Público.')],
   'Ley 1564 de 2012, art. 46; Ley 1437 de 2011, art. 182A', lib='L1564', d=2, b=4, f='mejor', r='Solicitud de pruebas: qué prueba cada una y por qué es útil.'),
 MQ('M22q26', 'Por auto notificado por estado el jueves 6 de mayo de 2027, fuera de audiencia, el magistrado de primera instancia negó un dictamen que había pedido el procurador judicial en una controversia contractual. El procurador decide apelar y el sustanciador debe proyectar el recurso y anotar el último día. Mayo de 2027 tiene festivo el lunes 10.',
   'Al aplicar el artículo 244 del CPACA, modificado por la Ley 2080 de 2021, el recurso debe interponerse y sustentarse por escrito a más tardar',
   ('el miércoles 12 de mayo de 2027, porque son tres días hábiles desde el día siguiente al estado y el lunes 10 es festivo', 'Correcto. 7, 11 y 12 de mayo.'),
   [('el martes 11 de mayo de 2027, porque los tres días se cuentan desde el viernes 7 de mayo y el lunes 10 se toma como día hábil', 'El 10 de mayo de 2027 es festivo.'),
    ('el viernes 21 de mayo de 2027, porque el término para apelar cualquier providencia en lo contencioso administrativo es de diez días', 'Diez días es para sentencias; para autos por estado son tres.'),
    ('en la siguiente audiencia que se celebre, porque el Ministerio Público solo puede interponer recursos de manera oral y en estrados', 'Notificado por estado, el recurso es escrito.')],
   'Ley 1437 de 2011, arts. 243, num. 7, y 244, num. 3', lib='L1437P2', d=3, b=4, f='calculo', r='Auto por estado: apelación escrita y sustentada en tres días.'),
 MQ('M22q27', 'El juez administrativo resolvió la reposición que el procurador judicial había interpuesto contra el auto que fijó fecha para la audiencia de pruebas, y la negó con los mismos argumentos del auto inicial, sin decidir ningún punto nuevo. El procurador le pide al sustanciador proyectar «otra reposición» contra esta última decisión. Faltan diez días para la audiencia.',
   'De acuerdo con el artículo 243A del CPACA, el sustanciador debe advertir que contra el auto que resolvió la reposición',
   ('no procede recurso, porque lo que decide una reposición no tiene recursos ordinarios, salvo que trate puntos nuevos', 'Correcto. CPACA, art. 243A, num. 3.'),
   [('procede una nueva reposición, porque la reposición se admite contra todos los autos sin excepción y tantas veces como se necesite', 'El art. 242 dice «salvo norma legal en contrario», y el 243A es esa norma.'),
    ('procede la apelación, porque al negar la reposición el juez dictó un auto nuevo que el Ministerio Público siempre puede apelar', 'La decisión que resuelve la reposición no admite recursos ordinarios.'),
    ('procede la queja, porque es el recurso que corresponde cuando el juez niega los argumentos de un recurso de reposición', 'La queja es contra la negativa de la apelación.')],
   'Ley 1437 de 2011, arts. 242 y 243A (mod. y adic. Ley 2080 de 2021)', lib='L1437P2', d=2, b=3, f='quepasa', r='Lo que resuelve una reposición no tiene recursos, salvo puntos nuevos.'),
 MQ('M22q28', 'En un proceso de nulidad y restablecimiento por la supresión de un cargo, el procurador judicial necesita conocer el estudio técnico que sustentó la supresión, que no está en el expediente. La entidad demandada no lo aportó. El sustanciador debe proyectar la actuación para obtenerlo con tiempo antes de la audiencia de pruebas. La entidad tiene sede en otra ciudad.',
   'De acuerdo con el numeral 9 del artículo 277 de la Constitución y las facultades del Ministerio Público, el sustanciador debe proyectar',
   ('un oficio firmado por el procurador que exija a la entidad el estudio técnico, y la solicitud al juez para que se incorpore al proceso', 'Correcto. CP, art. 277, num. 9; CGP, art. 46, parágrafo (pedir y aportar pruebas).'),
   [('un oficio firmado por él mismo como sustanciador, porque las comunicaciones para pedir información son trámites que no requieren al procurador', 'Exigir información es facultad del agente; firma el procurador.'),
    ('una tutela contra la entidad, porque la falta de un documento en el expediente vulnera el debido proceso de los sujetos procesales', 'Existe un medio directo: exigir la información y pedir la prueba.'),
    ('una denuncia penal contra el jefe de personal, porque no aportar un documento al proceso es fraude procesal en todos los casos', 'Atribuye un delito sin base.')],
   'Constitución Política, art. 277, num. 9; Ley 1564 de 2012, art. 46', lib='CP', d=2, b=3, f='mejor', r='El Ministerio Público puede exigir información; firma el procurador.'),
 MQ('M22q29', 'Al actualizar el sistema de información, el sustanciador encuentra que un juzgado administrativo admitió hace un mes una demanda de nulidad y restablecimiento contra una gobernación y la notificó al demandado, pero no envió ningún mensaje a la procuraduría judicial. El procurador quiere intervenir y pedir pruebas. El sustanciador revisa qué decía el auto admisorio.',
   'Según los artículos 171, 172 y 199 del CPACA, frente a la falta de notificación del auto admisorio al procurador, lo correcto es',
   ('pedir al juzgado que notifique personalmente al Ministerio Público el auto admisorio, porque desde esa notificación corre su traslado', 'Correcto. CPACA, arts. 171, 172 y 199.'),
   [('dar por perdido el término, porque el traslado corre para todos desde la notificación al demandado, aunque el procurador no fuera notificado', 'El Ministerio Público debe ser notificado personalmente.'),
    ('esperar a la audiencia inicial para enterarse del proceso, porque el Ministerio Público solo actúa desde esa etapa en lo contencioso', 'Puede actuar desde la admisión.'),
    ('pedir la nulidad de todo el proceso y que se archive la demanda, porque la falta de notificación al procurador impide continuar', 'Lo procedente es pedir la notificación.')],
   'Ley 1437 de 2011, arts. 171, 172 y 199', lib='L1437P2', d=2, b=3, f='quesigue', r='El auto admisorio se notifica personalmente al Ministerio Público.'),
 MQ('M22q30', 'En una nulidad y restablecimiento de un exempleado contra un municipio, las pruebas muestran que la insubsistencia se motivó en hechos falsos, y la jurisprudencia del Consejo de Estado sobre el punto es constante. El secretario de gobierno llama al despacho del procurador judicial para pedirle que «defienda a la alcaldía, porque se trata de plata pública». El sustanciador debe proyectar el concepto.',
   'De acuerdo con el artículo 303 del CPACA, pese a la llamada del secretario de gobierno, el concepto que debe proyectar el sustanciador es',
   ('favorable a la nulidad si las pruebas y la jurisprudencia lo indican, porque el Ministerio Público defiende el orden jurídico', 'Correcto. CPACA, art. 303; competencia de objetividad.'),
   [('favorable a la alcaldía en todo caso, porque la defensa del patrimonio público obliga al Ministerio Público a oponerse a cualquier condena', 'Defender el patrimonio no es oponerse a condenas debidas.'),
    ('neutral y sin conclusión, porque cuando una entidad pública es parte el Ministerio Público debe abstenerse de tomar posición', 'El concepto debe terminar en una posición motivada.'),
    ('favorable al exempleado sin analizar las pruebas, porque el Ministerio Público protege siempre los derechos de la parte más débil', 'El concepto se funda en las pruebas y la norma, no en la calidad de la parte.')],
   'Ley 1437 de 2011, art. 303', lib='L1437P2', d=3, b=5, f='mejor', r='El concepto sigue la norma y la prueba, no la conveniencia de la entidad.'),
 ],
 [C('Base de la intervención.', 'CP, art. 277, num. 7: intervenir cuando sea necesario en defensa del orden jurídico, del patrimonio público o de los derechos fundamentales.', 'CP'),
  C('¿Ante quién actúa el procurador judicial administrativo?', 'Ante tribunales y juzgados administrativos; ante el Consejo de Estado, los delegados (CPACA, art. 300; D. L. 262, art. 44).', 'L1437P2'),
  C('¿Quién firma el concepto?', 'El procurador designado; el sustanciador proyecta (CPACA, arts. 301 y 302).', 'L1437P2'),
  C('Atribuciones especiales del art. 303.', 'Vincular servidores dolosos, pedir nulidad de actos y de contratos, recurrir conciliaciones, recursos extraordinarios, extensión de jurisprudencia, conciliar.', 'L1437P2'),
  C('Auto que aprueba una conciliación.', 'Solo lo apela el Ministerio Público; el que la imprueba, también las partes (art. 243, num. 3).', 'L1437P2'),
  C('Concepto en primera instancia.', 'En la audiencia de alegaciones o por escrito en el mismo término de los alegatos (arts. 181 y 182).', 'L1437P2'),
  C('Concepto en segunda instancia.', 'Desde la admisión del recurso hasta antes del paso al despacho para sentencia (art. 247, num. 6).', 'L1437P2'),
  C('Jurisprudencia unificada y negativa a conciliar.', 'El agente suspende la audiencia para que el comité reconsidere (art. 303, parágrafo).', 'L1437P2'),
  C('En lo civil.', 'Sujeto procesal especial: recursos, conceptos, nulidades, pruebas; cautelas en funciones específicas (CGP, art. 46).', 'L1564'),
  C('En lo penal.', 'Interviene cuando sea necesario; vigila a la policía judicial y puede pedir condena o absolución (Ley 906, arts. 109 y 111).', 'L906'),
  C('Familia, agrario, laboral.', 'Familia: si se afectan la familia o los menores. Agrario: orden jurídico y patrimonio. Laboral: derechos de los trabajadores (D. L. 262, arts. 46 a 48).', 'D262J'),
 ])

MODS = [M21, M22]
