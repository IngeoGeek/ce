# -*- coding: utf-8 -*-
"""Módulo M41 · Infancia y adolescencia: protección integral, restablecimiento de derechos y SRPA.
Fuentes leídas el 15 dic. 2026:
- Ley 1098 de 2006, compilación de la Cancillería: https://cancilleria.gov.co/normograma/compilacion/docs/ley_1098_2006.htm (arts. 7-10, 14, 18, 22-24, 26, 50-71),
  https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1098_2006_pr001.htm (arts. 45-92), .../ley_1098_2006_pr002.htm (arts. 93-139) y .../ley_1098_2006_pr003.htm (arts. 140-187).
- Ley 1878 de 2018 (texto vigente de los arts. 52, 56, 99, 100, 102, 103, 107 y 108 de la Ley 1098), normograma de la PGN: https://apps.procuraduria.gov.co/gd_1952/docs/l1878018.htm
- Ley 2126 de 2021 (comisarías de familia), normograma de la PGN: https://apps.procuraduria.gov.co/Normograma/compilacion/docs/ley_2126_2021.htm
- Corte Constitucional, T-741 de 2017: https://www.corteconstitucional.gov.co/relatoria/2017/t-741-17.htm
- Consejo de Estado, Sala de Consulta, rad. 11001-03-06-000-2021-00009-00(C), 20 may. 2021: https://www.consejodeestado.gov.co/documentos/boletines/246/11001-03-06-000-2021-00009-00.pdf
- Constitución, arts. 42-45: https://cancilleria.gov.co/normograma/compilacion/docs/constitucion_politica_1991.htm
Casos y textos propios. Fechas calculadas con tools/festivos.py (días hábiles: Ley 4 de 1913, art. 62)."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

CAN = "https://cancilleria.gov.co/sites/default/files/Normograma/docs/"

LIB = [
 LB("L1098", "Ley 1098 de 2006 (Código de la Infancia y la Adolescencia)", "Protección integral, restablecimiento de derechos y SRPA", "Cancillería · Normograma (compilación)",
    CAN + "ley_1098_2006_pr002.htm",
    [("Art. 7", "Protección integral: reconocer a niños, niñas y adolescentes como sujetos de derechos, garantizar y cumplir esos derechos, prevenir su amenaza o vulneración y asegurar su restablecimiento inmediato en desarrollo del interés superior."),
     ("Art. 8", "Interés superior: imperativo que obliga a todas las personas a garantizar la satisfacción integral y simultánea de todos sus derechos humanos, que son universales, prevalentes e interdependientes."),
     ("Art. 9", "Prevalencia: en todo acto, decisión o medida administrativa, judicial o de otra naturaleza prevalecen los derechos de los niños, en especial si chocan con los de otra persona; entre dos normas, se aplica la más favorable a su interés superior."),
     ("Art. 10", "Corresponsabilidad: familia, sociedad y Estado son corresponsables; las instituciones públicas o privadas obligadas a prestar servicios sociales no pueden invocarla para negar la atención que demanden los derechos fundamentales de los niños."),
     ("Art. 22", "Derecho a tener una familia y a no ser expulsado de ella; los niños solo pueden ser separados de la familia cuando esta no garantice las condiciones para el ejercicio de sus derechos; en ningún caso la condición económica de la familia puede dar lugar a la separación."),
     ("Art. 26", "Debido proceso en todas las actuaciones administrativas y judiciales; derecho a ser escuchados y a que sus opiniones sean tenidas en cuenta."),
     ("Arts. 50 y 51", "El restablecimiento es la restauración de la dignidad e integridad del niño como sujeto de derechos; es responsabilidad del Estado en su conjunto, por medio de las autoridades públicas, que deben informar, oficiar o conducir al niño ante la policía, las defensorías o las comisarías de familia."),
     ("Art. 53 (par. 3 adic. Ley 2126 de 2021, art. 46)", "Medidas: 1) amonestación con asistencia obligatoria a curso pedagógico; 2) retiro de la actividad que amenace o vulnere sus derechos y ubicación en programa de atención especializada; 3) ubicación inmediata en medio familiar; 4) ubicación en centros de emergencia cuando no procede el hogar de paso; 5) adopción; 6) las de otras disposiciones; 7) promover acciones policivas, administrativas o judiciales. Par. 3: si la medida es de apoyo fuera de la familia, comisarías y defensorías hacen visita presencial al menos una vez al mes."),
     ("Art. 57", "Hogar de paso: ubicación inmediata y provisional con familias de la red de hogares de paso, a falta de padres o parientes; no puede exceder de ocho días hábiles."),
     ("Art. 59 (mod. Ley 2229 de 2022)", "Hogar sustituto: medida provisional de ubicación en una familia que sustituye a la de origen; su duración se sujeta a los términos de la Ley 1878 de 2018; para niños indígenas la primera opción es una familia indígena."),
     ("Arts. 61, 63, 66 y 68", "La adopción es una medida de protección que establece de manera irrevocable la relación paterno-filial; solo se adopta a menores de 18 declarados en adoptabilidad o con consentimiento previo de sus padres; el consentimiento se da ante el defensor de familia, libre e informado, y puede revocarse dentro del mes siguiente a su otorgamiento; el adoptante debe tener al menos 25 años y 15 más que el adoptable."),
     ("Art. 95", "El Ministerio Público (Procuraduría, Defensoría y personerías) promueve y defiende los derechos de la infancia y tramita quejas. Par.: las personerías vigilan y actúan en los procesos de restablecimiento donde no haya procuradores judiciales de familia; los procuradores judiciales de familia obran en todos los procesos judiciales y administrativos en defensa de los derechos de los niños y pueden impugnar las decisiones."),
     ("Arts. 96, 97 y 98", "Defensores y comisarios de familia procuran el restablecimiento; el seguimiento está a cargo del coordinador del centro zonal del ICBF. Es competente la autoridad del lugar donde se encuentre el niño. Donde no haya defensor, sus funciones las cumple el comisario y, a falta de este, el inspector de policía; la declaratoria de adoptabilidad corresponde exclusivamente al defensor de familia."),
     ("Art. 119", "El juez de familia conoce en única instancia de la homologación de la adoptabilidad, de la revisión de decisiones administrativas del defensor o comisario en los casos legales, de la restitución internacional y del restablecimiento cuando la autoridad administrativa perdió competencia; prelación salvo tutela y habeas corpus."),
     ("Art. 123", "La sentencia de homologación de la adoptabilidad se dicta de plano, termina la patria potestad y se inscribe; si el juez advierte la omisión de un requisito legal, devuelve el expediente al defensor para que lo subsane."),
     ("Arts. 139, 140, 142 y 143", "El SRPA rige la investigación y juzgamiento de delitos cometidos por personas entre 14 y 18 años al momento del hecho; proceso y medidas pedagógicos, específicos y diferenciados, con justicia restaurativa, verdad y reparación; los menores de 14 no son juzgados ni declarados penalmente responsables y solo se les aplican medidas de verificación y restablecimiento."),
     ("Arts. 144, 146, 151, 153, 157 y 159", "Se aplica la Ley 906 de 2004 salvo lo contrario al interés superior; el defensor de familia acompaña en todas las etapas; garantías procesales; reserva; no hay preacuerdos y la aceptación de cargos lleva a audiencia de imposición de sanción; las sentencias no son antecedentes."),
     ("Arts. 160, 161 y 162", "Privación de la libertad: internamiento ordenado por autoridad judicial; procede solo para mayores de 14 y menores de 18 al momento del hecho y solo como medida pedagógica; separación de adultos."),
     ("Arts. 177, 178 y 179", "Sanciones: amonestación, reglas de conducta, servicios a la comunidad, libertad asistida, internación en medio semicerrado y privación de libertad en centro de atención especializada; finalidad protectora, educativa y restaurativa; criterios: naturaleza y gravedad, proporcionalidad e idoneidad, edad, aceptación de cargos, incumplimientos. Par. 1 del art. 179: se descuenta el internamiento preventivo."),
     ("Art. 181", "Internamiento preventivo como último recurso, por el juez de control de garantías, ante riesgo de evasión, de obstrucción de pruebas o peligro grave para víctima o comunidad; solo cuando por la gravedad del delito sería admisible la privación de libertad; no puede exceder de cuatro meses, prorrogable con motivación por un mes más; vencido sin sentencia, el juez lo hace cesar y lo sustituye por otra medida."),
     ("Arts. 183 a 186", "Reglas de conducta hasta dos años; servicios a la comunidad hasta seis meses y no más de ocho horas semanales, sin afectar la jornada escolar; libertad vigilada hasta dos años; medio semicerrado hasta tres años."),
     ("Art. 187 (mod. Ley 1453 de 2011, art. 90)", "Privación de libertad en CAE: de 16 a 18 años, por delitos cuya pena mínima sea o exceda de seis años, de uno a cinco años; de 14 a 18 años, por homicidio doloso, secuestro, extorsión y delitos agravados contra la libertad, integridad y formación sexual, de dos a ocho años, con cumplimiento total y sin beneficios para redimir; no se aplica a quien fue víctima de constreñimiento para delinquir o de reclutamiento ilícito; puede sustituirse en parte; quien cumple 18 años termina la sanción en el CAE con separación física.")],
    vig="Compilación consultada con actualización al 31 jul. 2019; las reformas posteriores se leyeron aparte (Ley 1878 de 2018 en el normograma de la PGN; Ley 2126 de 2021, que derogó los arts. 83, 85 y 86 y, desde ago. 2023, el art. 84; Ley 2229 de 2022 en el art. 59)."),
 LB("L1878", "Ley 1878 de 2018 (modifica la Ley 1098 de 2006)", "Texto vigente del PARD: verificación, apertura, trámite, términos, seguimiento y adoptabilidad", "Procuraduría · Normograma",
    "https://apps.procuraduria.gov.co/gd_1952/docs/l1878018.htm",
    [("Art. 1 (art. 52 Ley 1098)", "Verificación de la garantía de derechos por auto de trámite (valoración psicológica y emocional, nutrición y vacunación, entorno familiar, registro civil, afiliación a salud y escolaridad); los informes son prueba. Es inmediata; si el niño no está ante la autoridad, no puede exceder de diez días desde el conocimiento. Si el asunto es conciliable y la conciliación fracasa, el funcionario fija por resolución motivada obligaciones provisionales de custodia, alimentos y visitas, y si una parte lo pide dentro de los cinco días siguientes presenta la demanda ante el juez."),
     ("Art. 2 (art. 56 Ley 1098)", "Ubicación en medio familiar: la búsqueda de parientes se hace dentro de los seis meses iniciales y no es excusa para mantener al niño en vulneración; las entidades responden en diez días, so pena de mala conducta; si la familia carece de recursos, se acude al SNBF."),
     ("Art. 3 (art. 99 Ley 1098)", "Cualquier persona puede pedir la protección ante el defensor o comisario, o en su defecto el inspector de policía. La apertura es por auto sin recurso, que ordena identificar y citar a representantes y cuidadores, medidas provisionales de urgencia, entrevista del niño (arts. 26 y 105) y pruebas. Par. 3: en conflicto de competencia entre autoridades administrativas, conoce a prevención la primera y decide el juez de familia en quince días."),
     ("Art. 4 (art. 100 Ley 1098)", "Traslado del auto de apertura por cinco días; pruebas; audiencia de pruebas y fallo; reposición verbal en audiencia, resuelta en diez días; remisión al juez de familia para homologar si dentro de los quince días siguientes a la ejecutoria alguna de las partes o el Ministerio Público manifiesta su inconformidad (el Ministerio Público expresa sus razones); el juez resuelve en veinte días. La situación jurídica se define dentro de los seis meses siguientes al conocimiento, término improrrogable; vencido, la autoridad pierde competencia y remite el expediente al juez de familia en tres días; el juez decide en dos meses e informa a la Procuraduría para lo disciplinario; si el juez no decide, pierde competencia, remite al siguiente en turno e informa al Consejo Superior de la Judicatura. Par. 2 y 5: las nulidades del CGP se decretan por auto motivado con reposición, solo si se evidencian antes del vencimiento de los seis meses. Par. 4: incumplir los términos es falta gravísima."),
     ("Art. 5 (art. 102 Ley 1098)", "Citación personal si se conoce la identidad y dirección; si no, publicación en la página del ICBF por cinco días y en medios masivos; la notificación se entiende surtida si no comparece dentro de los cinco días siguientes a la publicación."),
     ("Art. 6 (art. 103 Ley 1098)", "Las medidas se modifican cuando esté demostrada la alteración de las circunstancias: antes de la audiencia, por auto motivado sin recurso; después del fallo, en audiencia y con la oposición del art. 100. Seguimiento de la declaratoria de vulneración hasta seis meses desde la ejecutoria; prórroga excepcional por resolución motivada hasta seis meses más; el PARD con el seguimiento no puede exceder dieciocho meses desde el conocimiento; si se superan los términos, se pierde competencia de inmediato y el juez de familia decide en dos meses."),
     ("Art. 7 (art. 107 Ley 1098)", "La declaratoria de adoptabilidad o de vulneración ordena una o varias medidas; en la de vulneración se fija la cuota de alimentos a cargo de los padres; el defensor puede exigir a los padres asistir a programas de orientación o tratamiento."),
     ("Art. 8 (art. 108 Ley 1098)", "Si hay oposición en cualquier etapa o en la oportunidad del art. 100, el defensor remite el expediente al juez de familia para homologación; sin oposición, la resolución de adoptabilidad termina la patria potestad y se inscribe de inmediato; ejecutoriada, no se admite reconocimiento ni impugnación de paternidad."),
     ("Art. 13", "Transición: los PARD abiertos antes siguen la ley vigente al abrirse hasta definir la situación jurídica; el seguimiento se rige por la nueva ley.")],
    vig="Vigente desde el 9 ene. 2018. La compilación marca «Jurisprudencia Vigencia» en los arts. 4 y 8 sin mostrar el número de las providencias."),
 LB("L2126", "Ley 2126 de 2021 (comisarías de familia)", "Competencia de comisarías y defensorías de familia", "Procuraduría · Normograma",
    "https://apps.procuraduria.gov.co/Normograma/compilacion/docs/ley_2126_2021.htm",
    [("Art. 5", "Las comisarías conocen la violencia en el contexto familiar (física, sexual, psicológica, patrimonial o económica), aunque no se conviva. Par. 1: donde concurran defensorías y comisarías, el comisario restablece los derechos de niños en vulneraciones dentro del contexto de violencia familiar, salvo violencia sexual; el defensor atiende las demás y cualquier forma de violencia sexual, y asume a todos los hermanos víctimas de otras violencias; pero si además de la violencia sexual hubo violencia contra adultos del núcleo familiar, conoce el comisario. Par. 2: la autoridad que conoce un caso ajeno verifica derechos, abre el PARD si es necesario, ordena medidas y remite a más tardar al tercer día hábil siguiente al conocimiento. Par. 3: la competencia subsidiaria del art. 98 de la Ley 1098 la asume el comisario solo donde el ICBF no haya designado defensor. Par. 4: las remisiones injustificadas se sancionan disciplinariamente."),
     ("Art. 13", "Funciones del comisario, entre ellas adoptar medidas de protección, atención y estabilización; verificar derechos y restablecerlos según la Ley 1098; definir provisionalmente custodia, alimentos y visitas; sancionar incumplimientos (art. 7, Ley 294). Par. 1: en vulneraciones de derechos de niños se prefiere el procedimiento de la Ley 1098. Par. 2: donde no hay defensor, el comisario cumple sus funciones (art. 98, Ley 1098)."),
     ("Art. 48", "Deroga los arts. 83, 85 y 86 de la Ley 1098 desde la promulgación (4 ago. 2021) y el art. 84 dos años después.")]),
 LB("T741_17", "Corte Constitucional, sentencia T-741 de 2017", "Separación del niño de su familia y términos del PARD (régimen anterior a la Ley 1878)", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2017/t-741-17.htm",
    [("Subreglas", "La separación del niño de su familia biológica es excepcional: el Estado interviene de manera marginal y subsidiaria y solo con razones suficientes (riesgo claro para la vida, integridad o salud, antecedentes de abuso), cuya prueba corresponde a quien las alega; las medidas de ubicación son transitorias. La Corte estudió la pérdida de competencia con los términos del texto anterior a la Ley 1878 (cuatro meses prorrogables y homologación pedida en cinco días)."),],
    nota="Tutela de una defensora de familia de Caldas contra un juzgado de familia de Manizales que se negó a homologar; la Corte halló defecto sustantivo. Los términos que cita ya no rigen."),
 LB("CE21_0009", "Consejo de Estado, Sala de Consulta y Servicio Civil, rad. 11001-03-06-000-2021-00009-00(C), 20 de mayo de 2021", "Conflicto de competencias ICBF - juez de familia por pérdida de competencia", "Consejo de Estado · Boletín",
    "https://www.consejodeestado.gov.co/documentos/boletines/246/11001-03-06-000-2021-00009-00.pdf",
    [("Razonamiento", "La excepción de inconstitucionalidad que aplicó una defensoría para prorrogar «hasta nueva orden» tiene efectos inter partes, no ata a otras autoridades ni saca la norma del ordenamiento: los términos legales y la pérdida de competencia siguen rigiendo. La pérdida de competencia no termina el proceso ni levanta las medidas; quien asume continúa desde la etapa en que está.")],
    nota="La parte resolutiva no se leyó (el documento se corta antes)."),
 LB("CP", "Constitución Política de 1991", "Familia, mujer y niñez", "Cancillería · Normograma",
    "https://cancilleria.gov.co/normograma/compilacion/docs/constitucion_politica_1991.htm",
    [("Art. 42", "La familia es el núcleo fundamental de la sociedad; las relaciones familiares se basan en la igualdad de derechos y deberes de la pareja; cualquier forma de violencia en la familia se considera destructiva y será sancionada."),
     ("Art. 43", "La mujer y el hombre tienen iguales derechos y oportunidades; la mujer no puede ser sometida a ninguna clase de discriminación."),
     ("Art. 44", "Los derechos de los niños prevalecen sobre los de los demás; la familia, la sociedad y el Estado deben asistirlos y protegerlos; cualquier persona puede exigir a la autoridad competente su cumplimiento."),
     ("Art. 45", "El adolescente tiene derecho a la protección y a la formación integral.")]),
]

LECC = [
 L('M41l1', 'Principios, autoridades y competencia en la protección de la niñez', '''
**Los cuatro principios que ordenan todo el código** (Ley 1098 de 2006):

| Principio | Qué exige | Cómo lo usa el procurador |
|---|---|---|
| **Protección integral** (art. 7) | Reconocer al niño como sujeto de derechos, prevenir la vulneración y asegurar su **restablecimiento inmediato** | Exige que la autoridad actúe, no que espere |
| **Interés superior** (art. 8) | Satisfacción **integral y simultánea** de todos sus derechos | Mide cada medida: ¿garantiza todos los derechos a la vez? |
| **Prevalencia** (art. 9; CP art. 44) | En todo acto prevalecen sus derechos; entre dos normas, la **más favorable** | Resuelve choques de normas o de derechos |
| **Corresponsabilidad** (art. 10) | Familia, sociedad y Estado concurren | Ninguna institución puede invocarla para **negar** la atención |

**Debido proceso (art. 26):** en toda actuación administrativa o judicial el niño tiene las garantías del debido proceso y el derecho a **ser escuchado** y a que su opinión **se tenga en cuenta** (no a que decida).

**Autoridades administrativas** (arts. 96 a 98; Ley 2126 de 2021, art. 5):
- **Defensor de familia** (ICBF) y **comisario de familia** (municipio) procuran el restablecimiento. Es competente la autoridad del **lugar donde se encuentre el niño** (art. 97).
- Donde concurren: el **comisario** atiende las vulneraciones dentro del contexto de **violencia familiar**, salvo **violencia sexual**; el **defensor** atiende las demás situaciones y **toda** violencia sexual (y asume a los hermanos víctimas de otras violencias); pero si además de la violencia sexual hubo violencia contra **adultos** del núcleo, conoce el **comisario** (Ley 2126, art. 5, par. 1).
- Quien recibe un caso ajeno **verifica derechos**, abre el PARD si hace falta, ordena medidas y **remite a más tardar al tercer día hábil** (par. 2).
- **Competencia subsidiaria:** sin defensor, el comisario; sin ambos, el inspector de policía (art. 98). Desde la Ley 2126, el comisario la asume solo donde el ICBF **no haya designado** defensor (par. 3). La **adoptabilidad** es **exclusiva** del defensor (art. 98, inc. 3).
- Los arts. 83, 85 y 86 de la Ley 1098 (comisarías) fueron **derogados** por la Ley 2126 (art. 48); hoy las funciones del comisario están en su art. 13.

**El Ministerio Público** (art. 95, par.): los **procuradores judiciales de familia** obran en **todos** los procesos judiciales y administrativos en defensa de los derechos de los niños y **pueden impugnar** las decisiones; donde no los hay, actúan las personerías. El Decreto Ley 262 de 2000 (art. 47) los manda a actuar especialmente cuando puedan resultar afectados la familia o los derechos de los menores.

> Para recordarlo: **«violencia familiar = comisario; violencia sexual = defensor; sexual + golpes a adultos = comisario; adoptabilidad = solo el defensor».**
''', rec='Interés superior, prevalencia, protección integral y corresponsabilidad. Comisario: violencia familiar salvo sexual. Defensor: lo demás y toda violencia sexual. Adoptabilidad: exclusiva del defensor.', trampa='Creer que el comisario con competencia subsidiaria puede declarar la adoptabilidad, o que la corresponsabilidad permite a una entidad negar un servicio.', fuentes=['L1098', 'L2126', 'CP', 'D262J']),
 L('M41l2', 'El proceso administrativo de restablecimiento de derechos (PARD) y sus términos', '''
El texto vigente es el de la **Ley 1878 de 2018** (rige desde el 9 de enero de 2018), que reescribió los arts. 52, 99, 100, 102 y 103 de la Ley 1098.

| Etapa | Regla | Término |
|---|---|---|
| **Verificación de derechos** (art. 52) | Auto de trámite: valoraciones psicológica, nutricional, familiar, de registro, salud y escolaridad; los informes son prueba | **Inmediata**; si el niño no está ante la autoridad, **máximo 10 días** desde el conocimiento |
| **Apertura** (art. 99) | Auto **sin recurso**: citar representantes, **medidas provisionales de urgencia**, entrevista del niño, pruebas | — |
| **Traslado** (art. 100) | Del auto de apertura | **5 días** |
| **Audiencia de pruebas y fallo** | Se practica lo pendiente y se decide: vulneración o adoptabilidad | Fecha por auto notificado por estado |
| **Reposición** | Verbal en la audiencia (por estado a los ausentes) | Se resuelve en **10 días** |
| **Homologación** | Si **una parte o el Ministerio Público** manifiesta inconformidad (el Ministerio Público, **con razones**) | Dentro de los **15 días** siguientes a la **ejecutoria**; el juez decide en **20 días** |
| **Definir la situación jurídica** | Declarar vulneración o adoptabilidad | **6 meses** desde el conocimiento, **improrrogables** |

**Pérdida de competencia:** vencidos los seis meses sin decisión, la autoridad **pierde competencia**, remite el expediente al **juez de familia en 3 días**; el juez decide en **2 meses** e informa a la **Procuraduría** para lo disciplinario. Si el juez tampoco decide, pierde competencia, remite al siguiente en turno y avisa al Consejo Superior de la Judicatura. Incumplir los términos es **falta gravísima** (par. 4). Perder la competencia **no** termina el proceso ni levanta las medidas (Consejo de Estado, Sala de Consulta, 2021-00009).

**Nulidades (pars. 2 y 5):** las del CGP, por auto motivado con **reposición**, **solo antes** de vencer los seis meses. Después, el yerro lo resuelve el juez de familia.

**Notificación de desconocidos (art. 102):** publicación en la página del ICBF **5 días** y en medios masivos; se entiende surtida si no comparece en los **5 días** siguientes.

**Seguimiento (art. 103):** hasta **6 meses** desde la ejecutoria de la declaratoria de vulneración; prórroga **excepcional**, por resolución motivada, hasta **6 meses más**; el PARD con el seguimiento **nunca** excede **18 meses** desde el conocimiento. Superado el término, pérdida inmediata de competencia y remisión al juez (2 meses).

> Para recordarlo: **«10 para verificar, 5 de traslado, 6 meses para decidir, 15 para pedir homologación, 20 para homologar, 18 meses en total».**
''', rec='Seis meses improrrogables para definir la situación jurídica; sin decisión, pérdida de competencia y juez de familia en dos meses. Homologación: 15 días desde la ejecutoria, a pedido de parte o del Ministerio Público.', trampa='Aplicar los términos derogados (cuatro meses prorrogables por dos, homologación en cinco días) o creer que la autoridad puede anular su propia actuación después de vencidos los seis meses.', fuentes=['L1878', 'L1098', 'CE21_0009', 'L0004']),
 L('M41l3', 'Medidas de restablecimiento, proporcionalidad y adoptabilidad', '''
**Las medidas (art. 53):** amonestación con curso pedagógico; retiro de la actividad que vulnera y ubicación en programa especializado; **ubicación inmediata en medio familiar**; centros de emergencia; **adopción**; las de otras normas; promover acciones policivas, administrativas o judiciales. Si el niño queda en una modalidad **fuera de su familia**, la autoridad lo **visita en persona al menos una vez al mes** (par. 3, adicionado por la Ley 2126).

**Proporcionalidad: la separación es la excepción.**
- El niño solo se separa de su familia cuando esta **no garantiza** las condiciones para ejercer sus derechos, y **en ningún caso** por la **condición económica** de la familia (art. 22).
- La Corte Constitucional (T-741 de 2017) exige **razones suficientes** (riesgo claro para la vida, integridad o salud, antecedentes de abuso), con carga de la prueba para quien las alega; el Estado interviene de manera **marginal y subsidiaria**.
- La pobreza se atiende con **apoyo**: si la familia no tiene recursos, la autoridad acude a las entidades del Sistema Nacional de Bienestar Familiar (art. 56).

| Medida de ubicación | Regla clave |
|---|---|
| Medio familiar (art. 56) | Padres o parientes que garanticen derechos; búsqueda de parientes en los 6 meses iniciales; las entidades responden en 10 días |
| Hogar de paso (art. 57) | Inmediata y provisional; **máximo 8 días hábiles**, plazo en que se decreta otra medida |
| Hogar sustituto (art. 59, mod. Ley 2229 de 2022) | Provisional; para niños indígenas, primero una familia indígena |

**Cambiar la medida (art. 103):** cuando está demostrada la **alteración de las circunstancias**; antes de la audiencia, por auto motivado sin recurso; después del fallo, en audiencia y con la oposición del art. 100 (homologación).

**Adoptabilidad (arts. 107, 108 y 123):**
- La declaratoria de vulneración **fija la cuota de alimentos** a cargo de los padres; el defensor puede exigirles programas de orientación o tratamiento (art. 107).
- Si hay **oposición** en cualquier etapa, el defensor **remite al juez de familia para homologación**; sin oposición, la resolución termina la patria potestad y se inscribe (art. 108).
- La homologación se dicta **de plano**; si falta un requisito, el juez **devuelve** el expediente para que se subsane (art. 123).

**Adopción en lo esencial:** medida de protección **irrevocable** (art. 61); procede respecto de declarados adoptables o con consentimiento previo de los padres (art. 63); el consentimiento se da ante el **defensor**, libre e informado, y se puede **revocar dentro del mes** siguiente (art. 66); el adoptante tiene **25 años** y **15 más** que el adoptable (art. 68).

> Para recordarlo: **«Pobreza no separa: se apoya. Ocho días hábiles en hogar de paso. Con oposición, la adoptabilidad va al juez».**
''', rec='La condición económica nunca justifica separar al niño. Hogar de paso: máximo 8 días hábiles. Adoptabilidad con oposición: homologación judicial.', trampa='Mantener al niño en hogar de paso «mientras aparece un cupo» o retirar a los hijos por la sola pobreza del hogar.', fuentes=['L1098', 'L1878', 'T741_17']),
 L('M41l4', 'Sistema de Responsabilidad Penal para Adolescentes (SRPA)', '''
**Ámbito (arts. 139 y 142):** delitos cometidos por personas **entre 14 y 18 años al momento del hecho**. Los **menores de 14** no se juzgan: solo se les aplican medidas de **verificación y restablecimiento** (art. 143). La edad que cuenta es la del **hecho**, no la del juicio.

**Finalidad (art. 140):** proceso y medidas **pedagógicos, específicos y diferenciados** del sistema de adultos, con **justicia restaurativa, verdad y reparación**. Las sanciones tienen finalidad **protectora, educativa y restaurativa** (art. 178).

**Procedimiento:** se aplica la Ley 906 de 2004 salvo lo contrario al interés superior (art. 144); el **defensor de familia** acompaña en todas las etapas (art. 146); **no hay preacuerdos**: la aceptación de cargos lleva a la audiencia de sanción (art. 157); las sentencias **no son antecedentes** (art. 159). El procurador interviene como Ministerio Público (Ley 906, arts. 109 a 111) y, en defensa de los derechos de los adolescentes, como procurador judicial de familia (art. 95, par.).

**Sanciones (art. 177) y topes:**

| Sanción | Tope |
|---|---|
| Amonestación | Con curso de derechos humanos y convivencia |
| Reglas de conducta | 2 años |
| Servicios a la comunidad | 6 meses, máximo 8 horas semanales |
| Libertad vigilada (asistida) | 2 años |
| Medio semicerrado | 3 años |
| Privación de libertad en CAE (art. 187) | Ver abajo |

**Privación de la libertad (arts. 161 y 187):** excepcional y **solo como medida pedagógica**.
- **16 a 18 años**, delitos con **pena mínima de seis años o más**: de **1 a 5 años**.
- **14 a 18 años**, **homicidio doloso, secuestro, extorsión** y delitos **agravados** contra la libertad, integridad y formación sexual: de **2 a 8 años**, con **cumplimiento total** y **sin beneficios para redimir**.
- **No** se aplica a quien fue víctima de **constreñimiento para delinquir** o de **reclutamiento ilícito**.
- Quien cumple 18 años **termina la sanción en el CAE**, separado físicamente de los menores.

**Internamiento preventivo (art. 181):** último recurso, por el juez de control de garantías, solo si por la gravedad del delito **sería admisible la privación de libertad**; máximo **4 meses**, prorrogable con motivación **1 mes**; vencido sin sentencia, **cesa** y se sustituye. Se **descuenta** de la sanción (art. 179, par. 1).

**Criterios (art. 179):** naturaleza y gravedad, **proporcionalidad e idoneidad**, edad, aceptación de cargos, incumplimientos.

> Para recordarlo: **«14 a 18 al hecho; privación solo pedagógica; 1 a 5 con pena mínima de 6 años si tiene 16; 2 a 8 sin rebaja en los cuatro delitos graves».**
''', rec='SRPA: 14 a 18 años al momento del hecho. Privación: 16-18 con pena mínima ≥ 6 años (1 a 5 años); 14-18 en homicidio doloso, secuestro, extorsión y agravados sexuales (2 a 8 años, sin redención). Internamiento preventivo: 4 + 1 meses.', trampa='Tomar la edad del día del juicio, permitir preacuerdos o imponer privación de libertad por un delito cuya pena mínima no llega a seis años.', fuentes=['L1098', 'L906']),
]

MAPA = T('Infancia y adolescencia: protección y SRPA',
  T('!Principios', 'Protección integral (art. 7)', 'Interés superior (art. 8)', 'Prevalencia (art. 9)', 'Corresponsabilidad (art. 10)', 'Debido proceso y ser escuchado (art. 26)'),
  T('!Autoridades', 'Defensor: lo no familiar y toda violencia sexual', 'Comisario: violencia familiar', 'Subsidiaria: comisario e inspector (art. 98)', 'Adoptabilidad: solo el defensor', 'Procurador de familia: actúa e impugna (art. 95)'),
  T('!PARD', 'Verificación: 10 días', 'Apertura sin recurso', 'Seis meses improrrogables', 'Homologación: 15 días / 20 días', 'Seguimiento: 6 + 6, tope 18 meses'),
  T('!Medidas', 'Pobreza no separa (art. 22)', 'Hogar de paso: 8 días hábiles', 'Cambio por alteración de circunstancias', 'Adoptabilidad con oposición: al juez'),
  T('!SRPA', '14 a 18 al momento del hecho', 'Sanciones pedagógicas', 'Privación: 1-5 y 2-8 años', 'Internamiento preventivo 4 + 1 meses'))

FICHAS = [
 C('¿Desde cuándo corren los seis meses para definir la situación jurídica en el PARD?', 'Desde el conocimiento de la presunta amenaza o vulneración; son improrrogables.', 'Ley 1098, art. 100 (mod. Ley 1878, art. 4)'),
 C('¿Qué pasa si la autoridad no decide en seis meses?', 'Pierde competencia, remite al juez de familia en tres días; el juez decide en dos meses e informa a la Procuraduría.', 'Ley 1098, art. 100'),
 C('¿Quién puede pedir la homologación del fallo del PARD y en qué plazo?', 'Cualquiera de las partes o el Ministerio Público (este con sus razones), dentro de los 15 días siguientes a la ejecutoria.', 'Ley 1098, art. 100'),
 C('¿En cuánto tiempo homologa el juez?', 'En un término no superior a 20 días desde la radicación.', 'Ley 1098, art. 100'),
 C('¿Hasta cuándo se pueden decretar nulidades en el PARD?', 'Solo antes del vencimiento de los seis meses, por auto motivado con reposición.', 'Ley 1098, art. 100, pars. 2 y 5'),
 C('¿Cuánto dura el seguimiento de la declaratoria de vulneración?', 'Hasta 6 meses desde la ejecutoria, prorrogable una vez hasta 6 meses más; el PARD con seguimiento no supera 18 meses.', 'Ley 1098, art. 103'),
 C('¿Plazo máximo para verificar derechos si el niño no está ante la autoridad?', 'Diez días desde el conocimiento.', 'Ley 1098, art. 52, par. 2'),
 C('¿Cuánto puede durar un niño en hogar de paso?', 'Máximo ocho días hábiles; en ese plazo se decreta otra medida.', 'Ley 1098, art. 57'),
 C('¿Puede separarse a un niño de su familia por pobreza?', 'No. En ningún caso la condición económica de la familia da lugar a la separación.', 'Ley 1098, art. 22'),
 C('¿Quién conoce la violencia sexual contra un niño en su familia?', 'El defensor de familia, salvo que además haya violencia contra adultos del núcleo: entonces el comisario.', 'Ley 2126, art. 5, par. 1'),
 C('¿Puede el comisario declarar la adoptabilidad?', 'No. Es exclusiva del defensor de familia.', 'Ley 1098, art. 98'),
 C('¿Desde qué edad responde un adolescente en el SRPA?', 'Desde los 14 años cumplidos al momento del hecho y hasta antes de los 18.', 'Ley 1098, arts. 139 y 142'),
 C('¿Cuánto dura el internamiento preventivo en el SRPA?', 'Hasta cuatro meses, prorrogable con motivación por un mes más.', 'Ley 1098, art. 181'),
 C('¿Puede privarse de la libertad al adolescente víctima de reclutamiento ilícito?', 'No; la ley excluye la privación de libertad en ese caso.', 'Ley 1098, art. 187'),
]

QS = [
 MQ('M41q01', 'La defensora de familia del centro zonal de Leticia conoció el 3 de febrero de 2027 el reporte de un colegio sobre dos hermanos de 7 y 9 años con signos de desnutrición. Abrió el PARD el 3 de junio, decretó pruebas y el 5 de agosto de 2027 fijó la audiencia de pruebas y fallo para el 20 de agosto, porque «faltaba el informe de nutrición y la ley permite prorrogar dos meses cuando hay pruebas pendientes». El padre trabaja como lanchero y no ha comparecido.',
  'Revisado el expediente el 5 de agosto de 2027 y de acuerdo con el artículo 100 de la Ley 1098 de 2006, modificado por la Ley 1878 de 2018, el procurador judicial de familia debe',
  ('exigir la remisión del expediente al juez de familia, porque los seis meses vencieron el 3 de agosto, son improrrogables y la defensora perdió la competencia', 'El término de seis meses corre desde el conocimiento y no admite prórroga; vencido, la autoridad pierde competencia y remite al juez de familia en tres días.'),
  [('aceptar la audiencia del 20 de agosto, porque la prórroga de dos meses para practicar pruebas pendientes se concede de oficio cuando el informe técnico no ha llegado', 'La prórroga de dos meses era del texto anterior a la Ley 1878; hoy el término es improrrogable.'),
   ('pedir a la defensora que falle antes del 3 de diciembre, porque el plazo de seis meses se cuenta desde el auto de apertura y no desde el reporte del colegio', 'El término corre desde el conocimiento de la presunta vulneración, no desde la apertura.'),
   ('solicitar al juez de familia que anule todo lo actuado, porque la pérdida de competencia invalida el proceso y levanta las medidas provisionales vigentes', 'La pérdida de competencia no termina el proceso ni levanta las medidas: el juez continúa desde la etapa en que está.')],
  'Ley 1098 de 2006, art. 100 (mod. Ley 1878 de 2018, art. 4); Consejo de Estado, Sala de Consulta, 2021-00009', lib='L1878', d=3, b=5, f='calculo', r='Seis meses desde el conocimiento, improrrogables: vencidos, el expediente va al juez de familia.'),

 MQ('M41q02', 'En Montería, el comisario de familia abrió el 11 de mayo de 2027 un PARD por maltrato a una niña de 6 años, conocido ese mismo día. El 30 de julio advirtió que la madre, a quien el auto de apertura ordenó citar, nunca fue notificada porque la citación se envió a una dirección equivocada; la audiencia estaba fijada para el 9 de agosto. La abuela paterna, que cuida a la niña, pidió celeridad.',
  'Frente a ese yerro y conforme a los parágrafos 2 y 5 del artículo 100 de la Ley 1098 de 2006, la actuación que el procurador judicial de familia debe respaldar es que el comisario',
  ('decrete por auto motivado la nulidad de la actuación afectada y rehaga la citación, porque el yerro se advirtió antes de vencer los seis meses', 'Los yerros se subsanan por auto que anula la actuación específica, siempre que se adviertan antes del vencimiento de los seis meses.'),
  [('celebre la audiencia el 9 de agosto y deje la nulidad para el juez de familia, porque solo el juez puede declarar nulidades dentro del proceso de restablecimiento', 'Antes de vencer los seis meses es la propia autoridad administrativa la que decreta la nulidad.'),
   ('remita de inmediato el expediente al juez de familia, porque la indebida notificación de la madre hace perder la competencia administrativa', 'La indebida notificación es causal de nulidad, no de pérdida de competencia.'),
   ('anule todo el proceso desde el auto de apertura, porque cualquier nulidad del CGP invalida la totalidad de la actuación administrativa cumplida', 'La ley ordena anular la actuación específica afectada, no todo el proceso.')],
  'Ley 1098 de 2006, art. 100, pars. 2 y 5 (mod. Ley 1878 de 2018)', lib='L1878', d=3, b=4, f='quepasa', r='Yerro visto antes de los seis meses: nulidad de la actuación concreta por auto con reposición.'),

 MQ('M41q03', 'Mismo caso de Montería: el comisario abrió el PARD el 11 de mayo de 2027, día del conocimiento, pero solo el 16 de noviembre de 2027 advirtió que la madre nunca fue citada. Para «sanear» decretó la nulidad de lo actuado desde la citación y fijó nueva audiencia para diciembre. La abuela paterna sigue cuidando a la niña y aportó constancias escolares.',
  'Según el artículo 100 de la Ley 1098 de 2006 y sus parágrafos 2 y 5, ante ese auto de nulidad el procurador judicial de familia debe sostener que',
  ('el comisario ya no podía anular, porque el yerro se advirtió después del 11 de noviembre, cuando vencieron los seis meses, y el expediente va al juez de familia', 'La nulidad administrativa solo procede antes del vencimiento de los seis meses; después hay pérdida de competencia y decide el juez de familia.'),
  [('la nulidad es válida, porque al anular desde la citación el término de seis meses se reinicia y el comisario recupera la competencia hasta mayo de 2028', 'Ninguna actuación reinicia el término: es improrrogable y no se extiende ni por actuación administrativa ni judicial.'),
   ('la nulidad es válida, porque la ley permite subsanar yerros en cualquier tiempo y por cualquier autoridad cuando se trata de proteger el derecho de defensa de los padres', 'La subsanación por nulidad está limitada a que el yerro se evidencie antes del vencimiento.'),
   ('el proceso debe archivarse, porque si el comisario perdió competencia ningún otro funcionario puede definir la situación jurídica de la niña', 'La pérdida de competencia traslada el asunto al juez de familia; no lo extingue.')],
  'Ley 1098 de 2006, art. 100, pars. 2 y 5; art. 119, num. 4', lib='L1878', d=3, b=5, f='contrastado', r='Después de los seis meses, la autoridad no anula: el juez de familia decide.'),

 MQ('M41q04', 'En audiencia del lunes 1 de marzo de 2027 la defensora de familia de Riohacha declaró en vulneración a un niño wayuu de 4 años y lo ubicó en hogar sustituto no indígena en otra ciudad; nadie interpuso reposición. El procurador judicial de familia radicó el 23 de marzo un escrito de inconformidad con sus razones. La defensora lo rechazó por extemporáneo, «pues el plazo para pedir homologación es de cinco días». El tío materno ofrece acogerlo.',
  'De acuerdo con el artículo 100 de la Ley 1098 de 2006 (mod. Ley 1878 de 2018) y el artículo 59 sobre hogar sustituto, la posición correcta del procurador es que',
  ('el escrito fue oportuno, porque los quince días hábiles desde la ejecutoria vencían el 23 de marzo y la defensora debe remitirlo al juez de familia', 'El Ministerio Público puede manifestar inconformidad dentro de los quince días siguientes a la ejecutoria; el 23 de marzo era el último día.'),
  [('el escrito fue extemporáneo, porque la homologación debe pedirse dentro de los cinco días siguientes a la ejecutoria y venció el 8 de marzo', 'Los cinco días eran del texto anterior; la Ley 1878 fijó quince días.'),
   ('el escrito era innecesario, porque el procurador podía apelar el fallo ante el director regional del ICBF dentro de los diez días hábiles siguientes a la audiencia', 'El fallo solo tiene reposición en audiencia; el control es la homologación ante el juez de familia.'),
   ('el escrito fue oportuno, pero solo las partes pueden pedir la homologación y el procurador debe limitarse a presentar una tutela contra el fallo', 'La ley legitima expresamente al Ministerio Público para manifestar su inconformidad.')],
  'Ley 1098 de 2006, arts. 59 (mod. Ley 2229 de 2022), 95 par. y 100 (mod. Ley 1878 de 2018); Ley 4 de 1913, art. 62', lib='L1878', d=3, b=5, f='cuando', r='Homologación: 15 días hábiles desde la ejecutoria, a pedido de parte o del Ministerio Público con razones.'),

 MQ('M41q05', 'Por pérdida de competencia de la comisaría de Garzón, el Juzgado Promiscuo de Familia recibió el 15 de abril de 2027 el expediente de un adolescente de 14 años en situación de calle. El 20 de julio de 2027 el juez no había decidido y ordenó nuevas pruebas «para mejor proveer». El adolescente sigue en un programa de atención especializada y su madre pide que lo devuelvan a casa.',
  'Ante esa situación y conforme al artículo 100 de la Ley 1098 de 2006, la actuación más ajustada del procurador judicial de familia, como agente del Ministerio Público, es',
  ('advertir que el juez perdió competencia al vencer el 15 de junio y pedir la remisión inmediata al juez que le sigue en turno, con aviso al Consejo Superior', 'El juez que recibe por pérdida de competencia tiene dos meses; si no decide, pierde competencia y remite al siguiente en turno.'),
  [('esperar la práctica de las pruebas para mejor proveer, porque el término de dos meses del juez se suspende mientras se practican las pruebas decretadas de oficio en el proceso', 'La ley no prevé suspensión del término del juez por pruebas de oficio.'),
   ('pedir al juez que devuelva el expediente a la comisaría, porque vencido el plazo judicial la autoridad administrativa recupera su competencia original', 'La competencia perdida no se recupera; el expediente pasa al juez siguiente en turno.'),
   ('solicitar al juez que cierre el proceso y entregue al adolescente a su madre, porque el vencimiento de los términos obliga al reintegro familiar', 'El vencimiento de términos no impone una decisión de fondo; la situación se define según las pruebas.')],
  'Ley 1098 de 2006, arts. 100 (mod. Ley 1878 de 2018) y 119, par.', lib='L1878', d=3, b=4, f='calculo', r='Juez que recibe por pérdida de competencia: dos meses; si no decide, al juez siguiente en turno.'),

 MQ('M41q06', 'En Valledupar, la madre de una niña de 2 años se opuso por escrito, en la etapa de pruebas, a que la declararan adoptable y pidió que la entregaran a su hermana. La defensora de familia declaró la adoptabilidad, nadie interpuso reposición y ordenó oficiar a la Registraduría para inscribirla en el libro de varios. La niña está en hogar sustituto desde hace cinco meses.',
  'Conforme al artículo 108 de la Ley 1098 de 2006 (mod. Ley 1878 de 2018) y al artículo 123 del mismo código, el procurador judicial de familia debe exigir que la defensora',
  ('remita el expediente al juez de familia para homologación, porque hubo oposición y sin ella la resolución no termina la patria potestad ni se inscribe', 'Si hay oposición en cualquier etapa, la declaratoria de adoptabilidad se homologa ante el juez de familia.'),
  [('inscriba de inmediato la resolución, porque la oposición solo obliga a homologar cuando se presenta mediante recurso de reposición en la audiencia de pruebas y fallo', 'La ley exige homologación si hubo oposición «en cualquier etapa», no solo por reposición.'),
   ('envíe el expediente al comité de adopciones, porque la oposición de la madre la resuelve el comité regional al estudiar la historia de la niña', 'El comité recibe la historia después de la inscripción; no resuelve oposiciones.'),
   ('revoque la adoptabilidad y entregue la niña a la tía, porque la oposición de la madre obliga a preferir siempre la ubicación en la familia extensa', 'La oposición no impone el resultado; obliga al control judicial de la decisión.')],
  'Ley 1098 de 2006, arts. 108 (mod. Ley 1878 de 2018, art. 8), 119 num. 1 y 123', lib='L1878', d=3, b=4, f='quesigue', r='Adoptabilidad con oposición en cualquier etapa: homologación judicial antes de inscribir.'),

 MQ('M41q07', 'En Quibdó, la defensora de familia abrió un PARD a tres hermanos de 3, 6 y 10 años porque viven con su madre en una vivienda sin agua potable y la madre, vendedora informal, no tiene ingresos fijos. Las valoraciones no muestran maltrato, los niños están escolarizados y vacunados, y la entrevista revela un vínculo afectivo fuerte. Como medida de urgencia los ubicó en hogar sustituto. Un vecino dice que «la casa es muy humilde».',
  'Con base en los artículos 22, 56 y 103 de la Ley 1098 de 2006 y en la sentencia T-741 de 2017, la actuación más ajustada del procurador judicial de familia es',
  ('pedir que se modifique la medida y se ubique a los niños con su madre, con apoyo del Sistema Nacional de Bienestar Familiar, porque la pobreza no justifica separarlos', 'La condición económica nunca da lugar a la separación; la carencia se atiende con apoyo estatal a la familia.'),
  [('avalar el hogar sustituto mientras la madre consigue un empleo estable, porque la falta de agua potable en la vivienda acredita por sí sola la vulneración del derecho a la salud', 'Ese razonamiento separa por pobreza, lo que el art. 22 prohíbe; el riesgo debe probarse con razones suficientes.'),
   ('interponer reposición contra el auto de apertura que ordenó la medida, porque las medidas de urgencia solo pueden discutirse por esa vía en el PARD', 'El auto de apertura no tiene recursos; la medida se modifica por la vía del art. 103.'),
   ('presentar de inmediato una tutela contra la defensora, porque las medidas provisionales de urgencia no tienen ningún mecanismo de revisión dentro del proceso', 'Dentro del PARD existen la modificación de la medida y la homologación; la tutela es subsidiaria.')],
  'Ley 1098 de 2006, arts. 22, 53, 56 (mod. Ley 1878) y 103 (mod. Ley 1878); Corte Constitucional, T-741 de 2017', lib='L1098', d=3, b=5, f='mejor', r='La pobreza no separa: se apoya a la familia y se modifica la medida.'),

 MQ('M41q08', 'El lunes 12 de abril de 2027 la comisaría de familia de Sogamoso recibió una llamada anónima sobre un niño de 5 años que permanecería solo y encerrado. El comisario dictó auto de verificación de derechos, pero su equipo hizo la visita y las valoraciones el 10 de mayo, por «exceso de casos». En la visita se halló al niño con quemaduras sin tratar. La comisaría tiene un solo psicólogo.',
  'Al revisar la actuación conforme al artículo 52 de la Ley 1098 de 2006 (mod. Ley 1878 de 2018), el procurador judicial de familia debe concluir que',
  ('la verificación debía hacerse a más tardar el 26 de abril, porque si el niño no está ante la autoridad no puede exceder de diez días, y hay mérito disciplinario', 'La verificación es inmediata y, si el niño no está presente, no puede pasar de diez días desde el conocimiento.'),
  [('la verificación fue oportuna, porque los diez días se cuentan desde que el equipo interdisciplinario tiene disponibilidad para practicar las valoraciones', 'El término corre desde el conocimiento de la amenaza, no desde la disponibilidad del equipo.'),
   ('la verificación fue oportuna, porque el plazo para verificar derechos es de un mes calendario cuando la denuncia es anónima y debe confirmarse', 'La ley no distingue según el origen de la noticia: diez días como máximo.'),
   ('la demora es irrelevante, porque el término de diez días es indicativo y su incumplimiento no tiene ninguna consecuencia mientras no venzan los seis meses del PARD', 'Incumplir los términos del restablecimiento es falta gravísima (art. 100, par. 4).')],
  'Ley 1098 de 2006, arts. 52 par. 2 y 100 par. 4 (mod. Ley 1878 de 2018); Ley 4 de 1913, art. 62', lib='L1878', d=3, b=4, f='calculo', r='Niño ausente: verificación en máximo diez días desde el conocimiento.'),

 MQ('M41q09', 'En Pereira, donde funcionan defensorías y comisarías, una niña de 12 años contó en el colegio que su padrastro la toca de noche; la orientadora además constató que el padrastro golpea con frecuencia a la madre, quien tiene un dictamen de lesiones. La defensora de familia abrió el PARD y la comisaría de familia, que ya tenía una medida de protección a favor de la madre, se declaró incompetente.',
  'Según el parágrafo 1 del artículo 5 de la Ley 2126 de 2021, el procurador judicial de familia debe sostener que la competencia para restablecer los derechos de la niña corresponde',
  ('al comisario de familia, porque además de la violencia sexual contra la niña hubo violencia contra un adulto del núcleo familiar, y la ley se la asigna', 'El numeral 4 del parágrafo 1 asigna al comisario los casos de violencia sexual con violencia contra adultos del núcleo.'),
  [('a la defensora de familia, porque la violencia sexual contra niños es siempre de su competencia exclusiva, sin importar que haya otras víctimas adultas en el mismo hogar', 'Esa es la regla general del numeral 3, pero el numeral 4 establece la excepción cuando también hay violencia contra adultos.'),
   ('al juez de familia, porque cuando dos autoridades administrativas concurren sobre un mismo hecho la competencia pasa directamente al juez', 'El juez resuelve el conflicto de competencia, pero mientras tanto conoce a prevención la primera autoridad; no asume el PARD.'),
   ('a la Fiscalía, porque la violencia sexual es un delito y la investigación penal desplaza el proceso administrativo de restablecimiento de derechos', 'La denuncia penal no desplaza el restablecimiento; ambos se adelantan.')],
  'Ley 2126 de 2021, art. 5, par. 1, nums. 3 y 4; Ley 1098 de 2006, art. 99, par. 1', lib='L2126', d=3, b=4, f='quien', r='Violencia sexual contra el niño + violencia contra adultos del núcleo: comisario.'),

 MQ('M41q10', 'Mismo caso de Pereira, con un cambio: el padrastro abusa sexualmente de la niña de 12 años, pero no hay violencia contra la madre; el hermano de 8 años, en cambio, sufre negligencia (no lo llevan al médico pese a una otitis crónica). La comisaría abrió un PARD por el hermano y la defensora uno por la niña. El rector del colegio pidió una sola autoridad.',
  'Conforme al parágrafo 1 del artículo 5 de la Ley 2126 de 2021, la intervención correcta del procurador judicial de familia es pedir que',
  ('la defensora asuma a los dos hermanos, porque conoce toda violencia sexual y la ley le asigna a los demás niños del núcleo víctimas de otras violencias', 'El numeral 3 da al defensor la violencia sexual y le atribuye los demás niños del mismo núcleo víctimas de violencias distintas.'),
  [('cada autoridad siga con su propio PARD, porque la negligencia del hermano es violencia en el contexto familiar y esta corresponde siempre al comisario de familia', 'La regla general cede ante la regla especial del numeral 3, que concentra a los hermanos en el defensor.'),
   ('el comisario asuma a los dos hermanos, porque la violencia ocurrió dentro del hogar y todo lo que sucede en la familia es competencia de la comisaría', 'Sin violencia contra adultos, la violencia sexual es del defensor (numerales 3 y 4).'),
   ('ambos procesos se suspendan hasta que el juez de familia resuelva el conflicto, porque la ley prohíbe actuar mientras se discute la competencia', 'En conflicto, la primera autoridad conoce a prevención; no se suspende la protección.')],
  'Ley 2126 de 2021, art. 5, par. 1, nums. 1 a 4; Ley 1098 de 2006, art. 99, par. 3', lib='L2126', d=3, b=4, f='contrastado', r='Solo violencia sexual: el defensor asume también a los hermanos víctimas de otras violencias.'),

 MQ('M41q11', 'El martes 6 de julio de 2027 una abuela acudió a la comisaría de familia de Zipaquirá a denunciar que su nieto de 9 años trabaja en una mina de carbón con un tío que no lo envía al colegio; no hay violencia familiar. El comisario le dijo que «eso es del ICBF» y el 16 de julio envió el escrito a la defensoría sin ver al niño ni dictar ninguna medida. El tío es minero artesanal con título.',
  'Según el parágrafo 2 del artículo 5 de la Ley 2126 de 2021, la conclusión del procurador judicial de familia sobre la actuación de la comisaría debe ser que el comisario',
  ('debió verificar derechos, abrir el PARD si era necesario, ordenar medidas y remitir a más tardar el 9 de julio; su remisión injustificada es sancionable', 'Quien conoce un caso ajeno verifica, protege y remite a más tardar al tercer día hábil siguiente al conocimiento.'),
  [('actuó bien, porque el trabajo infantil no es violencia familiar y la comisaría carece de toda facultad frente a casos de competencia del defensor', 'La ley obliga a la autoridad que conoce un caso ajeno a verificar y proteger antes de remitir.'),
   ('actuó bien en el fondo, aunque remitió tarde, porque el plazo para remitir un caso ajeno a otra autoridad es de diez días hábiles contados desde el reparto interno', 'El plazo es el tercer día hábil siguiente al conocimiento.'),
   ('debió asumir el PARD hasta su terminación, porque la autoridad que conoce primero un caso conserva la competencia aunque el asunto sea de otra', 'La primera autoridad verifica y protege, pero remite a la competente; solo en conflicto conoce a prevención.')],
  'Ley 2126 de 2021, art. 5, pars. 2 y 4; Ley 1098 de 2006, arts. 52 y 53', lib='L2126', d=3, b=4, f='cuando', r='Caso ajeno: verificar, proteger y remitir a más tardar al tercer día hábil.'),

 MQ('M41q12', 'En un municipio del Guaviare el ICBF tiene designado un defensor de familia itinerante que atiende dos días al mes; el resto del tiempo actúa la comisaría. El comisario adelantó un PARD de un niño de 3 años abandonado y, tras seis meses de búsqueda infructuosa de la familia, lo declaró en adoptabilidad. Nadie se opuso. El alcalde destacó la «agilidad» de la comisaría.',
  'De acuerdo con el artículo 98 de la Ley 1098 de 2006 y el parágrafo 3 del artículo 5 de la Ley 2126 de 2021, el procurador judicial de familia debe advertir que',
  ('el comisario carecía de competencia, porque hay defensor designado y, además, la adoptabilidad corresponde exclusivamente al defensor de familia', 'La subsidiaria solo opera si el ICBF no designó defensor, y en todo caso la adoptabilidad es exclusiva del defensor.'),
  [('la declaratoria es válida, porque cuando el defensor no atiende de manera permanente el comisario asume todas sus funciones, incluida la adoptabilidad', 'Aun en competencia subsidiaria, la adoptabilidad sigue reservada al defensor.'),
   ('la declaratoria es válida, porque al no haber oposición la resolución termina la patria potestad sin necesidad de examinar quién la profirió', 'La falta de oposición no sanea la falta de competencia funcional.'),
   ('la declaratoria es válida, pero debe homologarse ante el juez de familia porque toda adoptabilidad dictada por un comisario requiere homologación', 'La ley no prevé homologar adoptabilidades del comisario: simplemente no puede dictarlas.')],
  'Ley 1098 de 2006, art. 98; Ley 2126 de 2021, art. 5, par. 3', lib='L1098', d=3, b=5, f='quien', r='La adoptabilidad es solo del defensor; la subsidiaria del comisario opera si no hay defensor designado.'),

 MQ('M41q13', 'En Tunja la defensora conoció el 18 de enero de 2027 la vulneración de los derechos de una niña de 8 años y la declaró en vulneración por fallo ejecutoriado el 18 de mayo de 2027, con ubicación en medio familiar y seguimiento. Al vencer el seguimiento inicial lo prorrogó por resolución motivada hasta el 18 de mayo de 2028. Ese día dictó otra prórroga de dos meses «para observar la adaptación escolar».',
  'De acuerdo con el artículo 103 de la Ley 1098 de 2006 (mod. Ley 1878 de 2018), el procurador judicial de familia debe sostener que la segunda prórroga',
  ('es improcedente, porque la ley admite una sola prórroga de hasta seis meses; vencida sin decisión de fondo, hay pérdida de competencia y decide el juez', 'El seguimiento dura seis meses, prorrogables una vez hasta seis más; superado el término, la pérdida de competencia es inmediata.'),
  [('es válida, porque con ella el proceso llega al 18 de julio de 2028 y la única limitación legal es no superar los dieciocho meses contados desde el conocimiento de los hechos', 'El tope de dieciocho meses no autoriza prórrogas adicionales: la prórroga es una sola, de hasta seis meses.'),
   ('es válida, porque el seguimiento de una ubicación en medio familiar no tiene límite temporal mientras la niña permanezca con su familia', 'El seguimiento tiene término legal en todo caso: seis meses más una prórroga excepcional.'),
   ('es válida, siempre que se notifique personalmente a los padres, porque la falta de notificación personal es lo único que vicia una prórroga del seguimiento', 'La prórroga se notifica por estado; el problema es que la ley no permite una segunda.')],
  'Ley 1098 de 2006, art. 103 (mod. Ley 1878 de 2018, art. 6)', lib='L1878', d=3, b=5, f='calculo', r='Seguimiento: 6 meses + una prórroga de hasta 6; tope de 18 meses; nada más.'),

 MQ('M41q14', 'El lunes 3 de mayo de 2027 la Policía de Infancia y Adolescencia encontró en el terminal de Yopal a un niño de 6 años perdido. El defensor de familia, al no aparecer los padres, lo ubicó ese día en un hogar de paso. El 21 de mayo el niño seguía allí porque «no había cupo en hogar sustituto»; la madre apareció el 20 de mayo con documentos. El 10 de mayo fue festivo.',
  'Al revisar la medida con base en el artículo 57 de la Ley 1098 de 2006, el procurador judicial de familia debe advertir que',
  ('el hogar de paso debía cesar el 14 de mayo, porque no puede exceder de ocho días hábiles, plazo en el que el defensor debía decretar otra medida', 'El hogar de paso es transitorio: máximo ocho días hábiles, dentro de los cuales se decreta otra medida.'),
  [('la medida sigue vigente, porque el hogar de paso dura hasta que se consiga cupo en un hogar sustituto, sin término legal mientras se busque a la familia del niño', 'La ley fija un máximo de ocho días hábiles; la falta de cupo no lo extiende.'),
   ('la medida vencía el 11 de mayo, porque los ocho días del hogar de paso son calendario y se cuentan desde el día en que el niño fue ubicado', 'Son ocho días hábiles; descontando el festivo del 10 de mayo, vencían el 14.'),
   ('la medida sigue vigente, porque el hogar de paso puede prolongarse hasta seis meses, que es el plazo legal para buscar a los parientes del niño', 'Los seis meses son para la búsqueda de parientes y el PARD, no para el hogar de paso.')],
  'Ley 1098 de 2006, arts. 56 y 57; Ley 4 de 1913, art. 62', lib='L1098', d=2, b=3, f='calculo', r='Hogar de paso: máximo ocho días hábiles; luego, otra medida.'),
]

QS += [
 MQ('M41q15', 'En Funza, dentro de un PARD por negligencia leve, la defensora de familia citó a los padres separados de un niño de 7 años a conciliar custodia, alimentos y visitas; la conciliación fracasó y el martes 1 de junio de 2027 fijó por resolución motivada la custodia provisional en la madre y una cuota a cargo del padre. El padre pidió el martes 8 de junio que se presentara la demanda ante el juez; la defensora respondió que «su resolución es definitiva».',
  'De acuerdo con el parágrafo 3 del artículo 52 de la Ley 1098 de 2006 (mod. Ley 1878 de 2018), el procurador judicial de familia debe sostener que la defensora',
  ('debe presentar la demanda ante el juez, porque las obligaciones que fijó son provisionales y el padre lo pidió dentro de los cinco días siguientes', 'Fracasada la conciliación, el funcionario fija obligaciones provisionales y, si una parte lo pide en cinco días, presenta la demanda ante el juez.'),
  [('tiene razón, porque fracasada la conciliación dentro del PARD la resolución de custodia y alimentos hace tránsito a cosa juzgada y solo se revisa por tutela', 'La resolución fija obligaciones provisionales; no hace tránsito a cosa juzgada.'),
   ('debe rechazar la solicitud, porque el plazo de cinco días se cuenta en días calendario y venció el 6 de junio, antes de la petición del padre', 'Los días de la ley son hábiles (Ley 4 de 1913, art. 62); con el festivo del 7 de junio, el plazo iba hasta el 9.'),
   ('debe remitir el PARD completo al juez de familia, porque la petición de una parte sobre alimentos hace perder la competencia administrativa', 'La petición solo obliga a presentar la demanda sobre las obligaciones provisionales; el PARD sigue.')],
  'Ley 1098 de 2006, art. 52, par. 3, y art. 100, par. 1 (mod. Ley 1878 de 2018); Ley 4 de 1913, art. 62', lib='L1878', d=3, b=4, f='cuando', r='Conciliación fallida en el PARD: obligaciones provisionales; demanda si una parte la pide en cinco días.'),

 MQ('M41q16', 'En Ibagué, el comisario de familia declaró en vulneración a un niño de 11 años y lo ubicó con su abuela paterna en otro municipio, separándolo de su madre. En el expediente no hay entrevista del niño: el auto de apertura la ordenó, pero se omitió «porque es muy pequeño para opinar». La madre no interpuso recurso. El procurador judicial de familia está dentro del término para manifestar inconformidad.',
  'Con apoyo en los artículos 26 y 99 de la Ley 1098 de 2006 y en el artículo 100 del mismo código, la intervención más ajustada del procurador es',
  ('manifestar inconformidad con razones para que el juez homologue, porque se omitió escuchar al niño, cuya opinión debía conocerse y tenerse en cuenta', 'El derecho a ser escuchado (art. 26) y la entrevista (art. 99) son garantías del debido proceso; el control es la homologación.'),
  [('pedir al juez que entregue al niño a quien él elija, porque la opinión de un niño de 11 años es vinculante para la autoridad en las decisiones de ubicación', 'La opinión se tiene en cuenta, pero no es vinculante: decide la autoridad con base en el interés superior.'),
   ('abstenerse de intervenir, porque la entrevista del niño es una prueba facultativa que la autoridad decreta solo si la considera conducente', 'La entrevista es un contenido obligatorio del auto de apertura y concreta el derecho a ser escuchado.'),
   ('solicitar al comisario que anule el fallo, porque las nulidades por omisión de pruebas pueden decretarse en cualquier momento después de la sentencia', 'La nulidad administrativa solo procede antes de vencer los seis meses; dictado el fallo, la vía es la homologación.')],
  'Ley 1098 de 2006, arts. 26, 95 par., 99 num. 3 y 100 (mod. Ley 1878 de 2018)', lib='L1098', d=3, b=5, f='mejor', r='El niño tiene derecho a ser escuchado; su opinión se tiene en cuenta, no decide.'),

 MQ('M41q17', 'En Melgar, la defensora de familia abrió un PARD a favor de una adolescente de 15 años que dejó de asistir al colegio y ordenó como medida provisional de urgencia su vinculación a un programa de atención especializada. El padre interpuso recurso de reposición contra el auto de apertura y la defensora suspendió el trámite para resolverlo. La adolescente vive con una tía.',
  'Según el artículo 99 de la Ley 1098 de 2006 (mod. Ley 1878 de 2018), el procurador judicial de familia debe advertir a la defensora que',
  ('el recurso no procede, porque contra el auto de apertura del PARD no cabe recurso alguno, y el trámite debe continuar sin ninguna suspensión', 'El auto de apertura se dicta mediante auto contra el cual no procede recurso alguno.'),
  [('debe resolver la reposición en diez días, porque es el término legal para decidir los recursos contra los autos dictados dentro del PARD', 'Los diez días son para la reposición contra el fallo, no para un auto sin recursos.'),
   ('debe conceder el recurso en apelación ante el juez de familia, porque las medidas provisionales de urgencia afectan derechos y tienen doble instancia', 'Las medidas provisionales no tienen apelación; se modifican según el art. 103.'),
   ('debe tramitar el recurso, porque el padre puede impugnar el auto de apertura dentro de los cinco días del traslado, que es el único momento para hacerlo', 'En el traslado se pide y aporta pruebas; no se recurre el auto de apertura.')],
  'Ley 1098 de 2006, arts. 99 y 100 (mod. Ley 1878 de 2018, arts. 3 y 4)', lib='L1878', d=2, b=3, f='quepasa', r='El auto de apertura del PARD no tiene recursos.'),

 MQ('M41q18', 'En Santa Marta, la defensora de familia abrió un PARD por una bebé de 3 meses dejada en un hospital; no se conoce la identidad de los padres. Ordenó publicar la citación en un periódico local por un día y, sin publicarla en la página del ICBF ni en otros medios, declaró la adoptabilidad. No hubo oposición. El hospital aportó la historia clínica y fotos de la bebé.',
  'De acuerdo con el artículo 102 de la Ley 1098 de 2006 (mod. Ley 1878 de 2018), el procurador judicial de familia que revisa el expediente debe concluir que',
  ('la citación fue indebida, porque debía publicarse en la página del ICBF por cinco días y en medios masivos, y se entiende surtida a los cinco días siguientes', 'La citación de personas desconocidas exige publicación en la página del ICBF y en medios masivos; es una garantía para los padres.'),
  [('la citación fue suficiente, porque cuando se desconoce la identidad de los padres basta un aviso en un diario de amplia circulación durante un solo día', 'La ley exige la página del ICBF por cinco días y difusión en medios masivos.'),
   ('la citación era innecesaria, porque si se desconoce la identidad de los padres la ley permite declarar la adoptabilidad sin intentar ninguna notificación', 'La ley regula expresamente cómo citar a quien no se conoce: no la suprime.'),
   ('la citación fue indebida, pero el vicio quedó saneado porque nadie se opuso dentro del proceso y la falta de oposición convalida cualquier defecto de notificación', 'Quien no fue debidamente citado no pudo oponerse; su silencio no sanea la falta de citación.')],
  'Ley 1098 de 2006, arts. 102 y 108 (mod. Ley 1878 de 2018, arts. 5 y 8)', lib='L1878', d=3, b=4, f='quepasa', r='Padres desconocidos: página del ICBF cinco días y medios masivos; notificación surtida a los cinco días.'),

 MQ('M41q19', 'En Cartagena, una mujer de 22 años dio ante el defensor de familia, el martes 18 de mayo de 2027, su consentimiento libre e informado para la adopción de su hijo recién nacido. El viernes 18 de junio de 2027 se presentó a revocarlo. El defensor lo rechazó porque «el mes legal son treinta días y vencieron el 17 de junio». La familia paterna no ha comparecido.',
  'Según el artículo 66 de la Ley 1098 de 2006 y las reglas de cómputo de plazos de meses, el procurador judicial de familia debe sostener que la revocatoria',
  ('fue oportuna, porque el plazo de un mes se computa según el calendario y vencía el 18 de junio, mismo día del mes siguiente', 'El consentimiento puede revocarse dentro del mes siguiente; los plazos de meses se cuentan por el calendario.'),
  [('fue extemporánea, porque el mes del artículo 66 equivale a treinta días calendario contados desde el día siguiente al consentimiento', 'Los plazos de meses se computan según el calendario, no como treinta días.'),
   ('fue extemporánea, porque el consentimiento para la adopción es irrevocable una vez otorgado ante el defensor de familia con la asesoría legal', 'La ley permite revocarlo dentro del mes; lo irrevocable es la adopción ya decretada.'),
   ('era innecesaria, porque el consentimiento de una madre mayor de edad solo produce efectos cuando el juez de familia lo homologa', 'El consentimiento produce efectos sin homologación; puede revocarse dentro del mes.')],
  'Ley 1098 de 2006, arts. 61 y 66; Ley 4 de 1913, arts. 59 y 62', lib='L1098', d=3, b=4, f='calculo', r='Consentimiento para adopción: revocable dentro del mes, contado por el calendario.'),

 MQ('M41q20', 'En Cúcuta, un joven de 15 años fue capturado por hurto con violencia ocurrido cuando tenía 13 años y 10 meses, según su registro civil. El fiscal delegado ante los jueces penales para adolescentes pidió audiencia de imputación porque «hoy ya tiene más de 14». La madre trabaja en un almacén de cadena y el joven repite curso.',
  'De acuerdo con los artículos 139, 142 y 143 de la Ley 1098 de 2006, la intervención del procurador judicial en la audiencia debe ser',
  ('oponerse a la imputación, porque el SRPA atiende a la edad al momento del hecho y a los menores de catorce solo se les aplican medidas de restablecimiento', 'El sistema rige para quienes tenían entre 14 y 18 años al cometer el hecho; los menores de 14 no son juzgados.'),
  [('avalar la imputación, porque la responsabilidad penal del adolescente se determina por la edad que tiene al momento de la audiencia de imputación', 'La edad relevante es la del momento del hecho, no la de la imputación.'),
   ('avalar la imputación, pero pedir que la sanción sea solo amonestación, porque a quien tenía 13 años al momento del hecho se le aplica la sanción más leve del sistema', 'Quien tenía 13 años no es juzgado: no se le impone ninguna sanción del SRPA.'),
   ('pedir que el caso pase a la justicia ordinaria de adultos, porque el hurto con violencia excluye la aplicación del sistema diferenciado para adolescentes', 'Ninguna conducta lleva a un menor de 18 a la justicia de adultos; a uno de 13, ni siquiera al SRPA.')],
  'Ley 1098 de 2006, arts. 139, 142 y 143', lib='L1098', d=3, b=4, f='quepasa', r='SRPA: cuenta la edad al momento del hecho; menor de 14: solo restablecimiento.'),

 MQ('M41q21', 'En Armenia, un adolescente de 16 años y 6 meses fue declarado responsable de un delito cuya pena mínima en el Código Penal es de cuatro años de prisión; aceptó cargos, estudia y vive con su madre. La jueza penal para adolescentes anunció que le impondrá privación de la libertad en centro de atención especializada por dos años, «para que aprenda». El defensor de familia guardó silencio.',
  'Conforme a los artículos 161, 179 y 187 de la Ley 1098 de 2006, el procurador judicial, en la audiencia de imposición de sanción, debe sostener que',
  ('la privación de libertad no procede, porque para quien tiene entre 16 y 18 años exige un delito con pena mínima de seis años o más, y cabe otra sanción', 'La privación de libertad es excepcional y pedagógica; para 16-18 años exige pena mínima de seis años o más.'),
  [('la privación de libertad procede por dos años, porque a partir de los 16 años la jueza puede imponerla por cualquier delito doloso hasta por cinco años', 'La edad no basta: se requiere además que la pena mínima del delito sea o exceda de seis años.'),
   ('la privación de libertad procede, pero solo por un año, porque la aceptación de cargos obliga a imponer el mínimo legal de la sanción más grave del sistema', 'Sin pena mínima de seis años, la privación no procede ni siquiera por el mínimo.'),
   ('la privación de libertad procede, porque la jueza puede elegir libremente entre las sanciones del artículo 177 según la finalidad educativa que persiga', 'La elección se sujeta a los criterios del art. 179 y a los requisitos especiales del art. 187.')],
  'Ley 1098 de 2006, arts. 161, 177, 179 y 187 (mod. Ley 1453 de 2011, art. 90)', lib='L1098', d=3, b=5, f='mejor', r='Privación de libertad a los 16-18: solo con pena mínima de seis años o más.'),

 MQ('M41q22', 'En Barrancabermeja, una adolescente que tenía 15 años al cometer una extorsión fue sancionada con cuatro años de privación de la libertad en centro de atención especializada. Al año, su defensor pidió que se le reconociera redención por los estudios cursados en el centro y que se le descontara ese tiempo de la sanción, alegando además su buen comportamiento. La víctima es un comerciante del barrio.',
  'De acuerdo con el artículo 187 de la Ley 1098 de 2006 (mod. Ley 1453 de 2011), frente a esa petición el procurador judicial debe sostener que',
  ('no cabe la redención, porque en la extorsión la privación de dos a ocho años exige cumplir todo el tiempo impuesto, sin beneficios para redimir', 'En los delitos del inciso segundo del art. 187 la sanción se cumple totalmente y la ley excluye los beneficios de redención.'),
  [('procede la redención por estudio, porque en el SRPA todas las sanciones privativas admiten los beneficios de redención previstos para adultos', 'La ley excluye expresamente los beneficios para redimir en estos delitos.'),
   ('procede la redención, pero solo después de cumplida la mitad de la sanción, porque así se aplica a los adultos condenados por extorsión', 'No se trata de cuándo: en estos delitos no hay redención en ningún momento.'),
   ('procede la redención, porque a quien tenía 15 años no puede imponérsele privación de la libertad y todo descuento favorece la legalidad', 'Desde los 14 años procede la privación en homicidio doloso, secuestro, extorsión y agravados sexuales.')],
  'Ley 1098 de 2006, arts. 178 y 187 (mod. Ley 1453 de 2011, art. 90)', lib='L1098', d=3, b=4, f='mejor', r='Homicidio doloso, secuestro, extorsión, agravados sexuales: 2 a 8 años, sin redención.'),

 MQ('M41q23', 'En Caucasia, un adolescente de 17 años fue declarado responsable de concierto para delinquir y porte de armas. En el juicio quedó probado con testimonios y el informe del ICBF que a los 13 años fue reclutado por un grupo armado ilegal, del que se fugó hace dos meses. La fiscal pide privación de libertad porque los delitos tienen pena mínima superior a seis años. Su abuela vive en Turbo.',
  'Conforme al artículo 187 de la Ley 1098 de 2006 y a la finalidad del artículo 140, la posición del procurador judicial en la audiencia de sanción debe ser',
  ('oponerse a la privación de libertad, porque no se aplica al adolescente víctima de reclutamiento ilícito, y pedir una sanción pedagógica con apoyo familiar', 'La ley excluye la privación de la libertad cuando el adolescente fue víctima del reclutamiento ilícito.'),
  [('apoyar la privación de libertad por uno a cinco años, porque tiene más de 16 años y los delitos por los que responde tienen pena mínima superior a seis años', 'Ese es el inciso general, pero rige la excepción del reclutamiento ilícito.'),
   ('pedir que se le declare inimputable, porque el reclutamiento ilícito elimina la capacidad de comprender la ilicitud y excluye toda sanción del SRPA', 'La ley no lo declara inimputable: impide la privación de libertad, no las demás sanciones.'),
   ('apoyar la privación de libertad, pero en un centro para adultos, porque el reclutamiento lo vincula con delitos de grupos armados que exceden el SRPA', 'Los adolescentes nunca se recluyen con adultos (art. 162).')],
  'Ley 1098 de 2006, arts. 140, 162 y 187 (mod. Ley 1453 de 2011)', lib='L1098', d=3, b=5, f='quepasa', r='Víctima de reclutamiento ilícito: no hay privación de la libertad.'),

 MQ('M41q24', 'En Popayán, el juez de control de garantías decretó el jueves 7 de octubre de 2027 el internamiento preventivo de un adolescente de 17 años investigado por homicidio doloso, por peligro para los testigos. El 7 de febrero de 2028 lo prorrogó por un mes con motivación. El martes 14 de marzo de 2028 el juicio no había terminado y el adolescente seguía internado.',
  'De acuerdo con el artículo 181 de la Ley 1098 de 2006, el procurador judicial que vigila el proceso debe pedir que',
  ('cese el internamiento y se sustituya por otra medida, porque el máximo de cuatro meses más un mes de prórroga venció el 7 de marzo sin sentencia', 'El internamiento preventivo no puede exceder de cuatro meses, prorrogable un mes; vencido sin sentencia, el juez lo hace cesar y lo sustituye.'),
  [('se mantenga el internamiento hasta la sentencia, porque en el homicidio doloso el término del internamiento preventivo se amplía hasta ocho años', 'Los ocho años son el máximo de la sanción, no del internamiento preventivo.'),
   ('se prorrogue otra vez por un mes, porque la prórroga motivada puede repetirse mientras subsista el peligro para los testigos del proceso', 'La ley autoriza una sola prórroga de un mes.'),
   ('se mantenga el internamiento, porque el término se suspende mientras se practican las pruebas del juicio oral y luego se descuenta de la sanción definitiva', 'La ley no prevé suspensión del término; lo que se descuenta es el internamiento de la sanción final.')],
  'Ley 1098 de 2006, arts. 179 par. 1 y 181', lib='L1098', d=3, b=4, f='calculo', r='Internamiento preventivo: 4 meses + 1 de prórroga; sin sentencia, cesa.'),

 MQ('M41q25', 'En Florencia, la fiscal pidió el internamiento preventivo de una adolescente de 17 años investigada por un delito cuya pena mínima es de tres años de prisión, porque «no tiene arraigo y podría evadirse». La adolescente vive en una finca con su padre, quien se comprometió a presentarla. Es su primera investigación.',
  'Según el artículo 181 de la Ley 1098 de 2006, en concordancia con el artículo 187, el procurador judicial en la audiencia debe sostener que el internamiento preventivo',
  ('no procede, porque solo cabe cuando por la gravedad del delito sería admisible la privación de libertad, y una pena mínima de tres años no lo permite', 'El parágrafo 1 del art. 181 limita el internamiento a los casos en que sería admisible la privación de libertad como sanción.'),
  [('procede, porque el riesgo de evasión es causal suficiente para decretarlo frente a cualquier delito cuando el adolescente carece de arraigo', 'Las causales se suman al requisito de gravedad: sin delito que admita privación, no hay internamiento.'),
   ('procede, pero solo por dos meses, porque cuando el delito es menos grave el juez de garantías debe reducir a la mitad el término máximo de cuatro meses', 'La ley no prevé esa reducción: simplemente no procede.'),
   ('no procede, porque el internamiento preventivo solo puede decretarse después del juicio oral, cuando ya está probada la responsabilidad', 'Procede antes de la audiencia de juicio, como último recurso, si se cumplen sus requisitos.')],
  'Ley 1098 de 2006, arts. 181 par. 1 y 187', lib='L1098', d=3, b=4, f='contrastado', r='Sin delito que admita privación de libertad, no hay internamiento preventivo.'),

 MQ('M41q26', 'En Barranquilla, un joven sancionado a los 17 años con privación de la libertad en centro de atención especializada cumplió 18 años y le falta un año de sanción. La directora del centro pidió al juez trasladarlo a un establecimiento del INPEC «porque ya es adulto». El joven estudia el bachillerato en el centro.',
  'De acuerdo con el parágrafo del artículo 187 de la Ley 1098 de 2006, el procurador judicial debe oponerse al traslado porque',
  ('quien cumple 18 años durante la sanción la termina en el centro de atención especializada, separado físicamente de los menores', 'La ley ordena terminar la sanción en el CAE, con separación física al interior del centro.'),
  [('el traslado solo procede si el joven lo solicita, ya que al cumplir 18 años puede escoger entre el centro especializado y el establecimiento del INPEC', 'La ley no da esa opción: la sanción se termina en el CAE.'),
   ('la sanción se extingue al cumplir los 18 años y el joven debe quedar en libertad, pues el SRPA no puede ejecutarse sobre adultos', 'La sanción continúa hasta su terminación; no se extingue por la mayoría de edad.'),
   ('el traslado al INPEC solo procede cuando la sanción que resta por cumplir es mayor de dos años, y en este caso falta únicamente uno', 'La ley no fija ese umbral: en todo caso se termina en el CAE.')],
  'Ley 1098 de 2006, arts. 162 y 187, par. (mod. Ley 1453 de 2011)', lib='L1098', d=2, b=3, f='quepasa', r='Cumple 18 durante la sanción: la termina en el CAE, separado de los menores.'),

 MQ('M41q27', 'En Arauca, un adolescente de 15 años aceptó cargos por daño en bien ajeno a una escuela. La jueza le impuso prestación de servicios a la comunidad por diez meses, doce horas semanales de lunes a viernes en horario escolar, «para que repare a la escuela». La rectora ofreció en cambio tareas los sábados. El adolescente estudia en jornada de la mañana.',
  'Conforme a los artículos 178, 179 y 184 de la Ley 1098 de 2006, el procurador judicial debe pedir que la sanción se ajuste porque',
  ('excede el tope de seis meses y de ocho horas semanales, y afecta la jornada escolar, cuando debe cumplirse preferiblemente en fines de semana', 'La prestación de servicios a la comunidad dura máximo seis meses, hasta ocho horas semanales, sin afectar la escuela.'),
  [('la prestación de servicios a la comunidad es improcedente para adolescentes de 15 años, a quienes solo puede imponerse amonestación o reglas de conducta', 'La ley no limita esta sanción por edad dentro del SRPA.'),
   ('la aceptación de cargos obliga a imponer solo amonestación, porque es la única sanción compatible con el reconocimiento de responsabilidad', 'La aceptación de cargos es un criterio (art. 179), no una regla que imponga una sanción determinada.'),
   ('la sanción debe convertirse en privación de libertad sustituible, porque el daño a una escuela pública es un delito contra el patrimonio del Estado y es más grave', 'La privación exige los requisitos del art. 187; el daño en bien ajeno descrito no los cumple.')],
  'Ley 1098 de 2006, arts. 178, 179 y 184', lib='L1098', d=3, b=4, f='mejor', r='Servicios a la comunidad: máximo seis meses, ocho horas semanales, sin afectar la escuela.'),

 MQ('M41q28', 'En Buenaventura, una defensora abrió en 2026 un PARD a un niño con discapacidad múltiple y, al acercarse los seis meses, aplicó la excepción de inconstitucionalidad para extender el proceso «hasta nueva orden». Un año después, la regional del ICBF remitió el expediente al juez de familia por pérdida de competencia, pero el juez lo devolvió diciendo que «los términos no han corrido por la excepción aplicada». El niño sigue en un hogar gestor.',
  'Con base en los artículos 100 y 103 de la Ley 1098 de 2006 y en el razonamiento de la Sala de Consulta del Consejo de Estado en el radicado 2021-00009, el procurador judicial de familia debe sostener que',
  ('la excepción tiene efectos solo entre las partes, no suspende los términos ni ata al juez, y este debe asumir sin que se levanten las medidas', 'La excepción de inconstitucionalidad no saca la norma del ordenamiento; la pérdida de competencia opera y no levanta las medidas.'),
  [('la excepción aplicada por la defensora tiene efectos generales y obliga al juez a respetar la extensión del proceso hasta que la defensora decida', 'Sus efectos son relativos, inter partes; no obligan a otras autoridades.'),
   ('el juez actuó bien, pero el proceso debe archivarse porque al aplicar la excepción la defensora ya no podía mantener ninguna medida de restablecimiento', 'La pérdida de competencia no termina el proceso ni levanta las medidas: alguien debe decidir.'),
   ('el juez actuó bien, porque la discapacidad del niño suspende por sí sola los términos del PARD hasta que cese su condición médica', 'La ley no establece esa suspensión automática; los términos legales siguen corriendo.')],
  'Ley 1098 de 2006, arts. 100 y 103 (mod. Ley 1878 de 2018); Consejo de Estado, Sala de Consulta, rad. 2021-00009', lib='CE21_0009', d=3, b=5, f='mejor', r='La excepción de inconstitucionalidad no detiene los términos ni ata al juez.'),
]

PACK = MOD('M41', '41', 'Infancia y adolescencia: protección integral, restablecimiento de derechos y SRPA',
  'Ley 1098 de 2006 con la Ley 1878 de 2018 y la Ley 2126 de 2021: principios, autoridades, PARD y sus términos, homologación, medidas, adoptabilidad y responsabilidad penal de adolescentes',
  '#FFF0D9', 'oficial', [5, 9, 10, 11],
  'Procuradurías judiciales para la defensa de los derechos de la infancia, la adolescencia y la familia · Funciones 5, 9, 10 y 11', 4,
  LECC, MAPA, QS, FICHAS)

EX = {
'M41q01': '''**La regla.** La situación jurídica del niño debe definirse, declarando vulneración o adoptabilidad, dentro de los **seis meses** siguientes al **conocimiento** de la presunta amenaza o vulneración; el término es **improrrogable** y no puede extenderse ni por actuación administrativa ni judicial. Vencido, la autoridad **pierde competencia** y remite el expediente al juez de familia dentro de los **tres días** siguientes; el juez decide en dos meses (Ley 1098, art. 100, mod. Ley 1878 de 2018, art. 4).

**Interpretación.** El reloj no arranca con el auto de apertura sino con el reporte. Y la pérdida de competencia no extingue el proceso ni levanta las medidas: el juez sigue desde la etapa en que está (Consejo de Estado, Sala de Consulta, rad. 2021-00009).

**Paso a paso.** Conocimiento: miércoles 3 de febrero de 2027. Seis meses por el calendario: martes **3 de agosto de 2027**. El 5 de agosto la defensora ya no tenía competencia; la remisión debió hacerse dentro de los tres días hábiles siguientes al vencimiento (4, 5 y 6 de agosto).

**En este caso.** La audiencia del 20 de agosto sería dictada por autoridad sin competencia: el procurador exige la remisión al juez de familia.

**Las trampas.** La «prórroga de dos meses» existía en el texto anterior a la Ley 1878. Contar desde la apertura (3 de junio) da el 3 de diciembre, fecha falsa. Pedir la nulidad total y el levantamiento de medidas desprotege a los niños. El oficio del padre es relleno.''',
'M41q02': '''**La regla.** La subsanación de los yerros del trámite se hace mediante **auto que decrete la nulidad de la actuación específica**, siempre que se evidencien **antes del vencimiento** del término para definir la situación jurídica (Ley 1098, art. 100, par. 2). Las causales son las del Código General del Proceso y se decretan por **auto motivado susceptible de reposición** (par. 5).

**Interpretación.** La ley quiere que la autoridad administrativa corrija a tiempo sus propios errores, sin desbaratar todo el proceso: se anula solo lo afectado por el vicio (aquí, lo que dependía de la citación de la madre).

**Paso a paso.** Conocimiento y apertura: 11 de mayo de 2027. Los seis meses vencen el 11 de noviembre de 2027. El yerro se advirtió el 30 de julio: dentro del término.

**En este caso.** El procurador respalda que el comisario anule la actuación afectada, cite en debida forma a la madre y continúe, cuidando que la decisión de fondo llegue antes del 11 de noviembre.

**Las trampas.** No es el juez quien anula mientras corre el término. La indebida notificación no es causal de pérdida de competencia. Anular «todo» desde la apertura excede la regla de la actuación específica. La petición de celeridad de la abuela es relleno que empuja a celebrar una audiencia viciada.''',
'M41q03': '''**La regla.** La nulidad administrativa solo procede si el yerro se evidencia **antes** del vencimiento de los seis meses (Ley 1098, art. 100, pars. 2 y 5). Vencido el término sin decisión, la autoridad **pierde competencia** y el asunto pasa al juez de familia (art. 100 y art. 119, num. 4).

**Interpretación.** Una nulidad no reinicia el término: los seis meses son improrrogables y no pueden extenderse por ninguna actuación administrativa o judicial. Permitir anular después equivaldría a una prórroga encubierta.

**Paso a paso.** Conocimiento: 11 de mayo de 2027. Vencimiento: 11 de noviembre de 2027. El yerro se advirtió el 16 de noviembre, cinco días después: el comisario ya no era competente.

**En este caso.** El procurador sostiene que el auto de nulidad lo profirió autoridad sin competencia y que el expediente debe ir al juez de familia, quien podrá sanear la falta de citación de la madre y definir la situación jurídica en dos meses.

**Las trampas.** Es el caso contrastado del anterior: cambia solo la fecha en que se advierte el vicio, y cambia la autoridad que lo corrige. Archivar el proceso dejaría a la niña sin decisión. Las constancias escolares de la abuela son relleno.''',
'M41q04': '''**La regla.** Ejecutoriado el fallo, el expediente se remite al juez de familia para **homologarlo** si, dentro de los **quince días** siguientes a la ejecutoria, **alguna de las partes o el Ministerio Público** manifiesta su inconformidad; el Ministerio Público la expresa **con las razones** en que funda su oposición. El juez resuelve en **veinte días** (Ley 1098, art. 100, mod. Ley 1878). Los procuradores judiciales de familia pueden **impugnar** las decisiones (art. 95, par.).

**Interpretación.** Los días de la ley son hábiles (Ley 4 de 1913, art. 62). La providencia dictada en audiencia sin recurso queda ejecutoriada ese día. Además, para niños indígenas la primera opción de hogar sustituto es una familia indígena (art. 59, mod. Ley 2229 de 2022), lo que da razones de fondo al escrito.

**Paso a paso.** Ejecutoria: lunes 1 de marzo de 2027. Quince días hábiles desde el 2 de marzo, descontando el festivo del lunes 22: el plazo vence el **martes 23 de marzo**.

**En este caso.** El escrito del procurador fue oportuno y la defensora debe remitir el expediente al juez de familia.

**Las trampas.** Los «cinco días» son del texto anterior a la Ley 1878. No hay apelación ante el director regional. La tutela no reemplaza la homologación, para la cual el Ministerio Público está expresamente legitimado.''',
'M41q05': '''**La regla.** Cuando el juez de familia recibe el expediente por pérdida de competencia de la autoridad administrativa, debe resolver en un término **máximo de dos meses**; si no lo hace, **pierde competencia**, remite **inmediatamente** el expediente al juez de familia que le sigue en turno y se pone en conocimiento del **Consejo Superior de la Judicatura** (Ley 1098, art. 100, mod. Ley 1878). El art. 119 (par.) ordena tramitar estos asuntos con prelación.

**Interpretación.** El término del juez, como el de la autoridad administrativa, no se suspende por pruebas de oficio. La competencia perdida no vuelve a la comisaría.

**Paso a paso.** Recibo: jueves 15 de abril de 2027. Dos meses por el calendario: martes **15 de junio de 2027**. El 20 de julio el juez llevaba más de un mes sin competencia.

**En este caso.** El procurador, que debe intervenir en defensa de los derechos del adolescente, pide la remisión inmediata al siguiente juez en turno y que se informe al Consejo Superior de la Judicatura.

**Las trampas.** Devolver a la comisaría o cerrar el proceso por vencimiento son salidas sin base legal. El deseo de la madre de recibir al hijo es un argumento de fondo, no de competencia.''',
'M41q06': '''**La regla.** Si dentro del proceso se presenta **oposición** a la declaratoria de adoptabilidad, **en cualquier etapa** o en la oportunidad del art. 100, el defensor de familia **remite el expediente al juez de familia para su homologación**; solo si no hay oposición la resolución termina la patria potestad y se inscribe de inmediato (Ley 1098, art. 108, mod. Ley 1878, art. 8). La homologación se dicta de plano (art. 123) y es de única instancia (art. 119, num. 1).

**Interpretación.** La oposición de la madre no tiene que vestirse de recurso: basta que exista en el proceso. Su efecto es procesal: abrir el control judicial, no imponer el resultado.

**En este caso.** La madre se opuso por escrito en la etapa de pruebas. Aunque no interpuso reposición, la defensora no puede inscribir la resolución; debe remitir el expediente para homologación, y el procurador puede presentar ante el juez sus razones sobre la ubicación con la tía.

**Las trampas.** El comité de adopciones recibe la historia **después** de la inscripción. Revocar la adoptabilidad porque hubo oposición confunde control con decisión. Los cinco meses en hogar sustituto son un dato de contexto.''',
'M41q07': '''**La regla.** Los niños solo pueden ser separados de su familia cuando esta no garantice las condiciones para el ejercicio de sus derechos, y **en ningún caso la condición económica** de la familia puede dar lugar a la separación (Ley 1098, art. 22). Si la familia carece de recursos, la autoridad acude a las entidades del Sistema Nacional de Bienestar Familiar (art. 56, mod. Ley 1878). Las medidas se modifican cuando está demostrada la alteración de las circunstancias; antes de la audiencia, por auto motivado (art. 103).

**Interpretación.** La Corte Constitucional (T-741 de 2017) exige razones suficientes para separar a un niño de su familia biológica (riesgo claro para la vida, la integridad o la salud, antecedentes de abuso) y pone la carga de la prueba en quien las alega; el Estado interviene de manera marginal y subsidiaria.

**En este caso.** Las valoraciones descartan maltrato, los niños están escolarizados y vacunados y hay vínculo afectivo: la única razón es la pobreza. El procurador pide modificar la medida, reintegrar a los niños y vincular a la familia a programas de apoyo.

**Las trampas.** El auto de apertura no tiene recursos, de modo que la reposición no procede. La tutela es subsidiaria frente a los mecanismos del PARD. La opinión del vecino («casa humilde») es irrelevante.''',
'M41q08': '''**La regla.** La verificación de la garantía de derechos es **inmediata**; cuando el niño no está ante la autoridad, debe hacerse lo antes posible y **no puede exceder de diez días** contados desde el conocimiento de la amenaza (Ley 1098, art. 52, par. 2, mod. Ley 1878). El incumplimiento de los términos del restablecimiento es **falta gravísima** (art. 100, par. 4).

**Interpretación.** El término corre desde que la autoridad conoce la noticia, sin importar si es anónima o si el equipo tiene carga. Los días son hábiles (Ley 4 de 1913, art. 62).

**Paso a paso.** Conocimiento: lunes 12 de abril de 2027. Diez días hábiles desde el 13 de abril: vencen el **lunes 26 de abril**. La visita se hizo el 10 de mayo, dos semanas después.

**En este caso.** El procurador deja constancia del incumplimiento, pide que se adopten de inmediato las medidas que el hallazgo exige (las quemaduras sin tratar) y que se informe lo pertinente para la investigación disciplinaria.

**Las trampas.** «Exceso de casos» no suspende términos. No hay un mes calendario para denuncias anónimas. El término no es indicativo. Que la comisaría tenga un solo psicólogo explica la falla, pero no la justifica jurídicamente.''',
'M41q09': '''**La regla.** Donde concurren defensorías y comisarías, la competencia se reparte así (Ley 2126 de 2021, art. 5, par. 1): el comisario restablece derechos en las vulneraciones dentro del contexto de violencia familiar, **excepto** la violencia sexual (num. 1); el defensor conoce las demás situaciones (num. 2) y **toda forma de violencia sexual** (num. 3); pero si además de la violencia sexual contra el niño hubo violencia contra **uno o varios integrantes adultos** del núcleo familiar, la competencia la asume el **comisario** (num. 4).

**Interpretación.** El numeral 4 es la excepción a la excepción: cuando la violencia sexual se da dentro de un cuadro de violencia familiar que alcanza también a los adultos, la ley prefiere una sola autoridad, la comisaría, que ya atiende la violencia familiar.

**En este caso.** El padrastro abusa de la niña y golpea a la madre, que tiene un dictamen de lesiones y una medida de protección: conoce el comisario.

**Las trampas.** La regla del numeral 3 es la general, pero aquí rige el numeral 4. El juez de familia resuelve conflictos de competencia, no asume el PARD. La denuncia penal es obligatoria (art. 99, par. 1), pero no desplaza el restablecimiento.''',
'M41q10': '''**La regla.** El defensor de familia es competente frente a **cualquier forma de violencia sexual**, sin distinción de quien la cometa; si en el mismo núcleo familiar hay **otros niños víctimas de violencias distintas** a la sexual, el defensor **asume competencia frente a todos ellos** (Ley 2126 de 2021, art. 5, par. 1, num. 3). La excepción del numeral 4 (violencia contra adultos) no se da aquí.

**Interpretación.** La ley concentra en una sola autoridad a los hermanos para evitar decisiones contradictorias sobre un mismo hogar. Mientras se resuelve un conflicto de competencia, la primera autoridad conoce a prevención (Ley 1098, art. 99, par. 3); la protección no se suspende.

**En este caso.** Sin violencia contra la madre, la violencia sexual contra la niña es del defensor, que debe asumir también al hermano de 8 años víctima de negligencia; la comisaría debe remitirle su PARD.

**Las trampas.** Es el caso contrastado del anterior: al quitar la violencia contra un adulto, la competencia pasa del comisario al defensor. La negligencia del hermano es violencia en el contexto familiar, pero cede ante la regla especial de concentración. Suspender los procesos deja a los niños sin protección.''',
'M41q11': '''**La regla.** Cuando el defensor o el comisario conoce casos diferentes a los de su competencia, en virtud de la corresponsabilidad y del interés superior **verifica la garantía de derechos**, de ser necesario **inicia el PARD**, **ordena las medidas** de protección y restablecimiento y **remite** a la autoridad competente **a más tardar al tercer día hábil** siguiente al conocimiento (Ley 2126 de 2021, art. 5, par. 2). Las remisiones injustificadas que retardan el servicio se sancionan disciplinariamente (par. 4).

**Interpretación.** La regla impide el «ping-pong» entre autoridades: quien recibe el caso primero protege, aunque luego remita.

**Paso a paso.** Conocimiento: martes 6 de julio de 2027 (el lunes 5 fue festivo). Tercer día hábil: 7, 8 y **9 de julio**. La remisión se hizo el 16 de julio, sin verificación ni medidas.

**En este caso.** El trabajo infantil en una mina es una vulneración ajena a la violencia familiar (competencia del defensor), pero el comisario debía verificar y proteger antes de remitir. El procurador lo deja consignado y promueve la actuación disciplinaria.

**Las trampas.** No hay diez días hábiles ni cuentan desde el reparto interno. La primera autoridad no conserva el caso hasta el final. Que el tío tenga título minero no legaliza el trabajo del niño.''',
'M41q12': '''**La regla.** En los municipios donde no haya defensor de familia, sus funciones las cumple el comisario y, a falta de este, el inspector de policía; pero **la declaratoria de adoptabilidad corresponde exclusivamente al defensor de familia** (Ley 1098, art. 98). La competencia subsidiaria la asume el comisario **solo donde el ICBF no haya designado** defensor (Ley 2126 de 2021, art. 5, par. 3).

**Interpretación.** Hay dos barreras: la subsidiaria no opera si hay defensor designado, aunque sea itinerante; y aun cuando operara, la adoptabilidad nunca se traslada.

**En este caso.** El comisario dictó un acto que la ley reserva al defensor. El procurador advierte la falta de competencia y promueve que el asunto pase al defensor designado, sin que se pierdan las medidas de protección del niño.

**Las trampas.** La falta de oposición no sanea la incompetencia. No existe «homologación» de una adoptabilidad dictada por el comisario. La «agilidad» que elogia el alcalde es irrelevante.''',
'M41q13': '''**La regla.** Declarada la vulneración, la autoridad hace **seguimiento hasta por seis meses** desde la ejecutoria del fallo. En casos excepcionales puede **prorrogarlo** por resolución motivada, notificada por estado, **por un término que no puede exceder de seis meses** contados desde el vencimiento del seguimiento inicial. **En ningún caso** el PARD con el seguimiento excede **dieciocho meses** desde el conocimiento. Si se superan los términos sin resolver de fondo, la autoridad **pierde competencia de inmediato** y el juez de familia decide en dos meses (Ley 1098, art. 103, mod. Ley 1878, art. 6).

**Interpretación.** El tope de dieciocho meses es un límite adicional, no una autorización para encadenar prórrogas: la ley prevé una sola.

**Paso a paso.** Conocimiento: 18 de enero de 2027. Ejecutoria: 18 de mayo de 2027. Seguimiento: hasta el 18 de noviembre de 2027. Prórroga: hasta el 18 de mayo de 2028. Dieciocho meses desde el conocimiento: 18 de julio de 2028. La segunda prórroga (hasta el 18 de julio) no tiene base legal.

**En este caso.** El 18 de mayo de 2028 la defensora debía decidir el cierre, el reintegro o la adoptabilidad; al no hacerlo, el expediente va al juez.

**Las trampas.** Quedar dentro de los dieciocho meses no salva una segunda prórroga. El seguimiento en medio familiar también tiene término. La prórroga se notifica por estado.''',
'M41q14': '''**La regla.** El hogar de paso es la ubicación **inmediata y provisional** del niño con familias de la red de hogares de paso, cuando no aparecen sus padres o parientes; es una medida **transitoria** cuya duración **no puede exceder de ocho días hábiles**, término en el cual la autoridad debe decretar **otra medida** de protección (Ley 1098, art. 57).

**Interpretación.** La falta de cupo en hogar sustituto no extiende el término. Los seis meses de búsqueda de parientes (art. 56) son otra cosa.

**Paso a paso.** Ubicación: lunes 3 de mayo de 2027. Días hábiles: 4, 5, 6, 7, 11, 12, 13 y **14 de mayo** (el 10 fue festivo). El 21 de mayo la medida llevaba una semana vencida.

**En este caso.** El procurador exige que se decrete otra medida; como la madre apareció con documentos, lo indicado es verificar sus condiciones y considerar la ubicación en medio familiar.

**Las trampas.** Contar ocho días calendario da el 11 de mayo, fecha falsa. El hogar de paso no dura «hasta que haya cupo» ni seis meses.''',
'M41q15': '''**La regla.** Si dentro del PARD el asunto es conciliable, la autoridad provoca la conciliación; si fracasa, **fija mediante resolución motivada las obligaciones provisionales** de custodia, alimentos y visitas, y **si alguna de las partes lo solicita dentro de los cinco días siguientes**, el funcionario **presenta la demanda ante el juez competente** (Ley 1098, art. 52, par. 3, y art. 100, par. 1, mod. Ley 1878).

**Interpretación.** La resolución es provisional: protege mientras el juez define. Los días son hábiles (Ley 4 de 1913, art. 62).

**Paso a paso.** Resolución: martes 1 de junio de 2027. Cinco días hábiles desde el 2 de junio, con el festivo del lunes 7: 2, 3, 4, 8 y **9 de junio**. El padre pidió el 8: a tiempo.

**En este caso.** La defensora debe presentar la demanda; el procurador vigila que lo haga y que el PARD siga su curso.

**Las trampas.** La resolución no hace tránsito a cosa juzgada. Contar cinco días calendario da el 6 de junio. La petición no hace perder la competencia sobre el PARD.''',
'M41q16': '''**La regla.** Los niños tienen derecho a las garantías del debido proceso y a **ser escuchados**, y sus opiniones **deben ser tenidas en cuenta** (Ley 1098, art. 26). El auto de apertura del PARD ordena la **entrevista** del niño en concordancia con los arts. 26 y 105 (art. 99, num. 3, mod. Ley 1878). Los procuradores judiciales de familia pueden impugnar las decisiones (art. 95, par.), y la vía es la inconformidad dentro de los quince días siguientes a la ejecutoria, con razones, para la homologación (art. 100).

**Interpretación.** Escuchar no es obedecer: la opinión es un elemento de juicio que se pondera con el interés superior. Pero omitirla es un vicio del debido proceso, sobre todo en una decisión de ubicación.

**En este caso.** Un niño de 11 años puede expresarse; la omisión de su entrevista, ordenada en el auto de apertura, afecta el fallo. Ya dictado este, el procurador manifiesta su inconformidad para que el juez lo revise.

**Las trampas.** La opinión no es vinculante. La entrevista no es facultativa. Las nulidades administrativas solo caben antes de vencer los seis meses y no después del fallo.''',
'M41q17': '''**La regla.** La autoridad administrativa abre el PARD **mediante auto contra el cual no procede recurso alguno**; en él ordena, entre otras, las medidas provisionales de urgencia (Ley 1098, art. 99, mod. Ley 1878, art. 3). Después se notifica y se corre **traslado por cinco días**, para que los interesados se pronuncien y aporten pruebas (art. 100). La reposición procede contra el **fallo**, verbalmente en la audiencia, y se resuelve en diez días.

**Interpretación.** La ausencia de recursos contra la apertura busca que la protección no se detenga. Quien no está de acuerdo con la medida provisional puede pedir su modificación si cambian las circunstancias (art. 103) y controvertir en el traslado.

**En este caso.** El recurso del padre es improcedente y la defensora no debía suspender el trámite: el procurador se lo advierte para evitar dilaciones que consumen los seis meses.

**Las trampas.** Los diez días son para la reposición del fallo. No hay apelación de las medidas provisionales. El traslado no es una oportunidad para recurrir el auto. Que la adolescente viva con una tía es relleno.''',
'M41q18': '''**La regla.** Si se conoce la identidad y dirección de quien debe citarse, la citación es personal. Si no, se publica en la **página de internet del ICBF por cinco días** y en **medios masivos**, con fotografía del niño si es posible; la notificación se entiende surtida si la persona **no comparece dentro de los cinco días siguientes** a la publicación (Ley 1098, art. 102, mod. Ley 1878, art. 5).

**Interpretación.** La adoptabilidad termina la patria potestad: por eso la ley rodea de garantías la citación de padres desconocidos. Un aviso de un día en un periódico local no cumple ese estándar.

**En este caso.** La defensora omitió la publicación en la página del ICBF y en medios masivos. El procurador debe advertir el vicio y promover su corrección por la vía que corresponda según el momento: nulidad si aún corren los seis meses, o control judicial en la homologación.

**Las trampas.** No existe la regla del «aviso de un día». No se puede prescindir de la citación. La falta de oposición no sanea: quien no fue debidamente citado no pudo oponerse. La historia clínica y las fotos son útiles, pero no suplen la citación.''',
'M41q19': '''**La regla.** El consentimiento para la adopción se otorga ante el **defensor de familia**, de manera libre e informada, y quien lo da **puede revocarlo dentro del mes siguiente** a su otorgamiento (Ley 1098, art. 66). Los plazos de meses se computan **según el calendario** (Ley 4 de 1913, arts. 59 y 62).

**Interpretación.** El mes no son treinta días: vence el mismo día del mes siguiente. La adopción, una vez decretada, es irrevocable (art. 61), pero el consentimiento previo sí admite retracto dentro del mes.

**Paso a paso.** Consentimiento: martes 18 de mayo de 2027. Un mes por el calendario: **viernes 18 de junio de 2027**. Treinta días calendario darían el jueves 17 de junio, cómputo equivocado.

**En este caso.** La revocatoria del 18 de junio fue oportuna; el procurador pide que se tenga por revocado el consentimiento y que la situación del niño se defina por el PARD.

**Las trampas.** Confundir mes con treinta días. Confundir la irrevocabilidad de la adopción con la del consentimiento. El consentimiento no requiere homologación. La ausencia de la familia paterna es relleno.''',
'M41q20': '''**La regla.** El SRPA rige la investigación y el juzgamiento de delitos cometidos por personas que tengan **entre 14 y 18 años al momento de cometer el hecho** (Ley 1098, art. 139). Los menores de 14 años **no son juzgados ni declarados penalmente responsables** (art. 142); respecto de ellos solo proceden medidas de **verificación de derechos y restablecimiento** (art. 143).

**Interpretación.** El dato decisivo es la edad **en la fecha del hecho**, no la de la captura o la imputación. Si al cometer el hurto tenía 13 años y 10 meses, el sistema penal está cerrado para ese hecho, por grave que sea.

**En este caso.** El procurador se opone a la imputación y pide que se compulse a la autoridad administrativa para verificar los derechos del joven y adoptar las medidas de restablecimiento que correspondan.

**Las trampas.** «Hoy tiene más de 14» es la trampa central. No hay amonestación para quien no puede ser juzgado. Ningún delito traslada a un menor a la justicia de adultos. El trabajo de la madre y la repitencia son relleno (aunque la repitencia sirve para el restablecimiento).''',
'M41q21': '''**La regla.** La privación de la libertad procede solo para personas entre 14 y 18 años y **solo como medida pedagógica** (Ley 1098, art. 161). Para quien tiene **entre 16 y 18 años** se aplica cuando sea hallado responsable de delitos cuya **pena mínima sea o exceda de seis años** de prisión, con duración de uno a cinco años (art. 187, mod. Ley 1453 de 2011). Para definir la sanción se atienden la proporcionalidad, la edad y la aceptación de cargos (art. 179).

**Interpretación.** Son requisitos concurrentes: la edad y la gravedad del delito medida por la pena mínima. Sin la segunda, la privación está excluida aunque el juez la considere educativa.

**En este caso.** El delito tiene pena mínima de cuatro años: no alcanza el umbral. El procurador pide una sanción del art. 177 distinta de la privación (por ejemplo, reglas de conducta o libertad vigilada), proporcional y pedagógica.

**Las trampas.** «Desde los 16 cualquier delito doloso» es falso. Aceptar cargos no obliga a imponer el mínimo de la sanción más grave. La elección de sanción no es libre: la limitan los arts. 179 y 187. El silencio del defensor de familia no releva al Ministerio Público.''',
'M41q22': '''**La regla.** La privación de libertad se aplica a adolescentes entre 14 y 18 años hallados responsables de **homicidio doloso, secuestro, extorsión** en todas sus formas y delitos **agravados** contra la libertad, integridad y formación sexual; dura **de dos a ocho años**, con el **cumplimiento total** del tiempo impuesto por el juez y **sin lugar a beneficios para redimir penas** (Ley 1098, art. 187, inc. 2, mod. Ley 1453 de 2011).

**Interpretación.** La ley endureció el régimen para estos delitos: la edad de 15 años no impide la privación y el estudio en el centro, aunque valioso para la finalidad pedagógica, no se traduce en descuento de tiempo.

**En este caso.** El procurador se opone a la redención pedida: la extorsión está en la lista del inciso segundo.

**Las trampas.** Trasladar las reglas de redención de los adultos al SRPA. Creer que la redención es posible «después de la mitad». Creer que a los 15 años no procede la privación. La condición de comerciante de la víctima es relleno.''',
'M41q23': '''**La regla.** En los casos en que el adolescente haya sido **víctima del delito de constreñimiento de menores de edad para la comisión de delitos o de reclutamiento ilícito**, **no se aplicará privación de la libertad** (Ley 1098, art. 187). El proceso y las medidas son pedagógicos, específicos y diferenciados, con justicia restaurativa (art. 140), y los adolescentes nunca se recluyen con adultos (art. 162).

**Interpretación.** Es una excepción que prevalece sobre la regla general del mismo artículo (16 a 18 años y pena mínima de seis años). El reclutamiento no borra la responsabilidad: impide la sanción privativa, pero caben las demás.

**En este caso.** El reclutamiento quedó probado con testimonios y el informe del ICBF. El procurador se opone a la privación de libertad y pide una sanción pedagógica no privativa, con apoyo familiar (la abuela en Turbo) y programas de atención.

**Las trampas.** Aplicar la regla general donde rige la excepción. Confundir la excepción con inimputabilidad. Proponer un centro de adultos.''',
'M41q24': '''**La regla.** El internamiento preventivo, como último recurso, **no puede exceder de cuatro meses, prorrogable con motivación por un mes más**. Si cumplido ese término el juicio no ha concluido por sentencia condenatoria, el juez **lo hace cesar** y lo sustituye por otra medida (asignación a una familia, traslado a un hogar o a una institución educativa) (Ley 1098, art. 181, par. 2). El tiempo de internamiento se descuenta de la sanción (art. 179, par. 1).

**Interpretación.** La prórroga es una sola y de un mes. La gravedad del delito (homicidio doloso) justifica el internamiento, pero no amplía su término máximo.

**Paso a paso.** Decreto: jueves 7 de octubre de 2027. Cuatro meses: lunes 7 de febrero de 2028. Prórroga de un mes: martes **7 de marzo de 2028**. El 14 de marzo el internamiento llevaba una semana sin sustento.

**En este caso.** El procurador pide la cesación y la sustitución por otra medida.

**Las trampas.** Los ocho años son el máximo de la sanción, no del internamiento. No hay prórrogas sucesivas. El término no se suspende por la práctica de pruebas.''',
'M41q25': '''**La regla.** El internamiento preventivo procede como **último recurso** por riesgo de evasión, de obstrucción de pruebas o peligro grave para víctimas, denunciantes, testigos o la comunidad (Ley 1098, art. 181); pero **no procede sino en los casos en que, conforme a la gravedad del delito, sería admisible la privación de libertad como medida** (art. 181, par. 1). Para una adolescente de 17 años, la privación exige un delito con pena mínima de seis años o más, salvo los delitos del inciso segundo del art. 187.

**Interpretación.** Las causales (como el riesgo de evasión) son necesarias pero no suficientes: primero debe superarse el filtro de gravedad.

**En este caso.** El delito tiene pena mínima de tres años: la privación no sería admisible como sanción y, por tanto, tampoco el internamiento preventivo. El procurador lo sostiene y puede sugerir que el compromiso del padre de presentarla atiende el riesgo alegado.

**Las trampas.** Es el caso contrastado del anterior: cambia el delito y cambia todo. No existe una reducción a dos meses para delitos menos graves. El internamiento procede antes del juicio, no después.''',
'M41q26': '''**La regla.** Si estando vigente la sanción de privación de libertad el adolescente **cumple los dieciocho años**, **continuará cumpliéndola hasta su terminación en el centro de atención especializada**, con atención pedagógica, específica y diferenciada y con **separación física** al interior del centro (Ley 1098, art. 187, par., mod. Ley 1453 de 2011). Los adolescentes privados de libertad están separados de los adultos (art. 162).

**Interpretación.** La mayoría de edad no transforma la sanción del SRPA en pena de adultos: conserva su finalidad protectora, educativa y restaurativa.

**En este caso.** El procurador se opone al traslado al INPEC y pide que el centro garantice la separación física del joven respecto de los menores y la continuidad de sus estudios.

**Las trampas.** La ley no da al joven la opción de elegir establecimiento. La sanción no se extingue a los 18 años. El umbral de «más de dos años restantes» es inventado.''',
'M41q27': '''**La regla.** La prestación de servicios a la comunidad consiste en tareas de interés general, sin remuneración, por un **período que no exceda de seis meses**, durante una jornada **máxima de ocho horas semanales**, preferentemente los **fines de semana y festivos** o en días hábiles **sin afectar la asistencia a la escuela** (Ley 1098, art. 184). Las sanciones tienen finalidad protectora, educativa y restaurativa (art. 178) y se definen con proporcionalidad e idoneidad (art. 179).

**Interpretación.** La sanción es adecuada para un daño a una escuela (tiene sentido restaurativo), pero el juez debe respetar sus límites legales.

**En este caso.** Diez meses superan el tope de seis; doce horas superan las ocho semanales; y el horario de lunes a viernes en jornada escolar afecta su educación. El procurador pide ajustarla, por ejemplo, a tareas los sábados como ofreció la rectora.

**Las trampas.** La edad de 15 años no excluye esta sanción. La aceptación de cargos no impone una sanción determinada. La privación de libertad no procede por un daño en bien ajeno como el descrito.''',
'M41q28': '''**La regla.** La situación jurídica se define en seis meses improrrogables que no se extienden «ni por actuación de autoridad administrativa o judicial» (Ley 1098, art. 100), y el PARD con seguimiento no supera dieciocho meses (art. 103). Superados los términos, la autoridad pierde competencia y el juez de familia decide.

**Interpretación.** La Sala de Consulta del Consejo de Estado (rad. 11001-03-06-000-2021-00009-00, 20 de mayo de 2021), al resolver un conflicto entre una regional del ICBF y un juzgado de familia, razonó que la **excepción de inconstitucionalidad** aplicada por una defensoría tiene **efectos inter partes**, no ata a otras autoridades ni saca la norma del ordenamiento, de modo que los términos y la pérdida de competencia siguen rigiendo; y que la pérdida de competencia **no termina el proceso ni levanta las medidas**: quien asume continúa desde la etapa en que está.

**En este caso.** El juez no puede escudarse en la excepción aplicada por la defensora para devolver el expediente. El procurador sostiene que debe asumir el caso, mantener el hogar gestor mientras decide y definir la situación jurídica.

**Las trampas.** Atribuir efectos generales a la excepción. Archivar el proceso. Inventar una suspensión de términos por discapacidad (la decisión del Consejo de Estado se leyó en su razonamiento; su parte resolutiva no se pudo leer completa).''',
}

ENSAYOS = [E('P41', 'g2', 'El procurador judicial en el PARD: términos, competencia y control de la separación familiar', ['M41'], 8, '''
## Por qué esta lectura

En el examen, los casos de infancia casi nunca preguntan una definición. Preguntan qué hace el procurador judicial cuando el proceso administrativo de restablecimiento de derechos (PARD) se desvía: un término vencido, una autoridad que no es competente, una separación del niño sin causa suficiente o una sanción del SRPA que excede la ley. Esta lectura recorre un caso completo con el método de trabajo del agente del Ministerio Público: hechos, problema jurídico, norma y jurisprudencia, valoración probatoria y decisión.

## Los hechos

Una defensora de familia de un centro zonal conoce, el martes 2 de febrero de 2027, el reporte de una institución educativa: dos hermanos de 6 y 9 años llegan sin desayunar y con ropa sucia. Abre el PARD el 15 de marzo y, como medida provisional, los ubica en hogar sustituto. Las valoraciones de psicología y trabajo social no encuentran maltrato físico ni abuso; describen una madre cabeza de familia, desempleada, con vínculo afectivo fuerte con los niños. La audiencia de pruebas y fallo se fija para el 20 de agosto. La madre presenta un escrito en el que se opone a la separación. El niño de 9 años nunca fue entrevistado.

## El problema jurídico

Hay tres preguntas. Primera: si la defensora conserva competencia el 20 de agosto. Segunda: si la pobreza puede justificar la separación de los niños de su madre. Tercera: qué herramienta usa el procurador para corregir lo ocurrido y en qué momento.

## La norma y la jurisprudencia

**Términos.** El art. 100 de la Ley 1098 de 2006, modificado por la Ley 1878 de 2018, ordena definir la situación jurídica dentro de los seis meses siguientes al conocimiento de la amenaza o vulneración. El término es improrrogable y no se extiende por actuación administrativa ni judicial. Vencido, la autoridad pierde competencia y remite el expediente al juez de familia dentro de los tres días siguientes; el juez decide en dos meses y, si no lo hace, pierde a su vez competencia y el expediente pasa al juez siguiente en turno, con aviso al Consejo Superior de la Judicatura. El incumplimiento de los términos es falta gravísima. Los yerros del trámite se subsanan con auto de nulidad de la actuación específica solo si se advierten antes del vencimiento.

**Separación.** El art. 22 de la Ley 1098 permite separar al niño de su familia solo cuando esta no garantiza las condiciones para el ejercicio de sus derechos, y prohíbe que la condición económica sea causa de separación. El art. 56 ordena, ante la falta de recursos, acudir a las entidades del Sistema Nacional de Bienestar Familiar. La Corte Constitucional, en la sentencia T-741 de 2017, insistió en que la separación es excepcional, exige razones de peso (riesgo para la vida, la integridad o la salud, antecedentes de abuso) y pone la carga de la prueba en quien la alega; el Estado interviene en forma marginal y subsidiaria.

**Participación del niño.** El art. 26 garantiza a los niños el derecho a ser escuchados y a que sus opiniones se tengan en cuenta. El auto de apertura del PARD ordena la entrevista del niño (art. 99, num. 3).

**Intervención del Ministerio Público.** El art. 95 asigna a los procuradores judiciales de familia la intervención en los procesos en que estén en juego los derechos de los niños, con facultad de impugnar. El art. 100 los legitima para manifestar inconformidad con el fallo, con razones, dentro de los quince días siguientes a su ejecutoria, lo que obliga a remitir el expediente al juez para homologación.

## La valoración probatoria

El procurador no se queda en la etiqueta «negligencia». Lee las valoraciones: no hay maltrato ni abuso; hay carencias materiales y un vínculo afectivo sano. Las carencias son un problema de garantía de derechos que se atiende con apoyos (alimentación escolar, programas de familia, vinculación a subsidios), no con separación. La falta de entrevista al niño de 9 años es una omisión relevante, porque su opinión es un elemento de juicio obligatorio en una decisión de ubicación. El escrito de la madre es oposición en el sentido de la ley, aunque no haya sido formulado como recurso.

## El cómputo del término

El conocimiento ocurrió el 2 de febrero de 2027, no el 15 de marzo. Seis meses por el calendario llevan al lunes 2 de agosto de 2027; la autoridad debía haber resuelto a más tardar ese día. El 20 de agosto ya no tendrá competencia. Contar desde la apertura daría el 15 de septiembre y es el error típico que el examen castiga.

## La decisión del procurador

Primero, antes del vencimiento, el procurador debe pedir que se modifique la medida provisional (art. 103) porque no hay causa legal de separación, y que se vincule a la familia a los programas del Sistema; también debe pedir que se cumpla la entrevista ordenada en el auto de apertura. Si advierte un vicio de trámite a tiempo, puede promover la nulidad de la actuación específica.

Segundo, vencido el 2 de agosto sin decisión, debe exigir que el expediente se remita al juez de familia dentro de los tres días siguientes y oponerse a que la defensora celebre la audiencia del 20 de agosto. Ante el juez, sostendrá que la pobreza no justifica la separación y que los niños deben volver con su madre con acompañamiento. Debe recordar que la pérdida de competencia no levanta las medidas: el juez continúa desde la etapa en que está el proceso.

Tercero, si la defensora alcanzó a fallar en término con una decisión de separación, el procurador manifiesta su inconformidad con razones dentro de los quince días hábiles siguientes a la ejecutoria, para que el juez decida la homologación.

## Lo que el examen pregunta en esta zona

Las trampas más frecuentes son cinco: contar los seis meses desde el auto de apertura; aplicar la prórroga de dos meses o el término de cinco días de la redacción anterior a la Ley 1878; creer que la nulidad administrativa procede después del vencimiento; suponer que el auto de apertura admite recursos, cuando no admite ninguno; y aceptar la pobreza como causa de separación. En el SRPA, el error equivalente es olvidar que la edad que cuenta es la del día del hecho y que la privación de libertad exige, según la edad, una pena mínima de seis años o uno de los delitos del inciso segundo del art. 187, y nunca se impone al adolescente víctima de reclutamiento ilícito.
''')]
