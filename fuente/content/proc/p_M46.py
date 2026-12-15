# -*- coding: utf-8 -*-
"""Módulo M46 · Víctimas y justicia transicional. Fuentes leídas el 15 dic. 2026:
Ley 1448 de 2011: https://funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=43043 ;
https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/ley_1448_2011_pr001.pdf ,
https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/ley_1448_2011_pr002.pdf y
https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/ley_1448_2011_pr003.pdf (compilación actualizada a 31 jul. 2019; arts. 71 a 102 y 154 a 158).
Ley 2421 de 2024 (reforma la Ley 1448; arts. 1 a 48 leídos): https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=250056 y
https://www.unidadvictimas.gov.co/wp-content/uploads/Documentos/ley/Ley_2421_2024.pdf ; ABC oficial de la Unidad para las Víctimas:
https://www.unidadvictimas.gov.co/wp-content/uploads/2025/12/Abece-Ley-2421.pdf ; procedimiento de la Policía Nacional sobre la Ley 2421:
https://www.policia.gov.co/sites/default/files/2026-10/Procedimiento%20ley%202421%20de%202024.pdf .
Ley 2343 de 2023 (arts. 61 y 155): https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=227890 .
Ley 2078 de 2021: https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=155306 .
Corte Constitucional, C-781 de 2012: https://www.corteconstitucional.gov.co/relatoria/2012/C-781-12.htm .
Acto Legislativo 01 de 2017: https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=80615 .
Ley 1957 de 2019 (Estatutaria de la JEP): https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=94590 .
Ley 975 de 2005: https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=17161 .
No se pudo leer el texto de la Ley 2421 de 2024 desde su art. 49 (las páginas oficiales se cortan): por eso los recursos del art. 157 no se usan en casos."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

FP = "Función Pública · Gestor Normativo"
CC = "Corte Constitucional · Relatoría"

LIB = [
 LB("L1448", "Ley 1448 de 2011 (víctimas y restitución de tierras), reformada por las Leyes 2078 de 2021, 2343 de 2023 y 2421 de 2024", "Víctimas, registro, reparación integral y restitución de tierras", FP,
    "https://funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=43043",
    [("Art. 3 (familiares, Fuerza Pública y hechos anteriores a 1985; texto de la Ley 2421 de 2024)", "Son víctimas también el cónyuge, el compañero permanente, la pareja del mismo sexo y los familiares en primer grado de consanguinidad, de crianza o primero civil de la víctima directa asesinada, desaparecida o secuestrada; a falta de ellos, los del segundo grado de consanguinidad. También quien sufre un daño al asistir a una víctima en peligro o al prevenir la victimización, y los niños, niñas y adolescentes reclutados y desvinculados siendo menores. La condición de víctima no depende de que se identifique, capture, procese o condene al autor. Par. 1: los miembros de la Fuerza Pública reciben la reparación económica de su régimen especial y además medidas de satisfacción y garantías de no repetición; si quedan por fuera de ese régimen, todas las medidas, incluida la indemnización. Par. 2: los miembros de grupos armados organizados al margen de la ley no son víctimas, salvo los desvinculados siendo menores; sus cónyuges, compañeros y familiares sí lo son por el daño propio, no como víctimas indirectas del miembro del grupo. Par. 3: no son víctimas quienes sufran daños por delincuencia común. Par. 4: las víctimas de hechos anteriores al 1 de enero de 1985 tienen derecho a la verdad, a medidas de reparación simbólica y a garantías de no repetición, de carácter plural y colectivo, sin individualización. Par. 6: desplazamiento y confinamiento."),
     ("Art. 5", "El Estado presume la buena fe de las víctimas. La víctima puede acreditar el daño sufrido por cualquier medio legalmente aceptado; basta la prueba sumaria del daño ante la autoridad administrativa para que esta la releve de la carga de la prueba. En la restitución, la carga de la prueba se rige por el art. 78."),
     ("Art. 25 (texto de la Ley 2421 de 2024)", "Derecho a la reparación integral: adecuada, diferenciada, transformadora y efectiva; comprende restitución, indemnización, rehabilitación, satisfacción y garantías de no repetición, en sus dimensiones individual, colectiva, material, moral y simbólica. Par. 1: la asistencia no es reparación y su costo no se descuenta de la indemnización administrativa o judicial. Par. 2: la ayuda humanitaria no es reparación ni se descuenta de la indemnización."),
     ("Art. 74", "Define despojo y abandono forzado. La perturbación de la posesión o el abandono del bien inmueble con motivo de la situación de violencia no interrumpe el término de prescripción a favor del despojado; si el poseedor restituido cumple el término de la prescripción, puede pedir al juez o magistrado que en la misma sentencia declare la pertenencia."),
     ("Art. 75", "Son titulares de la restitución los propietarios o poseedores de predios, o explotadores de baldíos cuya propiedad pretendan adquirir por adjudicación, que fueron despojados u obligados a abandonarlos por hechos ocurridos entre el 1 de enero de 1991 y el término de vigencia de la ley."),
     ("Art. 76 (texto de la Ley 2421 de 2024)", "Registro de Tierras Despojadas y Abandonadas Forzosamente, a cargo de la Unidad de Restitución de Tierras, que lo implementa de forma gradual y progresiva por microfocalización. La Unidad comunica al propietario, poseedor u ocupante para que aporte pruebas y decide la inscripción dentro de los 60 días siguientes al inicio del estudio, prorrogables hasta por 30 días. La inscripción del predio es requisito de procedibilidad para iniciar la acción de restitución."),
     ("Art. 77", "Presunciones de despojo. Num. 1, de derecho: inexistencia del acto y nulidad absoluta de los contratos celebrados con quienes hayan sido condenados por pertenencia, colaboración o financiación de grupos armados al margen de la ley o por narcotráfico. Num. 2, legales (admiten prueba en contrario), entre otras: colindancia con hechos de violencia generalizada o con medidas de protección (lit. a); concentración de la propiedad o cambio de uso (lit. b); contratos con extraditados (lit. c); contratos cuyo valor formal o efectivamente pagado sea inferior al 50 % del valor real (lit. d). Num. 3 y 4: presunciones sobre actos administrativos y decisiones judiciales. Num. 5: se presume inexistente la posesión iniciada por un tercero durante el periodo de despojo."),
     ("Art. 78", "Basta la prueba sumaria de la propiedad, posesión u ocupación y el reconocimiento como desplazado en el proceso judicial, o en su defecto la prueba sumaria del despojo, para trasladar la carga de la prueba al demandado o a quienes se opongan, salvo que estos también hayan sido reconocidos como desplazados o despojados del mismo predio."),
     ("Art. 79", "Los magistrados de los Tribunales Superiores (Sala Civil especializada en restitución) deciden en única instancia los procesos en que se reconozcan opositores; los jueces civiles del circuito especializados, en única instancia, los que no los tengan. Con opositores, el juez tramita el proceso hasta antes del fallo y lo remite al Tribunal. Las sentencias de los jueces que no decreten la restitución a favor del despojado son objeto de consulta ante el Tribunal."),
     ("Art. 86", "El auto admisorio ordena, entre otros: la inscripción de la solicitud en el folio, la sustracción provisional del comercio del predio, la suspensión de los procesos sobre el inmueble (salvo expropiación) y la notificación del inicio del proceso al representante legal del municipio y al Ministerio Público."),
     ("Art. 88 (con C-438 de 2013 y C-330 de 2016, según notas de la compilación)", "Las oposiciones se presentan dentro de los quince días siguientes (contados, según la Corte, desde la notificación del auto admisorio) y deben aportar la prueba de la buena fe exenta de culpa, del justo título y las demás que se quieran hacer valer. La C-330 de 2016 ordenó aplicar ese estándar de manera diferencial a los segundos ocupantes en situación de vulnerabilidad que no tuvieron relación con el despojo."),
     ("Arts. 91 y 98", "La sentencia decide sobre la restitución y sobre las compensaciones a los opositores que probaron buena fe exenta de culpa; el valor de las compensaciones no puede exceder el valor del predio acreditado en el proceso. Par. 2 del art. 91: el fallo se dicta dentro de los cuatro meses siguientes a la solicitud."),
     ("Art. 97", "Compensación en especie y reubicación cuando la restitución es imposible: predio en zona de alto riesgo de inundación, derrumbe u otro desastre (lit. a), despojos sucesivos ya restituidos a otra víctima (lit. b), riesgo para la vida o integridad del despojado o su familia (lit. c), o destrucción parcial o total del predio (lit. d). La Ley 2421 de 2024 añadió el lit. f."),
     ("Art. 101", "Para proteger al restituido, el predio es intransferible por acto entre vivos a cualquier título durante los dos años siguientes, salvo que el acto sea con el Estado; toda negociación entre vivos dentro de ese lapso es ineficaz de pleno derecho sin autorización previa, expresa y motivada del juez o tribunal que ordenó la restitución. Se exceptúan los créditos con entidades vigiladas por la Superintendencia Financiera."),
     ("Art. 155 (texto de la Ley 2343 de 2023)", "Las víctimas presentan una declaración ante el Ministerio Público; para los hechos ocurridos después de la ley, dentro de los tres años siguientes a la ocurrencia del hecho. Si una fuerza mayor impidió declarar, el término se cuenta desde que cesan las circunstancias del impedimento; la víctima informa de ello al Ministerio Público, que remite la información a la Unidad para las Víctimas. La valoración respeta la dignidad, la buena fe, la confianza legítima y la prevalencia del derecho sustancial. El parágrafo transitorio fue modificado por el art. 77 de la Ley 2421 de 2024."),
     ("Art. 156", "Presentada la solicitud ante el Ministerio Público, la Unidad para las Víctimas valora la información y decide sobre la inclusión en el Registro Único de Víctimas en un término máximo de 60 días hábiles. El registro no confiere la calidad de víctima; la ayuda humanitaria de emergencia se entrega de inmediato."),
     ("Art. 208 (mod. Ley 2078 de 2021, art. 2)", "La ley rige hasta el 10 de junio de 2031.")],
    vig="Art. 3, 25 y 76: texto de la Ley 2421 de 2024. Art. 155: texto de la Ley 2343 de 2023 (29 dic. 2023), con parágrafo transitorio modificado por la Ley 2421. Arts. 74, 75, 77 a 101 y 156: compilación de 2019; las reformas de la Ley 2421 a esos artículos que se pudieron leer son las de los arts. 76 y 97.",
    nota="El texto de la Ley 2421 de 2024 desde su art. 49 no se pudo leer completo en las fuentes oficiales."),
 LB("L2343", "Ley 2343 de 2023 (29 de diciembre)", "Amplía los términos para declarar ante el Ministerio Público (arts. 61 y 155 de la Ley 1448)", FP,
    "https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=227890",
    [("Art. 2 (art. 61 de la Ley 1448)", "La víctima de desplazamiento forzado declara ante cualquiera de las instituciones del Ministerio Público dentro de los tres años siguientes al hecho; si declara después, el funcionario indaga por las razones de la demora; si hubo fuerza mayor, el término corre desde que cesa."),
     ("Art. 3 (art. 155 de la Ley 1448)", "Tres años desde la ocurrencia del hecho para declarar los hechos posteriores a la ley; fuerza mayor: el término corre desde que cesan las circunstancias."),
     ("Art. 4", "La Procuraduría General, con la Unidad para las Víctimas, elabora un plan de acción sobre las barreras para declarar.")]),
 LB("L2078", "Ley 2078 de 2021 (8 de enero)", "Prórroga de la Ley 1448 de 2011 y de los decretos ley étnicos", FP,
    "https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=155306",
    [("Art. 2", "Modifica el art. 208 de la Ley 1448: rige hasta el 10 de junio de 2031."),
     ("Art. 1", "Prorroga los Decretos Ley 4633, 4634 y 4635 de 2011 hasta el 9 de diciembre de 2031.")]),
 LB("C781", "Corte Constitucional, sentencia C-781 de 2012 (10 de octubre)", "La expresión «con ocasión del conflicto armado» del art. 3 de la Ley 1448", CC,
    "https://www.corteconstitucional.gov.co/relatoria/2012/C-781-12.htm",
    [("Decisión", "La expresión tiene un sentido amplio: comprende hechos en que exista una relación cercana y suficiente con el conflicto, que se valora en cada caso; no se excluye un hecho por la sola calidad del autor (por ejemplo, una banda criminal) si existe esa relación. Los hechos sin relación con el conflicto se atienden por las vías ordinarias.")],
    nota="La Corte examinó el texto original del art. 3; el texto vigente es el de la Ley 2421 de 2024."),
 LB("AL0117", "Acto Legislativo 01 de 2017", "Sistema Integral de Verdad, Justicia, Reparación y No Repetición; JEP", FP,
    "https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=80615",
    [("Art. 1 transitorio", "El Sistema Integral lo componen la Comisión de la Verdad, la Unidad de Búsqueda de Personas dadas por Desaparecidas, la JEP, las medidas de reparación integral y las garantías de no repetición; parte de la centralidad de las víctimas y del régimen de condicionalidad."),
     ("Art. 5 transitorio", "La JEP conoce de manera preferente y exclusiva de las conductas cometidas con anterioridad al 1 de diciembre de 2016, por causa, con ocasión o en relación directa o indirecta con el conflicto armado. El tratamiento especial exige aportar verdad plena, reparar a las víctimas y garantizar la no repetición."),
     ("Art. 12 transitorio", "El Procurador General de la Nación, por sí o por sus delegados, puede intervenir en las actuaciones de la JEP para la defensa de los derechos fundamentales de las víctimas, en los términos que allí se señalan."),
     ("Arts. 16 y 17 transitorios", "Los terceros civiles y los agentes del Estado no integrantes de la Fuerza Pública que hayan participado en el conflicto pueden acogerse a la JEP de manera voluntaria."),
     ("Art. 18 transitorio", "Reparación integral de las víctimas en el marco del Sistema.")]),
 LB("L1957", "Ley 1957 de 2019 (Estatutaria de la Administración de Justicia en la JEP)", "Competencia, víctimas y condicionalidad", FP,
    "https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=94590",
    [("Art. 8", "La JEP conoce de las conductas cometidas antes del 1 de diciembre de 2016 por causa, con ocasión o en relación directa o indirecta con el conflicto."),
     ("Arts. 13 y 14", "Centralidad de las víctimas y su participación en los procesos de la JEP."),
     ("Art. 20", "Régimen de condicionalidad: el tratamiento especial depende de aportar verdad plena, reparar, garantizar la no repetición y no cometer nuevos delitos dolosos después del 1 de diciembre de 2016, en los términos de la ley."),
     ("Art. 42", "No son amnistiables ni indultables, entre otros: los delitos de lesa humanidad, el genocidio, los graves crímenes de guerra, la toma de rehenes, la tortura, las ejecuciones extrajudiciales, la desaparición forzada, la violencia sexual, la sustracción de menores, el desplazamiento forzado y el reclutamiento de menores."),
     ("Art. 63", "Competencia personal: combatientes de grupos armados que suscribieron el acuerdo final, miembros de la Fuerza Pública; los agentes del Estado no integrantes de la Fuerza Pública y los terceros civiles solo por sometimiento voluntario.")]),
 LB("L975", "Ley 975 de 2005 (Justicia y Paz), modificada por la Ley 1592 de 2012", "Pena alternativa para desmovilizados de grupos armados", FP,
    "https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=17161",
    [("Art. 3", "Alternatividad: se suspende la ejecución de la pena ordinaria y se impone una pena alternativa a cambio de la contribución del beneficiario a la paz, a la justicia, a la reparación de las víctimas y a su resocialización (C-370 de 2006)."),
     ("Arts. 10 y 11", "Requisitos de elegibilidad para la desmovilización colectiva e individual, entre ellos entregar bienes producto de la actividad ilegal y cesar toda actividad ilícita."),
     ("Art. 29", "La pena alternativa es privativa de la libertad por un periodo mínimo de cinco años y no superior a ocho años, tasada según la gravedad de los delitos y la colaboración efectiva en su esclarecimiento; cumplida, se concede la libertad a prueba por un término igual a la mitad de la pena alternativa impuesta."),
     ("Art. 37", "Derechos de las víctimas en el proceso.")]),
]

LECC = [
 L('M46l1', 'Quién es víctima y cómo se entra al Registro Único', '''
**La definición (Ley 1448 de 2011, art. 3, sustituido por la Ley 2421 de 2024).** Es víctima quien, individual o colectivamente, sufrió un daño por hechos ocurridos **desde el 1 de enero de 1985**, por infracciones al DIH o violaciones graves de derechos humanos (y, ahora, por delitos ambientales) en el contexto del **conflicto armado interno**, incluidas las personas que están en el exterior.

| Quién | Regla |
|---|---|
| Familiares | Cónyuge, compañero permanente, pareja del mismo sexo y familiares en **primer grado** (de consanguinidad, de crianza o primero civil) de la víctima asesinada, desaparecida o secuestrada; **a falta de ellos, segundo grado de consanguinidad** |
| Quien ayuda | Quien sufre un daño al asistir a una víctima en peligro o al prevenir la victimización |
| Fuerza Pública | Víctima; reparación económica por su **régimen especial**, más satisfacción y no repetición (par. 1) |
| Integrantes de grupos armados | **No** son víctimas, **salvo** los reclutados y **desvinculados siendo menores**; sus familiares sí, por el **daño propio** (par. 2) |
| Delincuencia común | **No** da la condición de víctima (par. 3) |
| Hechos anteriores a 1985 | Solo verdad, **reparación simbólica** y no repetición, de carácter **colectivo** (par. 4) |

La condición de víctima **no depende** de que se identifique, capture o condene al autor. La C-781 de 2012 enseñó que la relación con el conflicto se valora **caso a caso**, con el criterio de la **relación cercana y suficiente**, sin excluir un hecho por la etiqueta del grupo que lo cometió.

**Buena fe (art. 5).** El Estado presume la buena fe de las víctimas; basta la **prueba sumaria** del daño ante la autoridad administrativa.

**La declaración (art. 155, texto de la Ley 2343 de 2023).** Se presenta ante el **Ministerio Público** (personerías, Defensoría, Procuraduría; en el exterior, consulados) dentro de los **tres años** siguientes al hecho. Si una **fuerza mayor** lo impidió, el término corre **desde que cesa**. Para los hechos anteriores a la Ley 2421, el ABC de la Unidad informó un plazo hasta el 22 de agosto de 2026 (parágrafo transitorio, modificado por el art. 77 de esa ley).

**La decisión (art. 156).** La **Unidad para las Víctimas** —no el Ministerio Público— valora y decide la inclusión en el RUV en un máximo de **60 días hábiles**. El registro no confiere la calidad de víctima: la reconoce. La ayuda humanitaria de emergencia no espera la decisión.

> Para recordarlo: **el Ministerio Público recibe y remite; la Unidad decide; la duda favorece a la víctima.**
''', rec='Víctima desde 1985; familiares de primer grado y, a falta, segundo; Fuerza Pública con régimen especial; grupos armados no, salvo menores desvinculados; delincuencia común no. Declarar en 3 años (fuerza mayor: desde que cesa); la Unidad decide en 60 días hábiles.', trampa='Exigir denuncia penal o identificación del autor para recibir la declaración, o que el funcionario del Ministerio Público decida la inclusión.', fuentes=['L1448', 'L2343', 'C781']),
 L('M46l2', 'Reparación integral y vigencia de la ley', '''
**Cinco medidas (art. 25, texto de la Ley 2421 de 2024).** La reparación es **adecuada, diferenciada, transformadora y efectiva**, y comprende:

1. **Restitución** (de tierras, de vivienda, de empleo y crédito).
2. **Indemnización** (administrativa o judicial).
3. **Rehabilitación** (física, psicológica y psicosocial).
4. **Satisfacción** (verdad, memoria, actos de reconocimiento, exención del servicio militar).
5. **Garantías de no repetición.**

Se dan en sus dimensiones **individual, colectiva, material, moral y simbólica** (art. 69).

**Lo que no es reparación.** La **asistencia** (salud, educación, atención) **no sustituye** la reparación y su costo **no se descuenta** de la indemnización (par. 1); la **ayuda humanitaria tampoco es reparación** ni se descuenta (par. 2). Es una pregunta típica: la Unidad no puede «compensar» lo que entregó como ayuda.

**El juez contencioso.** Cuando la víctima demanda la reparación directa, el juez debe tener en cuenta lo que el Estado ya reparó por vía administrativa (art. 9, texto de la Ley 2421), para no pagar dos veces el mismo daño.

**Vigencia.** La Ley 1448 rige hasta el **10 de junio de 2031** (art. 208, modificado por la Ley 2078 de 2021), y los decretos ley étnicos 4633, 4634 y 4635 de 2011 hasta el **9 de diciembre de 2031**.

**El papel del Ministerio Público.** Recibe las declaraciones, orienta a la víctima sobre sus derechos (art. 28), vigila que la Unidad decida a tiempo y que las medidas se apliquen sin descuentos indebidos, y puede pedir a la autoridad que corrija sus actos cuando desconocen la ley. No decide la inclusión ni liquida indemnizaciones.

> Para recordarlo: **ayudar no es reparar, y lo que se dio como ayuda no se descuenta.**
''', rec='Restitución, indemnización, rehabilitación, satisfacción y no repetición; asistencia y ayuda humanitaria no se descuentan; Ley 1448 hasta el 10 jun. 2031.', trampa='Aceptar que la Unidad descuente de la indemnización el valor de la ayuda humanitaria o de la atención en salud.', fuentes=['L1448', 'L2078']),
 L('M46l3', 'Restitución de tierras: etapa administrativa y judicial', '''
**Quién es titular (art. 75).** Propietarios, poseedores y **explotadores de baldíos** que fueron despojados u obligados a abandonar sus predios por hechos ocurridos **entre el 1 de enero de 1991** y la vigencia de la ley. Ojo: la víctima de 1985 a 1990 es víctima (art. 3), pero no titular de la acción de restitución.

**Etapa administrativa (art. 76, Ley 2421 de 2024).** La **Unidad de Restitución de Tierras** inscribe el predio en el **Registro de Tierras Despojadas**, por microfocalización, comunica al propietario, poseedor u ocupante, y decide dentro de **60 días** desde el inicio del estudio, prorrogables por **30**. La inscripción es **requisito de procedibilidad**: sin ella no hay demanda.

**Etapa judicial.**
| Tema | Regla |
|---|---|
| Competencia (art. 79) | Sin opositores: juez civil del circuito especializado, única instancia. Con opositores: el juez instruye y remite antes del fallo al **Tribunal** (Sala Civil especializada), que decide en única instancia. Sentencia del juez que **niega** la restitución: **consulta** |
| Auto admisorio (art. 86) | Inscripción, sustracción provisional del comercio, suspensión de procesos y **notificación al Ministerio Público** |
| Presunciones (art. 77) | **De derecho**: contratos con condenados por pertenencia, colaboración o financiación de grupos armados o por narcotráfico. **Legales**: violencia generalizada colindante, precio inferior al 50 % del valor real, entre otras |
| Carga de la prueba (art. 78) | Prueba sumaria + reconocimiento como desplazado → la carga pasa al opositor, **salvo** que este también sea desplazado o despojado del mismo predio |
| Oposición (art. 88) | **15 días** desde la notificación del auto admisorio; debe probar **buena fe exenta de culpa**. Segundos ocupantes vulnerables sin relación con el despojo: estándar diferencial (C-330 de 2016) |
| Sentencia (arts. 91, 97, 98) | Restitución, o compensación cuando es imposible (alto riesgo, despojos sucesivos, riesgo para la vida, destrucción); compensación a opositores de buena fe exenta de culpa, nunca mayor que el valor probado |
| Protección (art. 101) | Dos años sin transferir por acto entre vivos, salvo con el Estado; lo contrario es **ineficaz de pleno derecho** sin autorización del juez |

**Prescripción (art. 74).** El despojo **no interrumpe** la prescripción a favor del despojado; si cumple el término, puede pedir la **pertenencia en la misma sentencia**.

> Para recordarlo: **sin registro no hay demanda; sin buena fe exenta de culpa no hay compensación.**
''', rec='Titulares desde 1991; registro previo; 15 días para oponerse; presunción de derecho con condenados; carga invertida; dos años de protección.', trampa='Exigir al despojado que pruebe todo, o compensar a la empresa que compró sin diligencia en zona de violencia notoria.', fuentes=['L1448']),
 L('M46l4', 'Justicia transicional: Justicia y Paz y la JEP', '''
**Justicia y Paz (Ley 975 de 2005, reformada por la Ley 1592 de 2012).** Para miembros de grupos armados que se desmovilizaron y fueron postulados. Su núcleo es la **alternatividad** (art. 3): se suspende la pena ordinaria y se impone una **pena alternativa de 5 a 8 años** (art. 29), tasada según la gravedad de los delitos y la **colaboración efectiva**, a cambio de contribuir a la verdad, a la reparación y a la paz. Cumplida la pena alternativa, la **libertad a prueba** dura la **mitad** de la pena impuesta. Requisitos de elegibilidad: entregar bienes ilícitos y cesar toda actividad ilegal (arts. 10 y 11). Si incumple, pierde el beneficio.

**El Sistema Integral (Acto Legislativo 01 de 2017).** Comisión de la Verdad, Unidad de Búsqueda, **JEP**, reparación y no repetición, con la **centralidad de las víctimas** y el **régimen de condicionalidad**: quien recibe tratamiento especial debe aportar verdad plena, reparar y no repetir.

**La JEP (AL 01 de 2017, art. 5; Ley 1957 de 2019, arts. 8 y 63).**
| Pregunta | Respuesta |
|---|---|
| ¿Qué conductas? | Cometidas **antes del 1 de diciembre de 2016** por causa, con ocasión o en relación directa o indirecta con el conflicto |
| ¿Quiénes, obligatoriamente? | Excombatientes firmantes del acuerdo y miembros de la Fuerza Pública |
| ¿Quiénes, voluntariamente? | **Terceros civiles** y agentes del Estado **no** integrantes de la Fuerza Pública |
| ¿Qué no se amnistía? | Lesa humanidad, genocidio, graves crímenes de guerra, toma de rehenes, tortura, ejecuciones extrajudiciales, desaparición forzada, violencia sexual, desplazamiento forzado, reclutamiento de menores, entre otros (Ley 1957, art. 42) |
| ¿Y lo posterior? | Una conducta cometida después del 1 de diciembre de 2016 la conoce la justicia ordinaria, y puede afectar los beneficios por incumplir la condicionalidad (Ley 1957, art. 20) |

**El Ministerio Público.** En Justicia y Paz y en restitución actúa en defensa del orden jurídico y de las víctimas. En la JEP, el Procurador General, por sí o por sus delegados, puede intervenir para defender los derechos fundamentales de las víctimas (AL 01 de 2017, art. 12 transitorio).

> Para recordarlo: **5 a 8 años y libertad a prueba por la mitad; JEP hasta el 1 de diciembre de 2016, y para terceros solo si se someten.**
''', rec='Ley 975: pena alternativa de 5 a 8 años; libertad a prueba por la mitad. JEP: hechos antes del 1 dic. 2016; terceros y agentes no Fuerza Pública, voluntarios.', trampa='Llevar a un tercero civil a la JEP contra su voluntad, o pedir para un postulado una pena alternativa inferior a cinco años.', fuentes=['L975', 'AL0117', 'L1957']),
]

MAPA = T('Víctimas y justicia transicional',
  T('!Víctima', 'Desde 1985; conflicto armado', 'Familiares: primer y segundo grado', 'Excluidos: integrantes adultos y delincuencia común'),
  T('!Registro', 'Declaración ante el Ministerio Público: 3 años', 'Fuerza mayor: desde que cesa', 'Unidad decide en 60 días hábiles'),
  T('!Reparación', 'Cinco medidas (art. 25)', 'Ayuda humanitaria no se descuenta', 'Vigencia hasta el 10 jun. 2031'),
  T('!Restitución', 'Titulares desde 1991; registro previo', 'Presunciones e inversión de la carga', 'Oposición, buena fe exenta de culpa y protección'),
  T('!Transicional', 'Ley 975: pena alternativa 5 a 8 años', 'JEP: antes del 1 dic. 2016', 'Terceros civiles: voluntario'))

QS = [
 MQ('M46q01', 'El 5 de octubre de 2024, en zona rural de Tame (Arauca), un grupo armado ilegal asesinó a Wilson Pérez, presidente de una junta de acción comunal. Su esposa, Marleny Ortiz, se trasladó a Arauca capital y el 12 de octubre de 2027 acude a la Procuraduría Provincial para declarar el homicidio y pedir su inclusión en el Registro Único de Víctimas. No alega ningún hecho que le hubiera impedido declarar antes. Trabaja como vendedora en una plaza de mercado.',
   'De acuerdo con el artículo 155 de la Ley 1448 de 2011, modificado por la Ley 2343 de 2023, y con la función que tiene el Ministerio Público frente a la declaración, el funcionario debe',
  ('recibir la declaración y dejar constancia de las razones de la demora, porque el término venció el 5 de octubre de 2027 y decidir le corresponde a la Unidad', 'Correcto. Tres años desde el hecho: 5 oct. 2027. El Ministerio Público recibe y remite; la inclusión la decide la Unidad (art. 156).'),
  [('negarse a recibir la declaración, porque se presentó por fuera del término de dos años contados desde el hecho que fija la Ley 1448 para declarar', 'El término es de tres años (Ley 2343) y el Ministerio Público no decide sobre la oportunidad.'),
   ('recibir la declaración y ordenar la inclusión en el registro, porque el término de tres años se cuenta desde la llegada de la víctima a la ciudad', 'El término corre desde el hecho, y el Ministerio Público no ordena inclusiones.'),
   ('remitir a la declarante a la acción de tutela, porque solo un juez puede habilitar una declaración presentada después de vencido el término legal', 'No hay tal exigencia; la declaración se recibe y la Unidad valora.')],
  'Ley 1448 de 2011, arts. 155 (texto de la Ley 2343 de 2023) y 156', lib='L1448', d=3, b=4, f='calculo', r='Tres años desde el hecho; el Ministerio Público recibe, la Unidad decide.'),
 MQ('M46q02', 'El caso de Marleny Ortiz cambia en un dato: el mismo grupo armado la secuestró el 6 de octubre de 2024, un día después del homicidio de su esposo en Tame, y la mantuvo retenida hasta el 20 de febrero de 2026, cuando fue liberada en una operación de la Fuerza Pública. Declara el 12 de octubre de 2027 ante la Procuraduría Provincial de Arauca y cuenta lo ocurrido; aporta la constancia de su liberación expedida por la Fiscalía.',
   'Según el artículo 155 de la Ley 1448 de 2011, modificado por la Ley 2343 de 2023, frente a la declaración del homicidio de su esposo debe concluirse que',
  ('es oportuna, porque la fuerza mayor hace correr el término desde que cesó el impedimento, y el Ministerio Público debe informarlo a la Unidad', 'Correcto. Desde el 20 feb. 2026 corren tres años; el Ministerio Público remite la información de la fuerza mayor a la Unidad.'),
  [('es extemporánea, porque el término de tres años se cuenta siempre desde la fecha del hecho y la ley no prevé ninguna causa que lo suspenda', 'La ley prevé expresamente la fuerza mayor.'),
   ('es oportuna, pero solo si la víctima obtiene antes una sentencia que declare la fuerza mayor, porque el Ministerio Público no puede valorarla', 'No se exige sentencia; la víctima informa al Ministerio Público y este remite.'),
   ('es oportuna, porque el secuestro la convierte en víctima directa y las víctimas directas pueden declarar en cualquier tiempo sin límite alguno', 'Hay término para todos; lo que cambia es el momento desde el que corre.')],
  'Ley 1448 de 2011, art. 155 (texto de la Ley 2343 de 2023)', lib='L2343', d=3, b=4, f='contrastado', r='Fuerza mayor: el término empieza cuando cesa el impedimento.'),
 MQ('M46q03', 'En Pereira, Elías y Rosa Quintero, de 78 y 74 años, declaran ante la Personería que su nieto Andrés, de 23 años, fue desaparecido en 2025 por un grupo armado en zona rural de Pueblo Rico (Risaralda). Andrés era soltero, no tenía hijos ni compañera y sus padres murieron en un accidente en 2015; los abuelos lo criaron desde entonces. La Unidad niega la inclusión de los abuelos porque «solo son víctimas indirectas los familiares en primer grado». Los abuelos piden apoyo al procurador judicial.',
   'Con base en el artículo 3 de la Ley 1448 de 2011, en el texto de la Ley 2421 de 2024, el procurador debe sostener que',
  ('los abuelos son víctimas, porque a falta de cónyuge, compañera e hijos y de padres, la ley reconoce a los familiares del segundo grado de consanguinidad', 'Correcto. A falta de los de primer grado, se reconocen los del segundo grado.'),
  [('los abuelos no son víctimas, porque la ley reconoce como víctimas indirectas únicamente al cónyuge, al compañero permanente y a los familiares en primer grado', 'Omite la regla de «a falta de ellos».'),
   ('los abuelos solo son víctimas si prueban que dependían económicamente del nieto, porque ese es el requisito para los familiares del segundo grado', 'La ley no exige dependencia económica.'),
   ('los abuelos solo pueden ser víctimas si antes se condena a los autores, porque la desaparición debe estar probada en una sentencia penal', 'La condición de víctima no depende de la condena del autor.')],
  'Ley 1448 de 2011, art. 3, inc. 2 y 6 (Ley 2421 de 2024)', lib='L1448', d=3, b=4, f='mejor', r='A falta de primer grado, segundo grado.'),
 MQ('M46q04', 'En Florencia (Caquetá), Yeison Mora, de 27 años, integrante de una estructura armada ilegal, resultó herido en un combate en 2026. Su compañera permanente, Leidy Rojas, que nunca perteneció al grupo, fue amenazada y desplazada de su vereda por la misma estructura después de que Yeison quiso abandonarla. Ambos declaran ante la Defensoría Regional y piden su inclusión en el Registro Único: él por las heridas y ella por el desplazamiento.',
   'De acuerdo con el parágrafo 2 del artículo 3 de la Ley 1448 de 2011, sobre la situación de cada uno el procurador judicial debe advertir que',
  ('la compañera es víctima directa del desplazamiento que sufrió, mientras que Yeison no es víctima por sus heridas, porque era integrante adulto del grupo armado', 'Correcto. Los integrantes adultos no son víctimas; sus familiares sí, por el daño propio.'),
  [('ambos son víctimas, porque las heridas en combate y el desplazamiento son hechos del conflicto y la ley no distingue entre los combatientes y la población civil', 'La ley excluye a los integrantes de grupos armados.'),
   ('ninguno es víctima, porque la compañera de un integrante de un grupo armado queda excluida igual que él por su relación con el grupo', 'Sus familiares son víctimas por el daño propio.'),
   ('la compañera es víctima indirecta de las heridas de Yeison, porque los familiares del combatiente herido reciben las medidas que a él se le niegan', 'No son víctimas indirectas por el daño del integrante del grupo.')],
  'Ley 1448 de 2011, art. 3, par. 2 (Ley 2421 de 2024)', lib='L1448', d=3, b=4, f='quepasa', r='Integrante adulto: no. Su familia: sí, por el daño propio.'),
 MQ('M46q05', 'El caso de Florencia cambia en un dato: Yeison fue reclutado por la estructura armada a los 14 años, en 2013, y se escapó a los 17, en 2016, cuando resultó herido en un combate. Desde entonces vive con su compañera, Leidy Rojas, en Florencia. En 2026 ambos declaran ante la Defensoría Regional: él por el reclutamiento y las heridas; ella, por el desplazamiento que sufrió después. La Unidad anuncia que negará la solicitud de Yeison por haber sido integrante del grupo.',
   'Según el artículo 3 de la Ley 1448 de 2011, en el texto de la Ley 2421 de 2024, frente a la solicitud de Yeison el procurador debe sostener que',
  ('el joven es víctima, porque fue reclutado siendo menor y se desvinculó del grupo antes de cumplir los dieciocho años de edad', 'Correcto. La excepción exige reclutamiento y desvinculación siendo menor.'),
  [('el joven no es víctima, porque la exclusión de los integrantes de grupos armados no distingue la edad que tenían al momento del reclutamiento', 'La ley exceptúa a los desvinculados siendo menores.'),
   ('el joven es víctima solo si renuncia a los beneficios de reintegración, porque la ley prohíbe acumular la atención como víctima y como desmovilizado', 'No existe esa condición en la definición de víctima.'),
   ('el joven es víctima, pero solo por el reclutamiento y no por las heridas, porque los daños sufridos en combate nunca dan lugar a reparación', 'Desvinculado siendo menor, es víctima en los términos de la ley.')],
  'Ley 1448 de 2011, art. 3, inc. 4 y par. 2 (Ley 2421 de 2024)', lib='L1448', d=3, b=4, f='contrastado', r='Reclutado y desvinculado siendo menor: víctima.'),
 MQ('M46q06', 'En Cúcuta, en marzo de 2026, dos hombres en motocicleta asesinaron a Ramiro Pabón, comerciante del barrio La Libertad, para robarle el celular y el dinero de la caja. La Fiscalía capturó a los autores: pertenecían a una banda de atracadores del sector, sin vínculo con grupos armados, según la imputación. La viuda declara ante la Personería y pide la inclusión en el Registro Único. Un vecino asegura que en la ciudad «todo es por el conflicto».',
   'Con fundamento en el artículo 3 de la Ley 1448 de 2011 y la sentencia C-781 de 2012, frente a la solicitud de la viuda el procurador judicial debe sostener que',
  ('no procede la inclusión, porque el homicidio no guarda una relación cercana y suficiente con el conflicto y los daños de delincuencia común están excluidos', 'Correcto. Par. 3 del art. 3 y criterio de la C-781: sin relación con el conflicto, vías ordinarias.'),
  [('procede la inclusión, porque la Corte declaró que todo homicidio cometido en una ciudad con presencia de grupos armados se entiende ocurrido con ocasión del conflicto', 'La Corte exige valorar la relación en cada caso.'),
   ('procede la inclusión, porque la condición de víctima no depende de la identificación del autor y por eso no importa quién cometió el homicidio', 'Que no dependa de identificar al autor no elimina la exigencia de relación con el conflicto.'),
   ('no procede la inclusión, porque los homicidios urbanos nunca se relacionan con el conflicto y la ley excluye los hechos ocurridos en ciudades capitales', 'No hay exclusión por lugar; se valora la relación.')],
  'Ley 1448 de 2011, art. 3, par. 3; Corte Constitucional, C-781 de 2012', lib='C781', d=3, b=5, f='mejor', r='Delincuencia común sin relación con el conflicto: no es víctima de esta ley.'),
 MQ('M46q07', 'El caso de Cúcuta cambia en un dato: Ramiro Pabón fue asesinado porque dejó de pagar la «vacuna» mensual que una estructura armada cobra a los comerciantes del barrio para financiarse; la Defensoría emitió una alerta temprana sobre ese grupo, que disputa el territorio con otras organizaciones y tiene mando y armas largas. La Unidad niega la inclusión porque la estructura «es una banda criminal y no un grupo del conflicto».',
   'De acuerdo con la sentencia C-781 de 2012 sobre el artículo 3 de la Ley 1448 de 2011, el procurador judicial debe sostener que la Unidad',
  ('debe valorar si existe una relación cercana y suficiente con el conflicto, porque la etiqueta del grupo no basta para excluir el hecho', 'Correcto. La Corte rechazó excluir los hechos por la sola calidad del autor; se valora caso a caso.'),
  [('acertó, porque los hechos de las bandas criminales están excluidos por definición del concepto de víctima del conflicto armado interno', 'La C-781 no permite esa exclusión automática.'),
   ('debe incluir a la viuda sin más análisis, porque toda extorsión cometida por un grupo con armas largas constituye infracción del DIH', 'La inclusión exige valorar la relación con el conflicto.'),
   ('carece de competencia para decidir, porque la calidad del grupo armado solo puede definirla la jurisdicción penal en la sentencia condenatoria', 'La Unidad sí valora; no se exige condena.')],
  'Corte Constitucional, C-781 de 2012; Ley 1448 de 2011, arts. 3 y 156', lib='C781', d=3, b=5, f='contrastado', r='Relación cercana y suficiente, caso a caso; la etiqueta no basta.'),
 MQ('M46q08', 'En Riohacha, la Asociación de Familias de Mingueo pide al procurador judicial que solicite a la Unidad la indemnización administrativa individual de las familias de once campesinos asesinados por un grupo armado en 1982. Los familiares aportan registros civiles y recortes de prensa de la época. La Unidad respondió que solo puede ofrecer medidas colectivas. La asociación insiste en que la masacre está plenamente probada y fue reconocida por el alcalde en un acto público.',
   'Según el parágrafo 4 del artículo 3 de la Ley 1448 de 2011, en el texto de la Ley 2421 de 2024, el procurador debe orientar a las familias en el sentido de que',
  ('tienen derecho a la verdad, a la reparación simbólica y a garantías de no repetición, de carácter colectivo, pero no a la indemnización individual', 'Correcto. Hechos anteriores a 1985: medidas plurales y colectivas, sin individualización.'),
  [('tienen derecho a la indemnización individual, porque la masacre está probada y la ley protege a todas las víctimas del conflicto armado desde el año 1964', 'La ley fija el 1 de enero de 1985 como fecha para las medidas plenas.'),
   ('no tienen ningún derecho bajo la Ley 1448, porque esa ley solo cobija hechos ocurridos desde el 1 de enero de 1985 sin excepción alguna', 'El par. 4 reconoce medidas para los hechos anteriores.'),
   ('tienen derecho a la indemnización individual si un juez declara la masacre como crimen de lesa humanidad, porque así se levanta el límite de 1985', 'No existe esa vía en la ley.')],
  'Ley 1448 de 2011, art. 3, par. 4 (Ley 2421 de 2024)', lib='L1448', d=3, b=4, f='quepasa', r='Antes de 1985: verdad, reparación simbólica y no repetición, colectivas.'),
 MQ('M46q09', 'Kevin Arango, soldado que prestaba el servicio militar obligatorio, perdió una pierna en 2026 al pisar una mina antipersonal instalada por un grupo armado ilegal en una vereda de Puerto Rico (Caquetá). Recibió atención y la indemnización de su régimen especial. Pide ahora a la Unidad la indemnización administrativa de la Ley 1448, y la Unidad le responde que no es víctima «porque es un combatiente». Su madre acude al procurador judicial de Florencia.',
   'De acuerdo con el artículo 3 de la Ley 1448 de 2011 y su parágrafo 1, en el texto de la Ley 2421 de 2024, el procurador debe sostener que',
  ('el soldado es víctima y tiene derecho a medidas de satisfacción y no repetición, pero su reparación económica se rige por el régimen especial que ya lo cubrió', 'Correcto. Par. 1: régimen especial para lo económico; satisfacción y no repetición por la Ley 1448.'),
  [('el soldado no es víctima, porque los miembros de la Fuerza Pública son combatientes y la ley excluye a quienes participan en las hostilidades', 'La ley reconoce como víctimas a los miembros de la Fuerza Pública.'),
   ('el soldado tiene derecho a la indemnización administrativa además de la del régimen especial, porque la ley ordena sumar en todos los casos ambas reparaciones económicas', 'La reparación económica es la del régimen especial, salvo que quede por fuera de él.'),
   ('el soldado solo puede ser reparado por la JEP, porque las víctimas de minas antipersonal están sujetas de manera exclusiva al Sistema Integral', 'No existe esa exclusividad.')],
  'Ley 1448 de 2011, art. 3, inc. 3 y par. 1 (Ley 2421 de 2024)', lib='L1448', d=3, b=4, f='mejor', r='Fuerza Pública: lo económico, por su régimen; satisfacción y no repetición, por la Ley 1448.'),
 MQ('M46q10', 'En Quibdó, Dioselina Mosquera llega a la Personería para declarar que su hijo fue desaparecido en 2026 en el río Atrato. No tiene denuncia penal porque teme represalias, no sabe quiénes fueron y solo lleva su cédula y el registro civil de su hijo. El funcionario le exige la denuncia ante la Fiscalía y un certificado de la autoridad del lugar como condición para recibirle la declaración. Ella consulta al procurador judicial, que supervisa la actuación.',
   'Con fundamento en los artículos 3 y 5 de la Ley 1448 de 2011, el procurador debe advertir que la declaración',
  ('debe recibirse sin esas exigencias, porque se presume la buena fe de la víctima y su condición no depende de identificar o denunciar al autor', 'Correcto. Buena fe, prueba sumaria e independencia de la identificación del autor.'),
  [('solo puede recibirse con la denuncia penal, porque sin ella no hay prueba de que el hecho haya ocurrido con ocasión del conflicto armado interno', 'La ley no exige denuncia; basta la prueba sumaria.'),
   ('debe recibirse, pero la Unidad debe negar la inclusión mientras no se identifique al autor, porque sin autor no hay infracción del DIH', 'La condición de víctima no depende de identificar al autor.'),
   ('debe remitirse a la Fiscalía para que ella la tome, porque la desaparición forzada es un delito y solo esa entidad puede recibir el relato', 'La declaración se rinde ante el Ministerio Público.')],
  'Ley 1448 de 2011, arts. 3 y 5', lib='L1448', d=3, b=4, f='mejor', r='Buena fe y prueba sumaria; no se exige denuncia ni autor identificado.'),
 MQ('M46q11', 'El lunes 5 de abril de 2027, la Personería de Medellín tomó la declaración de Gloria Restrepo por el desplazamiento de su familia desde Ituango y la remitió ese mismo día a la Unidad para las Víctimas, que la recibió también ese día. A mediados de julio de 2027 la Unidad no ha decidido. La señora acude al procurador judicial, quien quiere saber desde qué fecha la Unidad está en mora.',
   'Según el artículo 156 de la Ley 1448 de 2011, que fija un término máximo de 60 días hábiles para decidir sobre la inclusión, la Unidad',
  ('debía decidir a más tardar el jueves 1 de julio de 2027, de modo que desde el día siguiente está en mora y el procurador puede requerirla', 'Correcto. 60 días hábiles desde el 5 de abril de 2027, descontando festivos: 1 de julio de 2027.'),
  [('debía decidir a más tardar el viernes 4 de junio de 2027, porque los 60 días del término legal se cuentan en días calendario', 'Son días hábiles.'),
   ('no está en mora, porque el término de 60 días hábiles solo empieza a correr cuando la Unidad termina de valorar la declaración recibida', 'El término es para decidir, no corre desde el fin de la valoración.'),
   ('debía decidir a más tardar el lunes 28 de junio de 2027, porque en el cómputo no se descuentan los festivos de junio ni los de mayo', 'Los festivos no son hábiles y se descuentan.')],
  'Ley 1448 de 2011, art. 156', lib='L1448', d=3, b=3, f='calculo', r='60 días hábiles: cuente con calendario y festivos.'),
 MQ('M46q12', 'En Santa Marta, la Unidad liquidó la indemnización administrativa de Esther Fonseca, víctima de desplazamiento, y le descontó el valor de tres giros de ayuda humanitaria que había recibido y el costo de su atención psicosocial en el hospital público. La resolución dice que así se evita «un doble pago». La víctima, que tiene setenta años y vive sola, pide orientación al procurador judicial, quien revisa la liquidación.',
   'De acuerdo con los parágrafos 1 y 2 del artículo 25 de la Ley 1448 de 2011, en el texto de la Ley 2421 de 2024, el procurador debe',
  ('pedir a la Unidad que corrija la liquidación, porque ni la asistencia ni la ayuda humanitaria son reparación y su valor no se descuenta de la indemnización', 'Correcto. Los pars. 1 y 2 prohíben esos descuentos.'),
  [('avalar la liquidación, porque la ayuda humanitaria y la atención en salud son reparación anticipada y descontarlas evita un pago doble al Estado', 'La ley dice lo contrario: no son reparación.'),
   ('pedir que se descuente solo la ayuda humanitaria, porque la atención psicosocial es rehabilitación y esta sí hace parte de la reparación integral', 'La ayuda humanitaria tampoco se descuenta.'),
   ('liquidar él mismo la indemnización correcta, porque el Ministerio Público fija el monto cuando la Unidad desconoce los parágrafos del artículo 25 de la Ley 1448', 'El procurador no liquida: pide a la autoridad que corrija.')],
  'Ley 1448 de 2011, art. 25, pars. 1 y 2 (Ley 2421 de 2024)', lib='L1448', d=3, b=4, f='mejor', r='Ayudar no es reparar: nada de eso se descuenta.'),
]

QS += [
 MQ('M46q13', 'En Montería, Abelardo Petro pide la restitución de una parcela de 18 hectáreas en Tierralta (Córdoba), que poseía y de la que fue expulsado por un grupo paramilitar en mayo de 1988; ese año vendió la parcela, bajo amenazas, a un hombre del grupo. Está incluido en el Registro Único de Víctimas por el desplazamiento. La Unidad de Restitución de Tierras le niega la inscripción del predio. Abelardo acude al procurador judicial especializado en restitución.',
   'De acuerdo con los artículos 3 y 75 de la Ley 1448 de 2011, el procurador debe orientarlo en el sentido de que',
  ('no es titular de la restitución, porque el despojo ocurrió antes del 1 de enero de 1991, aunque conserva la calidad de víctima para las demás medidas', 'Correcto. Restitución: hechos desde 1991. Víctima: desde 1985.'),
  [('es titular de la restitución, porque la ley protege a las víctimas por hechos ocurridos desde el 1 de enero de 1985 en todas sus medidas de reparación', 'La restitución tiene su propia fecha: 1991.'),
   ('no tiene ningún derecho como víctima, porque si no es titular de la restitución tampoco puede recibir las otras medidas de reparación de la ley', 'Sigue siendo víctima desde 1985.'),
   ('es titular de la restitución solo si prueba que el comprador fue condenado, porque esa condena traslada la fecha del despojo al momento del fallo', 'No existe esa regla.')],
  'Ley 1448 de 2011, arts. 3 y 75', lib='L1448', d=3, b=4, f='quepasa', r='Víctima desde 1985; restitución desde 1991.'),
 MQ('M46q14', 'El caso de Tierralta cambia en dos datos: Abelardo Petro fue expulsado en mayo de 1993, y la parcela de 18 hectáreas no tenía título: era un baldío que él explotaba con cultivos y animales desde 1984 y cuya adjudicación pensaba pedir al INCORA. La Unidad de Restitución de Tierras le niega la inscripción del predio porque «solo los propietarios inscritos pueden pedir la restitución».',
   'Según el artículo 75 de la Ley 1448 de 2011, sobre la titularidad de Abelardo el procurador debe sostener que',
  ('es titular, porque la ley reconoce como titulares a los explotadores de baldíos cuya propiedad pretendían adquirir por adjudicación', 'Correcto. Art. 75: propietarios, poseedores y explotadores de baldíos.'),
  [('no es titular, porque la restitución solo protege el derecho de dominio inscrito y el baldío pertenece a la Nación mientras no se adjudique', 'La ley incluye expresamente a los explotadores de baldíos.'),
   ('no es titular, porque quien explota un baldío es un simple ocupante y la ley solo protege a los propietarios y a los poseedores del predio', 'Los explotadores de baldíos están en el art. 75.'),
   ('es titular, pero solo para recibir una compensación en dinero, porque un baldío no puede ser restituido a quien nunca recibió la adjudicación', 'Puede pedirse la restitución con la formalización correspondiente.')],
  'Ley 1448 de 2011, art. 75', lib='L1448', d=3, b=4, f='contrastado', r='Titulares: propietario, poseedor y explotador de baldío.'),
 MQ('M46q15', 'En Valledupar, el abogado de la familia Arias presenta directamente ante el juez civil del circuito especializado en restitución una demanda por la finca El Silencio, en Pueblo Bello (Cesar), de la que fueron desplazados en 2002. El predio está en una zona ya microfocalizada, pero la familia nunca pidió su inscripción a la Unidad de Restitución de Tierras, porque «el trámite administrativo demora mucho». El juez pide concepto al procurador judicial.',
   'De acuerdo con el artículo 76 de la Ley 1448 de 2011, en el texto de la Ley 2421 de 2024, el procurador debe conceptuar que',
  ('la demanda no puede tramitarse, porque la inscripción del predio en el Registro de Tierras Despojadas es requisito de procedibilidad de la acción', 'Correcto. Art. 76: la inscripción es requisito de procedibilidad.'),
  [('la demanda debe admitirse, porque el registro es un trámite optativo para la víctima y el juez especializado puede ordenarlo dentro del mismo proceso judicial', 'La ley lo hace requisito previo.'),
   ('la demanda debe admitirse, porque la demora de la Unidad viola el debido proceso y autoriza a la víctima a acudir directamente al juez', 'La mora se combate con el término legal de 60 días, no omitiendo el registro.'),
   ('la demanda debe remitirse a la jurisdicción agraria, porque los predios rurales sin registro de despojo se rigen por el Procedimiento Único', 'Es un proceso de restitución; falta el requisito previo.')],
  'Ley 1448 de 2011, art. 76 (Ley 2421 de 2024)', lib='L1448', d=3, b=4, f='quesigue', r='Sin inscripción en el registro no hay demanda de restitución.'),
 MQ('M46q16', 'Ante el juez especializado en restitución de Cartagena cursa la solicitud de Noemí Barrios sobre un predio en El Carmen de Bolívar, que ella vendió en 2001. El comprador fue Evaristo Lugo, condenado en 2010 por concierto para delinquir agravado por pertenecer a un bloque paramilitar. Su heredero se opone con la escritura y la prueba de que Lugo pagó el precio comercial de la época, según un avalúo privado. El procurador debe pronunciarse sobre ese contrato.',
   'Según el numeral 1 del artículo 77 de la Ley 1448 de 2011, sobre la venta de 2001 el procurador debe sostener que',
  ('se presume de derecho la ausencia de consentimiento y la nulidad absoluta del contrato, de modo que el avalúo del opositor no puede desvirtuarla', 'Correcto. Contrato con condenado por pertenencia a grupo armado: presunción de derecho, sin prueba en contrario.'),
  [('se presume legalmente el despojo, pero el opositor la desvirtúa con el avalúo, porque el pago del precio comercial prueba la libertad de la vendedora', 'Es presunción de derecho, no legal.'),
   ('no opera ninguna presunción, porque la condena de Lugo es posterior a la venta y las presunciones solo valen para condenas anteriores al contrato', 'La norma no exige que la condena sea anterior al negocio.'),
   ('se presume la mala fe del heredero, quien debe responder penalmente, porque la responsabilidad del condenado se transmite a sus herederos', 'La presunción recae sobre el contrato, no sobre la responsabilidad penal.')],
  'Ley 1448 de 2011, art. 77, num. 1', lib='L1448', d=3, b=5, f='quepasa', r='Contrato con condenado por grupo armado o narcotráfico: presunción de derecho.'),
 MQ('M46q17', 'El caso de El Carmen de Bolívar cambia en un dato: Evaristo Lugo nunca fue condenado, aunque la comunidad lo señalaba como colaborador del bloque paramilitar. La escritura de 2001 dice que pagó 8 millones, y el dictamen pericial decretado por el juez establece que el valor real del predio era de 30 millones. El heredero se opone y aporta testigos que afirman que la vendedora quería irse de la región.',
   'Con base en el artículo 77 de la Ley 1448 de 2011, sobre la venta de 2001 el procurador debe sostener que',
  ('opera la presunción legal por precio inferior al cincuenta por ciento del valor real, que el opositor puede desvirtuar con pruebas en contrario', 'Correcto. Lit. d del num. 2: presunción legal; admite prueba en contrario.'),
  [('opera la presunción de derecho del numeral 1, porque basta que la comunidad señale al comprador como colaborador del grupo armado', 'El num. 1 exige condena.'),
   ('no opera ninguna presunción, porque sin condena del comprador la víctima debe probar por sí misma todos los hechos del despojo', 'Hay presunciones legales y la carga se invierte (art. 78).'),
   ('opera la presunción legal por precio irrisorio, que no admite prueba en contrario cuando el valor pagado es inferior a la tercera parte', 'La presunción del num. 2 es legal y la norma usa el 50 %.')],
  'Ley 1448 de 2011, art. 77, num. 2, lit. d', lib='L1448', d=3, b=5, f='contrastado', r='Precio menor al 50 % del valor real: presunción legal.'),
 MQ('M46q18', 'En Turbo, el juez especializado tramita la restitución de una parcela solicitada por Celso Úsuga, reconocido como desplazado en el Registro Único, que aporta una carta venta de 1994 y declaraciones de vecinos sobre su posesión. El opositor, Wilmer Cuesta, actual ocupante, también está inscrito en el Registro Único como desplazado y afirma que fue despojado del mismo predio en 2001 por otro grupo. El juez pregunta al procurador a quién corresponde la carga de la prueba.',
   'De acuerdo con el artículo 78 de la Ley 1448 de 2011, sobre la carga de la prueba el procurador debe conceptuar que',
  ('no se traslada al opositor, porque él también está reconocido como desplazado y alega haber sido despojado del mismo predio', 'Correcto. Excepción del art. 78.'),
  [('se traslada siempre al opositor, porque basta la prueba sumaria y el reconocimiento como desplazado del solicitante para invertirla', 'Se omite la excepción.'),
   ('corresponde al juez, porque en la restitución no hay cargas probatorias y el juez debe probar de oficio todos los hechos del caso', 'El art. 78 sí fija reglas de carga.'),
   ('corresponde al solicitante en todo caso, porque la inversión de la carga solo opera cuando el opositor es una empresa o un tercero no desplazado', 'La regla general es la inversión; la excepción es la que opera aquí.')],
  'Ley 1448 de 2011, art. 78', lib='L1448', d=3, b=5, f='mejor', r='Carga al opositor, salvo que él también sea desplazado o despojado del mismo predio.'),
 MQ('M46q19', 'En Popayán, el juez especializado en restitución admitió la solicitud sobre un predio en Cajibío (Cauca). El auto admisorio le fue notificado al actual ocupante, la sociedad Forestal Andina S. A. S., el lunes 9 de agosto de 2027. La sociedad presentó su escrito de oposición el jueves 2 de septiembre de 2027, con la escritura y fotos de sus plantaciones. El solicitante pide al procurador judicial que alegue que la oposición no puede tenerse en cuenta.',
   'Según el artículo 88 de la Ley 1448 de 2011, con el término de quince días contado desde la notificación del auto admisorio, el procurador debe sostener que la oposición',
  ('es extemporánea, porque el término de quince días hábiles venció el martes 31 de agosto de 2027, dos días hábiles antes de que se presentara', 'Correcto. 15 días hábiles desde el 9 de agosto, descontando el 16 de agosto (festivo): 31 de agosto.'),
  [('es oportuna, porque los quince días se cuentan en días hábiles desde el día siguiente y el festivo de agosto extiende el plazo hasta el 3 de septiembre', 'Un solo festivo corre el plazo un día, no hasta el 3 de septiembre.'),
   ('es oportuna, porque la ley no fija término para oponerse y el opositor puede intervenir en cualquier momento antes de que se dicte el fallo', 'Hay término de quince días.'),
   ('es extemporánea, porque el término de quince días calendario venció el martes 24 de agosto de 2027, sin descontar los fines de semana', 'Se cuentan días hábiles.')],
  'Ley 1448 de 2011, art. 88; Corte Constitucional, C-438 de 2013 (según la compilación)', lib='L1448', d=3, b=3, f='calculo', r='Oposición: 15 días hábiles desde la notificación del auto admisorio.'),
 MQ('M46q20', 'En Santa Marta, la sociedad Palmas del Caribe S. A. compró en 2006 tres parcelas en Zona Bananera (Magdalena), en una región donde la violencia paramilitar y los desplazamientos masivos eran de público conocimiento y habían sido registrados por la prensa nacional. No hizo ningún estudio sobre la historia de los predios ni sobre los anteriores ocupantes. En el proceso de restitución pide que, si se restituye, se le compense, porque pagó el precio y tiene escrituras.',
   'Con fundamento en los artículos 88, 91 y 98 de la Ley 1448 de 2011, el procurador debe sostener que la sociedad',
  ('no tiene derecho a compensación, porque comprar en una zona de violencia notoria sin ninguna diligencia excluye la buena fe exenta de culpa', 'Correcto. La compensación exige buena fe exenta de culpa.'),
  [('tiene derecho a compensación, porque la buena fe se presume y la escritura registrada demuestra que actuó con conciencia de estar en lo legal', 'Se exige buena fe exenta de culpa, que es más que la buena fe simple.'),
   ('tiene derecho a compensación por el valor comercial actual, porque las mejoras realizadas siempre deben pagarse a quien deba entregar el predio', 'La compensación exige buena fe exenta de culpa y no supera el valor probado.'),
   ('no tiene derecho a compensación, porque la ley prohíbe en todo caso compensar a las personas jurídicas que se oponen a la restitución', 'No hay esa prohibición; lo que falta es la buena fe exenta de culpa.')],
  'Ley 1448 de 2011, arts. 88, 91 y 98', lib='L1448', d=3, b=5, f='mejor', r='Compensación solo con buena fe exenta de culpa.'),
 MQ('M46q21', 'El caso de Zona Bananera cambia en un dato: el opositor no es la sociedad, sino Ismael Rangel, campesino analfabeta que en 2012 compró a un vecino, por un precio bajo, una de las parcelas de 4 hectáreas, donde vive con su esposa y cuatro hijos; no tiene otra tierra, nunca tuvo relación con los grupos armados ni con el despojo y no sabía de la historia del predio. No acredita haber hecho ningún estudio de títulos.',
   'De acuerdo con el artículo 88 de la Ley 1448 de 2011, interpretado en la sentencia C-330 de 2016, frente a la oposición de Ismael el procurador debe pedir que',
  ('se le aplique de manera diferencial el estándar de buena fe exenta de culpa, por ser segundo ocupante vulnerable sin relación con el despojo', 'Correcto. La C-330 de 2016 ordenó flexibilizar el estándar para estos segundos ocupantes.'),
  [('se le exija la misma diligencia que a la sociedad Palmas del Caribe, porque el estándar de buena fe exenta de culpa es igual para todos los opositores', 'La Corte ordenó un trato diferencial para los segundos ocupantes vulnerables.'),
   ('se niegue la restitución a la víctima, porque la vulnerabilidad del segundo ocupante prevalece siempre sobre el derecho del despojado a volver', 'El derecho a la restitución no desaparece; se protege también al ocupante.'),
   ('se le adjudique la parcela por prescripción, porque lleva más de diez años en el predio y la ley ordena preferir al ocupante de buena fe', 'No hay prescripción a favor del ocupante contra el despojado.')],
  'Ley 1448 de 2011, art. 88; Corte Constitucional, C-330 de 2016 (según la compilación)', lib='L1448', d=3, b=5, f='contrastado', r='Segundo ocupante vulnerable sin relación con el despojo: estándar diferencial.'),
 MQ('M46q22', 'En Barrancabermeja, el juez civil del circuito especializado en restitución tramita una solicitud sobre un predio en Puerto Wilches (Santander). Al vencer el término, se presentó oportunamente un opositor que alega compra de buena fe. El juez practicó las pruebas y anuncia que dictará sentencia. El procurador judicial revisa el expediente antes de la audiencia.',
   'Según el artículo 79 de la Ley 1448 de 2011, ante la existencia de un opositor reconocido, el procurador debe advertir al juez que',
  ('debe remitir el proceso al Tribunal antes del fallo, porque cuando hay opositores el juez lo tramita y el Tribunal decide en única instancia', 'Correcto. Con opositores, decide la Sala Civil especializada del Tribunal.'),
  [('puede dictar la sentencia de primera instancia, porque la oposición solo hace procedente el recurso de apelación ante el Tribunal Superior', 'La ley fija única instancia en el Tribunal, no apelación.'),
   ('debe remitir el proceso a la Corte Suprema, porque los procesos con opositores son de competencia de la Sala de Casación Civil en única instancia', 'La competencia es del Tribunal.'),
   ('debe suspender el proceso hasta que un juez civil decida la compra, porque la buena fe del opositor es un asunto de la jurisdicción ordinaria', 'El juez de restitución decide sobre la oposición.')],
  'Ley 1448 de 2011, art. 79', lib='L1448', d=2, b=3, f='quien', r='Con opositores: el juez instruye, el Tribunal decide.'),
 MQ('M46q23', 'En Ibagué, sin opositores reconocidos, el juez civil del circuito especializado en restitución dictó sentencia en la que negó la restitución de un predio en Ataco (Tolima) a Hernando Lozano, al considerar que no probó su calidad de poseedor. Hernando, que no tiene abogado, no interpuso ningún recurso. El procurador judicial considera que el juez no valoró las presunciones legales que favorecían al solicitante.',
   'De acuerdo con el artículo 79 de la Ley 1448 de 2011, frente a esa sentencia el procurador debe tener en cuenta que',
  ('la sentencia debe ir en consulta ante el Tribunal, porque no decretó la restitución a favor del solicitante, aunque nadie la haya recurrido', 'Correcto. Consulta de las sentencias que no decretan la restitución.'),
  [('la sentencia quedó en firme, porque el proceso es de única instancia y el solicitante no interpuso ningún recurso dentro del término legal', 'Procede la consulta.'),
   ('debe interponer el recurso de apelación, porque solo el Ministerio Público puede llevar al Tribunal una sentencia que niega la restitución', 'El mecanismo es la consulta, que opera por ministerio de la ley.'),
   ('debe pedir la revisión ante la Corte Suprema, porque es el único medio para cuestionar una sentencia de restitución dictada en única instancia', 'Antes de la revisión opera la consulta.')],
  'Ley 1448 de 2011, art. 79', lib='L1448', d=2, b=3, f='quesigue', r='Sentencia del juez que niega la restitución: consulta.'),
 MQ('M46q24', 'En Mocoa, en marzo de 2026, Rubiela Jansasoy recibió la entrega material de la finca que le fue restituida por sentencia en Villagarzón (Putumayo). En noviembre de 2026 la vendió por escritura a un ganadero vecino, sin pedir autorización al juez; antes, en julio, había constituido una hipoteca a favor de un banco vigilado por la Superintendencia Financiera para financiar un cultivo de cacao. El registrador consulta al procurador judicial.',
   'Según el artículo 101 de la Ley 1448 de 2011, sobre la venta y la hipoteca que hizo la propietaria restituida, el procurador debe advertir que',
  ('la venta es ineficaz de pleno derecho por hacerse dentro de los dos años sin autorización del juez, mientras que la hipoteca con el banco es válida', 'Correcto. Protección de dos años con excepción de los créditos con entidades vigiladas.'),
  [('ambos actos son válidos, porque la víctima restituida es propietaria plena y puede disponer libremente de la finca desde la entrega material', 'Existe la protección de dos años.'),
   ('ambos actos son ineficaces, porque durante los dos años la finca no puede ser objeto de ningún gravamen ni negocio de cualquier naturaleza', 'Se exceptúan los créditos con entidades vigiladas.'),
   ('la venta es anulable a petición del juez dentro de los dos años, porque la ley exige una sentencia que declare la nulidad relativa del contrato', 'Es ineficacia de pleno derecho, sin declaración judicial.')],
  'Ley 1448 de 2011, art. 101', lib='L1448', d=3, b=4, f='quepasa', r='Dos años intransferible; ineficaz sin autorización; créditos vigilados, sí.'),
 MQ('M46q25', 'En Zipaquirá cursa la restitución de un predio en Caparrapí (Cundinamarca) solicitado por Domitila Salgado, quien lo poseía como dueña sin título desde 1985 y fue desplazada en 1996. El juez da por probados la posesión y el despojo. La titular inscrita, una sociedad liquidada, no aparece. El apoderado de Domitila pide que la sentencia, además de restituir, declare la pertenencia, pero el juez duda porque «el desplazamiento interrumpió la posesión».',
   'Con base en el artículo 74 de la Ley 1448 de 2011, sobre la interrupción de la posesión y la pertenencia pedida, el procurador debe conceptuar que',
  ('el despojo no interrumpió la prescripción a favor de la poseedora, y si cumplió el término el juez puede declarar la pertenencia en la misma sentencia', 'Correcto. Art. 74: no interrupción y pertenencia en el mismo fallo.'),
  [('el desplazamiento interrumpió la posesión, de modo que la víctima debe iniciar de nuevo el término de posesión desde el momento de la restitución del predio', 'La ley dice que no se interrumpe.'),
   ('la pertenencia debe pedirse en un proceso separado ante el juez civil, porque el juez de restitución carece de competencia para declararla', 'El art. 74 permite pedirla en el mismo proceso.'),
   ('la víctima solo puede recibir una compensación en dinero, porque la posesión sin título no da derecho a que se restituya el predio poseído', 'Los poseedores son titulares de la restitución (art. 75).')],
  'Ley 1448 de 2011, arts. 74 y 75', lib='L1448', d=3, b=4, f='quepasa', r='El despojo no interrumpe la prescripción; pertenencia en la misma sentencia.'),
 MQ('M46q26', 'En Medellín, la Fiscalía investiga en la justicia ordinaria a Germán Restrepo, empresario ganadero, por haber financiado entre 1997 y 2003 a un bloque paramilitar en el Urabá. Restrepo no ha manifestado interés en acudir a la JEP. Las víctimas, a través de su apoderado, piden al procurador judicial que solicite a la JEP que «asuma de inmediato el caso, porque es un crimen del conflicto anterior a 2016».',
   'De acuerdo con el Acto Legislativo 01 de 2017 y el artículo 63 de la Ley 1957 de 2019, el procurador debe responder que',
  ('el caso sigue en la justicia ordinaria, porque los terceros civiles solo quedan sujetos a la JEP si se someten de manera voluntaria a esa jurisdicción', 'Correcto. Terceros civiles: competencia de la JEP por sometimiento voluntario.'),
  [('la JEP debe asumir el caso, porque conoce de manera preferente y exclusiva de toda conducta relacionada con el conflicto cometida antes de 2016', 'Para los terceros civiles la competencia es voluntaria.'),
   ('el caso debe archivarse, porque las conductas de financiación de grupos armados cometidas antes de 2016 quedaron amnistiadas de manera general por el acuerdo final', 'No hay tal amnistía; el caso sigue en la justicia ordinaria.'),
   ('la JEP debe asumir el caso, porque la financiación de grupos armados es un crimen no amnistiable y esos crímenes solo los juzga la JEP', 'La gravedad no cambia la regla de sometimiento voluntario de terceros.')],
  'Acto Legislativo 01 de 2017, arts. transitorios 5 y 16; Ley 1957 de 2019, art. 63', lib='L1957', d=3, b=4, f='quien', r='Terceros civiles y agentes no Fuerza Pública: a la JEP, solo voluntariamente.'),
 MQ('M46q27', 'En Popayán, Arnulfo Cuetia, excombatiente firmante del acuerdo de paz y compareciente ante la JEP por hechos de 2003, es capturado por extorsionar a comerciantes de El Tambo (Cauca) en 2025. Su defensor pide al juez de control de garantías que remita la nueva investigación a la JEP, «porque Arnulfo ya es compareciente y la JEP es preferente y exclusiva». El procurador judicial interviene en la audiencia.',
   'Con fundamento en el artículo 5 transitorio del Acto Legislativo 01 de 2017 y en los artículos 8 y 20 de la Ley 1957 de 2019, el procurador debe sostener que',
  ('la extorsión de 2025 la conoce la justicia ordinaria, porque es posterior al 1 de diciembre de 2016, y puede afectar sus beneficios por la condicionalidad', 'Correcto. La JEP conoce de conductas anteriores al 1 de diciembre de 2016.'),
  [('la extorsión de 2025 debe remitirse a la JEP, porque la calidad de compareciente atrae a esa jurisdicción todas las conductas de la persona, aun las cometidas después', 'La competencia temporal es para conductas anteriores al 1 dic. 2016.'),
   ('la extorsión de 2025 la conoce la JEP, porque la cometió un excombatiente y la ley presume que guarda relación con el conflicto armado', 'No hay esa presunción ni competencia.'),
   ('la nueva investigación debe suspenderse hasta que la JEP dicte sentencia por los hechos de 2003, porque así lo exige la prevalencia de la JEP', 'No procede la suspensión; la nueva conducta sigue su curso.')],
  'Acto Legislativo 01 de 2017, art. transitorio 5; Ley 1957 de 2019, arts. 8 y 20', lib='L1957', d=3, b=4, f='quien', r='Después del 1 dic. 2016: justicia ordinaria y riesgo para los beneficios.'),
 MQ('M46q28', 'En la Sala de Justicia y Paz del Tribunal Superior de Medellín se dicta sentencia contra Alcides Mena, postulado desmovilizado de un bloque paramilitar, por homicidios y desplazamientos cometidos en Urabá. La pena ordinaria tasada es de 40 años. Alcides confesó todos los hechos, entregó sus bienes y colaboró en la búsqueda de desaparecidos. La defensa pide una pena alternativa de cuatro años; las víctimas piden la máxima. El procurador judicial debe pronunciarse.',
   'Según los artículos 3 y 29 de la Ley 975 de 2005, frente a la pena que pide la defensa, el procurador debe sostener que la pena alternativa',
  ('debe fijarse entre cinco y ocho años según la gravedad y la colaboración, y cumplida da lugar a la libertad a prueba por la mitad de la pena alternativa', 'Correcto. Mínimo cinco, máximo ocho años; libertad a prueba por la mitad.'),
  [('puede fijarse en cuatro años, porque la plena colaboración del postulado autoriza a rebajar la pena alternativa por debajo del mínimo legal', 'El mínimo es de cinco años.'),
   ('debe ser la máxima de ocho años, porque los homicidios y desplazamientos no permiten otra pena y la colaboración no se tiene en cuenta', 'La pena se tasa según la gravedad y la colaboración.'),
   ('debe fijarse entre cinco y ocho años, y cumplida da lugar a la libertad definitiva, porque la ley no prevé ningún periodo de prueba posterior', 'La ley prevé la libertad a prueba por la mitad de la pena.')],
  'Ley 975 de 2005, arts. 3 y 29', lib='L975', d=3, b=4, f='calculo', r='Pena alternativa de 5 a 8 años; libertad a prueba por la mitad.'),
]

EX = {
'M46q01': '''**La regla.** Las víctimas declaran ante el Ministerio Público dentro de los tres años siguientes a la ocurrencia del hecho, cuando este es posterior a la ley; si una fuerza mayor lo impidió, el término corre desde que cesa (Ley 1448, art. 155, texto de la Ley 2343 de 2023). Presentada la solicitud, la Unidad para las Víctimas valora y decide sobre la inclusión (art. 156).

**Interpretación.** El Ministerio Público es la puerta de entrada: recibe la declaración y la remite. No tiene la competencia para negar la solicitud por extemporánea ni para incluir a nadie; esa decisión es de la Unidad, que valora con los principios de buena fe y prevalencia del derecho sustancial.

**Paso a paso.** Hecho: 5 de octubre de 2024. Tres años después: 5 de octubre de 2027 (martes). La declaración llega el 12 de octubre de 2027: siete días después del vencimiento.

**En este caso.** La declaración está por fuera del término y no se alega fuerza mayor. El funcionario la recibe, deja constancia de lo que la declarante diga sobre la demora y la remite; la Unidad decidirá. El oficio de la declarante es relleno.

**Las trampas.** El término de dos años es el del texto original de 2011, hoy modificado. El término corre desde el hecho, no desde la llegada a la ciudad. Y la tutela no es un requisito para que se reciba una declaración.''',
'M46q02': '''**La regla.** En el evento de fuerza mayor que haya impedido a la víctima declarar, el término se empieza a contar desde el momento en que cesen las circunstancias que motivaron el impedimento; la víctima informa al Ministerio Público, que remite esa información a la Unidad para las Víctimas (Ley 1448, art. 155, texto de la Ley 2343 de 2023).

**Interpretación.** No es una suspensión indefinida ni una excepción que deba declarar un juez: es una regla sobre el inicio del término. El secuestro por el mismo grupo armado es la fuerza mayor típica: impide física y absolutamente acudir a declarar.

**Paso a paso.** Cesó el impedimento: 20 de febrero de 2026 (liberación). Tres años desde entonces: 20 de febrero de 2029. La declaración del 12 de octubre de 2027 está dentro del término.

**En este caso.** La constancia de la Fiscalía acredita la liberación. El procurador recibe la declaración, deja constancia de la fuerza mayor y la remite a la Unidad con esa información.

**Las trampas.** Creer que el término es puramente objetivo; exigir una sentencia que declare la fuerza mayor; o pensar que las víctimas directas no tienen término. Todas las víctimas tienen término: lo que cambia es el momento desde el que corre.''',
'M46q03': '''**La regla.** Son víctimas el cónyuge, el compañero permanente, la pareja del mismo sexo y los familiares en primer grado de consanguinidad, de crianza o primero civil de la víctima directa asesinada, desaparecida o secuestrada; a falta de ellos, lo son los familiares del segundo grado de consanguinidad (Ley 1448, art. 3, texto de la Ley 2421 de 2024). La condición de víctima no depende de que se identifique, capture o condene al autor.

**Interpretación.** La ley ordena a los familiares en dos escalones. El segundo se abre cuando no existe nadie en el primero. Los abuelos son parientes en segundo grado de consanguinidad.

**En este caso.** Andrés no tenía cónyuge, compañera ni hijos, y sus padres murieron en 2015: el primer escalón está vacío. Los abuelos entran en el segundo. El hecho de que lo hayan criado refuerza el vínculo, pero el fundamento es la regla «a falta de ellos».

**Las trampas.** Leer solo la primera parte del inciso. Exigir dependencia económica, que la ley no pide. Exigir condena penal, cuando la ley dice lo contrario.''',
'M46q04': '''**La regla.** Los miembros de los grupos armados organizados al margen de la ley no son considerados víctimas, salvo los niños, niñas o adolescentes desvinculados siendo menores de edad; sus cónyuges, compañeros permanentes o parientes sí lo son como víctimas directas por el daño sufrido en sus derechos, pero no como víctimas indirectas por el daño sufrido por los miembros del grupo (Ley 1448, art. 3, par. 2, texto de la Ley 2421 de 2024).

**Interpretación.** La exclusión es personal: cubre al integrante adulto del grupo, no a su familia. Pero la familia solo es víctima por lo que ella misma sufrió, no por las heridas o la muerte del combatiente.

**En este caso.** Yeison era integrante adulto cuando fue herido: no es víctima por esas heridas. Leidy nunca perteneció al grupo y fue desplazada: es víctima directa del desplazamiento. El procurador debe orientar a cada uno según esa distinción.

**Las trampas.** Decir que ambos son víctimas porque todo hecho del conflicto cuenta. Excluir a Leidy por su relación con Yeison. O presentar a Leidy como víctima indirecta de las heridas de Yeison, lo que la ley prohíbe.''',
'M46q05': '''**La regla.** Son víctimas los niños, niñas y adolescentes reclutados ilícitamente siendo menores y desvinculados siendo menores de edad (Ley 1448, art. 3, inc. 4). La exclusión de los integrantes de grupos armados tiene esa misma excepción (par. 2).

**Interpretación.** La ley mira dos momentos: el reclutamiento y la desvinculación. Si ambos ocurrieron antes de los dieciocho años, el menor fue víctima del grupo, no uno de sus miembros para efectos de la ley.

**En este caso.** Yeison fue reclutado a los 14 años y se escapó a los 17: cumple la excepción. Es víctima por el reclutamiento y por el daño sufrido en ese periodo. La Unidad no puede negarle la inclusión por haber estado en el grupo. Leidy, por su parte, sigue siendo víctima del desplazamiento.

**Las trampas.** Aplicar la regla general de exclusión donde rige la excepción. Inventar una incompatibilidad con la ruta de reintegración. O fragmentar los daños con una prohibición de reparar los sufridos en combate que la ley no contiene.''',
'M46q06': '''**La regla.** No son víctimas quienes sufran un daño en sus derechos como consecuencia de actos de delincuencia común (Ley 1448, art. 3, par. 3). La C-781 de 2012 explicó que la relación con el conflicto se valora en cada caso: se exige una relación cercana y suficiente; los hechos sin esa relación se atienden por las vías ordinarias.

**Interpretación.** La amplitud de la noción de conflicto no convierte en víctima de esta ley a todo el que sufre un delito en una región con presencia de grupos armados. El criterio es material: qué hecho, quién lo cometió, con qué propósito.

**En este caso.** Los autores pertenecían a una banda de atracadores sin vínculo con grupos armados, y el móvil fue robar el celular y la caja. No hay relación cercana y suficiente con el conflicto. La viuda tiene derechos como víctima del delito en el proceso penal, pero no por esta ley. La opinión del vecino es relleno.

**Las trampas.** Atribuir a la Corte una presunción que no fijó. Confundir «no depende de identificar al autor» con «no importa quién lo cometió». O inventar una exclusión por el lugar del hecho.''',
'M46q07': '''**La regla.** La C-781 de 2012 sostuvo que la expresión «con ocasión del conflicto armado» tiene un sentido amplio y que la relación con el conflicto debe valorarse en cada caso, con el criterio de la relación cercana y suficiente; no se excluye un hecho por la sola calidad de su autor. La Unidad valora y decide la inclusión (Ley 1448, art. 156).

**Interpretación.** La Corte rechazó la exclusión automática de los hechos atribuidos a las llamadas bandas criminales. Lo que cuenta es el contexto: control territorial, estructura armada, financiación de la confrontación y riesgos documentados.

**En este caso.** La «vacuna» financia a una estructura con mando y armas largas que disputa el territorio, y hay alerta temprana de la Defensoría. La Unidad no puede negar la inclusión solo por la etiqueta; debe hacer el análisis del caso. El procurador puede pedirle que lo haga.

**Las trampas.** Excluir por definición a las bandas. Incluir automáticamente sin análisis. O exigir una sentencia penal que califique al grupo, cuando la Unidad hace su propia valoración y la condición de víctima no depende de la condena.''',
'M46q08': '''**La regla.** Las víctimas de hechos ocurridos antes del 1 de enero de 1985 tienen derecho a la verdad, a medidas de reparación simbólica y a garantías de no repetición, como parte del conglomerado social; esas medidas son de carácter plural y colectivo y no requieren individualización (Ley 1448, art. 3, par. 4, texto de la Ley 2421 de 2024).

**Interpretación.** El límite temporal de 1985 define el acceso a las medidas individuales, como la indemnización administrativa. Antes de esa fecha la ley no desconoce a las víctimas: les reconoce medidas de verdad, memoria y no repetición.

**En este caso.** La masacre de 1982 está probada y reconocida, pero eso no cambia la fecha. El procurador debe orientar a la asociación hacia las medidas colectivas y simbólicas y, si lo desean, hacia otras vías de verdad, como el aporte de testimonios al Centro de Memoria Histórica.

**Las trampas.** Inventar un límite de 1964. Decir que antes de 1985 no hay ningún derecho. O suponer que una calificación judicial como crimen de lesa humanidad levanta el límite de la ley.''',
'M46q09': '''**La regla.** Los miembros de la Fuerza Pública que, en cumplimiento de su deber, sufran infracciones al DIH o violaciones de derechos humanos son víctimas. Su reparación económica corresponde al régimen especial que les sea aplicable, y tienen derecho a las medidas de satisfacción y garantías de no repetición; si quedan por fuera de ese régimen, tienen derecho a todas las medidas, incluida la indemnización. Quienes prestan servicio militar también son reconocidos (Ley 1448, art. 3, inc. 3 y par. 1, texto de la Ley 2421 de 2024).

**Interpretación.** La ley evita el doble pago sin negar la condición de víctima: lo económico lo cubre el régimen especial; lo demás, la Ley 1448.

**En este caso.** Kevin es víctima de una mina instalada por un grupo armado. Ya recibió la indemnización del régimen especial. La Unidad no puede negarle la condición de víctima, pero tampoco debe pagarle una segunda indemnización; sí le corresponden satisfacción y no repetición.

**Las trampas.** Negarle la condición por ser combatiente; sumar las dos indemnizaciones; o mandarlo a la JEP, que no es una ventanilla de reparación individual.''',
'M46q10': '''**La regla.** El Estado presume la buena fe de las víctimas, que pueden acreditar el daño por cualquier medio; basta la prueba sumaria ante la autoridad administrativa para relevarlas de la carga de la prueba (Ley 1448, art. 5). La condición de víctima no depende de que se identifique, aprehenda, procese o condene al autor (art. 3). La declaración se presenta ante el Ministerio Público (art. 155).

**Interpretación.** Exigir denuncia o certificados como condición para recibir la declaración traslada a la víctima una carga que la ley le quita. El miedo a denunciar es frecuente y no puede cerrar la puerta del registro.

**En este caso.** Dioselina lleva su cédula y el registro civil de su hijo; su relato es la prueba sumaria. El funcionario de la Personería debe recibir la declaración. El procurador puede advertirlo y, si ella lo quiere, orientarla sobre la búsqueda urgente y la denuncia, sin condicionar el registro.

**Las trampas.** Hacer de la denuncia un requisito; negar la inclusión porque no hay autor identificado; o enviar a la víctima a la Fiscalía para declarar, cuando el canal es el Ministerio Público.''',
'M46q11': '''**La regla.** Presentada la solicitud ante el Ministerio Público, la Unidad para las Víctimas decide sobre la inclusión en el Registro Único en un término máximo de sesenta días hábiles (Ley 1448, art. 156).

**Interpretación.** Son días hábiles: no se cuentan sábados, domingos ni festivos. El término es para decidir; la valoración ocurre dentro de él.

**Paso a paso.** Inicio: lunes 5 de abril de 2027 (la declaración se tomó y llegó a la Unidad ese día). Se cuenta desde el día siguiente. Festivos hábiles que se descuentan en el periodo: 10 de mayo, 31 de mayo y 7 de junio (el 1 de mayo es sábado). Resultado del conteo con el calendario de festivos: el día hábil 60 es el jueves 1 de julio de 2027. Sin descontar los festivos se llegaría al lunes 28 de junio, y en días calendario al 4 de junio.

**En este caso.** A mediados de julio la Unidad está en mora desde el 2 de julio. El procurador puede requerirla para que decida y, si persiste, usar los mecanismos de vigilancia a su alcance.

**Las trampas.** Contar días calendario, olvidar los festivos, o creer que el término empieza cuando la Unidad termina de valorar.''',
'M46q12': '''**La regla.** La asistencia no sustituye la reparación: el costo de los servicios de asistencia no se descuenta de la indemnización administrativa o judicial (Ley 1448, art. 25, par. 1). La ayuda humanitaria tampoco constituye reparación ni se descuenta de la indemnización (par. 2, textos de la Ley 2421 de 2024).

**Interpretación.** La ley separa tres cosas: ayudar en la emergencia, atender las necesidades (salud, educación) y reparar el daño. Solo lo tercero es indemnización. Por eso la Unidad no puede presentar como «doble pago» lo que entregó para cubrir la urgencia o la atención.

**En este caso.** La resolución descontó los giros de ayuda humanitaria y el costo de la atención psicosocial. Ambos descuentos violan el art. 25. El procurador debe pedir a la Unidad que corrija la liquidación; la víctima puede además usar los recursos contra el acto.

**Las trampas.** Llamar a la ayuda «reparación anticipada»; aceptar solo uno de los descuentos; o que el procurador liquide por sí mismo, cuando su papel es pedir a la autoridad que corrija.''',
'M46q13': '''**La regla.** Son titulares de la acción de restitución los propietarios, poseedores o explotadores de baldíos despojados u obligados a abandonar sus predios por hechos ocurridos entre el 1 de enero de 1991 y el término de vigencia de la ley (Ley 1448, art. 75). En cambio, la condición de víctima cubre los hechos ocurridos desde el 1 de enero de 1985 (art. 3).

**Interpretación.** La ley fijó dos fechas distintas: una para ser víctima y otra para pedir la restitución jurídica y material de tierras. Entre 1985 y 1990 hay víctimas que no son titulares de la acción.

**En este caso.** El despojo ocurrió en mayo de 1988. Abelardo es víctima del desplazamiento y conserva el acceso a las demás medidas (indemnización, rehabilitación, satisfacción), pero no puede pedir la restitución por esta vía. El procurador debe explicárselo y orientarlo hacia las demás medidas.

**Las trampas.** Aplicar la fecha de 1985 a la restitución. Negarle toda medida por no ser titular. O inventar que la condena del comprador traslada la fecha del despojo.''',
'M46q14': '''**La regla.** Son titulares de la restitución los propietarios o poseedores de predios, o explotadores de baldíos cuya propiedad se pretenda adquirir por adjudicación, que fueron despojados u obligados a abandonarlos por hechos ocurridos desde el 1 de enero de 1991 (Ley 1448, art. 75).

**Interpretación.** La ley protege tres relaciones con la tierra, no solo el dominio inscrito. Para el explotador de un baldío, la restitución devuelve la relación jurídica que tenía, la expectativa de adjudicación, y el juez puede ordenar la formalización.

**En este caso.** Los dos datos cambian el resultado: el despojo es de 1993 (después de 1991) y Abelardo explotaba un baldío con la intención de pedir su adjudicación. Es titular, y la Unidad de Restitución no puede negar la inscripción por falta de dominio inscrito.

**Las trampas.** Exigir dominio inscrito. Tratar al explotador como un ocupante excluido. O reducir su derecho a una compensación en dinero, cuando la restitución es la medida preferente.''',
'M46q15': '''**La regla.** La inscripción del predio en el Registro de Tierras Despojadas y Abandonadas Forzosamente es requisito de procedibilidad para iniciar la acción de restitución. La Unidad de Restitución de Tierras decide dentro de los 60 días siguientes al inicio del estudio, prorrogables hasta por 30 días (Ley 1448, art. 76, texto de la Ley 2421 de 2024).

**Interpretación.** La etapa administrativa no es un trámite optativo: identifica el predio, la relación jurídica y a los ocupantes, y garantiza que estos sean comunicados. La lentitud se enfrenta exigiendo el cumplimiento del término, no saltándose la etapa.

**En este caso.** El predio está en zona microfocalizada, pero la familia nunca pidió la inscripción. Falta el requisito de procedibilidad. El procurador debe conceptuar en ese sentido y orientar a la familia para que presente la solicitud ante la Unidad.

**Las trampas.** Considerar el registro como optativo o subsanable por el juez; tratar la demora como causa para omitirlo; o mandar el caso a la jurisdicción agraria, que no es la vía de la restitución de tierras.''',
'M46q16': '''**La regla.** En los contratos celebrados con personas que hayan sido condenadas por pertenencia, colaboración o financiación de grupos armados al margen de la ley, o por narcotráfico, se presume de derecho la ausencia de consentimiento o la causa ilícita, lo que lleva a la inexistencia del acto y a la nulidad absoluta de los posteriores (Ley 1448, art. 77, num. 1).

**Interpretación.** Una presunción de derecho no admite prueba en contrario. El legislador entendió que vender a un integrante condenado de un grupo armado, en el contexto del conflicto, no es un acto libre.

**En este caso.** Lugo fue condenado por pertenecer a un bloque paramilitar. La presunción opera sobre la venta de 2001. El avalúo que muestra un precio comercial es irrelevante: no puede desvirtuar una presunción de derecho. La norma no exige que la condena sea anterior al contrato.

**Las trampas.** Tratarla como presunción legal; exigir una condena anterior al negocio; o confundir la consecuencia civil sobre el contrato con una responsabilidad penal del heredero, que no existe.''',
'M46q17': '''**La regla.** Salvo prueba en contrario, se presume la ausencia de consentimiento o causa lícita en los contratos en los que el valor formalmente consagrado o el efectivamente pagado sea inferior al cincuenta por ciento del valor real de los derechos cuya titularidad se traslada (Ley 1448, art. 77, num. 2, lit. d). El num. 1 (presunción de derecho) exige condena del contratante.

**Interpretación.** Las presunciones legales trasladan la carga de la prueba, pero admiten prueba en contrario. Son distintas de la presunción de derecho del num. 1, que no la admite.

**En este caso.** Lugo no fue condenado: no opera el num. 1. Pero pagó 8 millones por un predio que valía 30: menos de la mitad. Opera la presunción legal del lit. d. El heredero puede intentar desvirtuarla con sus testigos, aunque la carga es suya.

**Las trampas.** Basar la presunción de derecho en el señalamiento de la comunidad; negar toda presunción sin condena; o cambiar el porcentaje de la ley y decir que la presunción legal no admite prueba en contrario.''',
'M46q18': '''**La regla.** Basta la prueba sumaria de la propiedad, posesión u ocupación y el reconocimiento como desplazado en el proceso judicial, o en su defecto la prueba sumaria del despojo, para trasladar la carga de la prueba al demandado o a quienes se opongan, salvo que estos también hayan sido reconocidos como desplazados o despojados del mismo predio (Ley 1448, art. 78).

**Interpretación.** La inversión de la carga protege a la víctima frente a quien se aprovechó del despojo. Pero cuando dos víctimas se disputan el mismo predio, la ley no favorece a una sobre otra con la carga: cada una debe probar.

**En este caso.** Celso aporta prueba sumaria y está reconocido como desplazado; la regla general invertiría la carga. Pero Wilmer también está inscrito como desplazado y alega despojo del mismo predio: opera la excepción. El procurador debe conceptuar que la carga no se traslada al opositor.

**Las trampas.** Aplicar la regla general donde rige la excepción; afirmar que en la restitución no hay cargas; o limitar la inversión a empresas, lo que la ley no dice.''',
'M46q19': '''**La regla.** Las oposiciones se presentan dentro de los quince días siguientes, término que según la Corte Constitucional se cuenta desde la notificación del auto admisorio (Ley 1448, art. 88; C-438 de 2013, según las notas de la compilación oficial). Los términos de días en los procesos judiciales se cuentan en días hábiles.

**Interpretación.** El término es perentorio: la oposición extemporánea no puede tenerse como tal, sin perjuicio de que el juez decrete pruebas de oficio si las necesita.

**Paso a paso.** Notificación: lunes 9 de agosto de 2027. Se cuenta desde el día siguiente. El lunes 16 de agosto es festivo y no se cuenta. El día hábil 15 es el martes 31 de agosto de 2027. La oposición se presentó el jueves 2 de septiembre: dos días hábiles tarde.

**En este caso.** El procurador debe sostener que la oposición es extemporánea. Las fotos de las plantaciones no cambian el cómputo.

**Las trampas.** Contar días calendario (vencería el 24 de agosto); creer que el festivo corre el plazo más de un día; o decir que no hay término para oponerse.''',
'M46q20': '''**La regla.** El opositor debe probar la buena fe exenta de culpa (Ley 1448, art. 88). La sentencia decide sobre las compensaciones a favor de los opositores que la probaron (art. 91), y su valor no puede exceder el del predio acreditado en el proceso (art. 98).

**Interpretación.** La buena fe exenta de culpa es más exigente que la buena fe simple: exige haber obrado con la diligencia que habría tenido una persona prudente para conocer la situación real del bien. En una zona donde la violencia y los desplazamientos eran notorios, esa diligencia implica averiguar la historia de los predios.

**En este caso.** La sociedad compró en 2006 en Zona Bananera sin ningún estudio. La escritura prueba la tradición formal, no la diligencia. No hay derecho a compensación. El procurador debe sostenerlo.

**Las trampas.** Confundir la presunción de buena fe simple con la carga del art. 88; pedir el pago de mejoras a valor actual sin el requisito; o inventar una prohibición de compensar a personas jurídicas: lo que falla es la prueba, no la naturaleza del opositor.''',
'M46q21': '''**La regla.** El opositor debe probar la buena fe exenta de culpa (Ley 1448, art. 88). Según las notas de la compilación oficial, la Corte Constitucional, en la C-330 de 2016, dispuso que ese estándar se aplique de manera diferencial a los segundos ocupantes en situación de vulnerabilidad que no tuvieron relación directa ni indirecta con el despojo.

**Interpretación.** El estándar fue pensado para quienes se beneficiaron del despojo o compraron con poder económico y medios para averiguar. Exigir lo mismo a un campesino analfabeta sin tierra profundizaría su vulnerabilidad. La flexibilización no elimina el derecho de la víctima a la restitución: busca una solución también para el ocupante.

**En este caso.** Ismael compró 4 hectáreas, vive allí con su familia, no tiene otra tierra y no tuvo relación con el despojo. El procurador debe pedir que se le aplique el estándar diferencial y que se consideren medidas de atención para él.

**Las trampas.** Exigirle la diligencia de la sociedad; sacrificar el derecho de la víctima; o aplicar una prescripción a favor del ocupante, que no existe frente al despojado.''',
'M46q22': '''**La regla.** Los magistrados del Tribunal Superior (Sala Civil especializada en restitución de tierras) deciden en única instancia los procesos en que se reconozcan opositores; en esos casos, el juez especializado tramita el proceso hasta antes del fallo y lo remite al Tribunal (Ley 1448, art. 79).

**Interpretación.** La presencia de un opositor cambia la autoridad que decide, no el número de instancias: sigue siendo única instancia, pero en el Tribunal. La Corte Suprema conoce de la revisión (art. 92), no del fallo.

**En este caso.** Hay un opositor reconocido y el juez anuncia que dictará sentencia. El procurador debe advertirle que, terminadas las pruebas, debe remitir el expediente al Tribunal.

**Las trampas.** Creer que el juez dicta primera instancia y la oposición abre la apelación; enviar el proceso a la Corte Suprema; o suspenderlo para que un juez civil decida la buena fe, cuando esa es una cuestión propia del proceso de restitución.''',
'M46q23': '''**La regla.** Las sentencias proferidas por los jueces especializados en restitución que no decreten la restitución a favor del despojado son objeto de consulta ante el Tribunal Superior, en favor del despojado (Ley 1448, art. 79).

**Interpretación.** La consulta opera por ministerio de la ley: no depende de que la víctima o el Ministerio Público recurran. Es una garantía para la víctima, que muchas veces actúa sin abogado.

**En este caso.** El juez negó la restitución y nadie recurrió. La sentencia no quedó en firme: debe ir en consulta. El procurador debe velar por que el expediente se remita y puede presentar ante el Tribunal sus argumentos sobre las presunciones que el juez no valoró.

**Las trampas.** Dar por ejecutoriada la sentencia porque el proceso es de única instancia; creer que el Ministerio Público debe apelar; o saltar a la revisión ante la Corte Suprema, que es un mecanismo distinto y posterior.''',
'M46q24': '''**La regla.** Para proteger al restituido, el predio restituido es intransferible por acto entre vivos a cualquier título durante los dos años siguientes, salvo que se trate de un acto con el Estado; toda negociación dentro de ese lapso es ineficaz de pleno derecho, sin necesidad de declaración judicial, a menos que exista autorización previa, expresa y motivada del juez o tribunal que ordenó la restitución. Se exceptúan los créditos con entidades vigiladas por la Superintendencia Financiera (Ley 1448, art. 101).

**Interpretación.** La norma impide que la víctima restituida sea presionada a vender de nuevo, lo que repetiría el despojo. Pero no le cierra el acceso al crédito formal para producir.

**En este caso.** La venta de noviembre de 2026, sin autorización del juez, es ineficaz de pleno derecho. La hipoteca con un banco vigilado es válida por la excepción. El procurador debe advertir al registrador de ambas consecuencias.

**Las trampas.** Creer que la propietaria dispone libremente desde la entrega; extender la prohibición al crédito con entidades vigiladas; o hablar de una nulidad relativa que exige sentencia, cuando la ley dice ineficacia de pleno derecho.''',
'M46q25': '''**La regla.** La perturbación de la posesión o el abandono del bien con motivo de la situación de violencia no interrumpe el término de prescripción a favor del despojado; si el poseedor restituido cumple el término de la prescripción, puede pedir al juez o magistrado que en la sentencia declare la pertenencia (Ley 1448, art. 74). Los poseedores son titulares de la restitución (art. 75).

**Interpretación.** La regla impide que el despojo produzca un segundo daño: que la víctima pierda, además del predio, el tiempo de posesión que había ganado. Y ahorra a la víctima un segundo proceso.

**En este caso.** Domitila poseía como dueña desde 1985 y fue desplazada en 1996. El desplazamiento no interrumpió su posesión. Si se acredita el término de la prescripción, el juez puede declarar la pertenencia en la misma sentencia de restitución. El procurador debe conceptuar en ese sentido.

**Las trampas.** Afirmar que el desplazamiento interrumpió la posesión; mandar la pertenencia a otro juez; o reducir el derecho del poseedor a una compensación en dinero.''',
'M46q26': '''**La regla.** La JEP conoce de manera preferente de las conductas cometidas antes del 1 de diciembre de 2016 con relación al conflicto (Acto Legislativo 01 de 2017, art. transitorio 5). Pero los terceros civiles y los agentes del Estado no integrantes de la Fuerza Pública solo quedan sometidos a ella si se acogen voluntariamente (AL 01 de 2017, arts. transitorios 16 y 17; Ley 1957 de 2019, art. 63).

**Interpretación.** La competencia de la JEP es obligatoria para los excombatientes firmantes y para la Fuerza Pública, y voluntaria para los terceros. Sin sometimiento, el tercero sigue en la justicia ordinaria, que no pierde competencia por la fecha de los hechos.

**En este caso.** Restrepo es un tercero civil investigado por financiación de un grupo paramilitar y no ha manifestado su voluntad de acudir a la JEP. El caso sigue en la justicia ordinaria; el procurador debe explicarlo a las víctimas y vigilar allí sus derechos.

**Las trampas.** Aplicar la competencia preferente como si fuera obligatoria para todos; inventar una amnistía general; o confundir la gravedad de la conducta con la competencia personal.''',
'M46q27': '''**La regla.** La JEP conoce de las conductas cometidas con anterioridad al 1 de diciembre de 2016 (Acto Legislativo 01 de 2017, art. transitorio 5; Ley 1957 de 2019, art. 8). El tratamiento especial está sujeto a un régimen de condicionalidad que incluye no cometer nuevos delitos dolosos después de esa fecha, en los términos de la ley (Ley 1957, art. 20).

**Interpretación.** La calidad de compareciente no atrae a la JEP las conductas futuras. Lo nuevo va a la justicia ordinaria, y además puede tener consecuencias en la JEP sobre los beneficios ya concedidos.

**En este caso.** La extorsión es de 2025. La conoce la justicia ordinaria y el juez de control de garantías debe seguir adelante. El procurador debe oponerse a la remisión y puede advertir que el hecho es relevante para la verificación del régimen de condicionalidad.

**Las trampas.** Creer que ser compareciente da fuero en la JEP; inventar una presunción de relación con el conflicto para todo excombatiente; o pedir la suspensión del proceso nuevo.''',
'M46q28': '''**La regla.** La pena alternativa consiste en privación de la libertad por un periodo mínimo de cinco años y no superior a ocho años, tasada de acuerdo con la gravedad de los delitos y la colaboración efectiva en su esclarecimiento; cumplida la pena alternativa y las condiciones impuestas, se concede la libertad a prueba por un término igual a la mitad de la pena alternativa impuesta (Ley 975 de 2005, art. 29). La alternatividad exige la contribución a la verdad, la reparación y la paz (art. 3).

**Interpretación.** El rango de cinco a ocho años es un límite legal: la colaboración plena acerca la pena al mínimo, pero no la lleva por debajo de él. La pena ordinaria tasada queda suspendida y revive si se incumplen los compromisos.

**En este caso.** Alcides confesó, entregó bienes y colaboró en la búsqueda: su colaboración es un factor para fijar la pena dentro del rango. Si se le impusieran, por ejemplo, seis años, la libertad a prueba sería de tres años. Cuatro años es ilegal.

**Las trampas.** Rebajar por debajo del mínimo; imponer siempre el máximo sin considerar la colaboración; u olvidar la libertad a prueba.''',
}

CARDS = [
 C('¿Desde cuándo hay víctimas en la Ley 1448?', 'Hechos desde el 1 de enero de 1985; antes de esa fecha, solo verdad, reparación simbólica y no repetición, colectivas.', 'Ley 1448, art. 3'),
 C('Familiares víctimas', 'Cónyuge, compañero, pareja del mismo sexo y primer grado; a falta de ellos, segundo grado de consanguinidad.', 'Ley 1448, art. 3'),
 C('¿Los integrantes de grupos armados son víctimas?', 'No, salvo los reclutados y desvinculados siendo menores; su familia sí, por el daño propio.', 'Ley 1448, art. 3, par. 2'),
 C('¿Delincuencia común?', 'No da la condición de víctima; la relación con el conflicto se valora caso a caso (relación cercana y suficiente).', 'Ley 1448, art. 3, par. 3; C-781 de 2012'),
 C('¿Plazo para declarar?', 'Tres años desde el hecho; con fuerza mayor, desde que cesa el impedimento.', 'Ley 1448, art. 155 (Ley 2343 de 2023)'),
 C('¿Quién decide la inclusión en el RUV y en cuánto tiempo?', 'La Unidad para las Víctimas, en máximo 60 días hábiles; el Ministerio Público recibe y remite.', 'Ley 1448, art. 156'),
 C('¿Se descuenta la ayuda humanitaria de la indemnización?', 'No. Ni la ayuda humanitaria ni la asistencia son reparación.', 'Ley 1448, art. 25, pars. 1 y 2'),
 C('Titulares de la restitución', 'Propietarios, poseedores y explotadores de baldíos despojados por hechos desde el 1 de enero de 1991.', 'Ley 1448, art. 75'),
 C('Requisito de procedibilidad de la restitución', 'La inscripción del predio en el Registro de Tierras Despojadas (decisión en 60 días, prorrogables 30).', 'Ley 1448, art. 76'),
 C('Presunción de derecho en restitución', 'Contratos con condenados por pertenencia, colaboración o financiación de grupos armados o por narcotráfico.', 'Ley 1448, art. 77, num. 1'),
 C('¿Cuándo no se invierte la carga de la prueba?', 'Cuando el opositor también fue reconocido como desplazado o despojado del mismo predio.', 'Ley 1448, art. 78'),
 C('Oposición en restitución', '15 días desde la notificación del auto admisorio; debe probar buena fe exenta de culpa.', 'Ley 1448, art. 88'),
 C('Pena alternativa de Justicia y Paz', 'De 5 a 8 años; luego libertad a prueba por la mitad de la pena alternativa.', 'Ley 975 de 2005, art. 29'),
 C('Competencia de la JEP', 'Conductas anteriores al 1 dic. 2016; terceros civiles y agentes no Fuerza Pública, solo voluntariamente.', 'AL 01 de 2017; Ley 1957, art. 63'),
]

PACK = MOD('M46', '46', 'Víctimas y justicia transicional', 'Ley 1448 de 2011 y sus reformas, restitución de tierras, Justicia y Paz y JEP desde la silla del Ministerio Público',
  '#F7E1D7', 'inferido', [1, 2, 5],
  'Conocimiento derivado de las funciones 1, 2 y 5 de la OPEC 3PJ-EG (víctimas y justicia transicional)', 3,
  LECC, MAPA, QS, CARDS)

ENSAYOS = [E('P46', 'g2', 'La restitución con dos víctimas y una empresa: el procurador ante el juez especializado', ['M46'], 7, '''
## Los hechos

Ante el juez civil del circuito especializado en restitución de tierras de Montería cursa la solicitud de Ana Lucía Hoyos sobre la parcela La Esperanza, de 22 hectáreas, en zona rural de Valencia (Córdoba). Ana Lucía cuenta que su esposo y ella poseían la parcela como dueños, sin título, desde 1989, y que en marzo de 1997 un grupo paramilitar asesinó a un vecino y les ordenó irse. Meses después, desde Montería, firmó una escritura de venta a favor de Benigno Osorio por un precio que el dictamen pericial calcula en una cuarta parte del valor real de la época. Benigno nunca fue condenado, aunque algunos testigos lo señalan como cercano al grupo. Ana Lucía está inscrita en el Registro Único de Víctimas como desplazada, y la Unidad de Restitución de Tierras inscribió el predio en el Registro de Tierras Despojadas.

Se presentaron dos opositores. El primero es Agropecuaria del Sinú S. A. S., que compró a Benigno en 2005 las 22 hectáreas y otras cuatro parcelas vecinas para un proyecto ganadero; no hizo estudio de títulos ni averiguó la historia de la zona, aunque los desplazamientos de esa región fueron noticia nacional. El segundo es Eliécer Mendoza, campesino analfabeta que en 2014 compró a la empresa, por un precio bajo, 3 de las 22 hectáreas, donde vive con su familia; no tiene otra tierra y no tuvo relación con los grupos armados. La empresa presentó su escrito dentro del término; Eliécer lo presentó, sin abogado, dos días hábiles después de vencido. El juez tramitó el proceso y anuncia que dictará sentencia. El procurador judicial especializado en restitución de tierras debe pronunciarse.

## Los problemas jurídicos

El caso plantea cinco preguntas, que el procurador debe ordenar antes de opinar sobre el fondo: quién debe decidir el proceso; si Ana Lucía es titular de la restitución; qué presunciones operan y quién tiene la carga de la prueba; qué pasa con cada opositor; y qué medidas debe pedir la sentencia.

## Las normas

**Competencia.** Cuando se reconocen opositores, el juez especializado tramita el proceso hasta antes del fallo y lo remite al Tribunal Superior (Sala Civil especializada en restitución), que decide en única instancia (Ley 1448 de 2011, art. 79).

**Titularidad.** Son titulares los propietarios, poseedores o explotadores de baldíos despojados u obligados a abandonar sus predios por hechos ocurridos desde el 1 de enero de 1991 (art. 75). La inscripción en el Registro de Tierras Despojadas es requisito de procedibilidad (art. 76, texto de la Ley 2421 de 2024).

**Presunciones y carga.** El art. 77 presume de derecho la ausencia de consentimiento en los contratos con condenados por pertenencia, colaboración o financiación de grupos armados (num. 1), y presume legalmente el despojo, entre otros casos, cuando el valor pagado es inferior al cincuenta por ciento del valor real (num. 2, lit. d). Según el art. 78, basta la prueba sumaria de la posesión y el reconocimiento como desplazado para trasladar la carga de la prueba al opositor, salvo que este también haya sido reconocido como desplazado o despojado del mismo predio.

**Oposiciones.** Se presentan dentro de los quince días siguientes a la notificación del auto admisorio, con la prueba de la buena fe exenta de culpa (art. 88). Las compensaciones solo se reconocen a quienes la prueban, y no pueden exceder el valor del predio acreditado (arts. 91 y 98). Según las notas de la compilación oficial, la Corte Constitucional, en la C-330 de 2016, ordenó aplicar ese estándar de manera diferencial a los segundos ocupantes vulnerables que no tuvieron relación con el despojo.

**Prescripción.** El despojo no interrumpe la prescripción a favor del despojado; si el poseedor restituido cumple el término, el juez puede declarar la pertenencia en la sentencia (art. 74).

## La valoración

**Competencia.** Hay opositores reconocidos: la empresa. El juez no puede dictar sentencia; debe remitir el expediente al Tribunal. Lo primero que debe hacer el procurador es advertirlo.

**Titularidad.** El despojo ocurrió en 1997, después del 1 de enero de 1991. Ana Lucía era poseedora. El predio está inscrito. Es titular.

**Presunciones.** Benigno no fue condenado, de modo que no opera la presunción de derecho del num. 1; el señalamiento de algunos testigos no basta. Pero el precio pagado fue de una cuarta parte del valor real: opera la presunción legal del lit. d, que admite prueba en contrario. Además, Ana Lucía aportó prueba sumaria de su posesión y está reconocida como desplazada, y ninguno de los opositores alega ser desplazado o despojado del mismo predio: la carga de la prueba pasa a los opositores.

**La empresa.** Compró en 2005, en una región de desplazamientos notorios, sin ningún estudio. La escritura prueba la tradición formal, no la diligencia. No probó la buena fe exenta de culpa: no tiene derecho a compensación. Su condición de persona jurídica no es la razón; la razón es la falta de diligencia.

**Eliécer.** Su escrito llegó dos días hábiles tarde: no puede tenerse como oposición en sentido técnico. Pero eso no lo deja por fuera de la sentencia: el juez y el Tribunal pueden decretar pruebas de oficio, y la situación del segundo ocupante vulnerable debe valorarse porque la sentencia lo afecta directamente. Si se acredita que es campesino sin tierra, sin relación con el despojo, el estándar de buena fe exenta de culpa debe aplicarse de manera diferencial y procede considerar medidas de atención a su favor.

**Prescripción.** Ana Lucía poseía desde 1989. El despojo de 1997 no interrumpió su posesión. Si con ese tiempo se cumple el término de la prescripción que corresponda, puede pedir que la sentencia declare la pertenencia, lo que le daría un título que nunca tuvo.

## La decisión del procurador

El procurador presenta un concepto ordenado:

1. Que el juez **remita el expediente al Tribunal** antes del fallo, porque hay opositores reconocidos.
2. Que se declare que Ana Lucía es **titular** y que opera la **presunción legal** por precio inferior al cincuenta por ciento, con la **carga de la prueba** en cabeza de los opositores, que no la desvirtuaron.
3. Que se ordene la **restitución** y, si se acredita el término, se **declare la pertenencia** en la misma sentencia.
4. Que se niegue la **compensación** a la empresa por no probar la buena fe exenta de culpa.
5. Que se valore la situación de Eliécer como **segundo ocupante vulnerable**, con el estándar diferencial, y se dispongan medidas a su favor sin sacrificar el derecho de la víctima.
6. Que se recuerde que el predio restituido queda **protegido por dos años**: cualquier venta en ese lapso sin autorización del juez es ineficaz de pleno derecho (art. 101).

## Para recordar

En la restitución, el procurador ordena el caso antes de opinar: quién decide, quién es titular, qué presunción opera y quién carga con la prueba. Luego distingue a los opositores: no es igual una empresa sin diligencia que un campesino que compró para vivir. Y no olvida lo que viene después de la sentencia: la protección de dos años.
''')]
