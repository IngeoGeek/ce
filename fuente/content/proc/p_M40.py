# -*- coding: utf-8 -*-
"""Módulo M40 · Derecho agrario y rural. Fuentes leídas el 15 dic. 2026:
Ley 160 de 1994: https://cancilleria.gov.co/normograma/compilacion/docs/ley_0160_1994.htm (arts. 1 a 52),
https://normativa.colpensiones.gov.co/colpensiones/docs/ley_0160_1994_pr001.htm (arts. 42 a 85) y
https://normativa.colpensiones.gov.co/colpensiones/docs/ley_0160_1994_pr002.htm (arts. 86 a 112).
Decreto Ley 902 de 2017: https://cancilleria.gov.co/normograma/compilacion/docs/decreto_0902_2017.htm (arts. 1 a 30, con notas de la Ley 2294 de 2023 y la Ley 2539 de 2025)
y https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/decreto_0902_2017_pr001.pdf (arts. 43 a 82; versión 2019 con notas de C-073 de 2018).
Constitución: AL 01 de 2023 (art. 64) https://www1.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=213790 ;
AL 01 de 2025 (art. 65) https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=261216 ;
AL 03 de 2023 (jurisdicción agraria y rural) https://www1.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=214630 ;
Ley 2570 de 2026 (estatutaria) https://www.alcaldiabogota.gov.co/sisjur/normas/Norma1.jsp?dt=S&i=192694 .
Corte Constitucional: https://www.corteconstitucional.gov.co/relatoria/2014/T-488-14.htm ; https://www.corteconstitucional.gov.co/relatoria/2022/SU288-22.htm ;
https://www.corteconstitucional.gov.co/relatoria/2026/C-099-26.htm .
CGP, art. 375 (numerales 4 y 6, citados en autos de la Rama Judicial):
https://www.ramajudicial.gov.co/documents/36159082/0/04.+2021-00277+Rechaza+pertenencia%2C%20bien+bald%C3%ADo.pdf/c6e72fb7-c7f2-4916-9ccd-5e9a010f6ef3 ;
https://www.ramajudicial.gov.co/documents/36540623/139314335/190013103006%2B2023%2B00105%2B%2B%2Bauto%2Badmite%2Bdemanda.pdf/5fa95f31-aeb2-e0e1-0d89-cc8ea9bb887b
(num. 10 citado textualmente en la SU-288 de 2022). Decreto 2363 de 2015 (crea la ANT): resultado de búsqueda en Función Pública, i=67314.
Casos y textos propios. Fechas calculadas con Python (años calendario; no hubo términos en días hábiles en este módulo)."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

LIB = [
 LB("CP", "Constitución Política de 1991", "Artículos agrarios reformados", "Función Pública · Gestor Normativo",
    "https://www1.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=213790",
    [("Art. 64 (mod. AL 01 de 2023)", "Es deber del Estado promover el acceso progresivo a la propiedad de la tierra de los trabajadores agrarios y campesinos, en forma individual o asociativa. El campesinado es sujeto de derechos y de especial protección, con una relación particular con la tierra basada en la producción de alimentos; el Estado protege sus derechos individuales y colectivos (educación, vivienda, salud, tierra, agua, semillas, conectividad, mercados, entre otros)."),
     ("Art. 65 (mod. AL 01 de 2025)", "El Estado garantiza de manera progresiva el derecho humano a la alimentación adecuada y protege a las personas del hambre; la producción y el acceso a los alimentos gozan de especial protección, con prioridad para el desarrollo sostenible de las actividades agrícolas, pecuarias, pesqueras, forestales y campesinas, y para la adecuación de tierras y la infraestructura."),
     ("Art. 116 (mod. AL 03 de 2023)", "La Jurisdicción Agraria y Rural también administra justicia; su órgano de cierre es la Sala de Casación Civil, Agraria y Rural de la Corte Suprema de Justicia, sin perjuicio de las competencias del Consejo de Estado."),
     ("Art. 238A (AL 03 de 2023)", "Crea la Jurisdicción Agraria y Rural; la ley determina su competencia y funcionamiento, con acceso a la justicia y protección para campesinos, grupos étnicos y víctimas del conflicto.")],
    vig="El texto del art. 65 citado es el del AL 01 de 2025 (6 de febrero de 2025); el del art. 64, el del AL 01 de 2023 (5 de julio de 2023)."),
 LB("L160", "Ley 160 de 1994 (Sistema Nacional de Reforma Agraria y Desarrollo Rural Campesino)", "Unidad agrícola familiar, baldíos, procedimientos agrarios y Ministerio Público agrario", "Cancillería · Normograma y Colpensiones · Normograma (texto compilado)",
    "https://normativa.colpensiones.gov.co/colpensiones/docs/ley_0160_1994_pr001.htm",
    [("Art. 38", "La UAF es la empresa básica de producción agrícola, pecuaria, acuícola o forestal cuya extensión, según las condiciones agroecológicas de la zona y con tecnología adecuada, permite a la familia remunerar su trabajo y disponer de un excedente capitalizable que forme su patrimonio; normalmente la trabaja el propietario con su familia."),
     ("Art. 44", "Los predios rurales no pueden fraccionarse por debajo de la extensión de la UAF fijada para el municipio o zona, salvo las excepciones del art. 45; son absolutamente nulos los actos o contratos que lo contraríen."),
     ("Art. 45", "Excepciones: a) donaciones para habitaciones campesinas y pequeñas explotaciones anexas; b) actos que constituyan predios menores para un fin principal distinto de la explotación agrícola; c) predios que por sus condiciones especiales sean considerados UAF aunque tengan menor extensión; d) sentencias de prescripción cuya posesión se inició antes del 29 de diciembre de 1961. Para b) y c) la excepción no puede impugnarse si consta en la escritura y, en b), el predio se destina al fin señalado."),
     ("Art. 48", "Procedimientos para: 1) clarificar la situación de las tierras y determinar si salieron del dominio del Estado; la propiedad privada se prueba con el título originario expedido por el Estado que no haya perdido eficacia legal, o con títulos debidamente inscritos otorgados con anterioridad a esta ley en que consten tradiciones de dominio por un lapso no menor al de la prescripción extraordinaria (esto último no aplica a bienes no adjudicables, reservados o destinados a un servicio público); 2) delimitar las tierras de la Nación de las de los particulares; 3) determinar cuándo hay indebida ocupación de baldíos. Parágrafo: deslinde de resguardos y tierras de comunidades negras."),
     ("Arts. 49 a 51", "Derogados por el art. 82 del Decreto Ley 902 de 2017."),
     ("Art. 52", "Se extingue el dominio de los predios rurales en favor de la Nación si se deja de ejercer la posesión durante tres años continuos, salvo fuerza mayor o caso fortuito; también por violar normas ambientales y de reserva agrícola o forestal, o destinar el predio a cultivos ilícitos. Si la explotación es parcial, la extinción solo cubre las porciones incultas."),
     ("Art. 65", "La propiedad de los baldíos adjudicables solo puede adquirirse mediante título traslaticio de dominio otorgado por el Estado (hoy, por la ANT). Los ocupantes de baldíos no tienen la calidad de poseedores conforme al Código Civil y, frente a la adjudicación por el Estado, solo existe una mera expectativa. Los incisos sobre adjudicación por ocupación previa fueron derogados por el Decreto Ley 902 de 2017."),
     ("Art. 66 (mod. Ley 1728 de 2014, art. 2)", "Por regla general los baldíos se titulan en UAF."),
     ("Art. 67 (mod. Ley 1728 de 2014, art. 1)", "Se fijan extensiones máximas y mínimas adjudicables en UAF; los excesos se consideran indebida ocupación. Parágrafo 1: no son adjudicables los baldíos situados dentro de un radio de 2.500 metros alrededor de zonas donde se adelanten explotaciones de recursos naturales no renovables (se exceptúan los materiales de construcción y las salinas) ni los colindantes con la red vial nacional en las fajas de la Ley 1228 de 2008."),
     ("Art. 69 (incisos vigentes)", "Islas, playones y madreviejas solo se adjudican a campesinos y pescadores de escasos recursos, con preferencia para los ocupantes; no se adjudican baldíos donde estén establecidas comunidades indígenas, salvo para constituir resguardos. Los incisos 1 y 2 fueron derogados por el Decreto Ley 902 de 2017."),
     ("Art. 72", "No pueden titularse baldíos a quien sea propietario o poseedor de otros predios rurales en el territorio nacional; el peticionario declara bajo juramento si los tiene. Son absolutamente nulas las adjudicaciones que violen la prohibición, y la acción de nulidad puede ejercerla la entidad agraria, los procuradores agrarios o cualquier persona dentro de los dos años siguientes a la ejecutoria o publicación. La entidad agraria puede revocar en cualquier tiempo, sin consentimiento expreso y escrito del titular, las adjudicaciones expedidas con violación de las normas de baldíos. Las prohibiciones se extienden a sociedades del peticionario, a su cónyuge o compañero permanente y a sus hijos menores. Nadie puede adquirir terrenos inicialmente adjudicados como baldíos que excedan la UAF máxima; son nulos los aportes que excedan esos límites. Quien enajene la tierra adjudicada no puede recibir nueva adjudicación antes de quince años desde la enajenación. No pueden fraccionarse por debajo de la UAF."),
     ("Art. 74", "La entidad agraria ordena la restitución de las tierras baldías indebidamente ocupadas, con notificación personal al ocupante o a quien se pretenda dueño; la policía presta apoyo. Par. 2: no hay derecho a adjudicación si la ocupación proviene de fraccionamientos hechos por quienes ocupaban indebidamente, o si el terreno no era adjudicable."),
     ("Art. 91", "La Procuraduría Delegada para Asuntos Agrarios y los procuradores agrarios ejercen el Ministerio Público agrario, como delegados del Procurador General."),
     ("Art. 92", "Funciones del procurador delegado y de los procuradores agrarios: 1) velar por el cumplimiento del art. 277 de la Constitución y de las normas de reforma agraria; 2) tomar parte como agentes del Ministerio Público en los procesos judiciales, administrativos y de policía sobre conflictos agrarios, donde la ley lo prevea; 3) intervenir como Ministerio Público en los procedimientos agrarios de administración de baldíos, clarificación, deslinde, recuperación y extinción del dominio; 4) solicitar a la entidad agraria que adelante las acciones de recuperación de tierras indebidamente ocupadas; 5) informar a la Junta Directiva y al Ministro de Agricultura las irregularidades; 6) procurar la eficaz actuación de las entidades del Sistema.")],
    vig="Las referencias al INCORA y al INCODER deben entenderse hoy hechas a la Agencia Nacional de Tierras (creada por el Decreto 2363 de 2015) y a la Agencia de Desarrollo Rural. El texto de los arts. 42 a 112 se leyó en el normograma de Colpensiones (compilación oficial de una entidad pública); el art. 72 conserva la mención al Tribunal Administrativo como juez de la nulidad, que debe leerse con el Decreto Ley 902 de 2017 (acción de nulidad agraria) y la Ley 2570 de 2026."),
 LB("D902", "Decreto Ley 902 de 2017 (Reforma Rural Integral: acceso y formalización, Fondo de Tierras y Procedimiento Único)", "Sujetos de acceso, Fondo de Tierras, RESO y Procedimiento Único", "Cancillería · Normograma",
    "https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/decreto_0902_2017_pr001.pdf",
    [("Art. 4 (mod. Ley 2539 de 2025, art. 7)", "Sujetos de acceso a tierra y formalización a título gratuito: campesinos y trabajadores con vocación agraria sin tierra o con tierra insuficiente, con prioridad para población rural victimizada, mujeres rurales y desplazados, que cumplan: 1) patrimonio neto no superior a 1.367,54 UVT; 2) no ser propietarios de predios rurales o urbanos (salvo vivienda o sin aptitud productiva); 3) no haber sido beneficiarios de programas de tierras (salvo extensiones menores a una UAF); 4) no ser requeridos ni cumplir pena intramural; 5) no haber sido declarados ocupantes indebidos de baldíos ni estar en ese procedimiento."),
     ("Art. 5 (num. 1 mod. Ley 2294 de 2023, art. 58)", "Sujetos a título parcialmente gratuito: patrimonio neto superior a 1.367,54 UVT y no superior a 19.145,52 UVT, con los demás requisitos análogos."),
     ("Art. 6", "Sujetos de formalización a título oneroso: patrimonio neto superior a 700 SMMLV, o propietarios, poseedores u ocupantes de predios rurales iguales o superiores a una UAF."),
     ("Arts. 11 y 12", "Registro de Sujetos de Ordenamiento (RESO), administrado por la ANT; identifica a los beneficiarios del Fondo de Tierras y los ordena por puntaje."),
     ("Art. 18", "Fondo de Tierras para la Reforma Rural Integral: cuenta sin personería jurídica, administrada por la ANT, con subcuenta campesina y subcuenta étnica; lo integran, entre otros, baldíos adjudicables, predios recuperados y tierras con extinción de dominio."),
     ("Art. 21", "Los predios adjudicados o entregados con el decreto son inembargables, inalienables e imprescriptibles por siete años (no aplica a territorios colectivos étnicos)."),
     ("Art. 25", "La ANT adjudica baldíos y bienes fiscales patrimoniales a personas naturales en UAF, conforme al decreto y al Procedimiento Único, a quienes cumplan los arts. 4 y 5; los cónyuges o compañeros se titulan conjuntamente."),
     ("Art. 26", "La falta de ocupación previa del solicitante no obliga a la ANT a desalojar al ocupante; este tiene prioridad en la asignación de derechos, preferiblemente sobre el mismo predio o uno de mejores condiciones."),
     ("Art. 28", "Si el predio está en un proceso de restitución de tierras, no se decide sobre la adjudicación hasta que se tomen las decisiones en ese proceso."),
     ("Art. 48", "En el Procedimiento Único no se aplica el numeral 2 del art. 92 de la Ley 160 de 1994. A los procuradores ambientales y agrarios se les comunica la existencia de la actuación para que, si lo estiman procedente, se hagan parte en cualquier etapa. Su intervención no impide adelantar ni suspende el procedimiento; deben observar inmediación, concentración y celeridad, y no se aplica el art. 38 del CPACA."),
     ("Art. 56", "Los procesos administrativos o judiciales en curso sobre la propiedad, posesión u ocupación de predios incluidos en el Procedimiento Único se acumulan a este, sin perjuicio del art. 95 de la Ley 1448 de 2011; los funcionarios administrativos pierden competencia al ser informados por la ANT."),
     ("Art. 58", "Asuntos del Procedimiento Único: asignación de derechos sobre predios de la ANT; subsidios; formalización de predios privados; clarificación de la propiedad, deslinde y recuperación de baldíos; extinción judicial del dominio sobre tierras incultas; expropiación; caducidad, condición resolutoria, reversión y revocatoria de titulación de baldíos; resolución de controversias sobre la adjudicación; nulidad agraria; asuntos acumulados."),
     ("Arts. 60 y 61", "Fase administrativa (etapa preliminar, presentación de resultados, decisión y cierre) y fase judicial. Van siempre a fase judicial la clarificación, deslinde y recuperación de baldíos, la extinción, la expropiación y la caducidad o revocatoria de titulaciones; la formalización de predios privados, solo si hay oposición (en zonas no focalizadas, salvo acuerdo o conciliación)."),
     ("Art. 66", "Las visitas de campo pueden ser acompañadas por los procuradores ambientales y agrarios; su ausencia no impide la visita."),
     ("Arts. 75 y 76", "En los asuntos con oposición, el acto de cierre dispone presentar la demanda ante el juez competente y no admite recursos, porque la decisión de fondo se toma en sede judicial. Los actos de decisión sin oposición (arts. 73 y 74) admiten reposición y se controlan por la acción de nulidad agraria; no procede el medio de control de nulidad del CPACA."),
     ("Arts. 79 y 80", "Mientras se expide un procedimiento judicial especial, la fase judicial se tramita por el proceso verbal sumario del CGP. Se presume que la información del informe técnico jurídico que acompaña la demanda es veraz y suficiente, sin perjuicio de que se controvierta; si el juez la halla insuficiente, lo explica y puede decretar pruebas de oficio."),
     ("Art. 82", "Rige desde su expedición y deroga, entre otros, varios capítulos y artículos de la Ley 160 de 1994 (entre ellos los arts. 49 a 51).")],
    vig="El art. 78 (autoridades judiciales indeterminadas) fue declarado inexequible en la C-073 de 2018. La C-099 de 2026 (22 de abril de 2026) declaró inexequible la expresión «en los términos del presente decreto ley» de los arts. 38 y 39, condicionó varios artículos de la fase judicial y mantuvo el art. 79 por su carácter transitorio; los jueces fijados por la C-073 de 2018 siguen conociendo mientras entra a operar la jurisdicción agraria.",
    nota="Arts. 43 a 82 leídos en la versión compilada de 2019 del normograma de Cancillería: una reforma posterior a esos artículos no quedó verificada."),
 LB("L1564", "Ley 1564 de 2012 (Código General del Proceso)", "Declaración de pertenencia", "Rama Judicial (autos que transcriben el artículo) y Corte Constitucional (SU-288 de 2022)",
    "https://www.ramajudicial.gov.co/documents/36159082/0/04.+2021-00277+Rechaza+pertenencia%2C%20bien+bald%C3%ADo.pdf/c6e72fb7-c7f2-4916-9ccd-5e9a010f6ef3",
    [("Art. 375, num. 4", "La declaración de pertenencia no procede respecto de bienes imprescriptibles o de propiedad de entidades de derecho público. El juez rechaza de plano la demanda o declara la terminación anticipada del proceso cuando advierta que la pretensión recae sobre bienes de uso público, fiscales, fiscales adjudicables o baldíos, cualquier otro bien imprescriptible o de propiedad de una entidad de derecho público."),
     ("Art. 375, num. 6", "En el auto admisorio se ordena informar de la existencia del proceso a la Superintendencia de Notariado y Registro, a la entidad agraria (antes INCODER, hoy ANT), a la Unidad para las Víctimas y al IGAC, para que hagan las manifestaciones a que haya lugar."),
     ("Art. 375, num. 10", "En ningún caso las sentencias de declaración de pertenencia son oponibles a la entidad agraria respecto de los procesos de su competencia.")],
    nota="El texto se tomó de providencias judiciales que lo transcriben y de la SU-288 de 2022; no se leyó en el Gestor Normativo."),
 LB("T488", "Sentencia T-488 de 2014 de la Corte Constitucional (9 de julio de 2014, M. P. Jorge Iván Palacio Palacio)", "Pertenencia sobre presunto baldío", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2014/T-488-14.htm",
    [("Hechos", "Un juzgado de Orocué declaró la pertenencia de un predio rural de San Luis de Palenque (Casanare) contra personas indeterminadas; el registrador se negó a inscribir porque el predio podía ser baldío."),
     ("Subregla", "Si el predio no tiene titular de derechos reales inscrito y la demanda se dirige contra indeterminados, hay indicios razonables de que es baldío; el juez debe decretar pruebas de oficio y pedir concepto a la entidad agraria sobre la naturaleza del predio. Los testimonios y la inspección prueban la posesión, no la calidad del bien. Hubo defecto fáctico y desconocimiento del precedente; el juez no podía declarar la pertenencia de un baldío, cuya adjudicación es de la entidad agraria.")]),
 LB("SU288", "Sentencia SU-288 de 2022 de la Corte Constitucional (18 de agosto de 2022, M. S. Antonio José Lizarazo Ocampo)", "Imprescriptibilidad de baldíos y reglas para la pertenencia rural", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2022/SU288-22.htm",
    [("Reglas 1 y 2", "Al admitir una demanda de pertenencia sobre un predio rural, el juez informa a la ANT; esa información cumple una función esencialmente probatoria y no convierte a la ANT en litisconsorte."),
     ("Regla 3", "Los ocupantes de baldíos no son poseedores conforme al Código Civil; antes de la adjudicación solo tienen una mera expectativa."),
     ("Reglas 4 a 6", "En la pertenencia rural se debe acreditar la naturaleza privada del predio conforme al art. 48 de la Ley 160 de 1994 (título originario o títulos inscritos anteriores a esa ley con tradiciones por el término de la prescripción extraordinaria). Además del certificado del registrador, el juez recauda de oficio las pruebas necesarias. Si no se acredita la propiedad privada, la duda se resuelve en el procedimiento agrario de clarificación."),
     ("Regla 7", "La ANT reconstruye la historia jurídica del predio, se pronuncia sobre si es baldío, privado o dudoso y, si hay duda, pide al juez la clarificación; si hay sujetos de reforma agraria, los orienta sobre las vías de acceso y formalización."),
     ("Reglas 9 y 10", "Las sentencias de pertenencia sobre predios rurales cuya naturaleza privada no se acreditó no son oponibles al Estado (CGP, art. 375, num. 10); la ANT prioriza la recuperación de los baldíos de grandes extensiones o que exceden ampliamente la UAF, y reconoce las sentencias que, pese a sus defectos, cumplen la finalidad de los baldíos y los requisitos objetivos y subjetivos de adjudicación. Las oposiciones se tramitan en la fase judicial del Procedimiento Único."),
     ("Regla 11", "Las sentencias que aplicaron el art. 1 de la Ley 200 de 1936 para prescribir baldíos incurrieron en defecto sustantivo.")]),
 LB("C099", "Sentencia C-099 de 2026 de la Corte Constitucional (22 de abril de 2026, M. P. Vladimir Fernández Andrade)", "Fase judicial del Procedimiento Único y jurisdicción agraria", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2026/C-099-26.htm",
    [("Decisión", "Exequibilidad condicionada de varios artículos de la fase judicial del Decreto Ley 902 de 2017 (entre ellos 38, 39, 47, 56, 75 y 80): las autoridades judiciales señaladas en la C-073 de 2018 siguen conociendo hasta que asuma la jurisdicción agraria y rural. Inexequible la expresión «en los términos del presente decreto ley» de los arts. 38 y 39. Exequible el art. 79 por transitorio."),
     ("Estado de la jurisdicción", "La jurisdicción agraria y rural está creada en la Constitución pero no opera; la Corte ordenó al Consejo Superior de la Judicatura iniciar gradualmente la creación de tribunales y juzgados desde 2027 y exhortó al Congreso a expedir el procedimiento especial agrario.")],
    nota="La parte resolutiva no se leyó completa: el resumen proviene de la síntesis de la providencia."),
 LB("L2570", "Ley Estatutaria 2570 de 2026 (27 de marzo de 2026)", "Integración y estructura de la jurisdicción agraria y rural", "Alcaldía Mayor de Bogotá · Régimen Legal",
    "https://www.alcaldiabogota.gov.co/sisjur/normas/Norma1.jsp?dt=S&i=192694",
    [("Contenido", "Modifica la Ley 270 de 1996: la jurisdicción agraria y rural se integra por la Sala de Casación Civil, Agraria y Rural de la Corte Suprema (órgano de cierre, sin perjuicio del Consejo de Estado), los tribunales y los juzgados agrarios y rurales, creados gradualmente por el Consejo Superior de la Judicatura; prevé facilitadores agrarios de la Defensoría del Pueblo y concurso de méritos para proveer los cargos."),
     ("Lo que no trae", "No fija el procedimiento judicial agrario ni una regla transitoria sobre qué despacho conoce mientras se instalan los juzgados; no regula la intervención del Ministerio Público.")]),
]

LECC = [
 L('M40l1', 'La Constitución agraria, la UAF y quién es quién', '''
**El punto de partida constitucional.** El art. 64, reformado por el **Acto Legislativo 01 de 2023**, mantiene el deber del Estado de promover el **acceso progresivo a la propiedad de la tierra** de los trabajadores agrarios y reconoce al **campesinado como sujeto de derechos y de especial protección**. El art. 65, reformado por el **Acto Legislativo 01 de 2025**, consagra el **derecho humano a la alimentación adecuada** y la especial protección de la producción de alimentos. Estas normas explican por qué los baldíos son un instrumento de política pública y no una mercancía.

**La Unidad Agrícola Familiar (UAF)** es la medida de todo el sistema (Ley 160 de 1994, art. 38): la extensión que, según las condiciones agroecológicas de la zona, permite a una familia **remunerar su trabajo** y obtener un **excedente capitalizable**. Sirve para tres cosas:

| Uso | Regla |
|---|---|
| Titular baldíos | Por regla general se adjudican en UAF (art. 66) |
| Impedir el minifundio | No se fracciona por debajo de la UAF; el acto es absolutamente nulo (art. 44), salvo las excepciones del art. 45 |
| Impedir la concentración | Nadie adquiere tierras inicialmente adjudicadas como baldíos por encima de la UAF máxima (art. 72) |

**Los actores.**
- **Agencia Nacional de Tierras (ANT):** creada por el Decreto 2363 de 2015; hoy hace lo que la ley atribuía al INCORA y al INCODER (adjudicar, clarificar, recuperar). Administra el **Fondo de Tierras** y el **RESO** (Decreto Ley 902 de 2017, arts. 11, 12 y 18).
- **Ministerio Público agrario:** la Procuraduría Delegada para Asuntos Agrarios y los **procuradores agrarios**, delegados del Procurador General (Ley 160, art. 91). Hoy el empleo es el de procurador judicial para asuntos ambientales, minero energéticos y agrarios.
- **Juez:** el civil en la pertenencia y en la fase judicial del Procedimiento Único mientras opera la jurisdicción agraria y rural.

**Las funciones del procurador agrario (Ley 160, art. 92):** velar por el cumplimiento de las normas de reforma agraria; **tomar parte** como agente del Ministerio Público en procesos judiciales, administrativos y de policía; **intervenir** en los procedimientos de baldíos, clarificación, deslinde, recuperación y extinción; **pedir** a la entidad agraria que recupere tierras indebidamente ocupadas; **informar** irregularidades. El Decreto Ley 262 de 2000 (art. 46) añade que en los procesos agrarios interviene cuando sea necesario para defender el orden jurídico, el patrimonio público y los derechos fundamentales.

> Para recordarlo: **la UAF mide, la ANT adjudica y recupera, el juez decide lo contencioso y el procurador vigila e impulsa, sin reemplazar a ninguno.**
''', rec='UAF: extensión que permite a la familia vivir y capitalizar. ANT: adjudica, clarifica y recupera. Procurador agrario: interviene y pide, no decide.', trampa='Pensar que el procurador agrario adjudica, revoca o recupera baldíos por sí mismo: solo pide a la ANT y actúa como Ministerio Público.', fuentes=['CP', 'L160', 'D902', 'D262J']),
 L('M40l2', 'Baldíos: qué son, a quién se adjudican y qué está prohibido', '''
**Regla de oro (Ley 160, art. 65):** la propiedad de los baldíos adjudicables **solo se adquiere por título del Estado**. El ocupante **no es poseedor** conforme al Código Civil y tiene una **mera expectativa** frente a la adjudicación. Por eso los baldíos **no se ganan por prescripción** (CGP, art. 375, num. 4).

**Quién puede recibir tierra (Decreto Ley 902 de 2017):**

| Título | Patrimonio neto | Norma |
|---|---|---|
| Gratuito | Hasta 1.367,54 UVT, sin otros predios, sin haber sido beneficiario (salvo menos de una UAF), sin ser ocupante indebido | Art. 4 (mod. Ley 2539 de 2025) |
| Parcialmente gratuito | Más de 1.367,54 y hasta 19.145,52 UVT | Art. 5 (mod. Ley 2294 de 2023) |
| Oneroso (formalización) | Más de 700 SMMLV o predios de una UAF o más | Art. 6 |

La ANT adjudica en UAF a quienes cumplan los arts. 4 y 5 (art. 25). Si el solicitante no ocupa el predio, la ANT **no está obligada a desalojar al ocupante**, que tiene **prioridad** en la asignación (art. 26).

**Lo que no se adjudica:**
- Baldíos a **menos de 2.500 metros** de explotaciones de recursos no renovables, salvo materiales de construcción y salinas; los colindantes con la red vial nacional en las fajas de la Ley 1228 de 2008 (art. 67, par. 1, mod. Ley 1728 de 2014).
- Baldíos donde estén establecidas **comunidades indígenas**, salvo para resguardos (art. 69).
- **Islas, playones y madreviejas**: solo a campesinos y pescadores de escasos recursos (art. 69).

**Prohibiciones del art. 72 (el corazón de los casos):**
1. No se adjudica a quien **sea propietario o poseedor de otros predios rurales**; hay declaración juramentada. La prohibición se extiende a **sociedades** del peticionario, al **cónyuge o compañero** y a los **hijos menores**.
2. La adjudicación que viola la prohibición es **absolutamente nula**; la nulidad la piden la entidad agraria, los **procuradores agrarios** o cualquier persona.
3. La entidad agraria puede **revocar en cualquier tiempo**, sin consentimiento del titular, las adjudicaciones ilegales, con el procedimiento administrativo.
4. **Nadie** adquiere tierras inicialmente adjudicadas como baldíos por encima de la **UAF máxima**; son nulos los aportes a sociedades que la excedan.
5. Quien vende lo adjudicado no recibe nueva adjudicación antes de **15 años**.

Los predios adjudicados con el Decreto Ley 902 son **inembargables, inalienables e imprescriptibles por siete años** (art. 21).

> Para recordarlo: **el baldío se recibe del Estado, no se gana con el tiempo; y quien ya tiene tierra no recibe más.**
''', rec='Baldío: solo por adjudicación; ocupante = mera expectativa. Art. 72: otros predios (también cónyuge e hijos menores) = nulidad absoluta y revocatoria en cualquier tiempo.', trampa='Creer que la revocatoria de una adjudicación ilegal exige el consentimiento del adjudicatario, como en la regla general del CPACA.', fuentes=['L160', 'D902']),
 L('M40l3', 'La pertenencia sobre un presunto baldío', '''
**El problema.** Un campesino demanda en **pertenencia** (prescripción adquisitiva) un predio rural. El folio muestra **falsa tradición** o **no tiene titular de derechos reales**; la demanda va contra **personas indeterminadas**. Si el predio es baldío, el juez no puede declarar la pertenencia: los baldíos son **imprescriptibles** y el juez debe **rechazar de plano** o **terminar anticipadamente** el proceso (CGP, art. 375, num. 4).

**Lo que dijo la Corte:**
- **T-488 de 2014** (predio de San Luis de Palenque, Casanare): sin titular inscrito y con demanda contra indeterminados hay **indicios razonables de baldío**. Los testimonios y la inspección judicial prueban la **posesión**, no la **naturaleza** del predio. El juez debía decretar **pruebas de oficio** y pedir concepto a la entidad agraria. Hubo defecto fáctico y desconocimiento del precedente.
- **SU-288 de 2022** unificó: el juez **informa a la ANT** al admitir (función probatoria, no litisconsorcio); quien pide la pertenencia debe probar la **naturaleza privada** conforme al **art. 48 de la Ley 160** (título originario del Estado o títulos inscritos anteriores a esa ley con tradiciones por el término de la prescripción extraordinaria); el juez recauda pruebas **de oficio**; si no se prueba la propiedad privada, la **duda se resuelve en la clarificación**. Las sentencias que aplicaron el art. 1 de la **Ley 200 de 1936** para prescribir baldíos incurrieron en **defecto sustantivo**. Las sentencias de pertenencia sobre predios cuya naturaleza privada no se acreditó **no son oponibles al Estado** (CGP, art. 375, num. 10); la ANT **prioriza la recuperación** de grandes extensiones y **reconoce** las que cumplen la finalidad de los baldíos y los requisitos de adjudicación.

**Qué hace el procurador judicial agrario en el proceso:**

| Momento | Actuación |
|---|---|
| Admisión | Verificar que se informó a la SNR, la ANT, la Unidad para las Víctimas y el IGAC (art. 375, num. 6) |
| Pruebas | Pedir el certificado especial, la historia registral y el concepto de la ANT; advertir que los testigos no prueban la naturaleza |
| Decisión | Pedir terminación anticipada o rechazo si es baldío; si hay duda, que se acuda a la clarificación |
| Después | Si la sentencia ya existe, solicitar a la ANT la actuación que corresponda según la extensión y el beneficiario |

**Contraste clave:** si el folio muestra un **título originario** del Estado (una adjudicación antigua) y tradiciones inscritas, el predio **salió del dominio de la Nación**: es privado y la pertenencia procede si se prueba la posesión.

> Para recordarlo: **sin titular inscrito no hay presunción de propiedad privada; los testigos prueban posesión, no naturaleza.**
''', rec='Pertenencia rural: probar propiedad privada (Ley 160, art. 48); informar a la ANT; pruebas de oficio; duda = clarificación; baldío = rechazo o terminación.', trampa='Aceptar que diez años de explotación con testigos bastan para prescribir, aunque el predio no tenga titular inscrito.', fuentes=['L1564', 'T488', 'SU288', 'L160']),
 L('M40l4', 'Procedimientos agrarios especiales, Procedimiento Único y jurisdicción agraria', '''
**Los procedimientos clásicos (Ley 160):**
- **Clarificación** de la propiedad: ¿el predio salió del dominio del Estado? **Deslinde**: separar tierras de la Nación de las privadas. **Indebida ocupación**: determinar cuándo se ocupan baldíos sin derecho (art. 48).
- **Recuperación**: la entidad agraria ordena la **restitución** de baldíos indebidamente ocupados (art. 74).
- **Extinción del dominio** de tierras incultas: tres años continuos sin ejercer la posesión, salvo **fuerza mayor o caso fortuito**; si la explotación es parcial, solo se extinguen las **porciones incultas** (art. 52).

**El Procedimiento Único (Decreto Ley 902 de 2017).** Reúne esos asuntos y otros (art. 58). Tiene **fase administrativa** (ANT) y **fase judicial** (arts. 60 y 61):

| Asunto | ¿Va a juez? |
|---|---|
| Clarificación, deslinde, recuperación, extinción, expropiación, revocatoria o caducidad de titulaciones | **Siempre** |
| Formalización de predios privados | Solo si hay **oposición** |
| Asignación de derechos sin oposición | No: decide la ANT; reposición y **acción de nulidad agraria**, no la nulidad del CPACA (art. 76) |

Con oposición, el **acto de cierre** ordena presentar la demanda y **no admite recursos**, porque el fondo se decide en sede judicial (art. 75). En la fase judicial rige transitoriamente el **verbal sumario** del CGP (art. 79) y se **presume veraz y suficiente** el **informe técnico jurídico**, que puede controvertirse; si el juez lo halla insuficiente, lo explica y decreta pruebas de oficio (art. 80). Los procesos en curso sobre el mismo predio se **acumulan** al Procedimiento Único, **sin perjuicio de la restitución de tierras** de la Ley 1448 (art. 56); y si el predio está en restitución, no se decide la adjudicación hasta que se decida allá (art. 28).

**El Ministerio Público en el Procedimiento Único (art. 48):** se le **comunica** la actuación; **puede hacerse parte en cualquier etapa**; su intervención **no suspende** el procedimiento; debe respetar inmediación, concentración y celeridad; **no se aplica** el numeral 2 del art. 92 de la Ley 160 ni el art. 38 del CPACA. Puede acompañar las **visitas de campo**, cuya realización no depende de su presencia (art. 66).

**La jurisdicción agraria y rural.** El **Acto Legislativo 03 de 2023** la creó (arts. 116 y 238A), con la Sala de Casación Civil, Agraria y Rural como órgano de cierre. La **Ley Estatutaria 2570 de 2026** fijó su integración y estructura, pero **no** el procedimiento. En la **C-099 de 2026** la Corte constató que la jurisdicción **aún no opera**, ordenó iniciar gradualmente la creación de despachos desde 2027 y dispuso que, mientras tanto, conocen las autoridades judiciales señaladas en la **C-073 de 2018**, que declaró inexequible la competencia judicial indeterminada del art. 78 del Decreto Ley 902.

> Para recordarlo: **el procurador se entera, se hace parte cuando quiera y no frena el trámite; lo disputado lo decide un juez.**
''', rec='Procedimiento Único: lo disputado va a juez; acto de cierre sin recursos; ITJ presumido veraz; MP comunicado, interviene en cualquier etapa y no suspende.', trampa='Pedir la suspensión del procedimiento hasta que el procurador estudie el expediente, o atacar el acto de cierre con reposición.', fuentes=['L160', 'D902', 'C099', 'L2570', 'CP']),
]

MAPA = T('Derecho agrario y rural',
  T('!Constitución y actores', 'Art. 64: campesinado sujeto de especial protección', 'Art. 65: derecho a la alimentación', 'ANT, juez y procurador agrario'),
  T('!Baldíos', 'Solo por adjudicación; ocupante sin posesión', 'Sujetos y RESO (D. L. 902, arts. 4 a 6)', 'Prohibiciones y nulidad (Ley 160, art. 72)'),
  T('!Pertenencia', 'CGP, art. 375: rechazo o terminación', 'T-488 de 2014 y SU-288 de 2022', 'Prueba de propiedad privada (Ley 160, art. 48)'),
  T('!Procedimientos', 'Clarificación, deslinde, recuperación, extinción', 'Procedimiento Único: fase administrativa y judicial', 'MP: art. 48 del D. L. 902'),
  T('!Jurisdicción agraria', 'AL 03 de 2023', 'Ley 2570 de 2026', 'C-099 de 2026: aún no opera'))

QS = [
 MQ('M40q01', 'Ante un juzgado civil del circuito de Yopal (Casanare), Rubiel Cárdenas demanda contra personas indeterminadas la pertenencia del predio rural La Esperanza, de 38 hectáreas. El certificado del registrador dice que el folio solo registra falsa tradición y que no aparecen titulares de derechos reales. El juez admitió la demanda sin oficiar a ninguna entidad, recibió cuatro testimonios de vecinos según los cuales el demandante explota el predio con ganado desde 2009 y fijó fecha para sentencia. El demandante es concejal de un municipio vecino.',
   'Con fundamento en el artículo 375 del CGP, el artículo 48 de la Ley 160 de 1994 y las reglas de la sentencia SU-288 de 2022, la intervención más ajustada del procurador judicial agrario consiste en',
  ('pedir que se informe a la ANT y se decreten de oficio pruebas sobre la naturaleza del predio, porque los testigos prueban la explotación, no que el bien salió del dominio del Estado', 'Correcto. SU-288 de 2022, reglas 1, 5 y 6; T-488 de 2014; CGP, art. 375, num. 6.'),
  [('solicitar que se dicte sentencia favorable, porque diecisiete años de explotación económica continua con ganado convierten al ocupante en poseedor y le permiten prescribir el predio rural', 'El ocupante de un baldío no es poseedor (Ley 160, art. 65) y la explotación no cambia la naturaleza del predio.'),
   ('pedir la nulidad de todo lo actuado por falta de competencia, porque solo la Agencia Nacional de Tierras puede tramitar las demandas de pertenencia sobre predios rurales', 'El juez civil sí conoce la pertenencia; lo que no puede es declararla sobre un baldío.'),
   ('abstenerse de intervenir, porque la pertenencia es un proceso entre particulares en el que no están comprometidos el patrimonio público ni el orden jurídico', 'Inacción: si el predio puede ser baldío está en juego el patrimonio de la Nación (D. L. 262 de 2000, art. 46).')],
  'CGP, art. 375, nums. 4 y 6; Ley 160 de 1994, arts. 48 y 65; SU-288 de 2022; T-488 de 2014', lib='SU288', d=3, b=5, f='mejor', r='Sin titular inscrito no hay propiedad privada probada: ANT informada y pruebas de oficio.'),
 MQ('M40q02', 'En el mismo juzgado de Yopal se tramita otra pertenencia sobre el predio rural El Recreo, de 35 hectáreas, que no excede la UAF máxima de la zona. Esta vez el folio registra la resolución de adjudicación expedida por el INCORA en 1979 a favor de Aníbal Tovar y cuatro compraventas inscritas posteriores; la última titular inscrita murió en 2008 y la demanda se dirige contra sus herederos determinados e indeterminados. El demandante prueba con testigos, recibos y una inspección judicial que posee el predio como dueño desde 2011.',
   'Frente a la naturaleza del predio, y según el artículo 48 de la Ley 160 de 1994 y el artículo 375 del CGP, el procurador judicial debe concluir que',
  ('el predio es de propiedad privada porque tiene título originario del Estado inscrito, de modo que la pertenencia puede prosperar si se prueban la posesión y su término', 'Correcto. La adjudicación inscrita es título originario: el bien salió del dominio de la Nación (Ley 160, art. 48, num. 1).'),
  [('el predio sigue siendo baldío porque fue adjudicado por el INCORA, y las tierras de origen baldío son imprescriptibles aunque hayan sido tituladas a un particular', 'Confunde el baldío con la tierra ya adjudicada, que es privada.'),
   ('el juez debe terminar anticipadamente el proceso, porque toda demanda de pertenencia sobre un predio rural exige un concepto previo y favorable de la ANT', 'La información a la ANT es probatoria; no es un permiso previo (SU-288, regla 2).'),
   ('el proceso debe remitirse a la clarificación de la propiedad, porque solo la ANT puede declarar que un predio rural salió del dominio de la Nación', 'La clarificación es para la duda; aquí la propiedad privada está probada con el título originario.')],
  'Ley 160 de 1994, art. 48; CGP, art. 375; SU-288 de 2022', lib='L160', d=3, b=4, f='contrastado', r='Título originario del Estado inscrito = predio privado: la pertenencia es posible.'),
 MQ('M40q03', 'En 2025 la ANT adjudicó en Arauca un baldío de 60 hectáreas a Hernán Pabón, quien declaró bajo juramento no tener otros predios rurales. En una visita de seguimiento, el procurador judicial agrario encuentra que, desde 2019, la cónyuge de Pabón es propietaria inscrita de una finca de 120 hectáreas en Tame. Pabón alega que la finca es bien propio de su esposa y que él nunca firmó la escritura. La resolución de adjudicación quedó en firme hace catorce meses y el predio ya tiene cultivos de plátano.',
   'De acuerdo con los artículos 72 y 92 de la Ley 160 de 1994, la actuación más ajustada del procurador judicial es',
  ('pedir a la ANT que adelante la revocatoria de la titulación o ejercer la acción de nulidad, porque la prohibición de tener otros predios se extiende al cónyuge', 'Correcto. Art. 72: la prohibición cobija al cónyuge, la adjudicación es absolutamente nula y los procuradores agrarios están legitimados.'),
  [('archivar la queja, porque la finca es un bien propio de la esposa y la prohibición de tener otros predios rurales recae solo sobre quien pidió la adjudicación', 'El art. 72 extiende expresamente la prohibición al cónyuge o compañero permanente.'),
   ('pedir a la ANT la revocatoria solo si Pabón da su consentimiento escrito, porque un acto particular que creó un derecho no se revoca sin la anuencia de su titular', 'Regla general aplicada donde rige la excepción: el art. 72 no exige consentimiento del titular.'),
   ('declarar él mismo la nulidad absoluta de la resolución de adjudicación, porque el procurador agrario ejerce el control de legalidad sobre los actos de baldíos', 'Silla equivocada: el procurador pide la revocatoria o demanda; no anula actos.')],
  'Ley 160 de 1994, arts. 72 y 92', lib='L160', d=3, b=5, f='mejor', r='Otros predios del cónyuge = adjudicación nula; el procurador pide o demanda, no anula.'),
 MQ('M40q04', 'Cinco campesinos de Puerto Gaitán (Meta) recibieron del INCODER, en 2012, sendos baldíos de una UAF cada uno. En 2026 los aportaron a una sociedad agroindustrial domiciliada en Bogotá, que englobó los cinco lotes en un solo predio equivalente a cinco UAF y pidió inscribir las escrituras. El registrador consulta al procurador judicial agrario. La sociedad sostiene que pagó a cada campesino el valor comercial y que creará veinte empleos.',
   'Según el artículo 72 de la Ley 160 de 1994, que limita la acumulación de tierras de origen baldío, el procurador judicial debe advertir al registrador que',
  ('los aportes son nulos en lo que excedan la UAF máxima, porque nadie puede reunir tierras inicialmente adjudicadas como baldíos por encima de ese límite', 'Correcto. Art. 72: son nulos los actos o contratos de aporte que excedan los límites de la UAF.'),
  [('los aportes son válidos, porque los predios ya salieron del dominio de la Nación con la adjudicación y sus dueños pueden disponer de ellos sin límite alguno', 'La tierra de origen baldío conserva el límite de la UAF máxima.'),
   ('los aportes son válidos si la sociedad paga el precio comercial, porque la prohibición de concentrar solo cubre las transferencias gratuitas de tierra de origen baldío', 'Razón legal falsa: el límite no depende del precio pagado.'),
   ('los aportes solo son nulos si se hicieron dentro de los quince años siguientes a la adjudicación, porque ese es el término de la prohibición del artículo 72', 'Los quince años son para recibir una nueva adjudicación, no para concentrar.')],
  'Ley 160 de 1994, art. 72', lib='L160', d=3, b=4, f='quepasa', r='Tierra de origen baldío: nadie la acumula por encima de la UAF máxima, ni pagando.'),
 MQ('M40q05', 'Ovidio Rangel recibió en 2006 la adjudicación de un baldío de 8 hectáreas en Aguachica (Cesar), extensión que la ANT certificó inferior a una UAF de la zona, y lo vendió por escritura inscrita el 20 de marzo de 2014. El 15 de febrero de 2027 pide a la ANT un baldío en San Alberto. Vive con su familia en una casa arrendada, su patrimonio neto es inferior a 1.000 UVT, no tiene otros predios ni procesos de ocupación indebida. La ANT pide concepto al procurador agrario.',
   'De acuerdo con el artículo 72 de la Ley 160 de 1994 y el artículo 4 del Decreto Ley 902 de 2017, el procurador judicial debe conceptuar que Rangel',
  ('no puede recibir nueva adjudicación antes del 20 de marzo de 2029, porque deben pasar quince años desde que vendió lo que se le adjudicó', 'Correcto. Art. 72; y su beneficio anterior fue inferior a una UAF, de modo que el art. 4, num. 3, no lo excluye.'),
  [('puede recibirla de inmediato, porque cumple el tope de patrimonio y no tiene otros predios, que son los únicos requisitos exigidos para el acceso gratuito', 'Omite la prohibición de los quince años del art. 72.'),
   ('puede recibirla desde el 20 de marzo de 2021, porque la prohibición de nueva adjudicación dura siete años, que es el término de la inalienabilidad', 'Confunde los siete años del art. 21 del D. L. 902 con los quince del art. 72.'),
   ('nunca podrá recibirla, porque haber sido beneficiario de un programa de tierras lo excluye siempre como sujeto de acceso gratuito a la tierra', 'El art. 4, num. 3, exceptúa a quien recibió una extensión inferior a una UAF.')],
  'Ley 160 de 1994, art. 72; Decreto Ley 902 de 2017, arts. 4 y 21', lib='L160', d=3, b=4, f='calculo', r='Vendió lo adjudicado: quince años de espera desde la venta.'),
 MQ('M40q06', 'Ludivia Rojas, campesina sin tierra y con patrimonio inferior a 500 UVT, ocupa desde 2015 un baldío de 9 hectáreas en zona rural de Sogamoso (Boyacá) y pide su adjudicación. En la visita de campo se establece que el predio está a 1.800 metros del área de extracción de una mina de carbón con título minero vigente. El alcalde envía una carta de apoyo a la solicitud y la junta de acción comunal certifica la buena conducta de la ocupante.',
   'Con base en el parágrafo 1 del artículo 67 de la Ley 160 de 1994, modificado por la Ley 1728 de 2014, el procurador judicial debe advertir que',
  ('el baldío no es adjudicable mientras esté dentro del radio de 2.500 metros de la explotación de carbón, aunque la solicitante cumpla los requisitos subjetivos', 'Correcto. El impedimento es objetivo y no depende de las calidades de la solicitante.'),
  [('el baldío es adjudicable, porque la solicitante es sujeto de acceso gratuito y la cercanía de una mina solo importa cuando la explotación es ilegal', 'La norma no distingue entre minería legal e ilegal; aquí además la mina tiene título.'),
   ('el baldío es adjudicable, porque la restricción de los 2.500 metros solo opera alrededor de explotaciones de hidrocarburos y no de minería', 'El carbón es un recurso natural no renovable; la exclusión solo deja por fuera materiales de construcción y salinas.'),
   ('el baldío no es adjudicable, porque la ocupación de la campesina es inferior a quince años, que es el mínimo de tiempo para pedir un baldío', 'Razón falsa: el obstáculo es la distancia, no un tiempo de quince años.')],
  'Ley 160 de 1994, art. 67, par. 1 (mod. Ley 1728 de 2014); Decreto Ley 902 de 2017, art. 4', lib='L160', d=3, b=4, f='quepasa', r='Baldío a menos de 2.500 m de una mina (no de materiales de construcción): no adjudicable.'),
 MQ('M40q07', 'El caso de Ludivia Rojas cambia en un dato: la explotación que está a 1.800 metros del baldío que ocupa en Sogamoso no es una mina de carbón, sino una cantera de arena y gravilla que abastece obras municipales y tiene título minero y licencia ambiental. Lo demás es igual: es campesina sin tierra, su patrimonio es inferior a 500 UVT y explota el predio desde 2015. El abogado de un vecino pide al procurador que se oponga a la adjudicación por la cercanía a la cantera.',
   'De acuerdo con el parágrafo 1 del artículo 67 de la Ley 160 de 1994, modificado por la Ley 1728 de 2014, el procurador judicial debe sostener que',
  ('el baldío puede adjudicarse, porque la exclusión de los 2.500 metros no comprende las explotaciones de materiales de construcción ni las salinas', 'Correcto. La norma exceptúa expresamente los materiales de construcción y las salinas.'),
  [('el baldío no puede adjudicarse, porque toda explotación minera con título, cualquiera que sea el mineral, impide adjudicar en el radio de 2.500 metros', 'Ignora la excepción expresa de los materiales de construcción.'),
   ('el baldío no puede adjudicarse mientras la cantera tenga licencia ambiental, porque la ANT debe esperar a que el área minera se cierre y se restaure', 'Requisito inexistente: la excepción no depende del cierre de la cantera.'),
   ('el baldío puede adjudicarse, pero solo a título oneroso, porque la cercanía a una explotación minera reduce el subsidio y obliga a pagar el predio', 'El título depende del patrimonio del sujeto (D. L. 902, arts. 4 a 6), no de la cercanía a una cantera.')],
  'Ley 160 de 1994, art. 67, par. 1 (mod. Ley 1728 de 2014)', lib='L160', d=3, b=4, f='contrastado', r='Cantera de materiales de construcción o salina: no impide adjudicar.'),
 MQ('M40q08', 'La ANT adelanta en Caucasia (Antioquia) la recuperación de un baldío de 340 hectáreas ocupado por Ramiro Escobar, ganadero propietario de tres fincas en Córdoba. Escobar aporta doce testimonios y recibos de impuesto predial pagados desde 2008, alega ser poseedor de buena fe y pide al procurador judicial agrario que solicite el archivo, porque ya ganó el predio por prescripción. En la vereda, Escobar es conocido por haber financiado la escuela.',
   'Según los artículos 65, 72 y 74 de la Ley 160 de 1994, la posición más ajustada del procurador judicial en el procedimiento es',
  ('apoyar la recuperación, porque el ocupante de un baldío no es poseedor y quien tiene otros predios rurales no puede pretender que se le adjudique el que ocupa', 'Correcto. Arts. 65 (mera expectativa), 72 (prohibición) y 74 (restitución de lo indebidamente ocupado).'),
  [('pedir el archivo, porque dieciocho años de ocupación y el pago del impuesto predial consolidan la prescripción adquisitiva a favor de quien explota el predio', 'Los baldíos son imprescriptibles y el predial no prueba propiedad.'),
   ('pedir que se suspenda la recuperación hasta que un juez civil decida la pertenencia, porque la posesión sobre inmuebles solo se discute en la jurisdicción ordinaria', 'Sobre un baldío no hay posesión que discutir ni pertenencia posible.'),
   ('pedir que se adjudique a Escobar una UAF y se recupere el resto, porque la ocupación de buena fe da derecho preferente a la adjudicación de una unidad', 'Escobar tiene otros predios: no puede ser adjudicatario (art. 72).')],
  'Ley 160 de 1994, arts. 65, 72 y 74', lib='L160', d=3, b=5, f='mejor', r='Ocupante de baldío con otras fincas: ni poseedor ni adjudicatario; procede la recuperación.'),
 MQ('M40q09', 'En una zona focalizada de Turbo (Antioquia), la ANT asignó a una familia inscrita en el RESO, con el primer puntaje, un baldío de 14 hectáreas. El predio lo ocupa desde 2017 Celmira Úsuga, campesina viuda sin otras tierras y con patrimonio mínimo, que siembra cacao y nunca presentó solicitud de titulación. La ANT anuncia que pedirá a la policía desalojarla para entregar el predio. Celmira acude al procurador judicial agrario con sus tres hijos menores.',
   'De acuerdo con el artículo 26 del Decreto Ley 902 de 2017 y el artículo 92 de la Ley 160 de 1994, el procurador judicial debe',
  ('pedir a la ANT que reconozca a la ocupante prioridad en la asignación, porque no haber pedido antes la titulación no obliga a la agencia a desalojarla', 'Correcto. Art. 26: la falta de solicitud no obliga a desalojar y el ocupante tiene prioridad, preferiblemente sobre el mismo predio.'),
  [('apoyar el desalojo, porque el RESO ordena a los beneficiarios por puntaje y quien no se inscribió pierde todo derecho sobre el baldío que ocupa', 'Desconoce la prioridad del ocupante del art. 26.'),
   ('pedir que se le adjudique el predio por prescripción, porque lleva más de cinco años explotándolo con cultivos permanentes de cacao', 'Los baldíos no se adquieren por prescripción (Ley 160, art. 65).'),
   ('ordenar a la policía que se abstenga del desalojo, porque el procurador agrario tiene facultad para suspender los actos de la Agencia Nacional de Tierras', 'Extralimitación: el procurador pide y actúa como Ministerio Público; no suspende actos de la ANT.')],
  'Decreto Ley 902 de 2017, art. 26; Ley 160 de 1994, arts. 65 y 92', lib='D902', d=3, b=5, f='mejor', r='Ocupante campesino sin solicitud: no se desaloja por eso; tiene prioridad.'),
 MQ('M40q10', 'La ANT comunicó al procurador judicial agrario de Cúcuta que abrió, dentro del Procedimiento Único en zona focalizada de Tibú, la clarificación de la propiedad de un predio de 900 hectáreas. Veinte días después, el procurador decide intervenir y pide por escrito que se suspenda la actuación hasta que él estudie el expediente; además solicita ser reconocido como tercero interesado conforme al artículo 38 del CPACA. La visita de campo ya está programada para la semana siguiente.',
   'Conforme al artículo 48 del Decreto Ley 902 de 2017, frente a la petición del procurador es correcto afirmar que',
  ('puede hacerse parte en esa etapa, pero su intervención no suspende el procedimiento ni lo convierte en tercero conforme al artículo 38 del CPACA', 'Correcto. Art. 48: se hace parte en cualquier etapa, no suspende y no aplica el art. 38 del CPACA.'),
  [('debe suspenderse la actuación, porque la intervención del Ministerio Público es obligatoria y ningún acto puede expedirse sin su concepto previo', 'El art. 48 dice que su intervención no impide adelantar ni suspende el procedimiento.'),
   ('perdió la oportunidad de intervenir, porque debía hacerse parte dentro de los diez días siguientes a la comunicación de la apertura de la actuación', 'Término inventado: puede hacerse parte en cualquier etapa.'),
   ('debe reconocérsele como tercero interesado, porque en los procedimientos administrativos el CPACA rige de manera preferente sobre la norma agraria', 'Al revés: la norma especial excluye el art. 38 del CPACA.')],
  'Decreto Ley 902 de 2017, art. 48; Ley 160 de 1994, art. 92', lib='D902', d=3, b=4, f='quesigue', r='Procedimiento Único: el MP entra cuando quiera, pero no frena el trámite.'),
 MQ('M40q11', 'En Barrancabermeja la ANT tramitó la clarificación de un predio de 520 hectáreas. Durante la fase administrativa se presentó un opositor que alega propiedad privada. La ANT expidió el acto de cierre que concluye que el predio es baldío y ordena presentar la demanda ante el juez competente. El procurador judicial agrario, que considera que el opositor sí aportó un título originario, interpone recurso de reposición contra el acto de cierre. El opositor, por su parte, anuncia una tutela.',
   'Según los artículos 60, 75 y 76 del Decreto Ley 902 de 2017, que regulan las fases del Procedimiento Único y los recursos, el recurso del procurador',
  ('es improcedente, porque el acto de cierre en asuntos con oposición no admite recursos y su desacuerdo debe plantearlo en la fase judicial', 'Correcto. Art. 75 y par. del art. 76: la decisión de fondo se toma en sede judicial.'),
  [('debe resolverse, porque todo acto administrativo definitivo admite reposición y el Ministerio Público puede interponerla en cualquier tiempo', 'Regla general donde rige la excepción del art. 76, par.'),
   ('debe tramitarse como apelación ante el director de la ANT, porque la decisión sobre la naturaleza de un predio se revisa en segunda instancia', 'Recurso inexistente para ese acto.'),
   ('es improcedente, porque el procurador no puede contradecir a la ANT, ya que el Ministerio Público solo vigila la legalidad del trámite y no su fondo', 'Misma conclusión, razón equivocada: el procurador sí puede discutir el fondo, pero en la fase judicial.')],
  'Decreto Ley 902 de 2017, arts. 60, 75 y 76', lib='D902', d=3, b=4, f='quepasa', r='Con oposición: acto de cierre sin recursos; la pelea se da ante el juez.'),
 MQ('M40q12', 'En zona no focalizada de Garzón (Huila), la ANT formalizó, mediante acto de decisión dentro del Procedimiento Único y sin que se presentaran oposiciones, un predio privado poseído por Gildardo Trujillo. Meses después, el procurador judicial agrario advierte que el levantamiento topográfico incluyó dos hectáreas de un predio vecino. Un funcionario de la ANT le sugiere demandar por nulidad simple ante el juez administrativo. Trujillo ya hipotecó el predio a un banco.',
   'De acuerdo con el artículo 76 del Decreto Ley 902 de 2017, el medio judicial para controvertir ese acto de decisión es',
  ('la acción de nulidad agraria, porque el decreto excluye para estos actos el medio de control de nulidad previsto en la Ley 1437 de 2011', 'Correcto. Art. 76: reposición y acción de nulidad agraria; no procede la nulidad del CPACA.'),
  [('el medio de control de nulidad simple del CPACA, porque cualquier acto administrativo puede demandarse ante la jurisdicción contencioso administrativa', 'El art. 76 excluye expresamente ese medio.'),
   ('la acción de tutela, porque el Ministerio Público no tiene ningún medio judicial ordinario para atacar los actos de la Agencia Nacional de Tierras', 'Sí existe un medio ordinario: la nulidad agraria.'),
   ('el recurso extraordinario de revisión ante la Corte Suprema, porque la formalización administrativa equivale a una sentencia de pertenencia', 'La formalización administrativa no es una sentencia.')],
  'Decreto Ley 902 de 2017, arts. 58, 74 y 76', lib='D902', d=2, b=3, f='quepasa', r='Acto de decisión sin oposición: reposición y nulidad agraria, no nulidad del CPACA.'),
 MQ('M40q13', 'En la fase judicial de una clarificación que se tramita en Ibagué sobre un predio de 210 hectáreas en Planadas (Tolima), la ANT presentó la demanda con su informe técnico jurídico, que concluye que no existe título originario. El opositor aporta copia de una escritura de 1932 inscrita y un dictamen privado según el cual el informe no estudió esa escritura ni las tradiciones posteriores. El juez pide al procurador judicial que se pronuncie sobre el valor del informe.',
   'Con fundamento en el artículo 80 del Decreto Ley 902 de 2017 y el artículo 48 de la Ley 160 de 1994, el procurador judicial debe sostener que',
  ('el informe se presume veraz y suficiente, pero puede desvirtuarse, y el juez puede decretar pruebas si advierte que no examinó la escritura y sus tradiciones', 'Correcto. Art. 80: presunción que admite controversia y pruebas de oficio si el juez lo halla insuficiente.'),
  [('el informe es plena prueba que no admite contradicción, porque lo elabora la autoridad agraria y goza de la presunción de legalidad de sus actos', 'La presunción admite prueba en contrario y contradicción.'),
   ('el informe carece de valor probatorio en el proceso, porque fue elaborado por una de las partes y solo vale el dictamen de un perito designado por el juez', 'El decreto le da una presunción de veracidad y suficiencia.'),
   ('la escritura de 1932 basta para probar la propiedad privada, porque cualquier título inscrito antes de 1994 demuestra por sí solo que el predio salió del Estado', 'El art. 48 exige título originario o tradiciones inscritas por el término de la prescripción extraordinaria.')],
  'Decreto Ley 902 de 2017, art. 80; Ley 160 de 1994, art. 48', lib='D902', d=3, b=5, f='comprension', r='Informe técnico jurídico: se presume veraz, pero se controvierte y el juez puede ordenar pruebas.'),
 MQ('M40q14', 'En un juzgado civil del circuito de Santander de Quilichao (Cauca) cursa desde 2025 una pertenencia sobre un predio rural de 20 hectáreas. En 2027 el municipio fue focalizado y la ANT incluyó el predio en el barrido predial del Procedimiento Único; informa que pedirá al juez acumular el proceso. El demandante pide al procurador judicial agrario que se oponga, porque su proceso ya está para sentencia. Sobre el predio no hay solicitudes de restitución de tierras.',
   'Según el artículo 56 del Decreto Ley 902 de 2017, sobre la acumulación procesal en el Procedimiento Único, el procurador judicial debe sostener que',
  ('el proceso de pertenencia debe acumularse al Procedimiento Único a solicitud de la ANT, para obtener una decisión integral sobre la propiedad del predio', 'Correcto. Art. 56: los procesos sobre la propiedad o la posesión se acumulan al Procedimiento Único.'),
  [('el proceso de pertenencia debe continuar por separado, porque la competencia del juez civil no puede afectarse por un trámite iniciado después por la ANT', 'El art. 56 ordena la acumulación sin importar cuál empezó primero.'),
   ('la ANT debe esperar a que se dicte la sentencia de pertenencia, porque la cosa juzgada que esta produzca será oponible a la entidad agraria', 'Al contrario: la sentencia no es oponible a la entidad agraria (CGP, art. 375, num. 10).'),
   ('el juez civil debe rechazar de plano la demanda, porque todo predio incluido en el barrido predial se presume baldío e imprescriptible', 'Presunción inexistente: el barrido no convierte el predio en baldío.')],
  'Decreto Ley 902 de 2017, art. 56; CGP, art. 375, num. 10', lib='D902', d=3, b=4, f='quesigue', r='Predio en el Procedimiento Único: los procesos sobre su propiedad se acumulan.'),
]

QS += [
 MQ('M40q15', 'El caso del predio de Santander de Quilichao cambia en un dato: además de la pertenencia, un juez civil del circuito especializado en restitución de tierras de Popayán admitió en 2026 la solicitud de restitución de una familia que dice haber sido desplazada del predio en 2003. La ANT propone acumular también la restitución al Procedimiento Único y adjudicar el predio a los ocupantes actuales, que figuran en el RESO. El procurador debe fijar posición.',
   'De acuerdo con los artículos 28 y 56 del Decreto Ley 902 de 2017, el procurador judicial debe sostener que',
  ('la restitución no se acumula y la adjudicación no puede decidirse hasta que el juez de restitución resuelva, porque el decreto deja a salvo ese proceso', 'Correcto. Art. 56 («sin perjuicio del art. 95 de la Ley 1448») y art. 28.'),
  [('la restitución debe acumularse al Procedimiento Único, porque este último prevalece sobre cualquier otro proceso judicial o administrativo relativo a la propiedad rural', 'El decreto exceptúa la restitución de tierras.'),
   ('la ANT puede adjudicar de inmediato a los ocupantes, porque la restitución de tierras solo protege a propietarios y no a explotadores de baldíos', 'La Ley 1448 (art. 75) también protege a los explotadores de baldíos.'),
   ('debe pedirse el archivo de la restitución, porque en zona focalizada el barrido predial es el único trámite posible sobre los predios rurales', 'No existe esa exclusividad; la restitución queda a salvo.')],
  'Decreto Ley 902 de 2017, arts. 28 y 56; Ley 1448 de 2011, arts. 75 y 95', lib='D902', d=3, b=4, f='contrastado', r='Si hay restitución en curso, la ANT espera: primero decide el juez de restitución.'),
 MQ('M40q16', 'La ANT inició en Melgar (Tolima) el trámite de extinción del dominio sobre la hacienda Las Brisas, de 400 hectáreas. El propietario cultiva arroz en 150 hectáreas; las otras 250 están sin explotación desde 2020 por decisión propia, según él mismo reconoce. Aporta los recibos del impuesto predial y alega que nunca dejó de ser dueño. La ANT anuncia que decretará la extinción total en el acto de cierre. El propietario es además miembro de la junta del gremio arrocero.',
   'Según el artículo 52 de la Ley 160 de 1994 y los artículos 58 y 60 del Decreto Ley 902 de 2017, el procurador judicial debe sostener que',
  ('la extinción, que se decide en fase judicial, solo puede recaer sobre las 250 hectáreas incultas, porque la explotación parcial protege la porción cultivada', 'Correcto. Art. 52 (solo porciones incultas) y arts. 58 y 60 (la extinción siempre va a fase judicial).'),
  [('la extinción debe recaer sobre todo el predio, porque basta que una parte del inmueble esté inculta por tres años para perder el dominio total', 'El art. 52 limita la extinción a las porciones no explotadas.'),
   ('no procede la extinción, porque el pago del impuesto predial demuestra el ejercicio de la posesión y el ánimo de señor y dueño del propietario', 'Pagar el predial no es explotar el predio.'),
   ('la extinción la decreta la ANT en el acto de cierre, porque el procedimiento agrario es administrativo y no requiere la intervención de un juez', 'La extinción judicial del dominio va siempre a la fase judicial.')],
  'Ley 160 de 1994, art. 52; Decreto Ley 902 de 2017, arts. 58, 60 y 61', lib='L160', d=3, b=4, f='quepasa', r='Extinción agraria: tres años sin explotar, solo sobre lo inculto y decidida por juez.'),
 MQ('M40q17', 'El caso de la hacienda Las Brisas, en Melgar, cambia en un dato: el propietario dejó de explotar las 250 hectáreas en 2020 porque un grupo armado ilegal asesinó al administrador y amenazó a los trabajadores; la Fiscalía tiene la denuncia y la Defensoría emitió una alerta temprana para la vereda. El propietario volvió a sembrar en 2025. La ANT sostiene que las amenazas no importan porque pasaron más de tres años sin explotación.',
   'De acuerdo con el artículo 52 de la Ley 160 de 1994, que regula la extinción del dominio sobre tierras incultas, el procurador judicial debe sostener que',
  ('no procede la extinción sobre esas 250 hectáreas, porque la falta de explotación obedeció a una fuerza mayor que está acreditada en el expediente', 'Correcto. El art. 52 exceptúa la fuerza mayor y el caso fortuito.'),
  [('procede la extinción, porque el término de tres años es objetivo y la ley no admite ninguna causa que justifique la falta de explotación del predio', 'Ignora la excepción expresa de fuerza mayor.'),
   ('procede la extinción, porque las amenazas solo excusan a los poseedores desplazados y no a los propietarios inscritos del predio rural', 'Distinción inexistente en el art. 52.'),
   ('no procede la extinción, porque el propietario volvió a sembrar en 2025 y la nueva explotación borra el tiempo anterior sin importar su causa', 'Misma conclusión, razón equivocada: lo decisivo es la fuerza mayor probada.')],
  'Ley 160 de 1994, art. 52', lib='L160', d=3, b=5, f='contrastado', r='Fuerza mayor probada (violencia): no corre la extinción por falta de explotación.'),
 MQ('M40q18', 'En Valledupar la ANT clarifica la propiedad de un predio de 1.100 hectáreas. El ocupante presenta una escritura de compraventa de 2003, que abrió el folio de matrícula ese año; una ficha catastral que lo registra como poseedor desde 1980; y diez declaraciones sobre cuarenta años de ganadería. No aparece título originario del Estado ni títulos inscritos anteriores a 2003. El procurador judicial agrario debe emitir concepto.',
   'Con base en el artículo 48 de la Ley 160 de 1994 y la regla de la sentencia SU-288 de 2022, el procurador judicial debe conceptuar que',
  ('no está probada la propiedad privada, porque falta el título originario y no hay títulos inscritos anteriores a la Ley 160 por el término de la prescripción extraordinaria', 'Correcto. Art. 48, num. 1; SU-288, regla 5.'),
  [('está probada la propiedad privada, porque la escritura de 2003 está debidamente inscrita y la ficha catastral prueba que el predio está en manos de particulares por lo menos desde 1980', 'El catastro no prueba dominio y la escritura es posterior a la ley.'),
   ('está probada la propiedad privada, porque cuarenta años de ganadería demostrados con testigos acreditan que el predio salió del dominio de la Nación', 'La explotación no cambia la naturaleza del predio (SU-288).'),
   ('no está probada, porque la única prueba admisible de la propiedad privada rural es una sentencia judicial de pertenencia proferida antes de 1994', 'Requisito inventado: el art. 48 admite el título originario o la cadena de títulos inscritos.')],
  'Ley 160 de 1994, art. 48; SU-288 de 2022', lib='L160', d=3, b=5, f='comprension', r='Propiedad privada rural: título originario o títulos inscritos anteriores a 1994 por el término de la prescripción extraordinaria.'),
 MQ('M40q19', 'En la zona rural de Funza (Cundinamarca), el propietario de un predio de origen privado de 30 hectáreas, con títulos inscritos desde 1920, vende al municipio un lote de 1,5 hectáreas para construir una escuela rural. La escritura dice expresamente que el lote se destina a uso educativo y la escuela ya funciona. El registrador duda en inscribir porque la UAF de la zona es mayor que el lote. Un concejal sostiene que el municipio está exento de toda norma agraria.',
   'De acuerdo con los artículos 44 y 45 de la Ley 160 de 1994, el procurador judicial debe conceptuar que la venta',
  ('es válida, porque crea un predio menor para un fin principal distinto de la explotación agrícola que consta en la escritura y efectivamente se cumple', 'Correcto. Art. 45, literal b) y su inciso final.'),
  [('es absolutamente nula, porque ningún predio rural puede fraccionarse por debajo de la UAF, cualquiera que sea el destino que se le dé al lote', 'Regla general aplicada donde rige la excepción del art. 45.'),
   ('es válida solo si la ANT la autoriza previamente, porque toda segregación de un predio privado rural requiere un permiso de la entidad agraria', 'La autorización previa se exige para tierras de origen baldío, no para este predio.'),
   ('es válida porque el comprador es un municipio, y las entidades públicas están exentas de las normas sobre la UAF en cualquier circunstancia', 'Misma conclusión, razón equivocada: lo que salva el acto es el fin no agrícola, no la calidad del comprador.')],
  'Ley 160 de 1994, arts. 44, 45 y 72', lib='L160', d=3, b=4, f='quepasa', r='Lote menor a la UAF para un fin no agrícola que consta en la escritura: válido.'),
 MQ('M40q20', 'Un colono pide a la ANT la adjudicación de 50 hectáreas en zona rural de Riohacha (La Guajira). En la visita de campo se verifica que en el área están las viviendas, el cementerio y los corrales de una comunidad wayuu que habita allí desde hace generaciones, aunque no tiene resguardo constituido. El colono aporta pruebas de que cerca una parte del área desde 2014 y cumple los requisitos de patrimonio. El alcalde pide celeridad.',
   'Según el artículo 69 de la Ley 160 de 1994 y el artículo 22 del Decreto Ley 902 de 2017, el procurador judicial debe sostener que',
  ('no puede adjudicarse al colono, porque los baldíos donde están establecidas comunidades indígenas solo se adjudican para constituir resguardos', 'Correcto. Art. 69 de la Ley 160 y art. 22, inc. final, del D. L. 902.'),
  [('puede adjudicarse al colono si prueba mayor tiempo de ocupación que la comunidad, porque prevalece la ocupación más antigua y más productiva', 'La regla no es de antigüedad: el baldío habitado por indígenas solo va a resguardo.'),
   ('puede adjudicarse en común y proindiviso al colono y a la comunidad, porque el Decreto Ley 902 permite adjudicaciones conjuntas a organizaciones', 'La adjudicación conjunta es entre campesinos asociados, no para burlar la regla del art. 69.'),
   ('no puede adjudicarse a nadie, porque los territorios indígenas sin resguardo son baldíos reservados que la ANT no puede titular de ninguna forma', 'Misma conclusión parcial, razón equivocada: sí pueden titularse como resguardo.')],
  'Ley 160 de 1994, art. 69; Decreto Ley 902 de 2017, art. 22', lib='L160', d=3, b=4, f='quepasa', r='Baldío habitado por una comunidad indígena: solo para resguardo.'),
 MQ('M40q21', 'En Magangué (Bolívar) aflora cada verano un playón de 30 hectáreas en el que pescadores artesanales y pequeños agricultores siembran y secan pescado desde hace décadas. Un ganadero con patrimonio neto de 25.000 UVT pide su adjudicación, ofrece pagar su valor y presenta una carta de apoyo de la alcaldía que habla de «progreso para el municipio». La ANT pide concepto al procurador judicial agrario.',
   'De acuerdo con el artículo 69 de la Ley 160 de 1994 y los artículos 4 a 6 del Decreto Ley 902 de 2017, el procurador judicial debe conceptuar que el playón',
  ('solo puede adjudicarse a campesinos y pescadores de escasos recursos, con preferencia para quienes lo ocupan, de modo que el ganadero no es sujeto', 'Correcto. Art. 69: islas, playones y madreviejas solo para campesinos y pescadores de escasos recursos.'),
  [('puede adjudicarse al ganadero a título oneroso, porque su patrimonio lo ubica entre los sujetos de formalización onerosa del artículo 6 del decreto', 'El art. 6 no abre los playones a quien no es de escasos recursos.'),
   ('no es adjudicable a nadie, porque los playones son bienes de uso público y el Estado no puede transferirlos en ningún caso a los particulares', 'El art. 69 sí permite adjudicarlos a ciertos sujetos.'),
   ('puede adjudicarse a quien primero lo solicite, porque en los playones no hay ocupación estable que genere preferencia para ningún ocupante', 'El art. 69 da preferencia expresa a los ocupantes.')],
  'Ley 160 de 1994, art. 69; Decreto Ley 902 de 2017, arts. 4 a 6', lib='L160', d=3, b=4, f='quepasa', r='Playones: solo campesinos y pescadores pobres, con preferencia para los ocupantes.'),
 MQ('M40q22', 'En 2018 un juzgado promiscuo del circuito del Magdalena declaró, aplicando la presunción del artículo 1 de la Ley 200 de 1936, la pertenencia de 1.800 hectáreas sin titular inscrito a favor de una sociedad inversionista de Santa Marta, que demandó contra indeterminados. La sentencia se inscribió. En 2027 la ANT, que estudia la zona, pregunta al procurador judicial agrario qué hacer con ese predio, que excede muchas veces la UAF de la región.',
   'Según el numeral 10 del artículo 375 del CGP y las reglas de la sentencia SU-288 de 2022, el procurador judicial debe orientar que',
  ('la sentencia no es oponible al Estado y la ANT debe priorizar la recuperación, por tratarse de una extensión que excede ampliamente la UAF de la zona', 'Correcto. SU-288, reglas 9 y 11; CGP, art. 375, num. 10.'),
  [('la sentencia hizo tránsito a cosa juzgada y la ANT debe respetarla, porque ninguna autoridad administrativa puede desconocer una providencia judicial', 'El CGP declara inoponibles esas sentencias a la entidad agraria.'),
   ('la ANT puede dejar sin efecto la sentencia mediante un acto administrativo, porque las decisiones judiciales sobre baldíos son jurídicamente inexistentes', 'La SU-288 aclara que la ANT no tiene competencia para dejar sin efecto una sentencia.'),
   ('el procurador debe interponer la revisión ante la Corte Suprema, porque es el único medio para cuestionar una sentencia de pertenencia ejecutoriada', 'Falso: la vía es la inoponibilidad y la actuación agraria de recuperación.')],
  'CGP, art. 375, num. 10; SU-288 de 2022; Ley 200 de 1936, art. 1', lib='SU288', d=3, b=5, f='mejor', r='Pertenencia sobre baldío en gran extensión: inoponible al Estado; la ANT prioriza la recuperación.'),
 MQ('M40q23', 'El caso del Magdalena cambia en un dato: la sentencia de 2018, que también aplicó la presunción de la Ley 200 de 1936, declaró la pertenencia de 8 hectáreas a favor de Rosalba Ospino, campesina sin otras tierras, con patrimonio muy bajo, que vive en el predio con su familia y lo cultiva desde 1998. La extensión no supera la UAF de la región. Un funcionario de la ANT propone iniciar la recuperación porque «toda pertenencia sobre baldíos es inoponible».',
   'Con base en las reglas de la sentencia SU-288 de 2022 sobre las pertenencias ya declaradas sobre baldíos, el procurador judicial debe sostener que',
  ('la ANT debe reconocer la sentencia, porque pese a su defecto cumple la finalidad de los baldíos y la beneficiaria reúne los requisitos de adjudicación', 'Correcto. SU-288, regla 10: se reconocen las sentencias que cumplen la finalidad y los requisitos objetivos y subjetivos.'),
  [('la ANT debe recuperar el predio, porque toda sentencia que prescribió un baldío es inoponible al Estado y no admite ningún tipo de reconocimiento posterior', 'Ignora la regla 10 de la SU-288.'),
   ('la sentencia es plenamente válida, porque el artículo 1 de la Ley 200 de 1936 permite presumir la propiedad privada de todo predio explotado', 'Aplicar esa presunción a baldíos es un defecto sustantivo (regla 11).'),
   ('la ANT debe pedir al juez civil que anule la sentencia, porque la nulidad procesal puede alegarse en cualquier tiempo cuando se trata de baldíos', 'Vía inexistente: no hay nulidad procesal perpetua.')],
  'SU-288 de 2022, reglas 9 a 11', lib='SU288', d=3, b=5, f='contrastado', r='Pertenencia defectuosa a campesina sin tierra dentro de la UAF: la ANT la reconoce.'),
 MQ('M40q24', 'En enero de 2027 el apoderado de un opositor en una recuperación de baldíos que está en fase judicial ante un juzgado de Florencia (Caquetá) pide al procurador judicial agrario que solicite remitir el expediente a «los jueces agrarios creados por la Ley 2570 de 2026». En Caquetá no se ha creado ningún juzgado agrario y rural. El apoderado agrega que, por el Acto Legislativo 03 de 2023, los jueces ordinarios perdieron toda competencia agraria.',
   'Con base en el Acto Legislativo 03 de 2023, la Ley 2570 de 2026 y la sentencia C-099 de 2026, el procurador judicial debe sostener que',
  ('el proceso sigue a cargo de las autoridades judiciales que fijó la C-073 de 2018, porque la jurisdicción agraria aún no opera y conocerán hasta que ella asuma', 'Correcto. C-099 de 2026: la jurisdicción está creada pero no opera; la competencia transitoria se mantiene.'),
  [('el proceso debe remitirse a la Sala de Casación Civil, Agraria y Rural, porque mientras no haya juzgados agrarios conoce en única instancia el órgano de cierre', 'El órgano de cierre no asume en única instancia los procesos de primera.'),
   ('el proceso debe suspenderse hasta que el Consejo Superior cree los juzgados agrarios, porque la Constitución ya excluyó a los jueces ordinarios', 'La C-099 de 2026 mantuvo la competencia transitoria para no dejar sin juez los asuntos.'),
   ('el proceso debe pasar a la jurisdicción contencioso administrativa, porque la Ley 2570 trasladó allí los asuntos agrarios mientras se instala la nueva', 'La Ley 2570 no hizo ese traslado.')],
  'AL 03 de 2023; Ley 2570 de 2026; C-073 de 2018; C-099 de 2026', lib='C099', d=3, b=4, f='quien', r='Jurisdicción agraria creada pero sin operar: siguen los jueces de la C-073 de 2018.'),
 MQ('M40q25', 'En una visita del programa preventivo a una vereda de Mocoa (Putumayo), el procurador judicial agrario constata que una empresa cercó unas 700 hectáreas de baldíos sin título alguno y está talando bosque para sembrar pasto. Los campesinos de la zona, que no se atreven a quejarse por escrito, le cuentan que la empresa los amenaza con desalojarlos. No hay ningún procedimiento abierto en la ANT sobre esas tierras.',
   'Según el artículo 92 de la Ley 160 de 1994 y el artículo 46 del Decreto Ley 262 de 2000, la actuación más ajustada del procurador judicial es',
  ('solicitar a la ANT la recuperación del baldío indebidamente ocupado y avisar a la autoridad ambiental, porque esa es la vía legal para estos casos', 'Correcto. Art. 92, num. 4: pedir a la entidad agraria las acciones de recuperación; la tala va a la autoridad ambiental.'),
  [('ordenar a la policía el desalojo inmediato de la empresa, porque el procurador agrario puede restituir por sí mismo los baldíos indebidamente ocupados', 'Silla equivocada: la restitución la ordena la entidad agraria (art. 74).'),
   ('abrir investigación disciplinaria contra el representante de la empresa, porque ocupar baldíos de la Nación constituye una falta gravísima', 'El particular no es sujeto disciplinable por ocupar baldíos.'),
   ('esperar a que algún campesino presente una queja formal por escrito, porque el Ministerio Público agrario solo actúa cuando hay petición de parte', 'Inacción: el procurador actúa de oficio.')],
  'Ley 160 de 1994, arts. 74 y 92; Decreto Ley 262 de 2000, art. 46', lib='L160', d=3, b=5, f='mejor', r='Baldío acaparado: el procurador pide a la ANT la recuperación; no desaloja él.'),
 MQ('M40q26', 'Dentro del Procedimiento Único en zona focalizada de Quibdó (Chocó), la ANT programó para el martes la visita de campo a un predio en clarificación y comunicó la fecha al procurador judicial agrario, quien no pudo asistir por una audiencia en otro municipio. La visita se hizo con los vecinos y el topógrafo. El presunto propietario pide que se declare nula la visita porque el Ministerio Público no estuvo y anuncia que no firmará el acta.',
   'Según los artículos 48 y 66 del Decreto Ley 902 de 2017, frente a la petición es correcto afirmar que',
  ('la visita es válida, porque los procuradores pueden acompañarla pero su ausencia no impide realizarla, y el procurador conserva su derecho a intervenir', 'Correcto. Art. 66 (la ausencia no impide la visita) y art. 48 (interviene en cualquier etapa).'),
  [('la visita es nula, porque en el Procedimiento Único ninguna diligencia probatoria puede practicarse sin la presencia del agente del Ministerio Público', 'El art. 66 dice lo contrario.'),
   ('la visita debe repetirse, porque la ausencia del procurador obliga a suspender el procedimiento hasta que este pueda participar personalmente', 'El art. 48 dice que su intervención no suspende el procedimiento.'),
   ('la visita es válida solo si el presunto propietario firma el acta, porque sin su firma la diligencia carece de efectos frente a quien alega dominio', 'Requisito inventado.')],
  'Decreto Ley 902 de 2017, arts. 48 y 66', lib='D902', d=2, b=3, f='quepasa', r='Visita de campo: el procurador puede ir; si no va, la visita igual vale.'),
 MQ('M40q27', 'Ante un juzgado civil del circuito de Montería, Eusebio Galván demanda contra «herederos indeterminados» la pertenencia de 25 hectáreas que ocupa desde 2008. El certificado del registrador muestra que el titular inscrito del dominio es el INCORA, que adquirió el predio en 1992 para un programa de reforma agraria que nunca se ejecutó. El juez admitió la demanda y ordenó emplazar a los indeterminados. El demandante tiene cinco hijos y cultiva yuca y ñame.',
   'Con base en el numeral 4 del artículo 375 del CGP y el artículo 65 de la Ley 160 de 1994, el procurador judicial debe pedir que',
  ('el juez rechace la demanda o termine anticipadamente el proceso, porque el predio es un bien fiscal adjudicable de propiedad de una entidad pública', 'Correcto. Art. 375, num. 4: no procede la pertenencia sobre bienes fiscales adjudicables ni de entidades públicas.'),
  [('se declare la pertenencia, porque los bienes fiscales, a diferencia de los baldíos, son patrimoniales y prescriben como los bienes de los particulares', 'El art. 375 excluye expresamente los bienes fiscales adjudicables.'),
   ('se declare la pertenencia, porque el INCORA fue liquidado y sus predios quedaron sin dueño, de modo que pueden adquirirse por ocupación', 'Sus bienes pasaron a las entidades sucesoras (hoy la ANT).'),
   ('se vincule a la ANT como litisconsorte necesario y se falle de fondo, porque solo así se garantiza el debido proceso de la entidad pública', 'No resuelve el problema: la pretensión es improcedente por la naturaleza del bien.')],
  'CGP, art. 375, num. 4; Ley 160 de 1994, art. 65; Decreto Ley 902 de 2017, art. 18', lib='L1564', d=3, b=4, f='quepasa', r='Predio inscrito a nombre del INCORA: bien fiscal adjudicable, no prescribe.'),
 MQ('M40q28', 'El procurador judicial agrario revisa en Tunja tres inscripciones en el RESO. Aurora, campesina sin tierra, tiene patrimonio neto de 900 UVT. Benjamín, sin predios rurales, es dueño de una casa en el casco urbano donde vive y tiene patrimonio de 5.000 UVT. Clara, sin predios, tiene un patrimonio superior a 700 SMMLV por acciones heredadas. Los tres tienen vocación agraria y ninguno tiene antecedentes de ocupación indebida.',
   'Según los artículos 4, 5 y 6 del Decreto Ley 902 de 2017, la clasificación correcta de los tres aspirantes es',
  ('título gratuito para Aurora, parcialmente gratuito para Benjamín pese a su casa y solo formalización onerosa para Clara, porque así lo fijan los topes de patrimonio', 'Correcto. Art. 4 (hasta 1.367,54 UVT), art. 5 (hasta 19.145,52 UVT; la vivienda no excluye) y art. 6 (más de 700 SMMLV).'),
  [('título gratuito para Aurora y Benjamín, porque ninguno es propietario rural, y parcialmente gratuito para Clara, porque apenas supera el tope del artículo 4', 'Benjamín supera el tope del art. 4 y Clara el del art. 5.'),
   ('título parcialmente gratuito para Aurora y exclusión de Benjamín, por su casa urbana, y de Clara, porque su patrimonio impide cualquier acceso a la tierra', 'La vivienda urbana no excluye y Clara cabe en el art. 6.'),
   ('los tres, título gratuito, porque el Decreto Ley 902 solo exige no tener tierra rural y demostrar vocación agraria para acceder sin pagar', 'Omite los topes de patrimonio de los arts. 4 y 5.')],
  'Decreto Ley 902 de 2017, arts. 4, 5 y 6', lib='D902', d=3, b=4, f='calculo', r='Gratuito hasta 1.367,54 UVT; parcial hasta 19.145,52 UVT; oneroso por encima de 700 SMMLV.'),
]

EX = {
'M40q01': '''**La regla.** La pertenencia no procede sobre baldíos ni bienes imprescriptibles; el juez rechaza o termina anticipadamente el proceso (CGP, art. 375, num. 4). Al admitir, informa a la entidad agraria, entre otras (num. 6). La propiedad privada rural se prueba con título originario del Estado o con títulos inscritos anteriores a la Ley 160 que muestren tradiciones por el término de la prescripción extraordinaria (Ley 160, art. 48).

**Interpretación.** La T-488 de 2014 y la SU-288 de 2022 enseñan que un folio sin titulares de derechos reales y una demanda contra indeterminados son indicios de baldío; el juez debe informar a la ANT y recaudar pruebas de oficio. Testigos e inspección prueban la posesión, no la naturaleza del bien.

**En este caso.** El folio solo registra falsa tradición y el juez no ofició a nadie. El procurador debe pedir que se corrija el trámite antes de la sentencia. Que el demandante sea concejal es un dato de relleno.

**Las trampas.** La explotación con ganado no convierte al ocupante en poseedor (Ley 160, art. 65). El juez civil sí es competente para la pertenencia; el defecto está en declararla sobre un baldío. Callar sería renunciar a defender el patrimonio de la Nación.''',
'M40q02': '''**La regla.** Un predio sale del dominio del Estado cuando existe título originario expedido por este que no haya perdido eficacia, o títulos inscritos anteriores a la Ley 160 con tradiciones por el término de la prescripción extraordinaria (Ley 160, art. 48, num. 1). Sobre un predio privado la pertenencia procede si se prueban la posesión y su término.

**Interpretación.** La adjudicación del INCORA es precisamente un título originario: desde entonces el bien es de un particular, y quienes lo adquieren después tienen propiedad privada. La SU-288 exige probar la naturaleza privada; aquí está probada en el folio.

**En este caso.** Hay adjudicación de 1979 inscrita y cuatro compraventas posteriores; la demanda se dirige contra herederos determinados e indeterminados de la última titular. El procurador no debe pedir rechazo como baldío; su papel es verificar la prueba de la posesión. La extensión no excede la UAF, de modo que no hay problema de concentración (art. 72).

**Las trampas.** Confundir «tierra de origen baldío» con «baldío». Creer que la ANT da permiso previo (su información es probatoria, no un visto bueno). Mandar a clarificación cuando no hay duda.''',
'M40q03': '''**La regla.** No se adjudican baldíos a quien sea propietario o poseedor de otros predios rurales; la prohibición se extiende al cónyuge o compañero permanente y a los hijos menores, y la adjudicación que la viola es absolutamente nula. La nulidad la pueden pedir la entidad agraria, los procuradores agrarios o cualquier persona, y la entidad agraria puede revocar sin consentimiento del titular (Ley 160, art. 72). El procurador agrario pide a la entidad las acciones que correspondan (art. 92).

**Interpretación.** La norma mira al núcleo familiar, no al nombre que figura en la escritura. Por eso es irrelevante que la finca sea bien propio de la esposa.

**En este caso.** La cónyuge es propietaria inscrita desde 2019, antes de la adjudicación de 2025, y Pabón juró no tener otros predios. El procurador puede pedir a la ANT que adelante la revocatoria (hoy dentro del Procedimiento Único, que la lleva a fase judicial) o ejercer la acción de nulidad; los cultivos de plátano no sanean el vicio.

**Las trampas.** Exigir consentimiento del adjudicatario (regla general del CPACA) donde la ley agraria lo excluye. Y creer que el procurador anula actos: pide y demanda, no decide.''',
'M40q04': '''**La regla.** Nadie puede adquirir la propiedad de terrenos inicialmente adjudicados como baldíos si las extensiones exceden los límites máximos de la UAF; son nulos los actos o contratos, incluidos los aportes a sociedades, que excedan esos límites (Ley 160, art. 72).

**Interpretación.** La adjudicación hace privada la tierra, pero la tierra conserva una marca: no puede concentrarse por encima de la UAF. Es una protección del fin redistributivo de los baldíos (CP, art. 64).

**En este caso.** La sociedad reunió cinco UAF de origen baldío en un solo predio. El procurador debe advertir al registrador que los aportes son nulos en lo que excedan la UAF máxima. El precio pagado y los empleos prometidos son datos de relleno.

**Las trampas.** Pensar que después de la adjudicación el dueño dispone sin límites. Inventar que la prohibición solo cubre transferencias gratuitas. Confundir el término de quince años, que impide a quien vendió recibir una nueva adjudicación, con la prohibición de concentrar, que no tiene plazo.''',
'M40q05': '''**La regla.** Quien siendo adjudicatario de baldíos los hubiere enajenado no puede obtener una nueva adjudicación antes de quince años desde la enajenación (Ley 160, art. 72). Para el acceso gratuito se exige, entre otros, no haber sido beneficiario de un programa de tierras, salvo que la extensión recibida sea inferior a una UAF (Decreto Ley 902, art. 4, num. 3).

**Interpretación.** Las dos reglas se suman: la del Decreto 902 define si es sujeto; la de la Ley 160 fija desde cuándo puede volver a recibir.

**Paso a paso.** Venta inscrita: 20 de marzo de 2014. Quince años después: 20 de marzo de 2029. La solicitud de 15 de febrero de 2027 es anterior a esa fecha.

**En este caso.** Rangel cumple patrimonio y no tiene otros predios; su beneficio anterior fue inferior a una UAF, así que no queda excluido de por vida. Pero no puede recibir hasta el 20 de marzo de 2029.

**Las trampas.** Los siete años del art. 21 del D. L. 902 son el término de inalienabilidad, no el de espera para una nueva adjudicación. Y la exclusión por haber sido beneficiario no es absoluta.''',
'M40q06': '''**La regla.** No son adjudicables los baldíos situados dentro de un radio de 2.500 metros alrededor de las zonas donde se adelanten explotaciones de recursos naturales no renovables, con exclusión de los materiales de construcción y las salinas (Ley 160, art. 67, par. 1, modificado por la Ley 1728 de 2014).

**Interpretación.** Es un impedimento objetivo sobre el bien: aunque el solicitante cumpla todos los requisitos subjetivos (Decreto Ley 902, art. 4), el predio no puede titularse mientras se mantenga la causa.

**En este caso.** El baldío está a 1.800 metros del área de extracción de una mina de carbón, recurso no renovable distinto de los materiales de construcción. La carta del alcalde y la certificación de la junta son relleno.

**Las trampas.** La norma no distingue entre minería legal e ilegal ni se limita a hidrocarburos. Tampoco existe un tiempo mínimo de quince años de ocupación como requisito: es un dato inventado.''',
'M40q07': '''**La regla.** La exclusión de los 2.500 metros alrededor de explotaciones de recursos naturales no renovables no comprende los materiales de construcción ni las salinas (Ley 160, art. 67, par. 1, modificado por la Ley 1728 de 2014).

**Interpretación.** El legislador excluyó la explotación de materiales de construcción porque es frecuente cerca de las zonas rurales pobladas y su cercanía no compromete la reserva de áreas estratégicas como sí ocurre con el carbón, el oro o los hidrocarburos.

**En este caso.** La cantera produce arena y gravilla para obras: es material de construcción. Por tanto la cercanía no impide adjudicar; la ANT debe verificar los demás requisitos de la solicitante, que en principio es sujeto de acceso gratuito.

**Las trampas.** Generalizar la prohibición a toda minería con título. Inventar que hay que esperar el cierre de la cantera. Pensar que la cercanía cambia el título de acceso: lo gratuito u oneroso depende del patrimonio del sujeto (D. L. 902, arts. 4 a 6).''',
'M40q08': '''**La regla.** Los ocupantes de baldíos no son poseedores conforme al Código Civil y solo tienen una mera expectativa (Ley 160, art. 65). No se adjudican baldíos a quien es propietario o poseedor de otros predios rurales (art. 72). La entidad agraria ordena la restitución de los baldíos indebidamente ocupados (art. 74).

**Interpretación.** La «posesión de buena fe» no existe frente a un baldío. El pago del predial, los testimonios y el tiempo prueban ocupación, no derecho. Quien ya tiene tierra no puede pretender la adjudicación.

**En este caso.** Escobar tiene tres fincas en Córdoba y ocupa 340 hectáreas. El procurador debe apoyar la recuperación. Que haya financiado la escuela es relleno: no cambia la naturaleza del bien.

**Las trampas.** Invocar la prescripción, la competencia del juez civil para discutir la posesión o una supuesta preferencia de una UAF para el ocupante de buena fe. Ninguna se ajusta a la ley.''',
'M40q09': '''**La regla.** La falta de ocupación previa del solicitante no obliga a la ANT a desalojar al ocupante; este tiene prioridad en la asignación de derechos, preferiblemente sobre el mismo predio o sobre uno de mejores condiciones (Decreto Ley 902, art. 26). El procurador agrario vela por el cumplimiento de las normas de reforma agraria (Ley 160, art. 92).

**Interpretación.** El RESO ordena a los aspirantes por puntaje, pero no borra la situación de quien ya ocupa y trabaja el baldío. La norma protege al campesino ocupante que nunca formalizó.

**En este caso.** Celmira es campesina, viuda, sin tierra, con cultivos de cacao desde 2017. El procurador debe pedir que se le reconozca la prioridad y que se verifiquen sus requisitos como sujeto (art. 4). Los hijos menores refuerzan la protección, pero el fundamento es el art. 26.

**Las trampas.** Creer que quien no se inscribió pierde todo derecho; pedir prescripción sobre un baldío; o pensar que el procurador puede suspender actos de la ANT u ordenar a la policía. El Ministerio Público pide, no ordena.''',
'M40q10': '''**La regla.** En el Procedimiento Único se comunica a los procuradores ambientales y agrarios la existencia de la actuación para que, si lo estiman procedente, se hagan parte en cualquier etapa; su intervención no impide adelantar ni suspende el procedimiento; deben observar inmediación, concentración y celeridad; y no se aplica el art. 38 del CPACA ni el numeral 2 del art. 92 de la Ley 160 (Decreto Ley 902, art. 48).

**Interpretación.** El decreto equilibra dos fines: garantizar la vigilancia del Ministerio Público y evitar que su intervención se convierta en causa de demora.

**En este caso.** El procurador llegó veinte días después: no ha perdido la oportunidad, porque puede hacerse parte en cualquier etapa. Pero no puede pedir la suspensión ni reclamar la condición de tercero del CPACA. Debe prepararse para la visita de campo ya programada.

**Las trampas.** Inventar un término de diez días para hacerse parte; creer que el concepto del procurador es requisito previo; o aplicar el CPACA de manera preferente sobre la norma especial agraria.''',
'M40q11': '''**La regla.** En los asuntos con oposición, el acto administrativo de cierre dispone la presentación de la demanda ante el juez competente (Decreto Ley 902, art. 75) y no es susceptible de recursos, porque la decisión de fondo se toma en sede judicial (art. 76, par.). La clarificación va siempre a la fase judicial (arts. 60 y 61).

**Interpretación.** El acto de cierre no decide el derecho: abre la puerta al juez. Por eso no tiene sentido recurrirlo; el debate probatorio y jurídico se da ante el juez.

**En este caso.** El procurador cree que el opositor sí aportó título originario. Ese argumento es válido y debe llevarlo a la fase judicial, donde actuará como Ministerio Público. La reposición es improcedente. La tutela anunciada por el opositor es un dato de relleno.

**Las trampas.** Aplicar la regla general de que todo acto definitivo admite reposición. Inventar una apelación ante el director. O creer que el procurador no puede discutir el fondo: sí puede, en el escenario correcto.''',
'M40q12': '''**La regla.** Los actos administrativos de decisión de los arts. 73 y 74 del Decreto Ley 902 (asuntos sin oposición) admiten recurso de reposición, y su control judicial se ejerce mediante la acción de nulidad agraria; no procede el medio de control de nulidad de la Ley 1437 de 2011 (art. 76).

**Interpretación.** El decreto crea un medio judicial propio para los actos del Procedimiento Único y excluye el medio general del CPACA. La pregunta no es si el acto puede atacarse, sino por qué vía.

**En este caso.** La formalización se decidió sin oposiciones y el procurador encuentra que se incluyeron dos hectáreas de un predio vecino. Debe acudir a la nulidad agraria. La hipoteca constituida es un dato de relleno, aunque obliga a vincular al acreedor en el debate.

**Las trampas.** La nulidad simple del CPACA está excluida por norma expresa. La tutela no procede cuando existe un medio ordinario. La revisión ante la Corte es para sentencias, no para actos administrativos.''',
'M40q13': '''**La regla.** Se presume que la información del informe técnico jurídico que acompaña la demanda es veraz y suficiente para que el juez decida, sin perjuicio de que la parte lo controvierta y pida pruebas; si el juez la encuentra insuficiente, debe explicar por qué y puede decretar pruebas de oficio (Decreto Ley 902, art. 80). La propiedad privada se prueba con título originario o con títulos inscritos anteriores a la Ley 160 y tradiciones por el término de la prescripción extraordinaria (Ley 160, art. 48).

**Interpretación.** La presunción facilita la prueba al Estado, pero no elimina el debido proceso: es una presunción legal, que admite prueba en contrario.

**En este caso.** El opositor muestra que el informe omitió una escritura de 1932. El procurador debe pedir que se valore y, si hace falta, que el juez decrete pruebas sobre la cadena de títulos. La escritura sola no basta: hay que ver si es título originario o si hay tradiciones suficientes.

**Las trampas.** Tratar el informe como prueba irrefutable o como prueba sin valor. Y creer que cualquier título anterior a 1994 prueba por sí solo la propiedad privada.''',
'M40q14': '''**La regla.** Cuando se identifiquen predios dentro del Procedimiento Único y existan procesos administrativos o judiciales en curso sobre la propiedad, la posesión o la ocupación, esos procesos se acumulan al Procedimiento Único; la ANT pide la acumulación al juez competente para la fase judicial (Decreto Ley 902, art. 56). Las sentencias de pertenencia no son oponibles a la entidad agraria (CGP, art. 375, num. 10).

**Interpretación.** La acumulación busca una decisión integral, con seguridad jurídica, sobre el predio y sus vecinos. El orden cronológico de inicio no importa.

**En este caso.** El predio quedó dentro del barrido predial y no hay restitución en curso. El procurador debe sostener la acumulación aunque la pertenencia esté para sentencia.

**Las trampas.** Defender la «competencia adquirida» del juez civil; creer que la sentencia de pertenencia sería oponible a la ANT; o inventar que todo predio del barrido se presume baldío.''',
'M40q15': '''**La regla.** La acumulación al Procedimiento Único opera sin perjuicio del art. 95 de la Ley 1448 de 2011, que concentra en el proceso de restitución los demás procesos sobre el predio (Decreto Ley 902, art. 56). Si el predio está en un proceso de restitución, no se decide sobre la adjudicación hasta que se tomen las decisiones allí (art. 28).

**Interpretación.** La restitución de tierras es un mecanismo de reparación a víctimas y tiene prelación. El Procedimiento Único cede ante ella para no frustrar el derecho de quienes fueron despojados.

**En este caso.** El juez especializado de Popayán admitió la restitución. La ANT no puede acumularla ni adjudicar a los ocupantes mientras no haya decisión del juez de restitución. El procurador debe advertirlo.

**Las trampas.** Creer que el Procedimiento Único prevalece sobre todo. Pensar que la restitución no protege a ocupantes o explotadores de baldíos: el art. 75 de la Ley 1448 sí los incluye. Pedir el archivo de la restitución por la focalización es desconocer la ley.''',
'M40q16': '''**La regla.** Se extingue el dominio de los predios rurales en favor de la Nación cuando se deja de ejercer la posesión durante tres años continuos, salvo fuerza mayor o caso fortuito; si la explotación es parcial, la extinción solo comprende las porciones incultas (Ley 160, art. 52). La extinción judicial del dominio es un asunto del Procedimiento Único que va siempre a la fase judicial (Decreto Ley 902, arts. 58, num. 5, 60 y 61).

**Interpretación.** El dominio rural tiene una función social: no basta con ser dueño en el registro; hay que explotar. Pero la sanción es proporcional: alcanza solo lo inculto.

**En este caso.** 150 hectáreas cultivadas y 250 sin explotar desde 2020 por decisión propia. La extinción puede prosperar sobre las 250 y la decide un juez. La ANT no puede decretarla en el acto de cierre. La pertenencia al gremio arrocero es relleno.

**Las trampas.** Extinguir todo el predio por una parte inculta; confundir pagar impuestos con explotar; o creer que la ANT decide sola.''',
'M40q17': '''**La regla.** La extinción del dominio por falta de explotación durante tres años continuos no procede cuando la falta de explotación obedece a fuerza mayor o caso fortuito (Ley 160, art. 52).

**Interpretación.** La violencia de un grupo armado ilegal que asesina al administrador y amenaza a los trabajadores es un hecho irresistible e imprevisible para el propietario: es la fuerza mayor típica del conflicto. Su prueba puede hacerse con la denuncia, la alerta temprana y otros medios.

**En este caso.** La denuncia ante la Fiscalía y la alerta de la Defensoría acreditan la causa. El procurador debe sostener que no corre la extinción sobre esas 250 hectáreas. El hecho de que el propietario haya vuelto a sembrar en 2025 no es la razón principal.

**Las trampas.** Tratar el término como puramente objetivo; inventar que la fuerza mayor solo protege a poseedores; o acertar la conclusión con la razón equivocada (la reanudación de la siembra), cuando lo decisivo es la fuerza mayor probada.''',
'M40q18': '''**La regla.** A partir de la Ley 160, para acreditar propiedad privada sobre la extensión territorial se requiere el título originario expedido por el Estado que no haya perdido su eficacia legal, o los títulos debidamente inscritos otorgados con anterioridad a esa ley en que consten tradiciones de dominio por un lapso no menor del término de la prescripción extraordinaria (art. 48, num. 1). La SU-288 de 2022 reiteró esa exigencia.

**Interpretación.** La ficha catastral no prueba dominio; la explotación tampoco cambia la naturaleza del bien; y una escritura posterior a la ley no sirve para completar la cadena exigida.

**En este caso.** El folio nació en 2003 con una compraventa. No hay título originario ni títulos inscritos anteriores a la Ley 160. El procurador debe conceptuar que no está probada la propiedad privada.

**Las trampas.** Dar valor de título al catastro o a los testimonios de explotación. Y exigir una sentencia de pertenencia anterior a 1994 como única prueba, requisito que no existe.''',
'M40q19': '''**La regla.** Los predios rurales no pueden fraccionarse por debajo de la UAF; son absolutamente nulos los actos que lo contraríen (Ley 160, art. 44). Se exceptúan, entre otros, los actos que constituyan predios menores para un fin principal distinto de la explotación agrícola; la excepción no puede impugnarse si consta en la escritura y el predio se destina efectivamente a ese fin (art. 45, lit. b).

**Interpretación.** La norma persigue el minifundio agrícola improductivo, no impedir que exista una escuela o un acueducto en el campo.

**En este caso.** El predio es de origen privado, con títulos desde 1920, de modo que no se requiere autorización de la entidad agraria, exigida para las tierras de origen baldío (art. 72). La escritura dice el destino educativo y la escuela funciona. La venta es válida.

**Las trampas.** Aplicar la regla general del art. 44 donde rige la excepción. Exigir un permiso de la ANT para un predio privado. O acertar con la razón equivocada: el comprador público no está exento por ser municipio; lo que salva el acto es el fin no agrícola.''',
'M40q20': '''**La regla.** No pueden hacerse adjudicaciones de baldíos donde estén establecidas comunidades indígenas, salvo con destino a la constitución de resguardos (Ley 160, art. 69). El Decreto Ley 902 reitera que los baldíos donde habitan comunidades indígenas o que constituyen su hábitat no ingresan al Fondo para los beneficiarios campesinos (art. 22).

**Interpretación.** La protección del territorio indígena es constitucional (CP, arts. 63 y 329) y no depende de que el resguardo ya esté constituido: basta que la comunidad esté establecida allí.

**En este caso.** Las viviendas, el cementerio y los corrales wayuu prueban el asentamiento. El colono no puede recibir la adjudicación, aunque cumpla los requisitos de patrimonio y cerque desde 2014. El procurador debe advertirlo y, si es del caso, pedir que se impulse la constitución del resguardo.

**Las trampas.** Aplicar un criterio de antigüedad de la ocupación; usar la adjudicación en proindiviso para eludir la regla; o decir que esas tierras no pueden titularse de ninguna forma, cuando sí pueden titularse como resguardo.''',
'M40q21': '''**La regla.** Las islas, playones y madreviejas desecadas de los ríos, lagos y ciénagas de propiedad nacional solo pueden adjudicarse a campesinos y pescadores de escasos recursos, con preferencia para los ocupantes (Ley 160, art. 69). Los sujetos de acceso se clasifican por patrimonio en el Decreto Ley 902 (arts. 4 a 6).

**Interpretación.** La regla especial del art. 69 desplaza la general: aunque una persona sea sujeto de formalización onerosa, no puede recibir un playón si no es campesino o pescador de escasos recursos.

**En este caso.** El ganadero tiene 25.000 UVT de patrimonio: no es de escasos recursos. Los pescadores y agricultores que lo usan desde hace décadas tienen preferencia. El apoyo de la alcaldía es relleno.

**Las trampas.** Creer que pagar el valor abre la adjudicación; decir que los playones no se adjudican a nadie (la ley sí lo permite a ciertos sujetos); o negar la preferencia de los ocupantes.''',
'M40q22': '''**La regla.** Las sentencias de pertenencia no son oponibles a la entidad agraria respecto de los procesos de su competencia (CGP, art. 375, num. 10). La SU-288 de 2022 señaló que las sentencias sobre predios rurales cuya naturaleza privada no se acreditó no son oponibles al Estado, que la ANT debe priorizar la recuperación de grandes extensiones o de las que exceden ampliamente la UAF, y que aplicar el art. 1 de la Ley 200 de 1936 para prescribir baldíos es un defecto sustantivo.

**Interpretación.** La inoponibilidad no anula la sentencia: permite a la ANT actuar como si no existiera frente a sus procesos agrarios, en particular la recuperación.

**En este caso.** 1.800 hectáreas sin titular inscrito, declaradas a una sociedad inversionista con la presunción de la Ley 200: es el supuesto de prioridad. El procurador debe orientar a la ANT hacia la recuperación.

**Las trampas.** Invocar la cosa juzgada frente a la entidad agraria; creer que la ANT puede «dejar sin efecto» una sentencia (la SU-288 lo niega); o sostener que la revisión es el único camino.''',
'M40q23': '''**La regla.** La SU-288 de 2022 ordena a las autoridades reconocer las sentencias de pertenencia que, pese a sus defectos, cumplen la finalidad constitucional de los baldíos y los requisitos objetivos (extensión) y subjetivos (calidad del beneficiario) de la adjudicación; las oposiciones se tramitan en la fase judicial del Procedimiento Único.

**Interpretación.** La Corte distinguió: la inoponibilidad sirve para recuperar la tierra acaparada, no para quitarle a una campesina pobre las 8 hectáreas donde vive. Recuperar y volver a adjudicar a la misma persona sería un trámite inútil.

**En este caso.** Rosalba no tiene otras tierras, tiene patrimonio muy bajo y la extensión no supera la UAF. La ANT debe reconocer la sentencia. El procurador debe advertir que el argumento de que «toda pertenencia es inoponible» desconoce la regla 10.

**Las trampas.** Aplicar la inoponibilidad sin matices. Defender la presunción de la Ley 200 (la Corte la calificó de defecto sustantivo). O inventar una nulidad procesal perpetua.''',
'M40q24': '''**La regla.** El Acto Legislativo 03 de 2023 creó la jurisdicción agraria y rural y defirió a la ley su competencia y funcionamiento. La Ley Estatutaria 2570 de 2026 fijó su integración y estructura, sin regular el procedimiento ni una regla transitoria de reparto. En la C-099 de 2026 la Corte constató que la jurisdicción aún no opera y dispuso que las autoridades judiciales señaladas en la C-073 de 2018 siguen conociendo hasta que asuma la nueva jurisdicción.

**Interpretación.** Crear una jurisdicción en la Constitución no traslada los procesos de inmediato: mientras no existan despachos, sacar el expediente del juez actual dejaría el asunto sin juez.

**En este caso.** En Caquetá no hay juzgado agrario. El proceso sigue donde está. El procurador debe oponerse a la remisión.

**Las trampas.** Remitir al órgano de cierre como si fuera juez de única instancia; suspender el proceso indefinidamente; o inventar un traslado a lo contencioso administrativo. Verifique en su estudio el avance de la creación de despachos a partir de 2027.''',
'M40q25': '''**La regla.** El procurador agrario debe solicitar a la entidad agraria que adelante las acciones para recuperar las tierras de la Nación indebidamente ocupadas (Ley 160, art. 92, num. 4). La entidad agraria ordena la restitución, con apoyo de la policía (art. 74). El procurador judicial interviene en los procesos agrarios para defender el orden jurídico, el patrimonio público y los derechos fundamentales (Decreto Ley 262, art. 46).

**Interpretación.** La función preventiva se ejerce de oficio: no se necesita una queja escrita. Pero el procurador no reemplaza a la autoridad agraria ni a la ambiental.

**En este caso.** 700 hectáreas de baldíos cercadas, tala de bosque y amenazas a campesinos. Lo ajustado es pedir a la ANT la recuperación y avisar a la autoridad ambiental competente; las amenazas pueden ponerse en conocimiento de las autoridades de protección.

**Las trampas.** Ordenar el desalojo (silla de la ANT); abrir proceso disciplinario a un particular que no ejerce funciones públicas; o esperar una queja formal, que es inacción.''',
'M40q26': '''**La regla.** Las visitas de campo pueden ser acompañadas por los procuradores ambientales y agrarios, y su ausencia no impide realizarlas (Decreto Ley 902, art. 66). El procurador puede hacerse parte en cualquier etapa y su intervención no suspende el procedimiento (art. 48).

**Interpretación.** La presencia del Ministerio Público es una garantía, no un requisito de validez de cada diligencia. Si la ley hiciera obligatoria su asistencia, los procedimientos se paralizarían.

**En este caso.** La ANT comunicó la fecha y el procurador no pudo asistir. La visita es válida y el procurador puede revisar el acta y pedir lo que estime necesario en las etapas siguientes. Que el presunto propietario no firme el acta no la invalida.

**Las trampas.** Afirmar que ninguna diligencia vale sin el Ministerio Público; pedir que se suspenda el procedimiento; o inventar la firma del interesado como requisito de eficacia.''',
'M40q27': '''**La regla.** La declaración de pertenencia no procede sobre bienes fiscales, fiscales adjudicables o baldíos, ni sobre bienes de propiedad de entidades de derecho público; el juez rechaza de plano o termina anticipadamente el proceso (CGP, art. 375, num. 4). La propiedad de los baldíos y de los bienes de la entidad agraria se transfiere por adjudicación (Ley 160, art. 65; Decreto Ley 902, arts. 18 y 25).

**Interpretación.** Los predios que el INCORA adquirió para reforma agraria son bienes fiscales adjudicables; hoy integran el Fondo de Tierras que administra la ANT. No quedaron «sin dueño» por la liquidación de las entidades.

**En este caso.** El folio muestra al INCORA como titular. La demanda contra «herederos indeterminados» es improcedente. El procurador debe pedir rechazo o terminación anticipada y, por la situación del ocupante, que la ANT lo oriente sobre su acceso como sujeto de reforma.

**Las trampas.** Creer que los bienes fiscales prescriben; que la liquidación del INCORA los dejó vacantes; o que basta vincular a la ANT para fallar de fondo.''',
'M40q28': '''**La regla.** Sujetos a título gratuito: patrimonio neto no superior a 1.367,54 UVT, sin predios rurales ni urbanos (salvo los destinados a vivienda), entre otros requisitos (Decreto Ley 902, art. 4, mod. Ley 2539 de 2025). Parcialmente gratuito: más de 1.367,54 y hasta 19.145,52 UVT (art. 5, mod. Ley 2294 de 2023). Formalización onerosa: patrimonio superior a 700 SMMLV o predios iguales o superiores a una UAF (art. 6).

**Interpretación.** La clasificación es por patrimonio; la vivienda urbana en la que se vive no excluye.

**En este caso.** Aurora (900 UVT): gratuito. Benjamín (5.000 UVT, con casa propia en la que vive): parcialmente gratuito. Clara (más de 700 SMMLV): solo como sujeto de formalización a título oneroso.

**Las trampas.** Olvidar los topes de patrimonio; excluir a Benjamín por su vivienda; excluir a Clara de cualquier vía, cuando el art. 6 la contempla. Verifique en su estudio el valor de la UVT vigente si le piden convertir a pesos.''',
}

CARDS = [
 C('¿Cómo se adquiere un baldío?', 'Solo por adjudicación del Estado (hoy la ANT). El ocupante no es poseedor: tiene una mera expectativa.', 'Ley 160, art. 65'),
 C('¿Qué es la UAF?', 'La extensión que permite a una familia remunerar su trabajo y obtener un excedente capitalizable, según la zona.', 'Ley 160, art. 38'),
 C('¿A quién no se adjudican baldíos?', 'A quien sea propietario o poseedor de otros predios rurales; se extiende a cónyuge, hijos menores y sociedades del peticionario.', 'Ley 160, art. 72'),
 C('Consecuencia de adjudicar violando el art. 72', 'Nulidad absoluta (la piden la entidad agraria, los procuradores agrarios o cualquier persona) y revocatoria sin consentimiento del titular.', 'Ley 160, art. 72'),
 C('¿Cuándo puede recibir nueva adjudicación quien vendió lo adjudicado?', 'Quince años después de la enajenación.', 'Ley 160, art. 72'),
 C('Baldíos no adjudicables por ubicación', 'A menos de 2.500 m de explotaciones de recursos no renovables (salvo materiales de construcción y salinas) y en las fajas de la red vial nacional.', 'Ley 160, art. 67, par. 1'),
 C('Topes de patrimonio para acceso a tierra', 'Gratuito: hasta 1.367,54 UVT. Parcialmente gratuito: hasta 19.145,52 UVT. Oneroso: más de 700 SMMLV.', 'D. L. 902, arts. 4 a 6'),
 C('¿Cómo se prueba la propiedad privada rural?', 'Título originario del Estado vigente, o títulos inscritos anteriores a la Ley 160 con tradiciones por el término de la prescripción extraordinaria.', 'Ley 160, art. 48'),
 C('¿Qué hace el juez en una pertenencia rural?', 'Informa a la ANT, recauda pruebas de oficio sobre la naturaleza del predio y, si es baldío, rechaza o termina; si hay duda, clarificación.', 'CGP, art. 375; SU-288 de 2022'),
 C('¿La sentencia de pertenencia obliga a la ANT?', 'No le es oponible en los procesos de su competencia; la ANT recupera las grandes extensiones y reconoce las que cumplen la finalidad de los baldíos.', 'CGP, art. 375, num. 10; SU-288'),
 C('Extinción del dominio agraria', 'Tres años continuos sin posesión, salvo fuerza mayor; solo las porciones incultas; se decide en fase judicial.', 'Ley 160, art. 52; D. L. 902, arts. 58 y 60'),
 C('El Ministerio Público en el Procedimiento Único', 'Se le comunica; se hace parte en cualquier etapa; no suspende; no aplica el art. 38 del CPACA.', 'D. L. 902, art. 48'),
 C('¿Qué actos del Procedimiento Único no admiten recursos?', 'El acto de cierre en asuntos con oposición: el fondo lo decide el juez.', 'D. L. 902, arts. 75 y 76'),
 C('¿Opera ya la jurisdicción agraria y rural?', 'Está creada (AL 03 de 2023) y estructurada (Ley 2570 de 2026), pero no opera; siguen los jueces de la C-073 de 2018.', 'C-099 de 2026'),
]

PACK = MOD('M40', '40', 'Derecho agrario y rural', 'Baldíos, UAF, pertenencia sobre presuntos baldíos, Procedimiento Único y el procurador agrario',
  '#F3EED6', 'inferido', [1, 2, 3],
  'Conocimiento derivado de las funciones 1, 2 y 3 de la OPEC 3PJ-EG (derecho agrario y rural)', 3,
  LECC, MAPA, QS, CARDS)

ENSAYOS = [E('P40', 'g2', 'La pertenencia sobre un presunto baldío: el procurador agrario ante el juez civil', ['M40'], 7, '''
## Los hechos

Ante un juzgado civil del circuito de Yopal (Casanare), la sociedad Agropecuaria Los Esteros S. A. S. demanda contra personas indeterminadas la declaración de pertenencia del predio La Palmita, de 640 hectáreas, en zona rural de Paz de Ariporo. Afirma que lo posee desde 2004, cuando lo compró por documento privado a un ganadero que lo «tenía» desde los años setenta. El certificado del registrador indica que el folio se abrió en 2005 con la inscripción de una compraventa de «mejoras» y que no aparecen titulares de derechos reales: solo actos de falsa tradición. La sociedad aporta doce testimonios de vecinos, fotografías de cercas, recibos de vacunación del ganado y los pagos del impuesto predial desde 2006. El juez admitió la demanda, ordenó emplazar a los indeterminados, no ofició a ninguna entidad y, tras la inspección judicial, fijó fecha para dictar sentencia. La Unidad Agrícola Familiar de la zona, según la resolución que la fija, está muy por debajo de la extensión pedida. El procurador judicial agrario recibe la comunicación del proceso y debe decidir cómo actuar.

## El problema jurídico

La pregunta no es si la sociedad explota el predio: eso está bien probado. La pregunta es si el predio es susceptible de adquirirse por prescripción, lo que depende de su naturaleza jurídica. Si es un baldío, nadie puede ganarlo por el paso del tiempo; si es propiedad privada, la pertenencia puede prosperar con la prueba de la posesión y su término. Hay una segunda pregunta, propia del Ministerio Público: qué actuación es la más ajustada a su función, entre pedir pruebas, pedir el rechazo, demandar después o callar.

## Las normas y la jurisprudencia

La Constitución ordena al Estado promover el acceso progresivo a la propiedad de la tierra de los trabajadores agrarios y reconoce al campesinado como sujeto de especial protección (art. 64, modificado por el Acto Legislativo 01 de 2023). Los baldíos son el instrumento principal de esa política. Por eso la Ley 160 de 1994 dispone que la propiedad de los terrenos baldíos adjudicables solo puede adquirirse mediante título traslaticio de dominio otorgado por el Estado, y que los ocupantes de tierras baldías no tienen la calidad de poseedores conforme al Código Civil: frente a la adjudicación solo tienen una mera expectativa (art. 65).

El artículo 48 de la misma ley fija cómo se prueba la propiedad privada rural: con el título originario expedido por el Estado que no haya perdido su eficacia legal, o con títulos debidamente inscritos otorgados antes de esa ley en los que consten tradiciones de dominio por un lapso no menor del término de la prescripción extraordinaria.

El Código General del Proceso, en el artículo 375, ordena que la pertenencia no procede respecto de bienes imprescriptibles o de propiedad de entidades de derecho público, y que el juez rechace de plano la demanda o termine anticipadamente el proceso cuando advierta que el bien es baldío o de uso público (num. 4). Ordena también informar de la admisión a varias entidades, entre ellas la autoridad agraria (num. 6). Y aclara que las sentencias de pertenencia no son oponibles a la entidad agraria en los procesos de su competencia (num. 10).

La Corte Constitucional, en la T-488 de 2014, examinó un caso casi idéntico en San Luis de Palenque (Casanare): un juez declaró la pertenencia de un predio sin titulares de derechos reales, demandado contra indeterminados, con base en testimonios. La Corte encontró un defecto fáctico, un defecto orgánico y el desconocimiento del precedente: la ausencia de titular inscrito y la demanda contra indeterminados eran indicios de que el bien podía ser baldío; el juez debía decretar pruebas de oficio; y los testigos prueban la posesión, no la naturaleza jurídica del bien. En la SU-288 de 2022 la Corte unificó las reglas: el juez debe informar a la autoridad agraria, cuya intervención cumple una función probatoria; los ocupantes de baldíos no son poseedores; la carga de probar la propiedad privada se rige por el artículo 48 de la Ley 160; si hay duda, procede la clarificación; el juez debe decretar pruebas de oficio; y aplicar la presunción del artículo 1 de la Ley 200 de 1936 para prescribir baldíos es un defecto sustantivo.

Por último, la Ley 160 asigna a los procuradores agrarios la función de tomar parte en los procesos judiciales en que estén de por medio la reforma agraria y los baldíos (art. 92, num. 2), y el Decreto Ley 262 de 2000 les encarga intervenir en los procesos agrarios en defensa del orden jurídico y del patrimonio público (art. 46).

## La valoración probatoria

El expediente prueba con solidez hechos de explotación: cercas, ganado, vacunas, impuestos y testigos coinciden. Pero ninguno de esos medios prueba que el predio haya salido del dominio del Estado. El folio nació en 2005 con una compraventa de «mejoras»: no hay título originario ni títulos inscritos anteriores a 1994 con tradiciones de veinte años o más. El pago del predial demuestra que el catastro registra a la sociedad como ocupante, no que sea dueña. Los indicios señalados en la T-488 están todos presentes: folio sin titular de derechos reales, falsa tradición y demanda contra indeterminados.

Hay además un dato que pesa en la valoración y en la estrategia: 640 hectáreas en cabeza de una sociedad exceden ampliamente la UAF de la zona. Aun si el predio fuera baldío y la sociedad pidiera su adjudicación, no podría recibirlo: los baldíos se titulan en Unidades Agrícolas Familiares (Ley 160, art. 66) y la ley prohíbe reunir tierras de origen baldío por encima de ese límite (art. 72). La SU-288 pide priorizar precisamente la recuperación de las grandes extensiones.

## La decisión del procurador

Descartadas las salidas equivocadas, queda la actuación correcta.

No debe callar: la pertenencia sobre un presunto baldío compromete el patrimonio de la Nación y la política de acceso a la tierra; abstenerse sería desconocer su función. Tampoco debe pedir la nulidad por falta de competencia: el juez civil sí conoce de la pertenencia; su deber es verificar la naturaleza del bien. Y no le corresponde declarar por sí mismo que el predio es baldío, porque esa calificación la hace el juez o, en caso de duda, la autoridad agraria mediante la clarificación.

Lo ajustado es intervenir antes de la sentencia con una solicitud concreta: que el juez informe a la ANT conforme al artículo 375, numeral 6, del CGP y le pida pronunciarse sobre la naturaleza del predio; que decrete de oficio pruebas como el certificado de antecedentes registrales completo y el estudio de títulos; y, si de ellas resulta que el bien es baldío, que rechace la demanda o termine anticipadamente el proceso (num. 4). Si persiste la duda, que se remita a la ANT para la clarificación de la propiedad (SU-288). El procurador debe advertir, además, que la extensión excede la UAF, para que la ANT valore la recuperación del baldío indebidamente ocupado (Ley 160, art. 74; num. 4 del art. 92).

## Una variante para no confundir

Si el folio mostrara una adjudicación del INCORA de 1979 y una cadena de compraventas posteriores, el análisis cambiaría por completo: habría título originario del Estado y el predio sería de propiedad privada. Allí el procurador no pediría el rechazo, sino que vigilaría la prueba de la posesión y su término. Y si la sentencia ya se hubiera dictado, la vía no sería que la ANT la «deje sin efecto», sino reconocer su inoponibilidad y adelantar la recuperación, salvo que se trate de una campesina con pocas hectáreas que cumpla los requisitos de adjudicación, caso en el que la SU-288 ordena reconocerla.

## Para recordar

El tiempo no convierte un baldío en propiedad privada. Lo que prueba la propiedad rural es el título del Estado o la cadena de títulos del artículo 48. El procurador agrario no decide: pide las pruebas, pide el rechazo cuando corresponde y pide a la ANT la recuperación de las grandes extensiones.
''')]
