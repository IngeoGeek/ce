# -*- coding: utf-8 -*-
"""Módulo M45 · Penal y procesal penal: el Ministerio Público en el sistema acusatorio. Fuentes leídas el 15 dic. 2026:
https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_0906_2004.htm y páginas _pr001 a _pr011 (Ley 906 de 2004: arts. 2, 11, 23, 109 a 111, 132 a 137, 297, 300 a 302, 306 a 310, 313, 315, 317, 321 a 330, 348 a 353, 357, 359, 381, 455, 459, 471 y 472; texto con notas de vigencia actualizadas al 31 jul. 2019);
https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1098_2006_pr004.htm (Ley 1098 de 2006, art. 199);
https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_0599_2000_pr001.htm y _pr002.htm (Código Penal, arts. 38B, 63, 64 y 68A, con las reformas de la Ley 1709 de 2014);
https://www.corteconstitucional.gov.co/relatoria/2007/C-209-07.htm; https://www.corteconstitucional.gov.co/relatoria/2019/SU479-19.htm;
https://www.corteconstitucional.gov.co/relatoria/2010/C-144-10.htm;
Fiscalía General de la Nación, Directiva 0013 del 27 de noviembre de 2023 (cita de la parte resolutiva de la C-516 de 2007).
No se usan: el beneficio reducido por captura en flagrancia (art. 301, parágrafo), los numerales añadidos al art. 310 por la Ley 2197 de 2022 (con decisiones de constitucionalidad no leídas completas), ni el Código Penal Militar.
Casos y textos propios. Fechas calculadas con Python."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

LIB = [
 LB("L906", "Ley 906 de 2004 (Código de Procedimiento Penal)", "Captura, medidas de aseguramiento, principio de oportunidad, preacuerdos, prueba ilícita y ejecución", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_0906_2004_pr007.htm",
    [("Art. 2", "Toda persona tiene derecho a que se respete su libertad. Quien sea capturado debe ser puesto a disposición del juez de control de garantías dentro de las treinta y seis (36) horas siguientes."),
     ("Art. 11", "El Estado garantiza a las víctimas el acceso a la administración de justicia; entre sus derechos están recibir trato humano y digno, la protección de su intimidad y seguridad, una pronta e integral reparación, ser oídas y ser informadas sobre la decisión definitiva relativa a la persecución penal."),
     ("Art. 23", "Toda prueba obtenida con violación de las garantías fundamentales es nula de pleno derecho y debe excluirse de la actuación procesal. Igual tratamiento reciben las pruebas que sean consecuencia de las pruebas excluidas o que solo puedan explicarse en razón de su existencia."),
     ("Art. 137, nums. 3, 5 y 7", "Para ejercer sus derechos no es obligatorio que la víctima esté representada por abogado; a partir de la audiencia preparatoria y para intervenir debe ser asistida por un profesional del derecho o un estudiante de consultorio jurídico (num. 3). Si no tiene medios para contratar abogado, previa solicitud y comprobación sumaria de la necesidad, la Fiscalía le designa uno de oficio (num. 5). La víctima puede promover el incidente de reparación integral (num. 7)."),
     ("Art. 297 (mod. Ley 1142 de 2007, art. 19)", "Para la captura se requiere orden escrita y motivada del juez de control de garantías, con las formalidades legales; capturada la persona, se la pone a disposición del juez dentro de las 36 horas siguientes."),
     ("Art. 300 (mod. Ley 1142 de 2007, art. 21)", "El Fiscal General o su delegado pueden proferir excepcionalmente orden de captura escrita y motivada, cuando proceda la detención preventiva y no se encuentre un juez que pueda ordenarla, si concurre riesgo de fuga, probabilidad fundada de alterar las pruebas o peligro para la comunidad o la víctima. La vigencia de la orden depende de la posibilidad de acceso al juez; el capturado se pone a su disposición a más tardar dentro de las 36 horas para el control de legalidad de la orden y de la aprehensión."),
     ("Art. 301, num. 4 (mod. Ley 1453 de 2011, art. 57)", "Hay flagrancia cuando la persona es sorprendida o individualizada en la comisión de un delito en un sitio abierto al público a través de la grabación de un dispositivo de video y es aprehendida inmediatamente después."),
     ("Art. 302", "Cualquier persona puede capturar a quien sea sorprendido en flagrancia y debe entregarlo de inmediato a la autoridad; el capturado se conduce ante la Fiscalía y se pone a disposición del juez de control de garantías dentro de las 36 horas."),
     ("Art. 306 (mod. Ley 1453 de 2011, art. 59)", "El fiscal solicita al juez de control de garantías la medida de aseguramiento indicando la persona, el delito, los elementos de conocimiento y la urgencia; la presencia del defensor es requisito de validez de la audiencia. La víctima o su apoderado pueden solicitar la imposición de la medida cuando el fiscal no la pida."),
     ("Art. 307, parágrafos 1 y 2 (mod. Leyes 1760 de 2015 y 1786 de 2016)", "Salvo lo previsto en los parágrafos del art. 317, el término de las medidas privativas de la libertad no puede exceder de un año; puede prorrogarse, a solicitud del fiscal o del apoderado de la víctima, hasta por el mismo término cuando el proceso se surta ante la justicia penal especializada, sean tres o más los acusados con detención vigente, se trate de actos de corrupción de la Ley 1474 de 2011 o de delitos del Título IV del Libro II del Código Penal. Vencido el término, el juez puede sustituir la medida por una no privativa. No se cuenta el tiempo de maniobras dilatorias imputables al interesado o a su defensor. Las medidas privativas solo pueden imponerse cuando quien las pide pruebe que las no privativas resultan insuficientes."),
     ("Art. 308 y parágrafo 1 (par. Ley 1760 de 2015)", "El juez decreta la medida cuando de los elementos recogidos pueda inferirse razonablemente que el imputado puede ser autor o partícipe y se cumple alguno de estos fines: evitar la obstrucción de la justicia, proteger a la sociedad o a la víctima, o asegurar la comparecencia o el cumplimiento de la sentencia. La calificación jurídica provisional no es, en sí misma, determinante para inferir esos riesgos; debe valorarse junto con otros requisitos."),
     ("Art. 310 (mod. Ley 1760 de 2015, art. 3)", "Para estimar si el imputado es un peligro para la comunidad, además de la gravedad y modalidad de la conducta y la pena imponible, el juez valora, entre otras circunstancias: la continuación de la actividad delictiva o la vinculación con organizaciones criminales; el número y naturaleza de los delitos imputados; estar disfrutando un mecanismo sustitutivo de la pena por delito doloso o preterintencional; la existencia de sentencias condenatorias vigentes por delito doloso o preterintencional; el uso de armas de fuego o armas blancas."),
     ("Art. 313 (mod. Ley 1453 de 2011, art. 60)", "La detención preventiva en establecimiento procede, satisfechos los requisitos del art. 308, en los delitos de competencia de los jueces penales especializados, en los delitos investigables de oficio cuyo mínimo de pena sea o exceda de cuatro años, en los delitos contra el patrimonio económico cuya cuantía exceda de 150 salarios mínimos y cuando la persona haya sido capturada por conducta constitutiva de delito o contravención en los tres años anteriores, salvo preclusión o absolución."),
     ("Art. 315 (mod. Ley 1142 de 2007, art. 28)", "Cuando se proceda por delitos cuya pena principal no sea privativa de la libertad, por delitos querellables, o cuando el mínimo de la pena señalada en la ley sea inferior a cuatro años, satisfechos los requisitos del art. 308, solo pueden imponerse medidas no privativas del literal B del art. 307, razonables y proporcionadas."),
     ("Art. 317, nums. 4 a 6 y parágrafos (mod. Ley 1786 de 2016)", "Procede la libertad cuando transcurridos 60 días desde la imputación no se presentó la acusación o se solicitó la preclusión; cuando transcurridos 120 días desde la presentación de la acusación no se inició el juicio; o cuando transcurridos 150 días desde el inicio del juicio no se celebró la lectura de fallo. Esos términos se incrementan por igual término en los casos especiales del art. 307, se restablecen si se imprueba un preacuerdo, aceptación o principio de oportunidad, y no cuentan los días de maniobras dilatorias del acusado o su defensor."),
     ("Art. 324, num. 1 (mod. Ley 1312 de 2009)", "Procede el principio de oportunidad en delitos con pena privativa de la libertad cuyo máximo no exceda de seis años, o con pena principal de multa, siempre que se haya reparado integralmente a la víctima conocida o individualizada; si esto no sucede, el funcionario fija la caución pertinente como garantía de la reparación, una vez oído el concepto del Ministerio Público."),
     ("Art. 324, nums. 4, 5 y 9", "Procede cuando el imputado, antes de iniciarse el juzgamiento, colabora eficazmente para evitar que el delito continúe o suministra información eficaz para desarticular bandas (num. 4); cuando se compromete a servir como testigo de cargo contra los demás procesados (num. 5); o en atentados contra la administración pública o la recta administración de justicia cuya afectación funcional sea poco significativa y ya haya tenido como respuesta el reproche institucional y la sanción disciplinaria (num. 9)."),
     ("Art. 324, parágrafos 1 a 3", "En tráfico de estupefacientes, terrorismo y su financiación solo proceden las causales cuarta o quinta y nunca para jefes, cabecillas, determinadores, organizadores, promotores o directores de organizaciones delictivas (par. 1). Si el máximo de la pena excede de seis años, la decisión la profiere el Fiscal General o quien él delegue de manera especial (par. 2). No procede en graves infracciones al DIH, lesa humanidad, crímenes de guerra o genocidio, ni cuando, tratándose de conductas dolosas, la víctima sea menor de dieciocho años (par. 3, condicionalmente exequible)."),
     ("Art. 327", "El juez de control de garantías hace el control de legalidad de la aplicación del principio de oportunidad dentro de los cinco días siguientes a la decisión de la Fiscalía; es obligatorio y automático, en audiencia especial en la que la víctima y el Ministerio Público pueden controvertir la prueba aducida por la Fiscalía. El principio de oportunidad y los preacuerdos no pueden comprometer la presunción de inocencia y solo proceden si hay un mínimo de prueba que permita inferir la autoría o participación y la tipicidad."),
     ("Arts. 349 y 350", "Si el sujeto obtuvo incremento patrimonial del delito, no puede celebrar preacuerdo hasta reintegrar por lo menos el 50 % de su valor y asegurar el recaudo del remanente (349). Desde la imputación y hasta antes de presentarse el escrito de acusación, fiscal e imputado pueden preacordar que este se declare culpable del delito imputado o de uno relacionado de pena menor, a cambio de que el fiscal elimine una agravante o un cargo o tipifique la conducta de forma específica para disminuir la pena (350)."),
     ("Arts. 351, 352 y 353", "La aceptación de cargos en la imputación comporta una rebaja de hasta la mitad de la pena imponible; los preacuerdos obligan al juez salvo que desconozcan garantías fundamentales, y la víctima puede aceptar reparaciones o acudir a las vías judiciales (351). Presentada la acusación y hasta que el acusado sea interrogado al inicio del juicio oral, la pena imponible se reduce en una tercera parte (352). La aceptación puede ser total o parcial (353)."),
     ("Art. 359", "Las partes y el Ministerio Público pueden solicitar al juez la exclusión, rechazo o inadmisibilidad de los medios de prueba que resulten inadmisibles, impertinentes, inútiles, repetitivos o encaminados a probar hechos notorios (la C-209 de 2007 extendió la facultad a la víctima)."),
     ("Art. 381", "Para condenar se requiere el conocimiento más allá de toda duda acerca del delito y de la responsabilidad penal del acusado, fundado en las pruebas debatidas en el juicio. La sentencia condenatoria no puede fundamentarse exclusivamente en pruebas de referencia."),
     ("Art. 455", "Para la nulidad derivada de la prueba ilícita se consideran el vínculo atenuado, la fuente independiente, el descubrimiento inevitable y los demás que establezca la ley."),
     ("Art. 459", "En la ejecución de la pena el Ministerio Público puede intervenir e interponer los recursos que sean necesarios.")], v=True),
 LB("L1098", "Ley 1098 de 2006 (Código de la Infancia y la Adolescencia)", "Procedimientos especiales cuando los niños son víctimas", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1098_2006_pr004.htm",
    [("Art. 199, inciso 1 y nums. 3 y 7", "Cuando se trate de homicidio o lesiones personales dolosas, delitos contra la libertad, integridad y formación sexuales o secuestro, cometidos contra niños, niñas y adolescentes: no procede la extinción de la acción penal por principio de oportunidad (num. 3) y no proceden las rebajas de pena con base en los preacuerdos y negociaciones de los arts. 348 a 351 de la Ley 906 (num. 7).")], v=True),
 LB("L599", "Ley 599 de 2000 (Código Penal), con las reformas de la Ley 1709 de 2014", "Subrogados y exclusión de beneficios", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_0599_2000_pr002.htm",
    [("Art. 38B (adicionado por la Ley 1709, art. 23)", "La prisión domiciliaria como sustitutiva procede cuando la sentencia se imponga por delito cuya pena mínima prevista en la ley sea de ocho años o menos, no se trate de un delito del inciso 2 del art. 68A, se demuestre arraigo familiar y social y se garantice el cumplimiento de las obligaciones."),
     ("Art. 63 (mod. Ley 1709, art. 29)", "La suspensión condicional de la ejecución de la pena procede si la pena impuesta es de prisión que no exceda de cuatro años; si el condenado carece de antecedentes y no se trata de un delito del inciso 2 del art. 68A, se concede con base solamente en ese requisito objetivo."),
     ("Art. 64 (mod. Ley 1709, art. 30)", "El juez, previa valoración de la conducta punible, concede la libertad condicional cuando el condenado ha cumplido las tres quintas partes de la pena, su adecuado desempeño y comportamiento en el tratamiento penitenciario permite suponer que no es necesario continuar la ejecución, y demuestra arraigo familiar y social; la concesión queda supeditada a la reparación a la víctima o al aseguramiento del pago, salvo insolvencia demostrada."),
     ("Art. 68A (mod. Ley 1709, art. 32)", "Excluye la suspensión condicional, la prisión domiciliaria sustitutiva y otros beneficios a quien haya sido condenado por delito doloso dentro de los cinco años anteriores; tampoco se conceden a los condenados por los delitos de su inciso 2, entre ellos los delitos dolosos contra la Administración Pública. Parágrafo 1: lo dispuesto en el artículo no se aplica a la libertad condicional del art. 64 ni al art. 38G.")], v=True),
 LB("JPEN", "Jurisprudencia constitucional sobre la víctima, el Ministerio Público y los preacuerdos", "C-209 de 2007, C-516 de 2007, C-144 de 2010 y SU-479 de 2019", "Corte Constitucional · Relatoría; Fiscalía General · Directiva 0013 de 2023",
    "https://www.corteconstitucional.gov.co/relatoria/2007/C-209-07.htm",
    [("C-209 de 2007 (M. P. Manuel José Cepeda, 21 mar. 2007)", "Condicionó varias normas de la Ley 906 para que la víctima pueda solicitar medidas de aseguramiento y de protección, pedir pruebas y la exclusión de medios de prueba en la audiencia preparatoria y controvertir la aplicación del principio de oportunidad."),
     ("C-516 de 2007 (M. P. Jaime Córdoba Triviño, 11 jul. 2007)", "La víctima también puede intervenir en la celebración de acuerdos y preacuerdos: debe ser oída e informada, aunque no tiene poder de veto, y puede impugnar la decisión que los aprueba (parte resolutiva citada en la Directiva 0013 de 2023 de la Fiscalía)."),
     ("C-144 de 2010 (M. P. Juan Carlos Henao, 3 mar. 2010)", "La solicitud probatoria excepcional del Ministerio Público prevista en el art. 357 debe estar motivada."),
     ("SU-479 de 2019 (M. P. Gloria Stella Ortiz, 15 oct. 2019)", "El juez de conocimiento ejerce un control material del preacuerdo y debe velar por las garantías del imputado y los derechos de la víctima, que debe ser informada.")],
    nota='La parte resolutiva de la C-516 de 2007 se leyó en la cita textual de la Directiva 0013 de 2023 de la Fiscalía; de la SU-479 de 2019 solo se usa lo dicho arriba.', v=True),
]

PACK = MOD('M45', '45', 'Penal y procesal penal: el Ministerio Público en el sistema acusatorio',
  'Captura y control de legalidad, medidas de aseguramiento, principio de oportunidad, preacuerdos y aceptación de cargos, exclusión probatoria, estándar para condenar y ejecución de la pena desde la silla del procurador judicial penal',
  '#ECE2DA', 'oficial', [2, 12, 11],
  'Conocimiento esencial específico: intervención del Ministerio Público en el proceso penal acusatorio · Funciones 2, 12 y 11', 4,
  [L('M45l1', 'La silla del Ministerio Público en el proceso acusatorio', '''
En el sistema de la Ley 906 de 2004 hay dos partes (Fiscalía y defensa) y unos intervinientes: la **víctima** y el **Ministerio Público**. El procurador judicial penal no acusa ni defiende: interviene **cuando sea necesario**, en defensa del orden jurídico, del patrimonio público o de los derechos y garantías fundamentales (art. 109).

**Sus dos sombreros (art. 111).**

| Como garante de los derechos humanos y fundamentales (num. 1) | Como representante de la sociedad (num. 2) |
|---|---|
| Vigila las actuaciones de policía judicial que puedan afectar garantías | Solicita condena o absolución |
| Participa en las diligencias que afecten derechos fundamentales | Interviene en el control de la preclusión |
| Vigila que la privación de la libertad se ajuste a la Constitución y la ley | Procura la indemnización de perjuicios |
| Procura el respeto del debido proceso | Vela por los derechos de víctimas, testigos y jurados |
| Participa en las audiencias cuando lo estime necesario | Participa en las diligencias sobre disponibilidad de la acción penal (principio de oportunidad) |

**La víctima no es parte, pero tiene derechos.** El art. 11 le reconoce trato digno, protección, reparación integral, ser oída e informada. La Corte amplió su intervención: puede pedir **medidas de aseguramiento**, solicitar pruebas y la **exclusión** de medios de prueba en la preparatoria, y controvertir el **principio de oportunidad** (C-209 de 2007); puede **intervenir en los preacuerdos**, ser oída e informada, sin poder de veto (C-516 de 2007). No necesita abogado antes de la preparatoria; desde ella sí, y si no tiene medios, la **Fiscalía le designa uno de oficio** (art. 137, nums. 3 y 5).

**La regla de oro del agente.** Su concepto no es el eco del fiscal ni del defensor: es la lectura del expediente frente a la norma. Puede pedir la ilegalidad de una captura que el defensor no cuestionó, oponerse a un preacuerdo que todos firmaron o pedir la absolución de quien la Fiscalía acusa.

> Para recordarlo: **garante en la captura y en la prueba; representante de la sociedad en la condena, la reparación y la negociación.**
''', rec='Art. 109: interviene cuando sea necesario. Art. 111: garante de derechos (captura, policía judicial, debido proceso) y representante de la sociedad (condena o absolución, víctimas, principio de oportunidad).', trampa='Creer que el Ministerio Público solo puede respaldar lo que pidió la defensa o la Fiscalía, o que la víctima, por no ser parte, no puede pedir medidas ni intervenir en los preacuerdos.', fuentes=['L906', 'JPEN']),
   L('M45l2', 'Captura, control de legalidad y medidas de aseguramiento', '''
**Las tres puertas de la captura.**

| Clase | Regla | Lo que verifica el agente |
|---|---|---|
| Con orden judicial (art. 297) | Orden escrita y motivada del juez de control de garantías | Que exista, que esté vigente y que se cumplió |
| En flagrancia (arts. 301 y 302) | Sorprendido en el acto, perseguido inmediatamente o individualizado por video y **aprehendido inmediatamente después** | La inmediatez: días después ya no hay flagrancia |
| Excepcional de la Fiscalía (art. 300) | Solo si procede la detención y **no se encuentra un juez que pueda ordenarla**, con riesgo de fuga, de alteración de pruebas o peligro | Que realmente no había juez disponible |

En todos los casos el capturado debe quedar a disposición del juez **dentro de las 36 horas** (art. 2). Son horas corridas: el fin de semana cuenta.

**La medida de aseguramiento (arts. 306 a 310).** La pide el fiscal y, si este no lo hace, **la víctima** (art. 306). Requisitos: inferencia razonable de autoría o participación y uno de los fines del art. 308 (obstrucción, peligro para la sociedad o la víctima, no comparecencia). Dos frenos de la Ley 1760 de 2015: la **calificación jurídica** provisional **no es por sí sola** determinante del riesgo (art. 308, par. 1), y la medida privativa solo procede si quien la pide **prueba que las no privativas son insuficientes** (art. 307, par. 2).

**Peligro para la comunidad (art. 310).** Además de la gravedad y la modalidad, pesan la continuación delictiva, el número de delitos, **estar disfrutando un sustitutivo** por delito doloso, las **condenas vigentes** y el **uso de armas de fuego o blancas**.

**¿Cárcel, casa o medida no privativa?** La detención procede en los casos del art. 313 (especializados; investigables de oficio con **mínimo de cuatro años o más**; patrimonio por más de 150 SMLMV; captura en los tres años anteriores). Si el delito es querellable, no tiene pena privativa o su **mínimo es inferior a cuatro años**, solo proceden medidas del **literal B** (art. 315).

**Límite temporal (art. 307, par. 1).** La medida privativa no puede exceder de **un año**; solo se prorroga por igual término en justicia especializada, con tres o más acusados detenidos, en corrupción (Ley 1474) o en delitos sexuales (Título IV). No cuenta el tiempo de maniobras dilatorias de la defensa.

> Para recordarlo: **36 horas corridas; flagrancia es inmediatez; medida = inferencia + fin + necesidad; la gravedad sola no basta.**
''', rec='Captura: orden judicial, flagrancia o excepcional de la Fiscalía; 36 horas corridas. Medida: art. 308 más necesidad (art. 307, par. 2); la víctima puede pedirla; un año máximo con prórroga solo en casos especiales.', trampa='Pensar que las 36 horas no corren en fin de semana, o que la gravedad del delito imputado basta por sí sola para la detención.', fuentes=['L906']),
   L('M45l3', 'Principio de oportunidad: causales, límites y control', '''
La Fiscalía puede **suspender, interrumpir o renunciar** a la persecución penal por las causales taxativas del art. 324, con control obligatorio y automático del juez de control de garantías **dentro de los cinco días** siguientes (art. 327). El Ministerio Público participa en esas diligencias (art. 111, num. 2) y, con la víctima, puede **controvertir la prueba** de la Fiscalía en la audiencia (art. 327).

**Causales que más se ven en el despacho.**

| Causal | Condición clave |
|---|---|
| Num. 1 | Pena máxima de **hasta seis años** o multa, con **reparación integral** a la víctima conocida; si no hubo reparación, **caución** fijada oído el concepto del Ministerio Público |
| Num. 4 | Colaboración eficaz para evitar que el delito continúe o para **desarticular bandas** |
| Num. 5 | Compromiso de servir como **testigo de cargo** |
| Num. 9 | Atentado contra la administración pública con afectación funcional **poco significativa**, ya respondida con reproche institucional y **sanción disciplinaria** |

**Cuatro frenos que el agente debe revisar siempre.**
1. **¿Quién decide?** Si el máximo de la pena excede de seis años, lo hace el **Fiscal General o su delegado especial** (par. 2).
2. **¿Qué delito?** En tráfico de estupefacientes y terrorismo solo causales 4 o 5 y **nunca para jefes o cabecillas** (par. 1).
3. **¿Qué víctima?** No procede en DIH, lesa humanidad, guerra o genocidio, ni en **conductas dolosas contra menores de 18 años** (par. 3; Ley 1098, art. 199, num. 3).
4. **¿Qué prueba?** Debe existir un **mínimo de prueba** de autoría o participación y de tipicidad (art. 327).

El juez también vela por los **intereses de la víctima** (art. 328) y la Fiscalía debe consultarla para el plan de reparación (art. 325).

> Para recordarlo: **causal + competencia + delito + víctima + mínimo probatorio; si falta uno, el agente se opone.**
''', rec='Art. 324: causales taxativas. Par. 1: estupefacientes solo 4 y 5, nunca cabecillas. Par. 2: máximo superior a seis años, Fiscal General o delegado especial. Par. 3: no con víctimas menores de 18 en conductas dolosas. Art. 327: control en cinco días y mínimo de prueba.', trampa='Avalar el principio de oportunidad porque la víctima fue reparada, sin mirar que era menor de edad, o aceptar que lo decida un fiscal seccional cuando la pena máxima supera seis años.', fuentes=['L906', 'L1098', 'JPEN']),
   L('M45l4', 'Preacuerdos y aceptación de cargos: cuánto se rebaja y cuándo no', '''
**Los momentos y sus rebajas.**

| Momento | Regla | Rebaja |
|---|---|---|
| Imputación (art. 351) | Aceptación de cargos | **Hasta la mitad** de la pena imponible |
| Desde la imputación y antes del escrito de acusación (art. 350) | Preacuerdo: eliminar una agravante o un cargo, o tipificar en forma específica | Según lo pactado, con los límites legales |
| Desde la acusación hasta el interrogatorio al inicio del juicio (art. 352) | Preacuerdo | **Una tercera parte** |

La aceptación puede ser **parcial** (art. 353): la rebaja recae sobre el cargo aceptado y el resto sigue su curso.

**Las tres barreras legales que el agente revisa.**
- **Reintegro (art. 349).** Si hubo **incremento patrimonial**, no hay preacuerdo hasta que se reintegre **al menos el 50 %** y se **asegure el recaudo del remanente**. Es una regla de procedencia: sin ella el preacuerdo no puede aprobarse.
- **Niños víctimas (Ley 1098, art. 199, num. 7).** En homicidio o lesiones dolosas, delitos sexuales o secuestro contra niños, niñas y adolescentes, **no proceden rebajas** por preacuerdos de los arts. 348 a 351.
- **Mínimo de prueba (art. 327, último inciso).** El preacuerdo no puede comprometer la presunción de inocencia.

**La víctima en la negociación.** Debe ser **informada y oída**; no tiene veto, pero puede impugnar la aprobación (C-516 de 2007). El juez de conocimiento ejerce un **control material** del preacuerdo y vela por las garantías del imputado y los derechos de la víctima (SU-479 de 2019). Los preacuerdos obligan al juez salvo que desconozcan garantías fundamentales (art. 351).

**Paso a paso del agente en la audiencia de verificación.**
1. Momento procesal → rebaja máxima permitida.
2. ¿Hubo incremento patrimonial? → 50 % reintegrado y remanente asegurado.
3. ¿Víctima menor en delito del art. 199? → sin rebajas.
4. ¿La víctima fue informada y oída?
5. ¿Hay mínimo de prueba y proporcionalidad entre la pena pactada y los hechos?

> Para recordarlo: **mitad en la imputación, tercio después de la acusación; sin el 50 % no hay trato; con niños víctimas, no hay rebaja.**
''', rec='Imputación: hasta la mitad (351). Después de la acusación: una tercera parte (352). Art. 349: 50 % reintegrado y remanente asegurado. Ley 1098, art. 199, num. 7: sin rebajas con niños víctimas. Víctima informada y oída (C-516/07).', trampa='Aceptar una rebaja de la mitad en un preacuerdo celebrado después de la acusación, o tener por cumplido el art. 349 con una promesa de pagar después de la sentencia.', fuentes=['L906', 'L1098', 'JPEN']),
   L('M45l5', 'Prueba ilícita, estándar de condena y ejecución de la pena', '''
**Exclusión.** Toda prueba obtenida con violación de garantías fundamentales es **nula de pleno derecho** y se excluye, junto con la que sea su consecuencia (art. 23). La derivada se salva por **vínculo atenuado, fuente independiente o descubrimiento inevitable** (art. 455). En la audiencia preparatoria pueden pedir la exclusión **las partes y el Ministerio Público** (art. 359) y también **la víctima** (C-209 de 2007). El agente no espera a que la defensa reclame: si advierte el vicio, lo plantea.

**Estándar para condenar (art. 381).** Conocimiento **más allá de toda duda** sobre el delito y la responsabilidad, con las pruebas debatidas en el juicio. La condena **no puede fundarse exclusivamente** en prueba de referencia: si hay prueba directa que la acompaña, la referencia puede sumarse.

**Ejecución de la pena.** El Ministerio Público puede **intervenir e interponer recursos** ante el juez de ejecución (art. 459).

| Beneficio | Requisitos (Código Penal, Ley 1709 de 2014) | ¿Lo excluye el art. 68A? |
|---|---|---|
| Suspensión condicional (art. 63) | Pena impuesta de **hasta cuatro años**; sin antecedentes y fuera del inciso 2 del 68A, basta el requisito objetivo | **Sí**, entre otros, para delitos dolosos contra la Administración Pública |
| Prisión domiciliaria (art. 38B) | Pena mínima legal de **ocho años o menos**, arraigo y caución | **Sí**, para los delitos del inciso 2 del 68A |
| Libertad condicional (art. 64) | Valoración de la conducta, **3/5 partes** cumplidas, buen desempeño, arraigo y reparación o su aseguramiento | **No**: el parágrafo 1 del 68A la deja por fuera |

> Para recordarlo: **prueba sucia fuera, también la derivada salvo las tres excepciones; para condenar, certeza sin apoyarse solo en referencias; en ejecución, el 68A no toca la libertad condicional.**
''', rec='Art. 23 y 455: exclusión y sus excepciones. Art. 359 y C-209/07: piden exclusión partes, Ministerio Público y víctima. Art. 381: más allá de toda duda, no solo referencia. CP 63, 64 y 68A: el 68A excluye la suspensión pero no la libertad condicional.', trampa='Creer que solo la defensa puede pedir la exclusión, o negar la libertad condicional a un condenado por peculado invocando el art. 68A.', fuentes=['L906', 'L599', 'JPEN'], v=True)],
  T('Ministerio Público en el acusatorio: dónde se sienta y qué pide',
    T('!Captura', 'Orden judicial (art. 297)', 'Flagrancia: inmediatez (arts. 301-302)', 'Excepcional sin juez (art. 300)', '36 horas corridas (art. 2)'),
    T('!Medidas de aseguramiento', 'Inferencia + fin (art. 308)', 'Necesidad (art. 307, par. 2)', 'La víctima puede pedirla (art. 306)', 'Un año y prórrogas (art. 307, par. 1)'),
    T('!Principio de oportunidad', 'Causales (art. 324)', 'Fiscal General si pena > 6 años', 'Sin menores víctimas dolosas', 'Control en 5 días y mínimo de prueba (art. 327)'),
    T('!Preacuerdos', 'Mitad en imputación; tercio tras acusación', 'Reintegro del 50 % (art. 349)', 'Niños víctimas: sin rebaja (Ley 1098)', 'Víctima oída (C-516/07)'),
    T('!Prueba y ejecución', 'Exclusión (arts. 23, 359, 455)', 'Más allá de toda duda (art. 381)', 'Subrogados y art. 68A')),
  [
   MQ('M45q01', 'Audiencia preliminar en Neiva. La Policía capturó en flagrancia a Jhon Freddy Castaño el viernes 6 de noviembre de 2026 a las 10:00 p. m., cuando huía con un celular que acababa de arrebatar a una transeúnte. Por falta de transporte y porque, según el informe, «el fin de semana no hay turno ágil», lo pusieron a disposición del juez de control de garantías el domingo 8 de noviembre a las 2:00 p. m. El fiscal pide legalizar la captura y el defensor no hace ninguna objeción.',
    'Con base en los arts. 2 y 302 de la Ley 906 de 2004 y en el deber del art. 111, num. 1, de vigilar la privación de la libertad, el procurador judicial debe pedir que',
    ('se declare ilegal la captura, porque el capturado llegó ante el juez cuarenta horas después, por encima de las 36 que fija la ley', 'Correcto. Entre las 10:00 p. m. del viernes y las 2:00 p. m. del domingo hay 40 horas; el término de 36 horas es corrido.'),
    [('se legalice la captura, porque el término de 36 horas se cuenta en horas hábiles y durante el fin de semana no corre para la Policía', 'Las 36 horas son corridas; ni la ley ni la Constitución las suspenden en fines de semana o festivos.'),
     ('se legalice, porque en la flagrancia no rige un término máximo y al juez solo le corresponde verificar la situación de flagrancia', 'La flagrancia autoriza capturar sin orden, pero no exime del término de 36 horas (arts. 2 y 302).'),
     ('se legalice, porque el defensor no la objetó y el Ministerio Público no puede pedir en audiencia lo que la defensa no reclamó', 'El agente actúa como garante por iniciativa propia (art. 111, num. 1); no depende de lo que pida la defensa.')],
    'Ley 906 de 2004, arts. 2, 111, num. 1, y 302', lib='L906', d=3, b=5, f='cuando', r='36 horas corridas: el fin de semana cuenta.'),

   MQ('M45q02', 'Variante del caso de Neiva. El arrebato del celular quedó grabado por la cámara de un almacén. Con el video, la Policía identificó a Jhon Freddy dos días después y lo capturó en su casa el domingo a las 9:00 a. m., sin orden judicial, invocando la «flagrancia por video». A las 4:00 p. m. del mismo domingo estaba ante el juez de control de garantías, que pregunta al Ministerio Público su posición sobre la legalidad de la aprehensión.',
    'Según los arts. 297 y 301, num. 4, de la Ley 906 de 2004, el procurador judicial debe conceptuar que la captura',
    ('es ilegal, porque la flagrancia por video exige aprehender inmediatamente después y, pasados dos días, se requería orden judicial', 'Correcto. El num. 4 del art. 301 exige que la aprehensión sea inmediata; sin inmediatez, la captura necesita orden escrita del juez (art. 297).'),
    [('es legal, porque el video individualizó al autor en un sitio abierto al público y la ley no fija un plazo para la aprehensión posterior', 'La ley sí fija la condición: «aprehendida inmediatamente después». Dos días rompen la inmediatez.'),
     ('es legal, porque el capturado fue puesto ante el juez antes de las 36 horas y ese es el único control que se hace en esta audiencia', 'Cumplir el término no sanea una aprehensión sin orden y sin flagrancia.'),
     ('es ilegal solo si la defensa demuestra que el video fue editado, porque la grabación hace presumir la flagrancia del capturado', 'No existe esa presunción; el problema no es la autenticidad del video, sino la falta de inmediatez.')],
    'Ley 906 de 2004, arts. 297 y 301, num. 4 (mod. Ley 1453 de 2011)', lib='L906', d=3, b=5, f='contrastado', r='Flagrancia por video: solo con aprehensión inmediata.'),

   MQ('M45q03', 'En Pasto, un fiscal seccional que investiga una estafa expidió orden de captura excepcional contra Wilmer Bastidas un martes a las 10:00 a. m., porque supo que tenía tiquete para salir del país esa noche. Ese día dos jueces de control de garantías estaban de turno en el mismo edificio y atendían audiencias. La orden se cumplió a las 3:00 p. m. y al día siguiente se hace la audiencia de control de legalidad de la orden y de la aprehensión.',
    'Conforme al art. 300 de la Ley 906 de 2004 (mod. Ley 1142 de 2007), la posición más ajustada del procurador judicial es pedir que',
    ('se declare ilegal la orden, porque la captura por orden de la Fiscalía solo procede cuando no se encuentra un juez que pueda ordenarla', 'Correcto. La facultad es excepcional y su vigencia depende de la imposibilidad de acceder al juez; aquí había dos jueces disponibles.'),
    [('se legalice, porque el riesgo de fuga estaba probado con el tiquete aéreo y esa es la única condición que exige la norma para la Fiscalía', 'El riesgo de fuga es una de las causales, pero además se requiere que no se encuentre juez que pueda ordenar la captura.'),
     ('se legalice, porque la Fiscalía tiene facultad ordinaria de captura en todos los delitos con detención preventiva, aun con juez de turno', 'La regla general es la orden del juez (art. 297); la de la Fiscalía es excepcional.'),
     ('se legalice, siempre que el capturado haya sido puesto a disposición del juez dentro de las 36 horas siguientes a la aprehensión', 'El término se cumplió, pero no sanea una orden expedida sin el presupuesto de excepcionalidad.')],
    'Ley 906 de 2004, arts. 297 y 300', lib='L906', d=3, b=4, f='quien', r='Captura por la Fiscalía: solo si no hay juez que pueda ordenarla.'),

   MQ('M45q04', 'En Ibagué, Diana Rojas denunció a su expareja por violencia y amenazas reiteradas. En la audiencia de imputación el fiscal no solicitó medida de aseguramiento porque «prefiere esperar». La apoderada de la víctima, con elementos que muestran nuevas amenazas por mensajes de voz, pide al juez una medida no privativa de prohibición de acercamiento. El defensor se opone: «la víctima no es parte y la medida solo la puede pedir el fiscal».',
    'De acuerdo con el art. 306 de la Ley 906 de 2004 (mod. Ley 1453 de 2011) y la C-209 de 2007, el procurador judicial debe sostener que',
    ('la víctima puede pedir la medida cuando el fiscal no lo hace, y el juez debe resolver la solicitud con los requisitos del art. 308', 'Correcto. El art. 306 habilita a la víctima o a su apoderado, y así lo había reconocido la C-209 de 2007.'),
    [('la solicitud es improcedente, porque solo las partes del proceso acusatorio pueden pedir medidas de aseguramiento ante el juez', 'La ley y la jurisprudencia habilitan expresamente a la víctima.'),
     ('la solicitud solo procede si la formula el propio Ministerio Público, que es quien representa a la víctima en las audiencias penales', 'El Ministerio Público no representa a la víctima; ella actúa por sí o por su apoderado.'),
     ('la apoderada puede pedirla, pero el juez debe aplazar la decisión hasta que el fiscal manifieste si comparte o no la solicitud presentada', 'La petición de la víctima no está subordinada a la anuencia del fiscal.')],
    'Ley 906 de 2004, art. 306; C-209 de 2007', lib='L906', d=2, b=4, f='quien', r='Si el fiscal no pide medida, la víctima puede pedirla.'),

   MQ('M45q05', 'En Tunja, a Rodrigo Pérez, de 41 años, se le imputa homicidio agravado por una riña ocurrida hace cuatro meses. Se presentó voluntariamente ante la Fiscalía, tiene trabajo estable, vive con su familia en el mismo barrio desde hace veinte años, no registra antecedentes ni anotaciones y ha asistido a todas las citaciones. El fiscal pide detención en establecimiento carcelario con un solo argumento: «la gravedad del delito imputado demuestra el peligro para la comunidad».',
    'Con base en los arts. 307, parágrafo 2, y 308, parágrafo 1, de la Ley 906 de 2004 (Ley 1760 de 2015), la intervención más ajustada del procurador judicial es',
    ('oponerse a la detención así planteada, porque la sola calificación jurídica no prueba el riesgo ni se mostró que otras medidas fueran insuficientes', 'Correcto. La calificación provisional no es en sí misma determinante, y quien pide la medida privativa debe probar que las no privativas no bastan.'),
    [('apoyar la detención, porque en un homicidio agravado el peligro para la comunidad se presume y la defensa debe desvirtuarlo', 'La ley no presume el peligro; impide que la calificación jurídica sea por sí sola determinante.'),
     ('apoyar la detención, porque el juez solo debe constatar la inferencia razonable de autoría y la medida privativa es la regla en delitos graves', 'Además de la inferencia de autoría se requiere uno de los fines del art. 308 y la necesidad del art. 307, par. 2.'),
     ('abstenerse de opinar, porque la medida de aseguramiento es un asunto entre Fiscalía y defensa en el que el Ministerio Público no interviene', 'El agente vigila que la privación de la libertad se ajuste a la ley (art. 111, num. 1).')],
    'Ley 906 de 2004, arts. 307, par. 2, y 308, par. 1; art. 111, num. 1', lib='L906', d=3, b=5, f='mejor', r='La gravedad del delito sola no justifica la detención.'),

   MQ('M45q06', 'Variante del caso de Tunja. Ahora Rodrigo Pérez fue capturado en flagrancia después de herir con un cuchillo a un tendero para robarle la caja. En ese momento cumplía prisión domiciliaria, como sustitutiva, por una condena anterior por hurto calificado, y había salido sin permiso. El fiscal pide detención en establecimiento carcelario por peligro para la comunidad y aporta la sentencia anterior y las fotografías del arma incautada.',
    'Según los arts. 308 y 310 de la Ley 906 de 2004 (mod. Ley 1760 de 2015), el procurador judicial debe conceptuar que la solicitud',
    ('es procedente, porque usó un arma blanca y disfrutaba de un sustitutivo de la pena por delito doloso cuando cometió el nuevo hecho', 'Correcto. Son dos de las circunstancias del art. 310 que el juez valora para el peligro para la comunidad, además de la gravedad y la modalidad.'),
    [('es improcedente, porque la calificación jurídica nunca puede tenerse en cuenta y el juez solo debe valorar el arraigo familiar del imputado', 'La calificación no es por sí sola determinante, pero la gravedad y la modalidad sí se valoran junto con las demás circunstancias.'),
     ('es improcedente, porque la condena anterior ya fue sancionada y tenerla en cuenta violaría la prohibición de juzgar dos veces el mismo hecho', 'No se juzga de nuevo el hecho anterior: la ley manda valorarlo como circunstancia de peligro.'),
     ('es procedente solo si la víctima lo pide expresamente, porque el peligro para la comunidad se demuestra con la declaración del afectado', 'La solicitud la hizo el fiscal y el peligro se infiere de los elementos aportados, no de la petición de la víctima.')],
    'Ley 906 de 2004, arts. 308 y 310, nums. 3 y 5', lib='L906', d=3, b=4, f='contrastado', r='Arma blanca y sustitutivo vigente: circunstancias de peligro para la comunidad.'),

   MQ('M45q07', 'En Villavicencio, a Édgar Moreno, único procesado por un hurto calificado, se le impuso detención en establecimiento carcelario el 3 de marzo de 2025. El proceso se tramita ante un juez penal del circuito ordinario y el expediente no registra aplazamientos atribuibles a la defensa. El lunes 16 de marzo de 2026 el fiscal pide prorrogar la detención por un año más, porque «el juicio es complejo y hay muchos testigos». El juez pide concepto al Ministerio Público.',
    'Conforme al art. 307, parágrafo 1, de la Ley 906 de 2004 (mod. Ley 1786 de 2016), el procurador judicial debe sostener que',
    ('no procede la prórroga, porque no es uno de los casos especiales que fija la ley y el año de la medida venció el 3 de marzo de 2026', 'Correcto. La prórroga solo cabe en justicia especializada, con tres o más acusados detenidos, en corrupción o en delitos del Título IV; aquí no hay ninguno.'),
    [('procede la prórroga, porque la complejidad del juicio y el número de testigos son razones suficientes para extender el término inicial', 'La ley no admite la complejidad como causal de prórroga; enumera casos cerrados.'),
     ('procede la prórroga, porque el término de un año solo se cuenta desde la presentación del escrito de acusación y no desde la imposición', 'El término se cuenta para la medida privativa impuesta; no se reinicia con la acusación.'),
     ('no procede, pero la detención puede mantenerse sin límite hasta la sentencia, porque el plazo de un año es solo una recomendación al juez', 'El año es un límite legal; vencido, el juez puede sustituir la medida por una no privativa.')],
    'Ley 906 de 2004, art. 307, par. 1 (mod. Ley 1786 de 2016)', lib='L906', d=3, b=5, f='cuando', r='Un año de detención; prórroga solo en los casos especiales de la ley.'),

   MQ('M45q08', 'En Armenia se imputa a Liliana Giraldo un delito investigable de oficio cuya pena mínima es de 32 meses de prisión, por un perjuicio patrimonial de dos millones de pesos. No tiene capturas en los últimos tres años ni antecedentes. El fiscal acredita que ella intentó convencer a un testigo de cambiar su versión y pide detención preventiva en su residencia, «que es menos gravosa que la cárcel y por eso siempre procede».',
    'Con base en los arts. 307, 308, 313 y 315 de la Ley 906 de 2004, el procurador judicial debe conceptuar que',
    ('solo caben medidas no privativas del literal B del art. 307, porque la pena mínima del delito imputado es inferior a cuatro años', 'Correcto. Aunque haya riesgo de obstrucción (art. 308), el art. 315 limita la respuesta a las medidas del literal B cuando el mínimo es inferior a cuatro años.'),
    [('procede la detención domiciliaria, porque es la medida privativa más leve y la ley permite imponerla en todos los delitos con riesgo probado', 'La detención en la residencia es una medida privativa (literal A); el art. 315 la excluye en este caso.'),
     ('procede la detención en establecimiento, porque el intento de influir en un testigo obliga al juez a imponer la medida más rigurosa', 'El riesgo de obstrucción justifica una medida, pero dentro del límite del art. 315.'),
     ('no procede ninguna medida, porque en los delitos con pena mínima inferior a cuatro años el juez no puede restringir derechos del imputado', 'El art. 315 sí permite medidas no privativas, razonables y proporcionadas.')],
    'Ley 906 de 2004, arts. 307, 313 y 315', lib='L906', d=3, b=4, f='quepasa', r='Mínimo inferior a cuatro años: solo medidas no privativas.'),

   MQ('M45q09', 'En Riohacha, el fiscal aplica el principio de oportunidad por la causal 1 a favor de Kevin Pushaina, imputado por un delito cuya pena máxima es de 72 meses. La víctima, un comerciante identificado, no ha recibido ninguna reparación porque el imputado dice no tener recursos. En la audiencia de control, el fiscal pide al juez que avale la renuncia a la persecución penal «sin más trámite», y el juez pregunta al Ministerio Público.',
    'De acuerdo con el art. 324, num. 1, de la Ley 906 de 2004 (mod. Ley 1312 de 2009), lo que debe pedir el procurador judicial es',
    ('que se fije una caución como garantía de la reparación, porque la víctima conocida e individualizada no ha sido reparada integralmente', 'Correcto. Si no hubo reparación integral, la norma ordena fijar la caución pertinente, una vez oído el concepto del Ministerio Público.'),
    [('que se avale sin condiciones, porque la causal 1 solo exige que la pena máxima del delito no supere seis años de prisión para el imputado', 'La causal exige además la reparación integral o, en su defecto, la caución.'),
     ('que se niegue en todo caso, porque la falta de recursos del imputado impide aplicar el principio de oportunidad por la causal primera', 'La ley prevé la caución precisamente para cuando no se ha reparado; no impone la negativa automática.'),
     ('que se suspenda la audiencia hasta que la víctima presente demanda civil, porque la reparación se discute solo ante la jurisdicción ordinaria', 'La reparación o su garantía es condición de la causal y se resuelve en este trámite.')],
    'Ley 906 de 2004, arts. 324, num. 1, y 327', lib='L906', d=3, b=4, f='quesigue', r='Causal 1 sin reparación: caución, oído el Ministerio Público.'),

   MQ('M45q10', 'En Pereira, un estudiante de 19 años golpeó en la salida del colegio a un compañero de 15, que sufrió una incapacidad de doce días. Se le imputaron lesiones personales dolosas con pena máxima inferior a seis años. Los padres del menor recibieron una indemnización completa y firmaron paz y salvo. El fiscal aplica el principio de oportunidad por la causal 1 y, en la audiencia de control, la familia dice estar de acuerdo.',
    'Según el art. 324, parágrafo 3, de la Ley 906 de 2004 y el art. 199 de la Ley 1098 de 2006, el procurador judicial debe',
    ('oponerse, porque no procede el principio de oportunidad en conductas dolosas contra menores de 18 años, aunque se haya reparado el daño', 'Correcto. La prohibición del par. 3 y la del art. 199, num. 3, no se levantan con la reparación ni con el acuerdo de la familia.'),
    [('respaldarlo, porque la causal 1 está completa: la pena máxima no excede de seis años y la víctima fue reparada de manera integral', 'La causal estaría completa, pero el parágrafo 3 impide aplicarla cuando la víctima de una conducta dolosa es menor de edad.'),
     ('respaldarlo, porque la prohibición para menores víctimas solo rige en delitos sexuales y en homicidio, y no en las lesiones personales', 'El art. 199 incluye expresamente las lesiones personales dolosas, y el par. 3 cubre cualquier conducta dolosa.'),
     ('respaldarlo solo si el defensor de familia lo aprueba, porque la víctima menor de edad necesita representación para renunciar a la acción', 'No es un problema de representación: la ley prohíbe esa forma de terminación.')],
    'Ley 906 de 2004, art. 324, par. 3; Ley 1098 de 2006, art. 199, num. 3', lib='L906', d=3, b=5, f='quepasa', r='Víctima menor de 18 en conducta dolosa: no hay principio de oportunidad.'),

   MQ('M45q11', 'En Bucaramanga, un fiscal seccional aplicó el principio de oportunidad por la causal 4 a favor de Andrés Pinzón, imputado por un delito cuya pena máxima es de 14 años, porque entregó información eficaz que permitió desarticular una banda de hurto de vehículos. La decisión la firmó el mismo fiscal seccional; en el expediente no hay delegación especial del Fiscal General. En la audiencia de control, la defensa y la víctima no se oponen.',
    'Conforme al art. 324, num. 4 y parágrafo 2, de la Ley 906 de 2004, en la audiencia de control el procurador judicial debe señalar que',
    ('la decisión debía proferirla el Fiscal General o su delegado especial, porque la pena máxima del delito imputado supera los seis años', 'Correcto. La colaboración puede encajar en la causal 4, pero la competencia está reservada por el par. 2.'),
    [('el control es favorable, porque la causal 4 está acreditada y la ley permite a cualquier fiscal aplicarla mientras exista colaboración eficaz', 'La causal no basta: si la pena máxima excede de seis años, la decisión es del Fiscal General o de su delegado especial.'),
     ('el control es favorable, porque la falta de oposición de la víctima y de la defensa sanea cualquier irregularidad en la competencia del fiscal', 'La competencia no la sanea el silencio de los intervinientes.'),
     ('la causal 4 solo procede en delitos de narcotráfico y terrorismo, y por eso no puede aplicarse a un hurto de vehículos cometido en banda', 'Es al revés: en esos delitos solo proceden las causales 4 y 5, pero estas no se limitan a ellos.')],
    'Ley 906 de 2004, art. 324, num. 4 y par. 2', lib='L906', d=3, b=4, f='quien', r='Pena máxima superior a seis años: decide el Fiscal General o su delegado especial.'),

   MQ('M45q12', 'En Cali, la Fiscalía pide el control del principio de oportunidad por la causal 5 a favor de Yeison Valencia, imputado por tráfico de estupefacientes. Según la imputación y los informes de policía judicial, él organizaba las rutas, fijaba los pagos y daba órdenes a los demás integrantes. Se compromete a declarar como testigo de cargo contra dos de ellos. La decisión la firmó un delegado especial del Fiscal General.',
    'Según el art. 324, parágrafo 1, de la Ley 906 de 2004, el procurador judicial debe conceptuar que el principio de oportunidad',
    ('no procede, porque en tráfico de estupefacientes la ley excluye a jefes y organizadores, aunque la causal invocada sea la quinta', 'Correcto. El par. 1 permite las causales 4 y 5 en estos delitos, pero nunca para jefes, cabecillas, determinadores, organizadores, promotores o directores.'),
    [('procede, porque en tráfico de estupefacientes la ley permite precisamente las causales cuarta y quinta, y la decisión la tomó un delegado especial', 'Se cumplen la causal y la competencia, pero el rol de organizador lo excluye.'),
     ('procede, porque el compromiso de declarar como testigo de cargo vale más para la justicia que la sanción de un solo procesado', 'La ponderación de utilidad no permite saltar una exclusión legal expresa.'),
     ('no procede, porque en tráfico de estupefacientes el principio de oportunidad está prohibido para todos los imputados sin excepción', 'No es una prohibición total: las causales 4 y 5 sí proceden para quienes no son jefes u organizadores.')],
    'Ley 906 de 2004, art. 324, num. 5 y par. 1', lib='L906', d=3, b=5, f='contrastado', r='Estupefacientes: causales 4 y 5, nunca para cabecillas u organizadores.'),

   MQ('M45q13', 'En Sincelejo, el fiscal aplica el principio de oportunidad por la causal 1 a favor de Mario Paternina por un hurto simple. En la audiencia de control solo presenta la noticia criminal, basada en una llamada anónima que lo señala, y el acta de reparación que el imputado firmó «para salir rápido del problema». No hay testigos, cámaras ni recuperación del objeto. El defensor pide que se avale. La víctima, un comerciante, no asistió.',
    'Con base en el art. 327 de la Ley 906 de 2004, la intervención más ajustada del procurador judicial es',
    ('pedir que no se avale, porque no existe un mínimo de prueba que permita inferir la autoría y la tipicidad del hurto imputado', 'Correcto. El principio de oportunidad no puede comprometer la presunción de inocencia; sin mínimo probatorio, el control debe ser negativo.'),
    [('pedir que se avale, porque el imputado aceptó reparar a la víctima y esa aceptación reemplaza la prueba de su participación en el hurto', 'Reparar no equivale a aceptar responsabilidad ni suple el mínimo de prueba.'),
     ('pedir que se avale, porque el control del juez es formal y se limita a verificar que la causal esté en la lista del art. 324 de la ley', 'El control es de legalidad material: incluye el mínimo de prueba del último inciso del art. 327.'),
     ('pedir que se aplace hasta que asista la víctima, porque sin su consentimiento expreso el principio de oportunidad no puede ser aplicado', 'La víctima puede controvertir, pero su consentimiento no es requisito; el problema es la falta de prueba.')],
    'Ley 906 de 2004, art. 327', lib='L906', d=3, b=4, f='quepasa', r='Sin mínimo de prueba de autoría y tipicidad no hay principio de oportunidad.'),

   MQ('M45q14', 'En Popayán, Gloria Muñoz, auxiliar de una alcaldía, usó una tarde el vehículo oficial para un mandado personal de veinte minutos. La alcaldía le abrió proceso disciplinario y fue sancionada con suspensión; además, pagó el combustible y presentó disculpas públicas. Un fiscal delegado especialmente por el Fiscal General aplica el principio de oportunidad por la causal 9. En la audiencia, el juez pide concepto al Ministerio Público.',
    'Conforme al art. 324, num. 9, de la Ley 906 de 2004, la posición más ajustada del procurador judicial es',
    ('no oponerse, porque la afectación funcional fue poco significativa y ya tuvo como respuesta el reproche institucional y la sanción disciplinaria', 'Correcto. Es el supuesto de la causal 9: respuesta institucional y disciplinaria adecuada frente a una afectación mínima.'),
    [('oponerse, porque en los delitos contra la administración pública el principio de oportunidad está prohibido y siempre debe acusarse al servidor', 'No hay tal prohibición: la causal 9 existe precisamente para esos delitos cuando la afectación es poco significativa.'),
     ('oponerse, porque la sanción disciplinaria y la penal son independientes y la primera nunca puede tenerse en cuenta en el proceso penal', 'La causal 9 manda tener en cuenta el reproche institucional y la sanción disciplinaria.'),
     ('no oponerse, siempre que la servidora renuncie a su cargo, porque la causal exige que el autor ya no tenga vínculo con la entidad', 'La norma no exige la renuncia; exige afectación poco significativa y respuesta institucional adecuada.')],
    'Ley 906 de 2004, art. 324, num. 9', lib='L906', d=3, b=4, f='mejor', r='Causal 9: afectación mínima ya respondida con sanción disciplinaria.'),

   MQ('M45q15', 'En Montería, Óscar Petro, exalmacenista de un hospital departamental, está imputado por peculado por apropiación de $200.000.000 en medicamentos. Antes de la acusación firma un preacuerdo con la Fiscalía. Ha consignado $60.000.000 a favor del hospital y ofrece pagar el resto «con su salario, una vez quede en firme la sentencia», sin garantía alguna. En la audiencia ante el juez de conocimiento, el procurador judicial debe intervenir sobre la procedencia del acuerdo.',
    'De acuerdo con el art. 349 de la Ley 906 de 2004 y los arts. 111, num. 2, y 109 sobre la defensa del patrimonio público, el procurador judicial debe',
    ('oponerse, porque no se han reintegrado los $100.000.000 que exige la ley como mínimo ni está asegurado el recaudo del remanente', 'Correcto. El 50 % de $200.000.000 son $100.000.000; consignó $60.000.000 (30 %) y el resto no tiene garantía.'),
    [('no oponerse, porque el reintegro de $60.000.000 demuestra voluntad de reparar y la ley solo exige un abono que muestre buena fe del imputado', 'El art. 349 fija un umbral preciso: por lo menos el 50 % y el aseguramiento del remanente.'),
     ('no oponerse, porque el art. 349 solo se aplica a los particulares y no a los servidores públicos que se apropian de bienes del Estado', 'La norma se aplica a todo el que obtuvo incremento patrimonial con el delito.'),
     ('oponerse, porque en el peculado la ley exige el reintegro del cien por ciento antes de celebrar cualquier preacuerdo con la Fiscalía', 'El umbral legal es el 50 % más el aseguramiento del resto, no el cien por ciento.')],
    'Ley 906 de 2004, arts. 109, 111, num. 2, y 349', lib='L906', d=3, b=5, f='calculo', r='Preacuerdo con incremento patrimonial: 50 % reintegrado y remanente asegurado.'),

   MQ('M45q16', 'Variante del caso de Montería. Antes de la audiencia, Óscar Petro consignó $110.000.000 a favor del hospital y constituyó hipoteca de primer grado sobre un inmueble avaluado en $150.000.000 para garantizar los $90.000.000 restantes. El preacuerdo, celebrado antes de presentarse el escrito de acusación, elimina una circunstancia de agravación. El defensor pide su aprobación y la víctima, el hospital, fue informada y no se opone.',
    'Según el art. 349 de la Ley 906 de 2004, en cuanto al reintegro el procurador judicial debe conceptuar que',
    ('esa barrera está superada, porque reintegró más del 50 % y aseguró el remanente con hipoteca, y debe revisarse lo demás del acuerdo', 'Correcto. $110.000.000 son el 55 %; la hipoteca asegura el remanente. El agente sigue con la legalidad y la proporcionalidad.'),
    [('el preacuerdo es improcedente, porque en los delitos contra la administración pública la ley exige devolver el cien por ciento de lo apropiado', 'El umbral es del 50 % más el aseguramiento del remanente.'),
     ('el preacuerdo es improcedente, porque el remanente solo puede asegurarse con dinero consignado y nunca con una garantía real sobre un inmueble', 'La ley exige asegurar el recaudo, sin limitar la garantía a una consignación.'),
     ('la aprobación es automática, porque cumplido el art. 349 el juez ya no puede hacer ningún otro control material del preacuerdo celebrado', 'El juez conserva el control de garantías y de legalidad (art. 351; SU-479 de 2019).')],
    'Ley 906 de 2004, arts. 349 y 351; SU-479 de 2019', lib='L906', d=3, b=4, f='contrastado', r='Cumplido el 349, el agente sigue revisando legalidad y proporcionalidad.'),

   MQ('M45q17', 'En Valledupar, a un hombre de 38 años se le acusa de acto sexual abusivo contra una niña de 12 años, hija de su vecina. Antes de la audiencia preparatoria firma un preacuerdo con la Fiscalía: acepta el cargo a cambio de una rebaja de una tercera parte de la pena. La defensa alega que la rebaja es la que corresponde al momento procesal y que la madre de la niña, informada del acuerdo, «quiere cerrar el caso».',
    'Con base en el art. 199, num. 7, de la Ley 1098 de 2006 y el art. 352 de la Ley 906 de 2004, el procurador judicial debe',
    ('oponerse a la rebaja, porque en los delitos sexuales contra niños no proceden las rebajas por preacuerdos de los arts. 348 a 351 de la Ley 906', 'Correcto. La prohibición es expresa y no depende de la etapa ni de la voluntad de la representante de la víctima.'),
    [('respaldarlo, porque la tercera parte es exactamente la rebaja que el art. 352 prevé para los preacuerdos celebrados después de la acusación', 'La cifra coincide con el art. 352, pero la Ley 1098 excluye las rebajas por preacuerdo en estos delitos.'),
     ('respaldarlo, porque la representante de la víctima fue informada y aceptó el acuerdo, y su conformidad sanea cualquier prohibición legal', 'La víctima debe ser oída, pero su aceptación no levanta una prohibición legal.'),
     ('respaldarlo, siempre que el acusado pague una indemnización, porque la reparación permite aplicar las rebajas aun con víctimas menores', 'La ley no condiciona la prohibición a la reparación.')],
    'Ley 1098 de 2006, art. 199, num. 7; Ley 906 de 2004, art. 352', lib='L1098', d=3, b=5, f='quepasa', r='Niños víctimas de delitos sexuales: sin rebajas por preacuerdo.'),

   MQ('M45q18', 'En Cartagena, después de presentado el escrito de acusación y antes de la audiencia preparatoria, la Fiscalía y Fabián Herrera, acusado por un delito en el que la pena que correspondería imponer es de 120 meses de prisión, celebran un preacuerdo de rebaja directa: «aceptación del cargo a cambio de una pena de 60 meses». No hay incremento patrimonial ni víctimas menores de edad. El juez pide al Ministerio Público su concepto.',
    'Conforme a los arts. 351 y 352 de la Ley 906 de 2004, el procurador judicial debe conceptuar que el preacuerdo',
    ('excede el límite, porque tras la acusación la rebaja es de una tercera parte y la pena no podría bajar de los 80 meses de prisión', 'Correcto. Un tercio de 120 son 40 meses; la pena resultante es de 80 meses, no de 60.'),
    [('es legal, porque la rebaja de hasta la mitad de la pena puede pactarse en cualquier momento anterior al inicio del juicio oral', 'La rebaja de hasta la mitad es la de la aceptación en la imputación (art. 351); después de la acusación es una tercera parte.'),
     ('es legal, porque los preacuerdos obligan al juez y este no puede improbarlos por razones relacionadas con el monto de la pena pactada', 'Obligan salvo que desconozcan garantías fundamentales, y la legalidad de la rebaja es una de ellas.'),
     ('excede el límite, porque después de la acusación la única rebaja posible es de una sexta parte de la pena imponible al acusado', 'La ley prevé una tercera parte para esta etapa (art. 352).')],
    'Ley 906 de 2004, arts. 351 y 352', lib='L906', d=3, b=5, f='calculo', r='Preacuerdo después de la acusación: rebaja de una tercera parte.'),

   MQ('M45q19', 'En Manizales, Fiscalía y defensa presentan un preacuerdo por lesiones personales dolosas que eliminan una circunstancia de agravación. En la audiencia de verificación aparece la víctima, Luz Marina Arango, con un estudiante de consultorio jurídico, y manifiesta que nunca fue informada de la negociación ni consultada sobre la reparación. El fiscal responde que «la víctima no es parte y no tiene veto». El juez está listo para aprobar.',
    'De acuerdo con la C-516 de 2007, la SU-479 de 2019 y el art. 111, num. 2, de la Ley 906 de 2004, el procurador judicial debe pedir que',
    ('se oiga a la víctima antes de decidir, porque tiene derecho a ser informada y escuchada sobre el preacuerdo, aunque no tenga poder de veto', 'Correcto. La víctima interviene en los preacuerdos sin poder de veto; el juez, en su control material, debe considerar sus derechos.'),
    [('se impruebe de plano, porque sin el consentimiento expreso de la víctima ningún preacuerdo puede ser aprobado por el juez de conocimiento', 'La Corte negó el poder de veto; la víctima debe ser oída e informada, no consentir.'),
     ('se apruebe, porque el fiscal tiene razón: la víctima no es parte, no interviene en la negociación y solo puede acudir al incidente de reparación', 'La víctima sí interviene en los preacuerdos (C-516 de 2007) y puede impugnar la aprobación.'),
     ('se apruebe y se compulsen copias contra el fiscal, porque la omisión de informar a la víctima es solo una falta disciplinaria sin efecto procesal', 'La omisión afecta los derechos de la víctima en la actuación y debe corregirse antes de decidir.')],
    'C-516 de 2007; SU-479 de 2019; Ley 906 de 2004, arts. 11 y 111, num. 2', lib='JPEN', d=3, b=5, f='quesigue', r='La víctima es informada y oída en el preacuerdo, sin veto.'),

   MQ('M45q20', 'En Cúcuta, a Jairo Vera, capturado con orden judicial, se le imputan lesiones personales dolosas contra un adulto y daño en bien ajeno. En la misma audiencia de imputación acepta solo el cargo por lesiones, cuya pena, según el cálculo del fiscal, sería de 48 meses de prisión; niega el daño, que sigue su trámite. No hay incremento patrimonial ni víctimas menores. El juez pregunta cuál es el mínimo al que puede llegar la pena del cargo aceptado.',
    'Con base en los arts. 351 y 353 de la Ley 906 de 2004, el procurador judicial debe responder que la pena del cargo aceptado puede quedar, como mínimo, en',
    ('24 meses, porque la rebaja de hasta la mitad de la imputación recae solo sobre el cargo aceptado y el otro sigue su propio trámite', 'Correcto. Aceptación parcial (art. 353) en la imputación: hasta la mitad (art. 351); la mitad de 48 son 24 meses.'),
    [('32 meses, porque la aceptación parcial de los cargos solo da derecho a una tercera parte de rebaja sobre la pena del cargo aceptado', 'La aceptación parcial recibe los mismos beneficios del capítulo; en la imputación, hasta la mitad.'),
     ('48 meses, porque quien acepta solo una parte de los cargos pierde todo beneficio y la rebaja exige aceptar la totalidad de la imputación', 'El art. 353 permite la aceptación parcial con beneficios.'),
     ('12 meses, porque la rebaja de la mitad se duplica cuando el imputado acepta en la primera audiencia y no tiene antecedentes penales', 'No existe esa duplicación: el tope es la mitad.')],
    'Ley 906 de 2004, arts. 351 y 353', lib='L906', d=3, b=4, f='calculo', r='Aceptación parcial en la imputación: hasta la mitad sobre el cargo aceptado.'),

   MQ('M45q21', 'Audiencia preparatoria en Florencia. La Fiscalía enuncia como prueba 300 gramos de cocaína incautados en la habitación del acusado. Del descubrimiento resulta que los policías entraron a la vivienda sin orden de allanamiento, sin consentimiento de los moradores y sin situación de flagrancia, con base en «información de inteligencia». El defensor no pide la exclusión porque su estrategia es otra. El juez da la palabra al Ministerio Público.',
    'Según los arts. 23, 359 y 111, num. 1, de la Ley 906 de 2004, la actuación más ajustada del procurador judicial es',
    ('solicitar él mismo la exclusión, porque la prueba se obtuvo con violación de garantías fundamentales y el art. 359 lo legitima para pedirla', 'Correcto. El Ministerio Público puede pedir la exclusión (art. 359) y, como garante (art. 111, num. 1), debe hacerlo ante una prueba nula de pleno derecho.'),
    [('guardar silencio, porque la exclusión es una facultad de la defensa y el Ministerio Público no puede sustituir la estrategia del defensor del acusado', 'El agente no sustituye la estrategia: defiende el orden jurídico, y la ley lo legitima expresamente.'),
     ('pedir que la droga se admita y que su valor se discuta en el juicio, porque la ilicitud de la prueba solo se resuelve en la sentencia del juez', 'La prueba ilícita se excluye; no se admite para valorarla después.'),
     ('pedir la nulidad de todo el proceso desde la imputación, porque cualquier irregularidad en la obtención de una prueba anula toda la actuación', 'La consecuencia del art. 23 es la exclusión de la prueba y de sus derivadas, no la nulidad general.')],
    'Ley 906 de 2004, arts. 23, 111, num. 1, y 359', lib='L906', d=3, b=5, f='quien', r='Prueba ilícita: el Ministerio Público pide la exclusión aunque la defensa calle.'),

   MQ('M45q22', 'Variante del caso de Florencia. La Fiscalía demuestra que, tres semanas antes del ingreso ilegal a la vivienda, otro grupo de policía judicial, con interceptación de comunicaciones legalizada por un juez de control de garantías, ya había ubicado una bodega del acusado. Allí, con orden de registro válida, incautó 20 kilos de cocaína del mismo cargamento, sin usar ningún dato obtenido en el ingreso a la habitación.',
    'Conforme a los arts. 23 y 455 de la Ley 906 de 2004, el procurador judicial debe conceptuar que la cocaína de la bodega',
    ('puede admitirse, porque proviene de una fuente independiente y lícita, que no se apoyó en el ingreso ilegal a la habitación del acusado', 'Correcto. La fuente independiente es uno de los criterios del art. 455: la prueba no es consecuencia de la excluida.'),
    [('debe excluirse, porque pertenece al mismo cargamento de la droga ilícita y todo lo relacionado con un hecho ilegal queda contaminado', 'La exclusión alcanza lo que es consecuencia de la prueba ilícita; esta tiene un origen autónomo y anterior.'),
     ('debe excluirse, porque las interceptaciones de comunicaciones nunca pueden servir de base para ordenar un registro posterior en un inmueble', 'Las interceptaciones legalizadas por el juez son un medio lícito de investigación.'),
     ('puede admitirse solo si el acusado acepta los cargos, porque la fuente independiente opera únicamente cuando hay preacuerdo con la Fiscalía', 'El criterio del art. 455 no depende de una negociación.')],
    'Ley 906 de 2004, arts. 23 y 455', lib='L906', d=3, b=4, f='contrastado', r='Fuente independiente: la prueba lícita y autónoma no se excluye.'),

   MQ('M45q23', 'Audiencia preparatoria en Yopal por homicidio. El apoderado de la víctima pide excluir un dictamen ofrecido por la defensa porque el perito examinó evidencia sin cadena de custodia. El defensor objeta: «el art. 359 dice que la exclusión la pueden pedir las partes y el Ministerio Público; la víctima no es parte y debe callar». El juez pide al procurador judicial que se pronuncie sobre la legitimación de la víctima.',
    'De acuerdo con el art. 359 de la Ley 906 de 2004 y la C-209 de 2007, el procurador judicial debe sostener que la víctima',
    ('puede pedir la exclusión, porque la Corte Constitucional la habilitó para hacer solicitudes probatorias en la audiencia preparatoria', 'Correcto. La C-209 de 2007 extendió a la víctima la facultad de pedir la exclusión, el rechazo o la inadmisibilidad de medios de prueba.'),
    [('no puede pedirla, porque el texto del art. 359 solo menciona a las partes y al Ministerio Público, y la víctima carece de esa condición', 'El texto literal fue condicionado por la Corte para incluir a la víctima.'),
     ('solo puede pedirla a través del Ministerio Público, que es quien asume su representación en las audiencias del proceso penal acusatorio', 'La víctima actúa por medio de su apoderado; el agente no la representa.'),
     ('puede pedirla, pero solo en el incidente de reparación integral, porque antes de la sentencia la víctima no interviene en materia probatoria', 'La víctima interviene en la preparatoria; la Corte lo reconoció expresamente.')],
    'Ley 906 de 2004, art. 359; C-209 de 2007', lib='JPEN', d=3, b=4, f='comprension', r='La víctima también puede pedir la exclusión en la preparatoria.'),

   MQ('M45q24', 'En el juicio oral en Girardot por hurto con violencia, la víctima declaró en audiencia, reconoció al acusado sin dudar y fue contrainterrogada. Además se incorporó como prueba de referencia la entrevista de un vecino que vio la huida y falleció antes del juicio. En alegatos, la defensa sostiene: «hay una prueba de referencia, y el art. 381 prohíbe condenar con ella». El procurador judicial debe fijar su posición.',
    'Con base en el art. 381 de la Ley 906 de 2004, al responder el alegato de la defensa el procurador judicial debe sostener que',
    ('la condena es posible, porque no se funda exclusivamente en prueba de referencia y el testimonio directo puede dar el conocimiento exigido', 'Correcto. La prohibición es de condenar exclusivamente con prueba de referencia; aquí hay un testimonio directo controvertido.'),
    [('debe absolverse, porque la presencia de cualquier prueba de referencia en el juicio impide dictar sentencia condenatoria contra el acusado', 'El art. 381 prohíbe fundarse exclusivamente en ella, no que exista en el expediente.'),
     ('debe absolverse, porque la entrevista de un testigo fallecido es prueba ilícita y contamina el testimonio de la víctima rendido en el juicio', 'Es prueba de referencia admisible por la muerte del declarante, no ilícita.'),
     ('la condena es obligatoria, porque la sola declaración de la víctima equivale a plena prueba y el juez no puede valorarla con otros medios', 'Ningún medio es tarifa legal; el juez debe alcanzar conocimiento más allá de toda duda con las pruebas debatidas.')],
    'Ley 906 de 2004, art. 381', lib='L906', d=3, b=4, f='contrastado', r='Referencia más prueba directa: la condena es posible.'),

   MQ('M45q25', 'En Sogamoso se celebra la audiencia de control de legalidad del principio de oportunidad aplicado a favor de un imputado por lesiones personales. El procurador judicial y la apoderada de la víctima piden contrainterrogar al investigador que soporta la reparación integral, porque tienen dudas sobre la autenticidad del acuerdo de pago. El juez les niega la palabra: «es una decisión de la Fiscalía; los intervinientes solo pueden escuchar».',
    'Según los arts. 111, num. 2, y 327 de la Ley 906 de 2004, frente a la decisión del juez el procurador judicial debe insistir en que',
    ('la víctima y el Ministerio Público pueden controvertir en esa audiencia especial la prueba que la Fiscalía aduce para sustentar su decisión', 'Correcto. El art. 327 lo dice expresamente: la audiencia es especial y en ella la víctima y el Ministerio Público pueden controvertir la prueba.'),
    [('el control es formal y automático, y por eso los intervinientes solo pueden presentar sus observaciones por escrito dentro de los cinco días', 'El control es obligatorio y automático, pero se hace en audiencia en la que se puede controvertir la prueba.'),
     ('solo la víctima puede intervenir, porque el Ministerio Público carece de interés en las decisiones de disponibilidad de la acción penal', 'El art. 111, num. 2, le asigna participar en esas diligencias y el art. 327 le permite controvertir.'),
     ('la decisión de la Fiscalía es discrecional y no admite control judicial, de modo que la audiencia solo sirve para notificar a los intervinientes', 'El control judicial es obligatorio y material, no una simple notificación.')],
    'Ley 906 de 2004, arts. 111, num. 2, y 327', lib='L906', d=3, b=4, f='quien', r='En el control del principio de oportunidad, víctima y Ministerio Público controvierten la prueba.'),

   MQ('M45q26', 'Ante el juez de ejecución de penas de Ibagué, Hernán Cárdenas, condenado por peculado por apropiación a 60 meses de prisión, pide la libertad condicional. Lleva 37 meses de privación efectiva, tiene concepto favorable de conducta del establecimiento, arraigo familiar acreditado y suscribió un acuerdo de pago garantizado con la entidad afectada. El procurador judicial evalúa la solicitud; la entidad víctima sostiene que «el art. 68A prohíbe beneficios a los corruptos».',
    'Con base en los arts. 64 y 68A, parágrafo 1, del Código Penal (Ley 1709 de 2014) y el art. 459 de la Ley 906 de 2004, el procurador judicial debe conceptuar que',
    ('el art. 68A no es obstáculo, porque no se aplica a la libertad condicional, y el condenado ya superó las tres quintas partes de la pena', 'Correcto. 3/5 de 60 meses son 36; lleva 37. El parágrafo 1 del 68A deja por fuera la libertad condicional; el juez valora además la conducta punible.'),
    [('el beneficio está excluido, porque el art. 68A prohíbe todo subrogado a los condenados por delitos dolosos contra la Administración Pública', 'El inciso 2 del 68A no se aplica a la libertad condicional, por expresa disposición de su parágrafo 1.'),
     ('el requisito objetivo no se cumple, porque la libertad condicional exige haber cumplido las dos terceras partes de la pena impuesta en la sentencia', 'La Ley 1709 fijó las tres quintas partes; 36 de 60 meses.'),
     ('el beneficio procede de forma automática, porque cumplido el tiempo el juez de ejecución no puede valorar ningún otro requisito del condenado', 'El juez valora la conducta punible, el desempeño, el arraigo y la reparación o su aseguramiento.')],
    'Código Penal, arts. 64 y 68A, par. 1; Ley 906 de 2004, art. 459', lib='L599', d=3, b=5, f='calculo', r='Libertad condicional: 3/5 partes; el art. 68A no la excluye.'),

   MQ('M45q27', 'En Neiva, una funcionaria de tránsito fue condenada por cohecho propio a 48 meses de prisión. No tiene antecedentes penales y el juez de conocimiento, en la lectura de fallo, anuncia que concederá la suspensión condicional de la ejecución de la pena «porque la pena no excede de cuatro años y basta el requisito objetivo». La Fiscalía guarda silencio. El procurador judicial evalúa si debe interponer recurso.',
    'Según los arts. 63 y 68A, inciso 2, del Código Penal (Ley 1709 de 2014), el procurador judicial debe',
    ('impugnar, porque el cohecho es un delito doloso contra la Administración Pública y el art. 68A excluye la suspensión condicional', 'Correcto. El requisito objetivo del art. 63 se cumple, pero el inciso 2 del 68A excluye el subrogado para estos delitos.'),
    [('no impugnar, porque la pena impuesta no supera cuatro años y la condenada carece de antecedentes, de modo que basta el requisito objetivo del art. 63', 'El requisito objetivo basta solo si no se trata de un delito del inciso 2 del art. 68A.'),
     ('no impugnar, porque la exclusión del art. 68A solo se aplica a la libertad condicional y no a la suspensión de la ejecución de la pena', 'Es al revés: el parágrafo 1 del 68A deja por fuera la libertad condicional, no la suspensión.'),
     ('impugnar, porque la suspensión condicional exige que la pena impuesta no exceda de tres años de prisión y aquí son cuatro años completos', 'El art. 63, modificado por la Ley 1709, fija el tope en cuatro años.')],
    'Código Penal, arts. 63 y 68A; Ley 906 de 2004, art. 459', lib='L599', d=3, b=5, f='quepasa', r='Delito doloso contra la administración pública: no hay suspensión condicional.'),

   MQ('M45q28', 'En Quibdó, Rosa Mosquera, víctima de una estafa, llega sola a la audiencia de verificación del preacuerdo, celebrado antes del escrito de acusación. El juez le dice que no puede intervenir porque no tiene abogado. Ella explica que no tiene recursos para pagar uno y que quiere opinar sobre la reparación. El procurador judicial pide la palabra para orientar al juez sobre la participación de la víctima en esa etapa.',
    'De acuerdo con el art. 137, nums. 3 y 5, de la Ley 906 de 2004 y la C-516 de 2007, el procurador judicial debe señalar que la víctima',
    ('puede intervenir sin abogado en esta etapa y, si lo pide y carece de recursos, la Fiscalía debe designarle un abogado de oficio', 'Correcto. El abogado solo es obligatorio a partir de la preparatoria; la víctima sin medios puede pedir que la Fiscalía le designe uno.'),
    [('no puede intervenir, porque la víctima debe actuar siempre por medio de abogado titulado desde la primera audiencia del proceso penal', 'La exigencia de asistencia letrada rige desde la audiencia preparatoria.'),
     ('debe ser representada por el procurador judicial, porque el Ministerio Público asume la defensa de las víctimas que carecen de recursos', 'El agente vela por los derechos de las víctimas, pero no es su apoderado.'),
     ('solo podrá intervenir en el incidente de reparación integral, porque antes de la sentencia la víctima no opina sobre los preacuerdos', 'La víctima interviene en los preacuerdos (C-516 de 2007).')],
    'Ley 906 de 2004, art. 137, nums. 3 y 5; C-516 de 2007', lib='L906', d=2, b=3, f='quesigue', r='Antes de la preparatoria la víctima no necesita abogado; si no puede pagarlo, la Fiscalía lo designa.'),
  ],
  [C('¿Dentro de qué término debe ponerse al capturado ante el juez?', 'Dentro de las 36 horas siguientes; son horas corridas.', 'Ley 906 arts. 2, 297 y 302'),
   C('¿Cuándo hay flagrancia por video?', 'Cuando la persona es sorprendida o individualizada por la grabación en un sitio abierto al público y aprehendida inmediatamente después.', 'Ley 906 art. 301, num. 4'),
   C('¿Cuándo puede capturar la Fiscalía sin orden del juez?', 'Excepcionalmente, si procede la detención, no se encuentra un juez que pueda ordenarla y hay riesgo de fuga, de alterar pruebas o peligro.', 'Ley 906 art. 300'),
   C('¿Quién puede pedir la medida de aseguramiento?', 'El fiscal y, si este no la pide, la víctima o su apoderado.', 'Ley 906 art. 306; C-209 de 2007'),
   C('¿Basta la gravedad del delito para la detención?', 'No: la calificación jurídica no es por sí sola determinante y debe probarse que las medidas no privativas son insuficientes.', 'Ley 906 arts. 307 par. 2 y 308 par. 1'),
   C('Delito con pena mínima inferior a cuatro años', 'Solo medidas no privativas del literal B del art. 307.', 'Ley 906 art. 315'),
   C('Término máximo de la medida privativa', 'Un año; prórroga por igual término solo en justicia especializada, tres o más acusados, corrupción o delitos sexuales.', 'Ley 906 art. 307 par. 1'),
   C('Principio de oportunidad con pena máxima superior a seis años', 'Lo decide el Fiscal General o su delegado especial.', 'Ley 906 art. 324 par. 2'),
   C('¿Procede el principio de oportunidad si la víctima es menor de edad?', 'No en conductas dolosas contra menores de 18 años.', 'Ley 906 art. 324 par. 3; Ley 1098 art. 199 num. 3'),
   C('Rebajas por aceptación o preacuerdo según la etapa', 'Imputación: hasta la mitad; después de la acusación y hasta el interrogatorio del juicio: una tercera parte.', 'Ley 906 arts. 351 y 352'),
   C('Preacuerdo con incremento patrimonial', 'Reintegro de por lo menos el 50 % y aseguramiento del recaudo del remanente.', 'Ley 906 art. 349'),
   C('¿El art. 68A del Código Penal excluye la libertad condicional?', 'No; su parágrafo 1 la deja por fuera. Sí excluye la suspensión condicional y la domiciliaria sustitutiva en los delitos del inciso 2.', 'Código Penal arts. 63, 64 y 68A')])

EX = {
'M45q01': '''**La regla.** Quien sea capturado debe ser puesto a disposición del juez de control de garantías dentro de las **36 horas** siguientes (Ley 906, art. 2; en flagrancia, art. 302). El Ministerio Público vigila que la privación de la libertad se ajuste a la Constitución y la ley (art. 111, num. 1).

**Paso a paso.** Viernes 10:00 p. m. → sábado 10:00 p. m. = 24 horas. Sábado 10:00 p. m. → domingo 10:00 a. m. = 36 horas (vencimiento). Domingo 2:00 p. m. = **40 horas**: cuatro horas por fuera del término.

**Interpretación.** El término protege la libertad: obliga a que un juez revise pronto la privación. No admite suspensiones por logística ni por días no hábiles.

**En este caso.** La flagrancia justificaba la aprehensión sin orden, pero la prolongación de la privación superó el plazo legal sin causa que la ley reconozca; la falta de transporte o de «turno ágil» no suspende el término. El agente pide que se declare la ilegalidad.

**Las trampas.** Contar horas hábiles; creer que la flagrancia elimina el control del término; pensar que el agente necesita que la defensa objete primero. El Ministerio Público actúa como garante por iniciativa propia.''',
'M45q02': '''**La regla.** La captura exige orden escrita y motivada del juez de control de garantías (art. 297). La excepción de flagrancia por video exige que la persona sea sorprendida o individualizada por la grabación en un sitio abierto al público y **aprehendida inmediatamente después** (art. 301, num. 4, mod. Ley 1453 de 2011).

**Interpretación.** La flagrancia es una situación de **inmediatez**: justifica actuar sin orden porque no hay tiempo de pedirla. Cuando la Policía tiene días para identificar al autor, también los tiene para acudir al juez.

**En este caso.** El video permitió individualizar a Jhon Freddy, pero lo capturaron dos días después, en su casa. Ya no había flagrancia; sin orden judicial, la aprehensión es ilegal. Que haya llegado ante el juez en siete horas no sanea el vicio de origen.

**Las trampas.** Confundir «individualizar por video» con «capturar en cualquier momento»; creer que el cumplimiento de las 36 horas basta; inventar una presunción de flagrancia que la ley no contiene.''',
'M45q03': '''**La regla.** El Fiscal General o su delegado pueden expedir orden de captura **excepcionalmente**, cuando proceda la detención preventiva y **no se encuentre un juez que pueda ordenarla**, si concurre riesgo de fuga, probabilidad de alterar pruebas o peligro para la comunidad o la víctima. La vigencia de la orden está supeditada a la posibilidad de acceso al juez (art. 300, mod. Ley 1142 de 2007).

**Interpretación.** La regla general es la reserva judicial (art. 297). La facultad de la Fiscalía es residual: suple la ausencia de juez, no la reemplaza por comodidad.

**En este caso.** El riesgo de fuga existía (tiquete para esa noche), pero había dos jueces de control de garantías de turno en el mismo edificio, con cinco horas antes de la captura. El fiscal debía pedirles la orden. El agente pide declarar ilegal la orden y la aprehensión.

**Las trampas.** Creer que basta una causal de riesgo; tratar la facultad de la Fiscalía como ordinaria; pensar que el cumplimiento de las 36 horas sanea la falta del presupuesto de excepcionalidad.''',
'M45q04': '''**La regla.** El art. 306 de la Ley 906 (mod. Ley 1453 de 2011) dispone que la víctima o su apoderado pueden solicitar al juez de control de garantías la imposición de la medida de aseguramiento **cuando el fiscal no la pida**. La C-209 de 2007 ya había reconocido esa facultad.

**Interpretación.** La víctima no es parte, pero es interviniente con derechos a la protección y a la verdad, la justicia y la reparación (art. 11). Su solicitud se tramita con los mismos requisitos: inferencia razonable de autoría y uno de los fines del art. 308 (aquí, protección de la víctima), además de la necesidad.

**En este caso.** El fiscal prefirió esperar; la apoderada aporta nuevas amenazas y pide una medida no privativa. El agente sostiene la legitimación de la víctima y que el juez debe resolver de fondo.

**Las trampas.** Decir que solo las partes piden medidas; suponer que el Ministerio Público representa a la víctima; subordinar la petición a la anuencia del fiscal.''',
'M45q05': '''**La regla.** La medida exige inferencia razonable de autoría y un fin del art. 308. Dos límites de la Ley 1760 de 2015: la **calificación jurídica provisional no es, en sí misma, determinante** para inferir los riesgos (art. 308, par. 1), y la medida privativa solo procede si quien la pide **prueba que las no privativas son insuficientes** (art. 307, par. 2).

**Interpretación.** La gravedad del delito es un factor que se valora junto con otros (art. 310), pero no es una presunción de peligro. El agente, como garante (art. 111, num. 1), examina si la solicitud tiene sustento probatorio.

**En este caso.** El único argumento del fiscal es la denominación del delito. Frente a él hay presentación voluntaria, arraigo de veinte años, trabajo estable, ausencia de antecedentes y comparecencia a todas las citaciones. Sin otros elementos, la solicitud no satisface la carga legal.

**Las trampas.** Presumir el peligro por la gravedad; reducir el estudio a la inferencia de autoría; creer que el agente no interviene en medidas. El agente no pide la libertad «por principio»: pide que se cumpla la carga de la prueba.''',
'M45q06': '''**La regla.** Para estimar el peligro para la comunidad, además de la gravedad y modalidad de la conducta, el juez valora, entre otras, si el imputado **estaba disfrutando un mecanismo sustitutivo** de la pena por delito doloso (art. 310, num. 3) y si **usó armas de fuego o blancas** (num. 5), según la Ley 1760 de 2015.

**Interpretación.** Este es el contraste con el caso anterior: la calificación jurídica no basta por sí sola, pero sí cuenta cuando se suma a circunstancias concretas que la ley señala como indicativas de peligro.

**En este caso.** Hay arma blanca, violencia contra la víctima y un sustitutivo vigente que el imputado incumplió al salir sin permiso. Esos datos justifican la medida privativa y muestran que una no privativa sería insuficiente (art. 307, par. 2).

**Las trampas.** Creer que la calificación jurídica está proscrita del análisis; invocar la doble incriminación, cuando la ley manda valorar la condena anterior como circunstancia; exigir que la víctima pida la medida.''',
'M45q07': '''**La regla.** El término de las medidas privativas **no puede exceder de un año**. Puede prorrogarse, a solicitud del fiscal o del apoderado de la víctima, hasta por el mismo término solo si el proceso se surte ante la **justicia penal especializada**, hay **tres o más acusados** con detención vigente, se trata de **corrupción** (Ley 1474 de 2011) o de delitos del **Título IV** del Libro II del Código Penal. Vencido el término, el juez puede sustituir la medida por una no privativa. No se cuenta el tiempo de maniobras dilatorias de la defensa (art. 307, par. 1, mod. Ley 1786 de 2016).

**Paso a paso.** Imposición: 3 de marzo de 2025 → un año: 3 de marzo de 2026. No hay aplazamientos imputables a la defensa que descontar. La solicitud del 16 de marzo de 2026 llega después del vencimiento.

**Interpretación.** Los casos de prórroga son taxativos: la ley los enumera y no admite razones de conveniencia como la complejidad o el número de testigos.

**En este caso.** Hurto calificado, un solo procesado, juez ordinario: no es ninguno de los casos de prórroga. La complejidad del juicio no es causal.

**Las trampas.** Admitir la complejidad como razón; contar el año desde la acusación; tratar el término como una recomendación.''',
'M45q08': '''**La regla.** La detención preventiva procede en los casos del art. 313, entre ellos los delitos investigables de oficio con **pena mínima igual o superior a cuatro años**. Cuando el mínimo es **inferior a cuatro años**, satisfechos los requisitos del art. 308, solo pueden imponerse medidas **no privativas del literal B** del art. 307, razonables y proporcionadas (art. 315).

**Interpretación.** La detención en la residencia es una medida privativa (literal A, num. 2). Que sea menos gravosa que la cárcel no la convierte en no privativa.

**En este caso.** El mínimo es de 32 meses (menos de cuatro años), la cuantía es baja y no hay capturas en los tres años anteriores. El intento de influir en un testigo acredita el fin de evitar la obstrucción, pero la respuesta debe ser, por ejemplo, la prohibición de comunicarse con él u otra medida del literal B.

**Las trampas.** Tratar la domiciliaria como no privativa; pensar que el riesgo probado autoriza cualquier medida; concluir que no puede imponerse ninguna.''',
'M45q09': '''**La regla.** La causal 1 del art. 324 procede en delitos con pena máxima de hasta seis años o multa, **siempre que se haya reparado integralmente a la víctima conocida o individualizada**; si no, el funcionario **fija la caución** como garantía de la reparación, **una vez oído el concepto del Ministerio Público** (mod. Ley 1312 de 2009).

**Interpretación.** La reparación es parte de la causal. La falta de recursos no la elimina ni la convierte en un obstáculo absoluto: la ley ofrece la caución como garantía.

**En este caso.** La pena máxima es de 72 meses (seis años), dentro del límite. La víctima está identificada y no ha sido reparada. El agente pide que se fije la caución y que se considere su concepto, como lo exige la norma, antes de avalar la renuncia.

**Las trampas.** Mirar solo el tope de pena; negar de plano por la falta de recursos; remitir la reparación a otra jurisdicción cuando la ley la integra al control.''',
'M45q10': '''**La regla.** No se puede aplicar el principio de oportunidad cuando, tratándose de **conductas dolosas**, la víctima sea **menor de dieciocho años** (art. 324, par. 3, condicionalmente exequible). El art. 199, num. 3, de la Ley 1098 de 2006 repite la prohibición para homicidio o lesiones dolosas, delitos sexuales y secuestro contra niños, niñas y adolescentes.

**Interpretación.** Son prohibiciones de orden público: no dependen de la reparación ni de la voluntad de los representantes del menor.

**En este caso.** Las lesiones fueron dolosas y la víctima tiene 15 años. Aunque la causal 1 parezca completa (pena y reparación), la exclusión prevalece. El agente se opone y pide que el juez no avale.

**Las trampas.** Revisar solo la causal; limitar la prohibición a delitos sexuales u homicidio; convertir la exclusión en un asunto de representación del menor.''',
'M45q11': '''**La regla.** La aplicación del principio de oportunidad en delitos cuya pena máxima **exceda de seis años** debe proferirla el **Fiscal General de la Nación o quien él delegue de manera especial** (art. 324, par. 2). La causal 4 cubre la colaboración eficaz para evitar que el delito continúe o para desarticular bandas.

**Interpretación.** Hay dos preguntas distintas: si existe causal (aquí sí) y si decidió el funcionario competente (aquí no). El juez controla ambas.

**En este caso.** El delito tiene pena máxima de 14 años y la decisión la firmó un fiscal seccional sin delegación especial. El agente advierte el defecto de competencia; el silencio de la víctima y de la defensa no lo sanea.

**Las trampas.** Creer que basta la causal; tratar la falta de oposición como convalidación; invertir el parágrafo 1, que limita las causales en narcotráfico y terrorismo pero no restringe la causal 4 a esos delitos.''',
'M45q12': '''**La regla.** En tráfico de estupefacientes (capítulo II del Título XIII del Código Penal), terrorismo y su financiación, solo procede el principio de oportunidad por las causales **cuarta o quinta**, **siempre que no se trate de jefes, cabecillas, determinadores, organizadores, promotores o directores** de organizaciones delictivas (art. 324, par. 1).

**Interpretación.** El parágrafo tiene dos filtros acumulativos: la causal y el rol del imputado. Cumplir el primero no exime del segundo.

**En este caso.** La causal invocada es la quinta (testigo de cargo) y decidió un delegado especial. Pero los informes muestran que Yeison organizaba rutas, fijaba pagos y daba órdenes: es organizador. La exclusión opera.

**Las trampas.** Detenerse en la causal; ponderar la utilidad del testimonio por encima de una exclusión legal; afirmar que en narcotráfico está prohibido para todos, cuando la ley admite las causales 4 y 5 para quienes no dirigen.''',
'M45q13': '''**La regla.** El principio de oportunidad y los preacuerdos **no pueden comprometer la presunción de inocencia** y solo proceden si hay **un mínimo de prueba** que permita inferir la autoría o participación en la conducta y su tipicidad (art. 327, último inciso).

**Interpretación.** El control del juez es material. Si la Fiscalía renuncia a perseguir a alguien contra quien no tiene prueba, la decisión adecuada no es el principio de oportunidad sino el archivo o la preclusión, según la etapa; aplicar el principio implica atribuir un hecho sin sustento.

**En este caso.** Solo hay una llamada anónima y un acta de reparación firmada «para salir rápido del problema». Sin testigos, cámaras ni recuperación del objeto, no hay mínimo probatorio. El agente pide control negativo.

**Las trampas.** Tratar la reparación como confesión; reducir el control a verificar la lista de causales; exigir el consentimiento de la víctima, que puede controvertir pero no tiene veto.''',
'M45q14': '''**La regla.** La causal 9 del art. 324 procede en atentados contra la administración pública o la recta administración de justicia cuando **la afectación al bien jurídico funcional resulte poco significativa** y la infracción al deber funcional **haya tenido como respuesta adecuada el reproche institucional y la sanción disciplinaria** correspondientes.

**Interpretación.** La norma reconoce que, en ciertos casos menores, la respuesta disciplinaria es suficiente. No hay prohibición general del principio de oportunidad para servidores públicos.

**En este caso.** Uso del vehículo durante veinte minutos, sanción de suspensión ya impuesta, pago del combustible y disculpas públicas. La decisión la tomó un delegado especial del Fiscal General, de modo que no hay problema de competencia. El agente no se opone.

**Las trampas.** Afirmar una prohibición general en delitos contra la administración pública; decir que la sanción disciplinaria nunca cuenta en lo penal; inventar el requisito de la renuncia al cargo.''',
'M45q15': '''**La regla.** Si el sujeto obtuvo incremento patrimonial con el delito, **no puede celebrar preacuerdo** hasta que reintegre **por lo menos el 50 %** de su valor y **se asegure el recaudo del remanente** (art. 349). El Ministerio Público defiende el patrimonio público (art. 109) y representa a la sociedad (art. 111, num. 2).

**Paso a paso.** Valor apropiado: $200.000.000. 50 %: $100.000.000. Reintegrado: $60.000.000 (30 %). Faltan $40.000.000 para el umbral, y el remanente de $140.000.000 no tiene ninguna garantía: la promesa de pagar «después de la sentencia» no asegura el recaudo.

**Interpretación.** Son dos condiciones acumulativas: el reintegro mínimo y el aseguramiento del resto. Una promesa de pago futuro no es aseguramiento.

**En este caso.** No se cumplen ninguna de las dos condiciones. El preacuerdo es improcedente y el agente se opone.

**Las trampas.** Aceptar un abono de buena fe; excluir a los servidores públicos de la norma; exigir el cien por ciento, que la ley no pide.''',
'M45q16': '''**La regla.** El art. 349 exige el reintegro de **al menos el 50 %** y el **aseguramiento del recaudo del remanente**. Cumplida esa barrera, los preacuerdos obligan al juez salvo que desconozcan garantías fundamentales (art. 351), y el juez ejerce un **control material** que considera también los derechos de la víctima (SU-479 de 2019).

**Paso a paso.** $110.000.000 / $200.000.000 = **55 %**. Remanente: $90.000.000, garantizado con hipoteca de primer grado sobre un inmueble de $150.000.000.

**Interpretación.** El art. 349 es una condición de procedencia, no el único control: cumplida, el juez sigue verificando legalidad, garantías y derechos de la víctima.

**En este caso.** La barrera del art. 349 está superada. El preacuerdo se celebró antes del escrito de acusación y elimina una agravante (art. 350). El agente revisa entonces la legalidad de la modalidad pactada, la proporcionalidad y la intervención de la víctima, que fue informada.

**Las trampas.** Exigir el cien por ciento; limitar la garantía del remanente al dinero consignado; creer que cumplido el 349 la aprobación es automática.''',
'M45q17': '''**La regla.** Cuando se trate de delitos contra la libertad, integridad y formación sexuales (y de homicidio o lesiones dolosas o secuestro) cometidos contra niños, niñas y adolescentes, **no proceden las rebajas de pena** con base en los preacuerdos y negociaciones de los arts. 348 a 351 de la Ley 906 (Ley 1098 de 2006, art. 199, num. 7).

**Interpretación.** La prohibición es legal y de orden público. El art. 352 fija la rebaja propia de la etapa posterior a la acusación, pero no deroga la regla especial de la Ley 1098.

**En este caso.** Acto sexual abusivo contra una niña de 12 años: el preacuerdo con rebaja no puede aprobarse. La madre de la niña debía ser informada y oída, pero su aceptación no levanta la prohibición.

**Las trampas.** Fijarse solo en la cifra del art. 352; atribuir a la víctima un poder de disposición que la ley no le da; condicionar la prohibición a la reparación.''',
'M45q18': '''**La regla.** La aceptación de cargos en la imputación da una rebaja de **hasta la mitad** (art. 351). Presentada la acusación y hasta el interrogatorio al acusado al inicio del juicio oral, la pena imponible **se reduce en una tercera parte** (art. 352).

**Paso a paso.** Pena que correspondería: 120 meses. Un tercio: 40 meses. Pena resultante: 120 − 40 = **80 meses**. Pactado: 60 meses, equivalente a una rebaja del 50 %, que no corresponde a la etapa.

**Interpretación.** Los topes de rebaja dependen del momento procesal. Mientras más avanza el proceso, menor es el beneficio, y el juez controla que el acuerdo no los exceda.

**En este caso.** El preacuerdo se celebró después del escrito de acusación: el beneficio legal es de una tercera parte. Una rebaja mayor desconoce la legalidad de la pena, que es una garantía que el juez debe proteger. El agente conceptúa que el acuerdo excede el límite.

**Las trampas.** Trasladar la mitad del art. 351 a cualquier momento antes del juicio; creer que el juez no controla el monto; inventar una rebaja de una sexta parte para esta etapa.''',
'M45q19': '''**La regla.** La víctima **también puede intervenir en la celebración de acuerdos y preacuerdos**: debe ser **informada y oída**, aunque **no tiene poder de veto**, y puede impugnar la decisión que los aprueba (C-516 de 2007). El juez de conocimiento ejerce un control material y vela por los derechos de la víctima (SU-479 de 2019). El Ministerio Público vela por los derechos de las víctimas (art. 111, num. 2).

**Interpretación.** Oír no es consentir: la víctima no decide, pero su intervención es un presupuesto para que el juez controle el acuerdo con todos los elementos, en especial la reparación.

**En este caso.** Luz Marina no fue informada ni consultada. El agente pide que el juez la escuche antes de decidir; después, el juez resuelve sobre la aprobación con su intervención valorada.

**Las trampas.** Darle a la víctima un veto; negarle toda intervención porque «no es parte»; reducir la omisión a una falta disciplinaria sin efecto procesal.''',
'M45q20': '''**La regla.** El imputado o acusado puede aceptar **parcialmente** los cargos y recibe los beneficios del capítulo (art. 353). La aceptación en la audiencia de imputación comporta una rebaja de **hasta la mitad** de la pena imponible (art. 351).

**Paso a paso.** Cargo aceptado: lesiones personales dolosas, pena calculada de 48 meses. Rebaja máxima: la mitad = 24 meses. Pena mínima posible para ese cargo: **24 meses**. El cargo de daño en bien ajeno sigue su trámite ordinario.

**Interpretación.** La aceptación parcial no castiga al imputado: recibe el beneficio de la etapa, pero solo sobre lo que acepta.

**En este caso.** Jairo fue capturado con orden judicial, de modo que no se discute la limitación del beneficio por flagrancia; no hay incremento patrimonial (art. 349) ni víctimas menores (Ley 1098). La rebaja es «hasta» la mitad: el juez puede dar menos, pero no más.

**Las trampas.** Reducir a un tercio la rebaja por aceptación parcial; negar todo beneficio; duplicar la rebaja.''',
'M45q21': '''**La regla.** Toda prueba obtenida con violación de las garantías fundamentales es **nula de pleno derecho** y debe excluirse, junto con las que sean su consecuencia (art. 23). En la audiencia preparatoria, **las partes y el Ministerio Público** pueden solicitar la exclusión, rechazo o inadmisibilidad de los medios de prueba (art. 359). Como garante, el agente vigila las actuaciones de policía judicial que afecten garantías (art. 111, num. 1).

**Interpretación.** La exclusión protege el orden jurídico, no solo el interés del acusado. Por eso la ley legitima al Ministerio Público con independencia de la estrategia defensiva.

**En este caso.** Ingreso a la vivienda sin orden, sin consentimiento y sin flagrancia, con base en «inteligencia»: es una violación de la inviolabilidad del domicilio. El agente pide la exclusión de la droga incautada.

**Las trampas.** Creer que solo la defensa puede pedirla; admitir la prueba para valorarla en la sentencia; pedir la nulidad de todo el proceso, cuando la consecuencia es la exclusión.''',
'M45q22': '''**La regla.** La exclusión alcanza la prueba ilícita y la que sea su consecuencia (art. 23). Para establecer si una prueba deriva de la ilícita se consideran el **vínculo atenuado**, la **fuente independiente** y el **descubrimiento inevitable** (art. 455).

**Interpretación.** La fuente independiente se da cuando la prueba se obtuvo por un camino lícito y autónomo, que no se apoyó en la información ilícita.

**En este caso.** La bodega se ubicó tres semanas antes, con interceptaciones legalizadas por el juez, y se registró con orden válida, sin usar nada de lo obtenido en la habitación. La droga de la habitación sigue excluida; la de la bodega puede admitirse.

**Las trampas.** Contaminar todo lo relacionado con el mismo cargamento; descalificar las interceptaciones legalizadas; atar la fuente independiente a un preacuerdo. El agente distingue prueba por prueba.''',
'M45q23': '''**La regla.** El art. 359 menciona a las partes y al Ministerio Público como legitimados para pedir la exclusión, el rechazo o la inadmisibilidad de medios de prueba. La **C-209 de 2007** condicionó esa norma para que **la víctima** también pueda hacerlo en la audiencia preparatoria.

**Interpretación.** La lectura literal no basta en el sistema acusatorio colombiano: la jurisprudencia constitucional integró a la víctima como interviniente con facultades probatorias para garantizar sus derechos a la verdad, la justicia y la reparación.

**En este caso.** El apoderado de la víctima cuestiona un dictamen por falta de cadena de custodia. El agente sostiene la legitimación de la víctima; el juez decidirá después si la exclusión procede en el fondo.

**Las trampas.** Quedarse con el texto literal del art. 359; suponer que el Ministerio Público representa a la víctima; aplazar su intervención al incidente de reparación.''',
'M45q24': '''**La regla.** Para condenar se requiere el conocimiento **más allá de toda duda** acerca del delito y de la responsabilidad, fundado en las pruebas debatidas en el juicio. La sentencia condenatoria **no podrá fundamentarse exclusivamente** en pruebas de referencia (art. 381).

**Interpretación.** La prohibición es de exclusividad: la prueba de referencia admisible (por ejemplo, por muerte del declarante) puede sumarse a la prueba directa, pero no ser la única base de la condena.

**En este caso.** La víctima declaró en el juicio, reconoció al acusado y fue contrainterrogada. La entrevista del vecino fallecido complementa. Si el conjunto lleva al convencimiento más allá de toda duda, la condena es posible; el agente lo sostiene en sus alegatos.

**Las trampas.** Leer el art. 381 como prohibición de que exista cualquier referencia; confundir prueba de referencia admisible con prueba ilícita; convertir el testimonio de la víctima en tarifa legal.''',
'M45q25': '''**La regla.** El juez de control de garantías hace el control de legalidad del principio de oportunidad dentro de los cinco días siguientes a la decisión de la Fiscalía; el control es **obligatorio y automático** y se realiza en **audiencia especial** en la que **la víctima y el Ministerio Público podrán controvertir la prueba** aducida por la Fiscalía (art. 327). El agente participa en las diligencias sobre disponibilidad de la acción penal (art. 111, num. 2).

**Interpretación.** El principio de oportunidad es una excepción a la legalidad de la persecución. Por eso el control es judicial y contradictorio para los intervinientes.

**En este caso.** El juez negó la palabra al agente y a la apoderada de la víctima. El procurador insiste: tienen derecho a contrainterrogar al investigador sobre el acuerdo de pago que sustenta la reparación.

**Las trampas.** Reducir el control a observaciones escritas; excluir al Ministerio Público; tratar la decisión de la Fiscalía como discrecional e incontrolable.''',
'M45q26': '''**La regla.** El juez, **previa valoración de la conducta punible**, concede la libertad condicional cuando el condenado ha cumplido **las tres quintas partes** de la pena, su desempeño permite suponer que no es necesario continuar la ejecución y demuestra arraigo; queda supeditada a la reparación o a su aseguramiento, salvo insolvencia (Código Penal, art. 64, mod. Ley 1709 de 2014). El art. 68A excluye beneficios en los delitos de su inciso 2, pero su **parágrafo 1** dispone que no se aplica a la libertad condicional. El Ministerio Público interviene en la ejecución (Ley 906, art. 459).

**Paso a paso.** 60 meses × 3/5 = **36 meses**. Cumplidos: 37. Requisito objetivo satisfecho.

**Interpretación.** El parágrafo 1 del art. 68A separa la libertad condicional de la lista de beneficios excluidos: el legislador quiso que la ejecución progresiva de la pena siga disponible.

**En este caso.** Hay buena conducta, arraigo y acuerdo de pago garantizado. El argumento del art. 68A no es válido; el juez debe valorar la conducta punible y los demás requisitos.

**Las trampas.** Extender el 68A a la libertad condicional; usar las dos terceras partes de la legislación anterior; creer que el beneficio es automático.''',
'M45q27': '''**La regla.** La suspensión condicional procede si la pena impuesta no excede de **cuatro años**; si el condenado carece de antecedentes y **no se trata de un delito del inciso 2 del art. 68A**, se concede con base solo en ese requisito objetivo (Código Penal, art. 63, mod. Ley 1709 de 2014). El inciso 2 del art. 68A excluye los beneficios, entre otros, para los **delitos dolosos contra la Administración Pública**.

**Interpretación.** El requisito objetivo es necesario pero no suficiente: la exclusión del 68A opera antes.

**En este caso.** El cohecho propio es un delito doloso contra la Administración Pública. Aunque la pena es de 48 meses y no hay antecedentes, el subrogado está excluido. El agente interpone el recurso (Ley 906, art. 459, y facultad general de impugnación).

**Las trampas.** Detenerse en el requisito objetivo; confundir la exclusión de la suspensión con la de la libertad condicional; usar el tope de tres años anterior a la reforma.''',
'M45q28': '''**La regla.** Para el ejercicio de sus derechos **no es obligatorio que la víctima esté representada por abogado**; a partir de la audiencia preparatoria y para intervenir debe ser asistida por un profesional del derecho o un estudiante de consultorio jurídico (art. 137, num. 3). Si no tiene medios para contratar abogado, previa solicitud y comprobación sumaria de la necesidad, **la Fiscalía le designa uno de oficio** (num. 5). La víctima interviene en los preacuerdos y debe ser oída (C-516 de 2007).

**Interpretación.** La asistencia letrada es una garantía para la víctima, no una barrera para que sea escuchada en las etapas iniciales.

**En este caso.** La verificación del preacuerdo ocurre antes de la preparatoria: Rosa puede intervenir sola. Si quiere abogado y no puede pagarlo, la Fiscalía debe designarlo.

**Las trampas.** Exigir abogado desde la primera audiencia; convertir al agente en apoderado de la víctima; postergar su voz al incidente de reparación.''',
}

ENSAYOS = [E('P45', 'g2', 'La audiencia del almacenista: captura, medida y preacuerdo en un peculado con víctima pública', ['M45'], 9, '''
Esta lectura recorre un mismo caso desde la captura hasta la ejecución de la pena, con el método **hechos → problema jurídico → norma → valoración → petición**, desde la silla del procurador judicial penal. El caso es inventado; las reglas son las de la Ley 906 de 2004, el Código Penal y la jurisprudencia citada.

## Los hechos

Óscar Petro fue almacenista de un hospital departamental en Montería. Una auditoría detectó faltantes de medicamentos por $200.000.000. Un fiscal seccional, preocupado porque Óscar había puesto en venta su casa, expidió orden de captura excepcional un miércoles a mediodía, mientras dos jueces de control de garantías atendían audiencias en el mismo edificio. Óscar fue capturado esa tarde y presentado al juez al día siguiente.

En la audiencia, el fiscal pidió detención en establecimiento carcelario «por la gravedad del peculado». Óscar tiene 52 años, ningún antecedente, vive con su familia en la ciudad desde siempre y había atendido todas las citaciones de la auditoría.

## Primer problema: ¿la captura fue legal?

La captura de la Fiscalía es **excepcional**: procede cuando hay lugar a detención preventiva, existe riesgo de fuga, de alteración de pruebas o peligro, y **no se encuentra un juez que pueda ordenarla** (art. 300). La venta de la casa puede ser un indicio de riesgo de fuga, pero había dos jueces disponibles. El presupuesto que justifica la excepción no existía.

El procurador, como garante de que la privación de la libertad se ajuste a la Constitución y la ley (art. 111, num. 1), no necesita que la defensa objete: pide que se declare ilegal la orden y la aprehensión. Que el capturado llegara ante el juez antes de las **36 horas** (art. 2) no sanea la falta de orden judicial.

## Segundo problema: ¿procede la detención?

La medida exige inferencia razonable de autoría y uno de los fines del art. 308. La Ley 1760 de 2015 añadió dos frenos: la **calificación jurídica provisional no es, en sí misma, determinante** del riesgo (art. 308, par. 1) y la privación solo procede si quien la pide **prueba que las medidas no privativas son insuficientes** (art. 307, par. 2).

El fiscal solo invocó la gravedad del delito. Frente a ese argumento están el arraigo, la ausencia de antecedentes y la comparecencia previa. Sin embargo, la venta del inmueble es un dato relevante para otro fin: asegurar la reparación del patrimonio público. El procurador puede proponer una medida no privativa (por ejemplo, la prohibición de salir del país o la presentación periódica) y, en la órbita patrimonial, pedir a la Fiscalía las medidas sobre bienes que correspondan. Pedir cárcel por la sola denominación del delito no es defender a la sociedad: es desconocer la ley que protege la libertad.

Si la medida privativa llegara a imponerse, el procurador vigilará su límite: **un año**, prorrogable hasta por el mismo término porque se trata de un acto de corrupción de la Ley 1474 de 2011 (art. 307, par. 1). Esa prórroga no es automática: la pide el fiscal o el apoderado de la víctima y el juez la decide con los requisitos del art. 308.

## Tercer problema: el preacuerdo

Antes de presentarse el escrito de acusación, Fiscalía y defensa preacuerdan eliminar una circunstancia de agravación (art. 350). Óscar consignó $60.000.000 y ofrece pagar el resto «cuando quede en firme la sentencia».

| Pregunta del agente | Regla | Respuesta |
|---|---|---|
| ¿Hubo incremento patrimonial? | Art. 349 | Sí: $200.000.000 |
| ¿Reintegró al menos el 50 %? | Art. 349 | No: $60.000.000 son el 30 %; faltan $40.000.000 para el umbral |
| ¿Está asegurado el remanente? | Art. 349 | No: una promesa no es garantía |
| ¿Se informó y oyó a la víctima? | C-516 de 2007 | El hospital debe ser informado y escuchado, sin veto |
| ¿Hay mínimo de prueba? | Art. 327 | Sí: auditoría e inventarios |

Con esos datos, el preacuerdo **no puede aprobarse**. El art. 349 no es una cuestión de buena fe del imputado: es una condición de procedencia. El procurador se opone y explica la cifra que falta.

Supongamos que, semanas después, Óscar consigna $110.000.000 (55 %) y constituye hipoteca de primer grado para garantizar los $90.000.000 restantes. La barrera queda superada, pero el control no termina: el juez ejerce un **control material** del preacuerdo y vela por las garantías del imputado y los derechos de la víctima (SU-479 de 2019). El agente revisa entonces que la modalidad pactada sea una de las que permite la ley, que la pena resultante guarde relación con los hechos y que el hospital haya sido escuchado sobre la reparación.

Si el preacuerdo se celebrara **después** de la acusación, la rebaja sería de **una tercera parte** (art. 352); si Óscar hubiera aceptado en la imputación, de **hasta la mitad** (art. 351). Confundir esos topes es un error frecuente que el agente debe advertir.

## Cuarto problema: la ejecución de la pena

Óscar es condenado a 60 meses. En la lectura de fallo, el juez niega la suspensión condicional por dos razones: la pena supera el tope de cuatro años del art. 63 y, además, el inciso 2 del art. 68A excluye ese subrogado para los delitos dolosos contra la Administración Pública. El procurador comparte esa decisión.

Tres años después, Óscar pide la **libertad condicional**. Aquí el razonamiento cambia: el **parágrafo 1 del art. 68A** dispone que la exclusión no se aplica a la libertad condicional del art. 64. Lleva 37 meses de privación efectiva (3/5 de 60 = 36), buena conducta, arraigo y el remanente garantizado. El juez valorará la conducta punible, pero el art. 68A no es un obstáculo. El procurador interviene ante el juez de ejecución (art. 459) para que la decisión aplique la ley tal como es, ni más severa ni más benigna.

## Lo que deja el caso

1. **Garante primero.** Una captura sin presupuestos se cuestiona aunque nadie más lo haga.
2. **La gravedad no es prueba.** La medida privativa necesita un fin acreditado y la insuficiencia de las demás.
3. **El patrimonio público se defiende con cifras.** El 50 % del art. 349 se calcula y se exige con garantía del remanente.
4. **La víctima se oye, no decide.** Aun cuando es una entidad pública, tiene derecho a ser informada y escuchada.
5. **En ejecución, el 68A tiene un límite.** Excluye la suspensión, no la libertad condicional.

> Para recordarlo: **el procurador penal no es fiscal ni defensor: es el que pide lo que la ley manda, en la captura, en la medida, en el preacuerdo y en la cárcel.**
''')]
