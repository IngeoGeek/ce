# -*- coding: utf-8 -*-
"""Módulo M42 · Familia y mujer: alimentos, custodia, violencia intrafamiliar y violencias contra la mujer.
Fuentes leídas en dic. 2026:
- Ley 294 de 1996 (texto vigente, con las Leyes 575 de 2000, 1257 de 2008 y 2197 de 2022), normograma de la PGN: https://apps.procuraduria.gov.co/Normograma/compilacion/docs/ley_0294_1996.htm
- Ley 1257 de 2008: https://apps.procuraduria.gov.co/Normograma/compilacion/docs/ley_1257_2008.htm
- Ley 1761 de 2015: https://apps.procuraduria.gov.co/Normograma/compilacion/docs/ley_1761_2015.htm
- Ley 2126 de 2021: https://apps.procuraduria.gov.co/Normograma/compilacion/docs/ley_2126_2021.htm
- Ley 54 de 1990 (con las Leyes 979 de 2005 y 2447 de 2025): https://apps.procuraduria.gov.co/Normograma/compilacion/docs/ley_0054_1990.htm
- Ley 1098 de 2006, arts. 23, 24 y 129-133: https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1098_2006_pr002.htm
- Código Civil, Cancillería: https://cancilleria.gov.co/sites/default/files/Normograma/docs/codigo_civil_pr004.htm (arts. 124-155), .../codigo_civil_pr012.htm (arts. 381-414) y .../codigo_civil_pr013.htm (arts. 415 ss.)
- Ley 2220 de 2022, arts. 12 y 69: https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_2220_2022.htm
- Corte Constitucional: T-338 de 2018 (https://www.corteconstitucional.gov.co/relatoria/2018/T-338-18.htm), T-012 de 2016 (https://www.corteconstitucional.gov.co/relatoria/2016/t-012-16.htm) y SU-080 de 2020 (https://www.corteconstitucional.gov.co/relatoria/2020/SU080-20.htm).
Casos y textos propios. Fechas calculadas con tools/festivos.py (días hábiles: Ley 4 de 1913, art. 62)."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

PGN = "https://apps.procuraduria.gov.co/Normograma/compilacion/docs/"
CAN = "https://cancilleria.gov.co/sites/default/files/Normograma/docs/"
CC = "https://www.corteconstitucional.gov.co/relatoria/"

LIB = [
 LB("L294", "Ley 294 de 1996 (violencia intrafamiliar)", "Medidas de protección, trámite ante el comisario de familia y sanciones por incumplimiento", "Procuraduría · Normograma",
    PGN + "ley_0294_1996.htm",
    [("Art. 4 (mod. Ley 1257 de 2008, art. 16)", "Toda persona que dentro de su contexto familiar sea víctima de daño físico o psíquico, amenaza, agravio, ofensa o cualquier otra forma de agresión puede pedir una medida de protección inmediata que ponga fin a la violencia o evite que se realice, sin perjuicio de las denuncias penales."),
     ("Art. 5 (mod. Ley 2197 de 2022, art. 60)", "Medida definitiva de protección por providencia motivada que ordena al agresor abstenerse de la conducta, y además: a) desalojo de la casa que comparte con la víctima; b) prohibición de acercarse a donde esté la víctima; c) prohibición de esconder o trasladar a niños o personas con discapacidad; d) tratamiento reeducativo y terapéutico a costa del agresor, obligatorio si el maltrato generó incapacidad médico-legal igual o superior a 30 días, deformidad, perturbación funcional o psíquica o pérdida anatómica o funcional; e) pago de gastos de orientación y tratamientos de la víctima; f) protección policial temporal; g) acompañamiento policial para el reingreso al domicilio; h) decisión provisional de visitas, guarda y custodia de los hijos, sin perjuicio de la competencia civil, que puede ratificarla o modificarla; i) suspensión de armas; j) decisión provisional sobre pensiones alimentarias; k) uso y disfrute provisional de la vivienda familiar; l) prohibición de enajenar o gravar bienes sujetos a registro si hay sociedad conyugal o patrimonial vigente, medida que decreta la autoridad judicial; m) devolución de objetos y documentos de la víctima; n) cualquier otra necesaria. Par. 3: la autoridad remite todos los casos de violencia intrafamiliar a la Fiscalía."),
     ("Art. 7 (mod. Ley 575 de 2000, art. 4)", "Incumplimiento de las medidas: la primera vez, multa de 2 a 10 SMLMV, convertible en arresto, que se consigna dentro de los 5 días siguientes; la conversión se adopta de plano por auto que solo tiene reposición, a razón de tres días por cada salario mínimo; si el incumplimiento se repite dentro de los dos años siguientes, arresto de 30 a 45 días."),
     ("Art. 9 (mod. Ley 575 de 2000, art. 5)", "La petición de medida de protección se presenta a más tardar dentro de los 30 días siguientes al acaecimiento de los hechos, por la víctima, por quien actúe en su nombre o por el defensor de familia si ella no puede hacerlo."),
     ("Art. 11 (mod. Ley 575 de 2000, art. 6)", "Dentro de las cuatro horas hábiles siguientes a la petición, si hay al menos indicios leves, se dictan medidas provisionales de protección; contra ellas no procede recurso."),
     ("Art. 12 (mod. Ley 575 de 2000, art. 7)", "La audiencia se celebra entre los 5 y los 10 días siguientes a la presentación de la petición; si la víctima es una persona con discapacidad en indefensión, se notifica a la personería."),
     ("Art. 14", "Antes y durante la audiencia la autoridad procura fórmulas de solución al conflicto entre agresor y víctima."),
     ("Art. 15 (mod. Ley 575 de 2000, art. 9)", "Si el agresor no comparece se entiende que acepta los cargos; las partes pueden excusarse una sola vez con justa causa, y la nueva audiencia se fija dentro de los 5 días siguientes."),
     ("Art. 17 (mod. Ley 575 de 2000, art. 11)", "El funcionario que expidió la orden conserva competencia para su cumplimiento; la audiencia de sanciones se hace dentro de los 10 días siguientes a la solicitud; el arresto lo ordena, a solicitud del comisario, el juez de familia o promiscuo de familia (o, en su defecto, el civil o promiscuo municipal), que decide dentro de las 48 horas siguientes."),
     ("Art. 18 (mod. Ley 575 de 2000, art. 12)", "Las partes, el Ministerio Público o el defensor de familia pueden pedir la terminación de las medidas si se superaron las circunstancias; la decisión definitiva del comisario o del juez civil o promiscuo municipal es apelable ante el juez de familia o promiscuo de familia en efecto devolutivo; se aplica, en lo compatible, el Decreto 2591 de 1991.")],
    vig="Texto vigente según la compilación de la PGN; la redacción del art. 5 es la de la Ley 2197 de 2022 (art. 60)."),
 LB("L1257", "Ley 1257 de 2008 (violencias contra las mujeres)", "Derechos de las víctimas, medidas de protección y de atención", "Procuraduría · Normograma",
    PGN + "ley_1257_2008.htm",
    [("Art. 2", "Violencia contra la mujer: cualquier acción u omisión que le cause muerte, daño o sufrimiento físico, sexual, psicológico, económico o patrimonial por su condición de mujer, en el ámbito público o privado."),
     ("Art. 3", "Concepto de daño: psicológico, a la integridad física, sexual y patrimonial."),
     ("Art. 8", "Derechos de las víctimas, entre ellos atención integral, orientación y asesoría jurídica gratuita, información, dar su consentimiento informado y, según el literal k, decidir voluntariamente si puede ser confrontada con el agresor en cualquiera de los espacios de atención y en los procedimientos administrativos, judiciales o de otro tipo."),
     ("Art. 16", "Modifica el art. 4 de la Ley 294 de 1996 (derecho de la víctima a pedir medida de protección)."),
     ("Art. 19", "Medidas de atención, entre ellas habitación y alimentación de la víctima; el par. 1 permite otorgarlas hasta por seis meses, prorrogables hasta por seis meses más siempre que la situación lo amerite.")]),
 LB("L1761", "Ley 1761 de 2015 (feminicidio como delito autónomo, «Rosa Elvira Cely»)", "Tipo penal de feminicidio, agravantes y límites procesales", "Procuraduría · Normograma",
    PGN + "ley_1761_2015.htm",
    [("Art. 2 (art. 104A Código Penal)", "Feminicidio: quien cause la muerte a una mujer por su condición de mujer o por motivos de su identidad de género, o donde haya concurrido o antecedido cualquiera de las circunstancias de los literales a) a f), incurre en prisión de 250 a 500 meses. El literal e) fue declarado condicionalmente exequible."),
     ("Art. 3 (art. 104B Código Penal)", "Agravantes: la pena es de 500 a 600 meses, entre otros casos, cuando el autor es servidor público que se aprovecha de su calidad, cuando la víctima es menor de 18 años o mayor de 60 o está embarazada, cuando intervienen otras personas o cuando se comete en presencia de alguien de la unidad doméstica de la víctima."),
     ("Art. 5", "Preacuerdos: a quien incurra en feminicidio solo se le podrá aplicar un medio del beneficio del art. 351 de la Ley 906 de 2004, y no pueden celebrarse preacuerdos sobre los hechos imputados y sus consecuencias.")]),
 LB("L54", "Ley 54 de 1990 (unión marital de hecho), con las Leyes 979 de 2005 y 2447 de 2025", "Unión marital, sociedad patrimonial, declaración y prescripción", "Procuraduría · Normograma",
    PGN + "ley_0054_1990.htm",
    [("Art. 1 (mod. Ley 2447 de 2025)", "La unión marital de hecho es la formada entre dos personas mayores de 18 años que, sin estar casadas entre sí, hacen una comunidad de vida permanente y singular; la convivencia con una persona menor de edad no la constituye y da lugar al restablecimiento de sus derechos."),
     ("Art. 2", "Se presume la sociedad patrimonial y hay lugar a declararla judicialmente cuando la unión dure no menos de dos años, en los supuestos de la norma."),
     ("Art. 4 (mod. Ley 979 de 2005, art. 2)", "La existencia de la unión se declara por escritura pública ante notario por mutuo consentimiento, por acta de conciliación suscrita en centro legalmente constituido o por sentencia judicial."),
     ("Art. 8", "Las acciones para obtener la disolución y liquidación de la sociedad patrimonial prescriben en un año contado desde la separación física y definitiva de los compañeros, desde el matrimonio con terceros o desde la muerte de uno o de ambos.")],
    nota="La modificación del art. 1 por la Ley 2447 de 2025 se tomó de la compilación de la PGN."),
 LB("CCIV", "Código Civil", "Divorcio y alimentos", "Cancillería · Normograma (compilación)",
    CAN + "codigo_civil_pr012.htm",
    [("Art. 154", "Causales de divorcio; la 3.ª: los ultrajes, el trato cruel y los maltratamientos de obra."),
     ("Art. 411", "Se deben alimentos, entre otros, al cónyuge, a los descendientes, a los ascendientes y, según el num. 4, al cónyuge divorciado o separado de cuerpos sin su culpa, a cargo del cónyuge culpable."),
     ("Art. 421", "Los alimentos se deben desde la primera demanda."),
     ("Art. 422", "Los alimentos se deben por toda la vida del alimentario mientras continúen las circunstancias que legitimaron la demanda."),
     ("Art. 424", "El derecho de pedir alimentos no puede transmitirse por causa de muerte, ni venderse o cederse, ni renunciarse."),
     ("Art. 426", "Las pensiones alimenticias atrasadas pueden renunciarse o compensarse.")],
    nota="El art. 154 está en .../codigo_civil_pr004.htm y los arts. 415 y siguientes en .../codigo_civil_pr013.htm."),
 LB("L1098", "Ley 1098 de 2006 (Código de la Infancia y la Adolescencia)", "Alimentos, custodia y cuidado personal", "Cancillería · Normograma (compilación)",
    CAN + "ley_1098_2006_pr002.htm",
    [("Art. 23", "Custodia y cuidado personal: los niños tienen derecho a que sus padres asuman directa y oportunamente su custodia para su desarrollo integral; la obligación de cuidado se extiende a quienes convivan con ellos."),
     ("Art. 24", "Derecho a los alimentos: todo lo indispensable para el sustento, habitación, vestido, asistencia médica, recreación, educación y, en general, el desarrollo integral."),
     ("Art. 129", "En el auto que corre traslado de la demanda o del informe del defensor de familia, el juez fija cuota provisional si hay prueba del vínculo; a falta de prueba de la solvencia se presume que el alimentante devenga al menos el salario mínimo legal; con mora de más de un mes, el juez avisa para impedir la salida del país hasta que preste garantía suficiente y el deudor es reportado a las centrales de riesgo; la cuota se reajusta cada 1 de enero con el IPC, salvo otra fórmula; mientras el deudor no cumpla o se allane a cumplir, no es escuchado en la reclamación de custodia y cuidado personal ni en otros derechos sobre el niño."),
     ("Art. 130", "Si el obligado es asalariado, el juez puede ordenar al pagador descontar y consignar hasta el 50 % del salario y de las prestaciones, después de las deducciones de ley; el empleador que no cumple responde solidariamente por lo no descontado, lo que se decide por incidente en el mismo proceso."),
     ("Art. 132", "La suspensión o pérdida de la patria potestad no extingue la obligación alimentaria; esta termina con la entrega en adopción."),
     ("Art. 133", "El derecho de pedir alimentos no puede transmitirse por causa de muerte, venderse, cederse ni renunciarse, y el deudor no puede oponer compensación; las pensiones atrasadas sí pueden renunciarse o compensarse.")],
    vig="Compilación con actualización al 31 jul. 2019."),
 LB("L2126", "Ley 2126 de 2021 (comisarías de familia)", "Competencia de las comisarías en violencia en el contexto familiar", "Procuraduría · Normograma",
    PGN + "ley_2126_2021.htm",
    [("Art. 16", "Las comisarías adoptan medidas de protección provisionales y definitivas y medidas de atención y estabilización conforme a las Leyes 294 de 1996, 575 de 2000 y 1257 de 2008; si la víctima es mujer, rigen también los parámetros de la Ley 1257. Par. 3: las solicitudes de arresto por incumplimiento tienen trámite preferente ante el juez."),
     ("Art. 20", "Cualquier víctima puede pedir ante cualquier comisaría de familia una medida de protección inmediata, sin perjuicio de las denuncias penales; si la petición llega a una comisaría de otra jurisdicción, esta adopta las medidas provisionales y remite el asunto. Par. 1: donde no haya comisario de familia, es competente el juez civil municipal o promiscuo municipal. Par. 3: en comunidades indígenas, el comisario asume competencia con enfoque diferencial, sin perjuicio de la jurisdicción indígena (CP, art. 246).")]),
 LB("T338_18", "Corte Constitucional, sentencia T-338 de 2018", "Perspectiva de género y valoración probatoria en la violencia intrafamiliar", "Corte Constitucional · Relatoría",
    CC + "2018/T-338-18.htm",
    [("Subreglas", "Las autoridades administrativas y judiciales de familia deben decidir con perspectiva de género: flexibilizar la carga probatoria en casos de violencia, valorar que la violencia psicológica suele ocurrir sin testigos y que el dicho de la víctima tiene peso, evitar estereotipos y no imponer a la víctima la misma sanción que al agresor como si se tratara de una violencia mutua; desconocerlo configura defecto fáctico."),
     ("Decisión", "Dejó sin efecto la parte de la decisión que sancionó a la madre con multa de tres salarios mínimos y ordenó proferir una nueva con enfoque de género.")]),
 LB("T012_16", "Corte Constitucional, sentencia T-012 de 2016", "Alimentos a la cónyuge víctima de violencia y perspectiva de género en el divorcio", "Corte Constitucional · Relatoría",
    CC + "2016/t-012-16.htm",
    [("Subreglas", "El juez de familia que niega los alimentos a la cónyuge víctima con el argumento de una «violencia recíproca», sin valorar el contexto de violencia, incluida la económica, ni aplicar perspectiva de género, incurre en defectos fáctico y sustantivo.")],
    nota="Se leyeron los hechos y las consideraciones; la parte resolutiva no se leyó."),
 LB("SU080_20", "Corte Constitucional, sentencia SU-080 de 2020", "Reparación de la víctima de violencia intrafamiliar dentro del proceso de familia", "Corte Constitucional · Relatoría",
    CC + "2020/SU080-20.htm",
    [("Consideraciones", "La reparación de la víctima de violencia intrafamiliar es obligatoria (CP, art. 42; Convención de Belém do Pará, art. 7, lit. g); remitirla a un proceso civil separado la revictimiza y desconoce el plazo razonable; el juez de familia puede, con las facultades del art. 281 del CGP, pronunciarse sobre la reparación en el proceso de divorcio, con perspectiva de género.")],
    nota="Se leyeron las consideraciones; la parte resolutiva y el alcance exacto del exhorto al Congreso no se leyeron.", v=False),
]

LECC = [
 L('M42l1', 'Alimentos, custodia y conciliación en familia', '''
**Quién debe alimentos** (Código Civil, art. 411): al cónyuge, a los descendientes, a los ascendientes y, entre otros, **al cónyuge divorciado o separado de cuerpos sin su culpa, a cargo del culpable** (num. 4). Se deben **desde la primera demanda** (art. 421) y **por toda la vida** del alimentario mientras subsistan las circunstancias que los justificaron (art. 422).

**Qué son los alimentos del niño** (Ley 1098 de 2006, art. 24): todo lo indispensable para sustento, habitación, vestido, salud, recreación y educación; en general, su desarrollo integral. La **custodia y el cuidado personal** son un derecho del niño frente a sus padres (art. 23).

**Las reglas que más se preguntan** (Ley 1098, arts. 129-133):

| Regla | Contenido |
|---|---|
| Cuota provisional | El juez la fija en el auto que corre traslado de la demanda, si hay prueba del vínculo |
| Presunción de ingreso | Sin prueba de solvencia, se presume que el alimentante devenga **al menos el salario mínimo** |
| Asalariado | Descuento de hasta el **50 %** del salario y las prestaciones; el empleador que no descuenta responde **solidariamente** (incidente en el mismo proceso) |
| Mora de más de un mes | Aviso para **impedir la salida del país** hasta que preste garantía y **reporte a centrales de riesgo** |
| Reajuste | Cada 1 de enero con el IPC, salvo otra fórmula |
| Deudor incumplido | No es escuchado en la reclamación de custodia mientras no cumpla o se allane a cumplir |
| Patria potestad | Su pérdida **no** extingue la obligación; la adopción sí |
| Irrenunciabilidad | El derecho de pedir alimentos no se renuncia, cede ni compensa; las **pensiones atrasadas sí** pueden renunciarse o compensarse (art. 133; CC, arts. 424 y 426) |

**Conciliación.** La fijación de la cuota, la custodia y las visitas son asuntos conciliables en familia (Ley 2220 de 2022, art. 69). Entre los conciliadores en asuntos de familia están los **agentes del Ministerio Público** ante las autoridades judiciales y administrativas en asuntos de familia (art. 12). El procurador que concilia **no puede aprobar** un acuerdo que contenga la renuncia a alimentos futuros: sería un objeto ilícito frente a una norma de orden público.

> Para recordarlo: **«futuros, nunca; atrasados, sí».**
''', rec='Alimentos desde la primera demanda; presunción de salario mínimo; embargo hasta el 50 % con solidaridad del empleador; mora de más de un mes: impedimento de salida y reporte. Lo futuro es irrenunciable; lo atrasado se puede renunciar.', trampa='Aprobar en una conciliación la renuncia a la cuota futura a cambio de un pago único, o creer que la pérdida de la patria potestad libera al padre de los alimentos.', fuentes=['CCIV', 'L1098', 'L2220']),
 L('M42l2', 'Violencia intrafamiliar: competencia, trámite y sanciones', '''
**Quién conoce.** La comisaría de familia conoce la violencia en el contexto familiar, **aunque agresor y víctima no convivan** (Ley 2126 de 2021, art. 5). La víctima puede acudir a **cualquier comisaría**; si llega a una de otra jurisdicción, esta **adopta las medidas provisionales y remite** (art. 20). Donde no haya comisario, conoce el **juez civil municipal o promiscuo municipal** (art. 20, par. 1). En comunidades indígenas, el comisario asume con enfoque diferencial, sin perjuicio de la jurisdicción indígena (par. 3).

**Los términos del trámite** (Ley 294 de 1996, mod. Ley 575 de 2000):

| Etapa | Término |
|---|---|
| Petición | A más tardar **30 días** después del acaecimiento de los hechos (art. 9) |
| Medidas provisionales | Dentro de **cuatro horas hábiles**, con indicios leves; **sin recurso** (art. 11) |
| Audiencia | Entre los **5 y 10 días** siguientes a la petición (art. 12) |
| Excusa | **Una sola vez**; nueva audiencia dentro de 5 días; quien no comparece **acepta los cargos** (art. 15) |
| Audiencia de sanciones | Dentro de **10 días** de la solicitud (art. 17) |

**Medidas definitivas** (art. 5, mod. Ley 2197 de 2022): orden de abstenerse; desalojo; prohibición de acercarse; tratamiento reeducativo, **obligatorio** si hubo incapacidad médico-legal de **30 días o más**, deformidad, perturbación o pérdida; decisión **provisional** de custodia, visitas, alimentos y vivienda, que el juez puede ratificar o modificar; la prohibición de **enajenar** bienes sujetos a registro la decreta la **autoridad judicial**. Todos los casos se **remiten a la Fiscalía** (par. 3).

**Sanciones por incumplimiento** (art. 7): primera vez, **multa de 2 a 10 SMLMV**, a consignar en **5 días**; si no se paga, conversión en arresto por **auto con solo reposición**, a razón de **tres días por salario mínimo**; si se repite dentro de **dos años**, **arresto de 30 a 45 días**. El arresto lo ordena el **juez de familia** a solicitud del comisario, dentro de las **48 horas** (art. 17).

**Recurso.** La decisión definitiva del comisario se apela ante el juez de familia en **efecto devolutivo** (art. 18). El Ministerio Público puede pedir la terminación de las medidas cuando se superaron las circunstancias.
''', rec='Petición: 30 días. Provisionales: 4 horas hábiles, sin recurso. Audiencia: 5 a 10 días. Multa 2-10 SMLMV; reincidencia en dos años: arresto 30-45 días ordenado por el juez de familia. Apelación: efecto devolutivo.', trampa='Creer que el comisario ordena el arresto por sí mismo, o que la apelación suspende el desalojo.', fuentes=['L294', 'L2126']),
 L('M42l3', 'Violencias contra la mujer, perspectiva de género y feminicidio', '''
**Qué es violencia contra la mujer** (Ley 1257 de 2008, art. 2): toda acción u omisión que le cause muerte, daño o sufrimiento **físico, sexual, psicológico, económico o patrimonial** por su condición de mujer, en el ámbito público o privado. El art. 3 define cada tipo de daño.

**Derechos de la víctima** (art. 8): atención integral, asesoría jurídica gratuita, información, consentimiento informado y, en el literal k, **decidir voluntariamente si puede ser confrontada con el agresor** en cualquier espacio o procedimiento. Por eso el deber de procurar fórmulas de solución (Ley 294, art. 14) nunca autoriza a forzar un careo o una «conciliación» frente a frente.

**Medidas de atención** (art. 19): habitación y alimentación de la víctima, entre otras, **hasta seis meses, prorrogables hasta seis más** si la situación lo amerita. Si la víctima es mujer, la comisaría aplica también los parámetros de la Ley 1257 (Ley 2126, art. 16).

**Perspectiva de género en la decisión** (Corte Constitucional):
- **T-338 de 2018:** flexibilización probatoria; la violencia psicológica suele ocurrir sin testigos y el relato de la víctima tiene peso; no se puede sancionar a la víctima igual que al agresor como si fuera «violencia mutua»; omitir el contexto es defecto fáctico.
- **T-012 de 2016:** negar alimentos a la cónyuge víctima por una supuesta «violencia recíproca», sin valorar el contexto (incluida la violencia económica), configura defectos fáctico y sustantivo.
- **SU-080 de 2020:** la reparación de la víctima de violencia intrafamiliar es obligatoria; enviarla a un proceso civil separado la revictimiza; el juez de familia puede pronunciarse sobre ella en el divorcio (art. 281 del CGP).

**Feminicidio** (Ley 1761 de 2015): art. 104A del Código Penal, **250 a 500 meses**; agravado (art. 104B), **500 a 600 meses**, entre otros, si la víctima es menor de 18, mayor de 60 o está **embarazada**. Solo procede **un medio del beneficio** del art. 351 de la Ley 906 y **no** caben preacuerdos sobre los hechos imputados y sus consecuencias (art. 5).
''', rec='Ley 1257: la víctima decide si la confrontan. Perspectiva de género: el relato de la víctima pesa, no hay «violencia mutua» automática. Feminicidio: 250-500 meses; agravado 500-600; preacuerdos limitados.', trampa='Equiparar la reacción defensiva de la víctima con la agresión, o tramitar un preacuerdo que cambie la calificación del feminicidio.', fuentes=['L1257', 'T338_18', 'T012_16', 'SU080_20', 'L1761']),
 L('M42l4', 'Unión marital de hecho, sociedad patrimonial y divorcio', '''
**Unión marital de hecho** (Ley 54 de 1990, art. 1, mod. Ley 2447 de 2025): la forman **dos personas mayores de 18 años** que, sin estar casadas entre sí, hacen una comunidad de vida **permanente y singular**. La convivencia con una persona menor de edad **no** constituye unión marital: es una situación que exige el **restablecimiento de derechos** del adolescente.

**Sociedad patrimonial** (art. 2): se presume y puede declararse judicialmente cuando la unión dura **al menos dos años**, en los supuestos de la ley.

**Cómo se declara la unión** (art. 4, mod. Ley 979 de 2005): escritura pública ante notario por mutuo consentimiento, acta de conciliación en centro legalmente constituido o sentencia judicial.

**Prescripción** (art. 8): las acciones para obtener la **disolución y liquidación de la sociedad patrimonial** prescriben en **un año** desde la **separación física y definitiva**, el matrimonio con un tercero o la muerte de uno o ambos compañeros. El año se cuenta por el calendario. La norma habla de la sociedad patrimonial, no de la declaración de existencia de la unión.

**Divorcio** (Código Civil, art. 154): entre las causales están el grave incumplimiento de los deberes (num. 2) y **los ultrajes, el trato cruel y los maltratamientos de obra** (num. 3). El cónyuge inocente puede reclamar alimentos al culpable (art. 411, num. 4), y el juez puede decretar en el divorcio por maltrato las medidas de protección de la Ley 294 (art. 5, par. 1).

**El procurador judicial en familia** interviene en defensa del orden jurídico, de la familia y de los derechos de niños y mujeres víctimas: pide la valoración con perspectiva de género, la reparación de la víctima en el mismo proceso y la aplicación correcta de los términos.
''', rec='Unión marital: dos mayores de 18. Sociedad patrimonial: dos años de unión. Disolución y liquidación: prescriben en un año desde la separación física y definitiva. Divorcio por maltrato: alimentos a cargo del culpable.', trampa='Contar el año de prescripción desde la demanda o la sentencia, o tratar como unión marital la convivencia con una adolescente.', fuentes=['L54', 'CCIV', 'L294']),
]

MAPA = T('Familia y mujer: alimentos, violencia y unión marital',
  T('!Alimentos', 'Desde la primera demanda (CC 421)', 'Presunción de salario mínimo', 'Embargo hasta 50 %, empleador solidario', 'Mora > 1 mes: salida del país y centrales', 'Futuros irrenunciables, atrasados sí'),
  T('!Conciliación', 'Cuota, custodia y visitas (Ley 2220, art. 69)', 'Agente del Ministerio Público como conciliador (art. 12)', 'Nunca renuncia a alimentos futuros'),
  T('!Violencia intrafamiliar', 'Cualquier comisaría; si es de otra jurisdicción, provisionales y remite', 'Petición: 30 días', 'Provisionales: 4 horas hábiles', 'Audiencia: 5 a 10 días', 'Multa 2-10 SMLMV; reincidencia: arresto 30-45 días por juez', 'Apelación en efecto devolutivo'),
  T('!Mujer y género', 'Ley 1257: no confrontación forzada', 'Atención: 6 + 6 meses', 'T-338/18 y T-012/16: no «violencia mutua»', 'SU-080/20: reparación en el proceso', 'Feminicidio: 250-500 / 500-600 meses'),
  T('!Unión marital', 'Dos mayores de 18', 'Sociedad patrimonial: 2 años', 'Prescripción: 1 año desde la separación'))

FICHAS = [
 C('¿Se puede renunciar a la cuota alimentaria futura de un niño en una conciliación?', 'No. El derecho de pedir alimentos es irrenunciable; solo las pensiones atrasadas pueden renunciarse o compensarse.', 'Ley 1098, art. 133; CC, arts. 424 y 426'),
 C('¿Qué ingreso se presume del alimentante sin prueba de su solvencia?', 'Al menos el salario mínimo legal.', 'Ley 1098, art. 129'),
 C('¿Qué pasa si el empleador no descuenta la cuota ordenada?', 'Responde solidariamente por lo no descontado, por incidente en el mismo proceso.', 'Ley 1098, art. 130'),
 C('¿Qué consecuencias tiene la mora de más de un mes en la cuota?', 'Impedimento de salida del país hasta que preste garantía y reporte a centrales de riesgo.', 'Ley 1098, art. 129'),
 C('¿En qué plazo se pide la medida de protección por violencia intrafamiliar?', 'A más tardar dentro de los 30 días siguientes al acaecimiento de los hechos.', 'Ley 294, art. 9'),
 C('¿En qué plazo se dictan las medidas provisionales?', 'Dentro de las cuatro horas hábiles siguientes a la petición; no tienen recurso.', 'Ley 294, art. 11'),
 C('¿Cuándo se celebra la audiencia de violencia intrafamiliar?', 'Entre los 5 y los 10 días siguientes a la petición.', 'Ley 294, art. 12'),
 C('¿Qué sanción tiene el incumplimiento repetido de la medida dentro de dos años?', 'Arresto de 30 a 45 días, que ordena el juez de familia a solicitud del comisario.', 'Ley 294, arts. 7 y 17'),
 C('¿En qué efecto se concede la apelación contra la medida definitiva del comisario?', 'En efecto devolutivo, ante el juez de familia.', 'Ley 294, art. 18'),
 C('¿Cuándo es obligatorio el tratamiento reeducativo del agresor?', 'Cuando hubo incapacidad médico-legal de 30 días o más, deformidad, perturbación funcional o psíquica o pérdida anatómica o funcional.', 'Ley 294, art. 5, lit. d'),
 C('¿Quién decreta la prohibición de enajenar bienes del agresor?', 'La autoridad judicial.', 'Ley 294, art. 5, lit. l'),
 C('¿Puede forzarse a la víctima a una audiencia frente a frente con el agresor?', 'No. Ella decide voluntariamente si puede ser confrontada.', 'Ley 1257, art. 8, lit. k'),
 C('¿Qué pena tiene el feminicidio agravado por el embarazo de la víctima?', 'De 500 a 600 meses de prisión.', 'Código Penal, art. 104B (Ley 1761, art. 3)'),
 C('¿Desde cuándo prescribe la acción de disolución y liquidación de la sociedad patrimonial?', 'En un año desde la separación física y definitiva, el matrimonio con tercero o la muerte.', 'Ley 54 de 1990, art. 8'),
]

QS = [
 MQ('M42q01', 'En Bucaramanga, la procuradora judicial de familia actúa como conciliadora en una solicitud de cuota alimentaria para un niño de 5 años. El padre, ingeniero con salario fijo, propone entregar a la madre un apartamento de su propiedad «a cambio de que ella renuncie para siempre a cobrarle cuota alguna por el niño». La madre, que necesita vivienda, acepta y pide que se firme el acta de inmediato. El abogado del padre insiste en que la conciliación es un acuerdo de voluntades y que nadie puede oponerse a lo que las partes quieren.',
  'Conforme a la Ley 1098 de 2006 y al Código Civil, frente a la fórmula que las partes le presentan, la procuradora que actúa como conciliadora debe',
  ('abstenerse de consignar la renuncia, porque el derecho de pedir alimentos del niño es irrenunciable, y orientar el acuerdo hacia una cuota periódica que puede incluir el inmueble', 'El art. 133 de la Ley 1098 y el art. 424 del CC prohíben renunciar al derecho de pedir alimentos; la entrega del inmueble puede ser parte del acuerdo, pero no a cambio de extinguir la obligación futura.'),
  [('aprobar el acuerdo, porque la conciliación permite a los padres disponer libremente de la cuota y el inmueble garantiza al niño su vivienda por el resto de su vida', 'La autonomía de la voluntad no alcanza el derecho de alimentos, que es de orden público e irrenunciable.'),
   ('aprobar el acuerdo solo si un juez de familia lo homologa, porque la renuncia a alimentos futuros es válida cuando la autoriza la autoridad judicial competente', 'Ninguna autoridad puede validar la renuncia al derecho de pedir alimentos: la prohibición es absoluta.'),
   ('declarar fracasada la conciliación y remitir de inmediato el asunto a la Fiscalía, porque proponer la renuncia a los alimentos del hijo constituye por sí misma el delito de inasistencia alimentaria', 'Proponer una fórmula ilegal no es inasistencia alimentaria; la conciliadora debe corregir el acuerdo, no denunciar.')],
  'Ley 1098 de 2006, art. 133; Código Civil, art. 424; Ley 2220 de 2022, arts. 12 y 69', lib='L1098', d=3, b=4, f='mejor', r='Alimentos futuros: irrenunciables, aun en conciliación.'),

 MQ('M42q02', 'En la misma conciliación de Bucaramanga, el padre debe cuatro meses de la cuota fijada en un acuerdo anterior. Ofrece pagar desde ahora una cuota mayor, con descuento por nómina y reajuste anual con el IPC, si la madre le perdona los cuatro meses atrasados. La madre, asesorada por un consultorio jurídico, acepta porque prefiere asegurar el futuro del niño. El abogado del niño en un proceso anterior sostiene que tampoco eso puede hacerse, porque «todo lo de alimentos es irrenunciable».',
  'De acuerdo con el artículo 133 de la Ley 1098 de 2006, frente a esta nueva fórmula sobre las cuotas vencidas, la conciliadora puede',
  ('dejar en el acta la renuncia a los cuatro meses atrasados, porque las pensiones atrasadas sí pueden renunciarse si el acuerdo protege al niño', 'La ley exceptúa de la prohibición a las pensiones alimenticias atrasadas, que pueden renunciarse o compensarse (art. 133 de la Ley 1098; art. 426 del CC).'),
  [('negarse a consignar la renuncia, porque la irrenunciabilidad cubre por igual las cuotas futuras y las vencidas, que pertenecen siempre al niño y no a su madre', 'La irrenunciabilidad recae sobre el derecho de pedir alimentos; las pensiones atrasadas tienen una excepción expresa.'),
   ('consignar la renuncia solo si el padre presta primero una caución equivalente a las cuotas de los dos años siguientes, como exige la ley para toda conciliación', 'La caución de dos años es para levantar el embargo, no un requisito para renunciar a lo atrasado.'),
   ('consignar la renuncia, porque al haber mora de más de cuatro meses la deuda prescribió y el padre ya no está obligado a pagar esas cuotas', 'No hay prescripción en cuatro meses; la validez de la renuncia viene de la excepción legal, no de una extinción de la deuda.')],
  'Ley 1098 de 2006, art. 133; Código Civil, art. 426', lib='L1098', d=3, b=4, f='contrastado', r='Atrasadas: sí se pueden renunciar o compensar.'),

 MQ('M42q03', 'En Neiva, una mujer pidió medida de protección por los insultos, amenazas y empujones de su esposo. El comisario de familia fijó «audiencia de conciliación y descargos» y ordenó que ambos se sentaran juntos frente a él, porque la Ley 294 de 1996 le exige procurar fórmulas de solución que preserven la unidad familiar. La mujer manifestó por escrito que no quiere estar en la misma sala que su esposo y que le tiene miedo. El esposo exige que ella asista o que se archive el trámite.',
  'Atendiendo a la Ley 1257 de 2008, el procurador judicial que interviene en el trámite de la medida de protección debe pedir que',
  ('se respete la decisión de la víctima de no ser confrontada con el agresor y la audiencia se haga sin careo, porque es un derecho suyo', 'El art. 8, lit. k, de la Ley 1257 reconoce a la víctima el derecho a decidir voluntariamente si es confrontada; el art. 14 de la Ley 294 no la obliga a sentarse con el agresor.'),
  [('se archive el trámite, porque la negativa de la víctima a la audiencia conjunta impide procurar la solución del conflicto que es requisito previo de la medida', 'Su negativa es el ejercicio de un derecho; no impide la audiencia ni la decisión de fondo.'),
   ('se mantenga la audiencia conjunta, porque el deber legal de procurar fórmulas de solución que preserven la unidad familiar prevalece sobre la voluntad de la víctima', 'El deber de procurar soluciones no autoriza a imponer la confrontación que la víctima rechaza.'),
   ('se aplace la audiencia hasta que la víctima acepte la confrontación, porque sin careo el agresor no puede ejercer su derecho de defensa frente a los cargos', 'El agresor se defiende en la audiencia sin necesidad de un careo con la víctima.')],
  'Ley 1257 de 2008, art. 8, lit. k; Ley 294 de 1996, art. 14', lib='L1257', d=3, b=4, f='mejor', r='La víctima decide si la confrontan con el agresor.'),

 MQ('M42q04', 'En Sincelejo, el lunes 6 de septiembre de 2027 a las 9:00 a. m., una mujer presentó en la comisaría de familia petición de medida de protección contra su compañero, con un dictamen de lesiones y mensajes de amenaza. El comisario recibió la petición, no dictó medida alguna y citó a audiencia para el viernes 15 de octubre de 2027, «por la congestión del despacho». El 8 de septiembre la mujer acudió a la Procuraduría porque el compañero sigue viviendo en la casa.',
  'De acuerdo con los artículos 11 y 12 de la Ley 294 de 1996 y con el cómputo en días hábiles, el procurador judicial debe exigir que',
  ('se dicten ya las medidas provisionales, que debían adoptarse en las cuatro horas hábiles siguientes, y la audiencia se celebre entre el 13 y el 20 de septiembre', 'Con indicios leves, las medidas provisionales van dentro de cuatro horas hábiles; la audiencia, entre 5 y 10 días hábiles desde la petición (13 a 20 de septiembre de 2027).'),
  [('se dicten las medidas provisionales dentro de los diez días siguientes a la petición, y que la audiencia del 15 de octubre se mantenga por estar dentro del plazo máximo legal', 'Las provisionales son en cuatro horas hábiles y la audiencia no puede pasar del décimo día hábil.'),
   ('se mantenga la fecha del 15 de octubre, porque la congestión justificada permite al comisario fijar la audiencia dentro del mes siguiente, sin medidas previas', 'La congestión no amplía los términos legales, que buscan proteger a la víctima de inmediato.'),
   ('se celebre la audiencia el 13 de septiembre como fecha única e improrrogable, y que solo después de ella se dicten las medidas, porque antes faltaría oír al agresor', 'Las medidas provisionales se dictan sin oír al agresor, con indicios leves; la audiencia tiene una ventana de 5 a 10 días.')],
  'Ley 294 de 1996, arts. 11 y 12 (mod. Ley 575 de 2000); Ley 4 de 1913, art. 62', lib='L294', d=3, b=5, f='calculo', r='Provisionales: 4 horas hábiles. Audiencia: entre el 5.º y el 10.º día.'),

 MQ('M42q05', 'En Pasto, una mujer acudió a la comisaría de familia el lunes 4 de octubre de 2027. Relató que su expareja, con quien no convive desde hace un año, la acosa: la amenazó en febrero, la persiguió en mayo y el 20 de septiembre de 2027 la esperó a la salida del trabajo y la insultó delante de sus compañeros. La comisaria rechazó la petición «porque los hechos empezaron hace más de siete meses y porque ya no conviven, de modo que no hay contexto familiar».',
  'Según la Ley 294 de 1996 y la Ley 2126 de 2021, el procurador judicial debe sostener que la petición',
  ('es procedente, porque se presentó dentro de los treinta días siguientes al último hecho y la comisaría conoce aunque ya no convivan', 'El plazo del art. 9 corre desde el acaecimiento de los hechos, y el último ocurrió el 20 de septiembre; el art. 5 de la Ley 2126 extiende la competencia aunque no haya convivencia.'),
  [('es extemporánea, porque los treinta días se cuentan desde el primer hecho de violencia denunciado y en este caso ese término venció en marzo de 2027', 'Cada nuevo hecho de violencia abre el término; aquí el último ocurrió dentro de los treinta días.'),
   ('es procedente solo respecto del hecho del 20 de septiembre, porque los hechos anteriores no pueden valorarse para decidir sobre la medida de protección', 'Los hechos anteriores sirven de contexto para valorar el riesgo y la gravedad, aunque no se cuenten para el término.'),
   ('debe enviarse a la inspección de policía, porque sin convivencia la violencia de una expareja es un asunto de convivencia ciudadana y no de violencia familiar', 'La Ley 2126 asigna a la comisaría la violencia en el contexto familiar aunque no haya convivencia.')],
  'Ley 294 de 1996, art. 9 (mod. Ley 575 de 2000); Ley 2126 de 2021, art. 5', lib='L294', d=3, b=4, f='cuando', r='Treinta días desde el último hecho; la expareja sin convivencia también es contexto familiar.'),

 MQ('M42q06', 'En Manizales, el comisario de familia impuso el 15 de marzo de 2027 una multa de 3 SMLMV a un hombre que incumplió la orden de no acercarse a su excompañera, multa que él pagó. El miércoles 12 de enero de 2028 la mujer denunció que el hombre volvió a buscarla en su casa y a amenazarla. El comisario celebró la audiencia de sanciones, oyó los descargos y encontró probado el nuevo incumplimiento. El hombre pide que se le imponga «otra multa, porque la ley fija multas para el incumplimiento».',
  'De acuerdo con los artículos 7 y 17 de la Ley 294 de 1996, una vez probado el nuevo incumplimiento, lo que sigue es que el comisario',
  ('pida al juez de familia que ordene el arresto de 30 a 45 días, porque el incumplimiento se repitió dentro de los dos años, y el juez decida en 48 horas', 'La reincidencia dentro de dos años se sanciona con arresto de 30 a 45 días; el comisario lo solicita y el juez de familia lo ordena en 48 horas.'),
  [('imponga una nueva multa entre 2 y 10 SMLMV, porque el arresto solo procede cuando el agresor no consigna la multa dentro de los cinco días siguientes', 'La multa es para la primera vez; la repetición dentro de dos años lleva a arresto.'),
   ('ordene directamente el arresto de 30 a 45 días y lo comunique a la Policía, porque el funcionario que expidió la medida conserva competencia para su cumplimiento', 'Conservar competencia no lo faculta para privar de la libertad: el arresto lo ordena el juez.'),
   ('remita el expediente a la Fiscalía para que impute el delito de fraude a resolución judicial, porque el segundo incumplimiento ya no se sanciona en la comisaría', 'La remisión a la Fiscalía no sustituye la sanción del art. 7, que se tramita ante el comisario y el juez.')],
  'Ley 294 de 1996, arts. 7 y 17 (mod. Ley 575 de 2000); Ley 2126 de 2021, art. 16, par. 3', lib='L294', d=3, b=5, f='quesigue', r='Reincidencia en dos años: arresto de 30 a 45 días, que ordena el juez de familia.'),

 MQ('M42q07', 'En Pereira, la comisaria de familia impuso a un hombre una multa de 4 SMLMV por incumplir por primera vez la medida de protección a favor de su esposa, y le advirtió que debía consignarla dentro de los cinco días siguientes. Vencido el plazo sin pago, la comisaria convirtió la multa en arresto por auto, con un cálculo de «un día por cada salario mínimo», es decir, cuatro días. El hombre apeló el auto y pidió que se suspendiera mientras el juez decide.',
  'Conforme al artículo 7 de la Ley 294 de 1996, al intervenir frente al auto de conversión y al recurso presentado, el procurador judicial debe advertir que',
  ('la conversión debía ser de doce días de arresto, a razón de tres días por salario mínimo, y que contra ese auto solo procede reposición, no la apelación', 'El art. 7 fija tres días de arresto por cada SMLMV de multa y dice que el auto de conversión solo tiene reposición.'),
  [('la conversión de cuatro días es correcta, y que la apelación procede en efecto suspensivo porque se trata de una decisión que priva de la libertad', 'La tasa legal es de tres días por salario y el auto solo tiene reposición.'),
   ('la conversión debía ser de treinta días como mínimo, porque toda conversión de multa en arresto sigue la escala de 30 a 45 días prevista para la reincidencia', 'La escala de 30 a 45 días es para la repetición dentro de dos años, no para la conversión de la multa.'),
   ('la conversión es improcedente, porque la multa no pagada solo puede cobrarse por jurisdicción coactiva y nunca se convierte en arresto en este trámite', 'La ley dice expresamente que la multa es convertible en arresto.')],
  'Ley 294 de 1996, art. 7 (mod. Ley 575 de 2000, art. 4)', lib='L294', d=3, b=4, f='calculo', r='Multa no pagada: tres días de arresto por cada salario mínimo; solo reposición.'),

 MQ('M42q08', 'En Ibagué, el comisario de familia dictó medida definitiva de protección que ordenó el desalojo del esposo de la casa que comparte con su esposa y sus dos hijas, por las agresiones físicas probadas. El esposo apeló en la audiencia y, al día siguiente, se negó a salir de la casa: dice que mientras el juez de familia no resuelva el recurso la orden no puede cumplirse. La Policía consulta al procurador judicial si debe ejecutar la orden.',
  'Conforme al artículo 18 de la Ley 294 de 1996, ante la consulta de la Policía sobre la ejecución del desalojo, el procurador judicial debe responder que',
  ('la orden debe ejecutarse, porque la apelación contra la medida definitiva se concede en efecto devolutivo ante el juez de familia y no suspende su cumplimiento', 'La apelación procede ante el juez de familia en efecto devolutivo: la decisión se cumple mientras se resuelve el recurso.'),
  [('la orden queda suspendida, porque toda apelación contra decisiones que afectan el derecho de propiedad y la vivienda se concede en el efecto suspensivo', 'La ley fijó el efecto devolutivo para esta apelación, sin excepción por el tipo de medida.'),
   ('la orden solo puede ejecutarse si el comisario rechaza la apelación, porque contra la medida definitiva de protección únicamente procede el recurso de reposición', 'La medida definitiva sí es apelable; lo que no tiene recurso es la medida provisional.'),
   ('la Policía debe esperar el fallo del juez civil municipal, que es la autoridad que resuelve la apelación contra las decisiones definitivas de los comisarios', 'La apelación se surte ante el juez de familia o promiscuo de familia.')],
  'Ley 294 de 1996, arts. 5, lit. a, y 18 (mod. Ley 575 de 2000, art. 12)', lib='L294', d=3, b=4, f='quepasa', r='Apelación de la medida definitiva: juez de familia, efecto devolutivo.'),

 MQ('M42q09', 'En Armenia, un hombre citado a audiencia por violencia contra su madre de 70 años presentó antes de la diligencia una incapacidad médica, que el comisario aceptó como justa causa; la nueva audiencia se fijó para cuatro días después. El día de la nueva audiencia, el hombre envió otro escrito en el que pide un segundo aplazamiento porque su abogado tiene otra diligencia. La madre asistió acompañada de su hija.',
  'De acuerdo con el artículo 15 de la Ley 294 de 1996, frente al segundo escrito que pide aplazar otra vez la audiencia, el comisario debe',
  ('negar el aplazamiento, porque la excusa solo se admite una vez, y si el hombre no comparece se entiende que acepta los cargos', 'El art. 15 permite excusarse una sola vez; la inasistencia sin excusa válida equivale a aceptar los cargos.'),
  [('conceder el aplazamiento, porque la defensa técnica es obligatoria y sin abogado la audiencia de violencia intrafamiliar sería nula', 'El trámite no exige abogado y la ley limita las excusas a una sola vez.'),
   ('conceder el aplazamiento por cinco días más, porque la ley permite dos excusas siempre que la segunda la presente el apoderado del citado', 'La ley no permite una segunda excusa, la presente quien la presente.'),
   ('suspender el trámite y remitirlo a la Fiscalía, porque al ser la víctima una persona mayor la competencia pasa al juez penal de inmediato', 'La edad de la víctima no traslada el trámite de protección a la justicia penal.')],
  'Ley 294 de 1996, art. 15 (mod. Ley 575 de 2000, art. 9)', lib='L294', d=2, b=3, f='quesigue', r='Una sola excusa; quien no comparece acepta los cargos.'),

 MQ('M42q10', 'En Bogotá, una comisaría de familia de la localidad de Kennedy tramitó la petición de una mujer contra su compañero por gritos, insultos y control de su dinero durante años. En la audiencia, el compañero mostró un video en el que ella le lanza un vaso después de que él la acorraló contra la pared. El comisario concluyó que hubo «violencia mutua» e impuso a ambos la misma medida y una multa de dos salarios mínimos a cada uno. La mujer apeló.',
  'Atendiendo a la sentencia T-338 de 2018, el procurador judicial que interviene en la apelación debe pedir que',
  ('se revoque la sanción a la mujer, porque se ignoró el contexto de violencia previo y su reacción defensiva no puede equipararse a la agresión del compañero', 'La T-338 de 2018 exige perspectiva de género y considera desproporcionado sancionar a la víctima igual que al agresor sin valorar el contexto.'),
  [('se confirme la decisión, porque la violencia en la familia se sanciona sin distinción de género y el video prueba que ambos se agredieron en el mismo episodio', 'Aislar el episodio del contexto de violencia es el error que la Corte calificó como defecto fáctico.'),
   ('se anule todo el trámite, porque cuando ambos miembros de la pareja se agreden la competencia pasa al juez de familia y la comisaría pierde la competencia', 'No existe esa regla de competencia; el problema es de valoración probatoria y de proporcionalidad.'),
   ('se confirme la medida para ambos pero se reduzca la multa de la mujer a la mitad, porque su conducta fue posterior a la del compañero en el mismo episodio', 'La solución no es atenuar, sino valorar el contexto y no sancionar como agresora a la víctima.')],
  'Corte Constitucional, T-338 de 2018; Ley 1257 de 2008, art. 2; CP, art. 42', lib='T338_18', d=3, b=5, f='mejor', r='No hay «violencia mutua» automática: se mira el contexto con perspectiva de género.'),

 MQ('M42q11', 'En Villavicencio, una mujer denunció ante la comisaría de familia que su esposo la humilla a diario, revisa su celular, le prohíbe visitar a su familia y la amenaza con quitarle a los hijos. Aportó su declaración detallada y un informe de la psicóloga de la comisaría que describe ansiedad compatible con violencia psicológica. El comisario negó la medida porque «no hay testigos de los hechos ni lesiones, y la sola palabra de la denunciante no basta».',
  'De acuerdo con la sentencia T-338 de 2018 y la Ley 1257 de 2008, el procurador judicial debe sostener que',
  ('la violencia psicológica suele darse sin testigos, de modo que el relato de la víctima y el informe psicológico pueden sustentar la medida', 'La Corte pide flexibilizar la carga probatoria en violencia intrafamiliar y dar peso al relato de la víctima, sobre todo en la violencia psicológica.'),
  [('la medida exige prueba de lesiones, porque sin un dictamen de medicina legal no se configura ninguna forma de violencia en el contexto familiar', 'La ley reconoce el daño psicológico como violencia (Ley 1257, arts. 2 y 3), sin exigir lesiones físicas.'),
   ('la decisión es correcta, porque el principio de presunción de inocencia impide dar valor a la declaración de la denunciante cuando el esposo la niega', 'La medida de protección no es una condena penal; la presunción de inocencia no anula el valor del relato de la víctima.'),
   ('el informe de la psicóloga de la comisaría es inválido, porque solo los peritos de medicina legal pueden dictaminar violencia psicológica en este trámite', 'El informe del equipo de la comisaría es una prueba válida que se valora con las demás.')],
  'Corte Constitucional, T-338 de 2018; Ley 1257 de 2008, arts. 2 y 3', lib='T338_18', d=3, b=4, f='contrastado', r='Violencia psicológica: el relato de la víctima pesa; no se exigen testigos ni lesiones.'),

 MQ('M42q12', 'Una mujer que vive en Rionegro fue golpeada por su esposo y huyó esa noche con sus hijos a la casa de su hermana en Medellín. Al día siguiente pidió medida de protección en una comisaría de familia de Medellín. El funcionario de turno le dijo que «la competencia es del lugar de los hechos» y le entregó un oficio para que se presentara en la comisaría de Rionegro, sin dictar medida alguna. La mujer acudió a la Procuraduría ese mismo día.',
  'Conforme al artículo 20 de la Ley 2126 de 2021, el procurador judicial debe exigir que la comisaría de Medellín',
  ('adopte ya las medidas provisionales y luego remita el asunto a la comisaría competente, porque la víctima puede pedirlas ante cualquier comisaría', 'La Ley 2126 permite acudir a cualquier comisaría; si es de otra jurisdicción, esta adopta las medidas provisionales y remite el asunto.'),
  [('asuma el trámite completo hasta la medida definitiva, porque la víctima elige libremente la comisaría y la escogida conserva la competencia hasta el final', 'La comisaría de otra jurisdicción adopta las provisionales y remite; no conserva todo el trámite.'),
   ('remita el expediente sin medidas a Rionegro dentro del tercer día hábil, porque solo la comisaría del lugar de los hechos puede dictar medidas provisionales', 'La ley obliga a la comisaría de otra jurisdicción a adoptar las medidas provisionales antes de remitir.'),
   ('envíe el caso al juez civil municipal de Medellín, porque cuando la víctima cambia de municipio la competencia pasa a la autoridad judicial del nuevo domicilio', 'El juez civil o promiscuo municipal solo conoce donde no hay comisario.')],
  'Ley 2126 de 2021, art. 20', lib='L2126', d=3, b=4, f='quien', r='Cualquier comisaría protege: si es de otra jurisdicción, medidas provisionales y remisión.'),

 MQ('M42q13', 'En un municipio de Arauca que aún no ha creado su comisaría de familia, una mujer quiere pedir medida de protección contra su compañero, que la amenazó con un machete. El inspector de policía le dice que él no es competente, el personero le sugiere ir a la comisaría de la capital, a varias horas por carretera, y en el municipio solo funciona un juzgado promiscuo municipal. La mujer llama a la Procuraduría Provincial.',
  'Según el parágrafo 1 del artículo 20 de la Ley 2126 de 2021, para obtener la medida de protección en su propio municipio, la petición debe presentarse ante',
  ('el juez promiscuo municipal del municipio, porque donde no hay comisario de familia es competente el juez civil municipal o promiscuo municipal', 'El par. 1 del art. 20 asigna la competencia al juez civil municipal o promiscuo municipal donde no haya comisario de familia.'),
  [('la comisaría de familia de la capital del departamento, porque la víctima debe acudir siempre a la comisaría más cercana aunque esté en otro municipio', 'La ley da competencia al juez del municipio donde no hay comisario, sin obligar a la víctima a desplazarse.'),
   ('el inspector de policía del municipio, porque en defecto del comisario la ley asigna siempre la medida de protección a la autoridad de policía local', 'La ley asigna esta competencia subsidiaria al juez civil o promiscuo municipal.'),
   ('el personero municipal, porque como agente del Ministerio Público asume las funciones del comisario cuando el municipio no ha creado la comisaría', 'El personero no dicta medidas de protección; la competencia subsidiaria es del juez municipal.')],
  'Ley 2126 de 2021, art. 20, par. 1', lib='L2126', d=2, b=3, f='quien', r='Sin comisario: juez civil o promiscuo municipal.'),

 MQ('M42q14', 'En Buga, el comisario de familia dictó medida definitiva de protección a favor de una mujer y sus dos hijos y, como parte de ella, asignó provisionalmente la custodia de los niños a la madre y fijó visitas supervisadas para el padre. El padre apeló porque «la custodia es competencia exclusiva del juez de familia y el comisario no puede decidirla en un trámite de violencia». En el juzgado de familia cursa ya una demanda de custodia presentada por él.',
  'De acuerdo con el literal h del artículo 5 de la Ley 294 de 1996, el procurador judicial debe sostener que',
  ('el comisario sí podía decidir provisionalmente la custodia y las visitas, sin perjuicio del juez de familia, que podrá ratificar o modificar lo decidido', 'El literal h permite decidir provisionalmente visitas, guarda y custodia, sin perjuicio de la competencia civil, que puede ratificarlas o modificarlas.'),
  [('el comisario perdió la competencia para decidir sobre la custodia desde que el padre presentó la demanda, por lo cual esa parte de la medida es nula', 'La demanda en curso no impide la decisión provisional; el juez conserva su competencia para lo definitivo.'),
   ('la decisión sobre custodia es definitiva y hace tránsito a cosa juzgada, de modo que el juez de familia debe rechazar la demanda presentada por el padre', 'La decisión del comisario es provisional; el juez puede ratificarla o modificarla.'),
   ('el comisario solo puede decidir la custodia si los padres la concilian antes, porque en la medida de protección no puede imponerse ninguna decisión sobre los hijos', 'La ley permite al comisario decidirla provisionalmente como medida de protección, sin conciliación previa.')],
  'Ley 294 de 1996, art. 5, lit. h (mod. Ley 2197 de 2022, art. 60)', lib='L294', d=3, b=4, f='mejor', r='Custodia y visitas en la medida de protección: provisionales, el juez las ratifica o modifica.'),
]

QS += [
 MQ('M42q15', 'En Cali, una mujer quedó con incapacidad médico-legal definitiva de 35 días y perturbación funcional de la mano derecha tras la golpiza que le propinó su esposo. La comisaria de familia dictó medida definitiva: orden de abstenerse, prohibición de acercarse y protección policial. Sobre el tratamiento reeducativo del agresor dijo que «es una medida potestativa y el esposo manifestó que no tiene tiempo por su trabajo», de modo que no lo ordenó.',
  'De acuerdo con el literal d del artículo 5 de la Ley 294 de 1996, en la apelación el procurador judicial debe pedir que se adicione la decisión para',
  ('ordenar el tratamiento reeducativo y terapéutico a costa del agresor, porque es obligatorio si hubo incapacidad de 30 días o más o perturbación funcional', 'El literal d hace obligatorio el tratamiento cuando hay incapacidad médico-legal igual o superior a 30 días, deformidad, perturbación funcional o psíquica o pérdida.'),
  [('ordenar el tratamiento solo si el agresor lo acepta, porque una terapia impuesta contra su voluntad carece de eficacia y vulnera su libre desarrollo de la personalidad', 'La ley lo hace obligatorio en estos casos, sin depender de la aceptación del agresor.'),
   ('ordenar el tratamiento a cargo del Estado, porque la víctima no puede asumir sus costos y el agresor tampoco puede ser obligado a pagar una terapia que no eligió', 'El tratamiento es a costa del agresor, según el literal d.'),
   ('compulsar copias a la Fiscalía para que el juez penal ordene el tratamiento, porque una incapacidad superior a 30 días convierte el asunto en penal y excluye la medida', 'La remisión a la Fiscalía es obligatoria, pero no excluye la medida de protección, que la comisaría debe completar.')],
  'Ley 294 de 1996, art. 5, lit. d (mod. Ley 2197 de 2022, art. 60)', lib='L294', d=3, b=4, f='mejor', r='Incapacidad de 30 días o más: tratamiento reeducativo obligatorio y a costa del agresor.'),

 MQ('M42q16', 'En Cúcuta, una mujer casada, víctima de violencia física y económica, informó a la comisaría que su esposo está buscando comprador para la casa familiar, adquirida durante el matrimonio y registrada a nombre de él, «para dejarla en la calle». La comisaria, en la medida de protección, ordenó al esposo abstenerse de vender o hipotecar la casa y ofició a la oficina de registro. El esposo alega que la comisaria no podía hacerlo.',
  'Conforme al literal l del artículo 5 de la Ley 294 de 1996, el procurador judicial debe advertir que la prohibición de enajenar o gravar bienes sujetos a registro',
  ('la decreta la autoridad judicial, de modo que la comisaria debe buscar que la víctima la pida al juez, y entre tanto puede decidir el uso de la vivienda', 'El literal l dice que esa medida será decretada por autoridad judicial; la comisaría sí puede decidir provisionalmente el uso y disfrute de la vivienda (lit. k).'),
  [('la puede decretar la comisaria como medida provisional, porque la ley le permite cualquier medida necesaria para cumplir los objetivos de protección de la víctima', 'La cláusula general del literal n no desplaza la regla especial del literal l, que reserva la medida a la autoridad judicial.'),
   ('solo procede si la pareja ya liquidó la sociedad conyugal, porque antes de la liquidación los bienes no tienen dueño cierto y no pueden afectarse con medidas', 'Es al revés: la medida procede cuando hay sociedad conyugal o patrimonial vigente.'),
   ('la decreta el notario del lugar del inmueble, porque es la autoridad encargada de autorizar las escrituras de venta o hipoteca de los bienes sujetos a registro', 'La ley asigna la medida a la autoridad judicial; el notario no dicta medidas de protección.')],
  'Ley 294 de 1996, art. 5, lits. k, l y n (mod. Ley 2197 de 2022, art. 60)', lib='L294', d=3, b=4, f='quien', r='Prohibir enajenar bienes del agresor: solo la autoridad judicial.'),

 MQ('M42q17', 'En Pitalito, una mujer víctima de violencia de pareja y sus dos hijas fueron ubicadas como medida de atención en un lugar de alojamiento con alimentación, por seis meses, que terminan esta semana. El agresor sigue libre, la ha buscado dos veces en el barrio y la evaluación de riesgo sigue siendo alta. La entidad responsable informó que «la ley solo permite seis meses» y que el alojamiento terminará el viernes.',
  'De acuerdo con el artículo 19 de la Ley 1257 de 2008, ante el anuncio de la entidad sobre el fin del alojamiento, el procurador judicial debe pedir que',
  ('se prorrogue la medida de atención hasta por seis meses más, porque la ley lo permite si la situación de la víctima lo amerita, como ocurre aquí', 'El art. 19 permite otorgar las medidas de atención hasta por seis meses, prorrogables hasta por seis meses más si la situación lo amerita.'),
  [('se mantenga la medida de atención por tiempo indefinido, porque mientras el agresor siga libre la víctima tiene derecho a permanecer en el alojamiento sin límite', 'La ley fija un máximo de seis meses prorrogables por otros seis.'),
   ('se termine la medida y se sustituya por un subsidio de arriendo, porque la ley prohíbe prorrogar el alojamiento y solo permite un auxilio económico posterior', 'La ley sí permite la prórroga hasta por seis meses más cuando la situación lo amerita.'),
   ('se prorrogue la medida por un mes, porque toda medida de atención admite una única prórroga corta mientras la víctima consigue un lugar seguro donde vivir', 'La prórroga legal es de hasta seis meses, no de un mes.')],
  'Ley 1257 de 2008, art. 19, par. 1; Ley 2126 de 2021, art. 16', lib='L1257', d=3, b=4, f='cuando', r='Medidas de atención: 6 meses, prorrogables hasta 6 más.'),

 MQ('M42q18', 'En Soledad, la comisaria de familia dictó medida definitiva de protección a favor de una mujer golpeada por su compañero, con dictamen de lesiones. La víctima le pidió no informar nada a la Fiscalía porque «no quiere que él vaya a la cárcel y solo quiere que la deje en paz». La comisaria archivó el expediente sin remitirlo. Un mes después, en una visita de vigilancia, el procurador judicial revisó el caso.',
  'Según el parágrafo 3 del artículo 5 de la Ley 294 de 1996, el procurador judicial debe advertir a la comisaria que',
  ('debía remitir el caso a la Fiscalía, porque la autoridad debe enviarle todos los casos de violencia intrafamiliar, sin importar la voluntad de la víctima', 'El par. 3 ordena remitir a la Fiscalía todos los casos de violencia intrafamiliar para investigar el delito y los conexos.'),
  [('actuó bien, porque la violencia intrafamiliar es querellable y solo la víctima puede decidir si el caso se pone en conocimiento de la Fiscalía General', 'La remisión es un deber de la autoridad para todos los casos, que no depende de la decisión de la víctima.'),
   ('debía remitir el caso solo si la víctima firmaba la denuncia, porque sin la denuncia de la víctima la Fiscalía no puede iniciar ninguna investigación penal por estos hechos', 'La ley ordena la remisión de todos los casos, con o sin denuncia de la víctima.'),
   ('debía remitirlo a la Policía, no a la Fiscalía, porque es la autoridad encargada de ejecutar las medidas de protección y de vigilar al agresor en el barrio', 'La Policía ejecuta medidas, pero la remisión para investigación es a la Fiscalía.')],
  'Ley 294 de 1996, art. 5, par. 3 (mod. Ley 2197 de 2022, art. 60)', lib='L294', d=3, b=4, f='quepasa', r='Todos los casos de violencia intrafamiliar van a la Fiscalía.'),

 MQ('M42q19', 'En Cartagena, un hombre está acusado de feminicidio por matar a su excompañera después de meses de amenazas y seguimientos. En la audiencia preparatoria, la fiscal anuncia un preacuerdo: el acusado acepta responsabilidad por «homicidio simple» y, a cambio, se suprime la calificación de feminicidio y se le reconoce además una rebaja de la tercera parte. La familia de la víctima se opone. El juez pide concepto al procurador judicial.',
  'De acuerdo con el artículo 5 de la Ley 1761 de 2015, el procurador judicial debe conceptuar que el preacuerdo',
  ('no puede aprobarse, porque en el feminicidio no caben preacuerdos sobre los hechos imputados y sus consecuencias, y la rebaja se limita a un medio del beneficio legal', 'El art. 5 prohíbe preacuerdos sobre los hechos imputados y sus consecuencias y limita el beneficio a un medio del previsto en el art. 351 de la Ley 906.'),
  [('puede aprobarse, porque la Ley 1761 solo prohíbe los preacuerdos cuando la víctima es menor de edad o está embarazada, y aquí no concurre ninguna de esas condiciones', 'La prohibición del art. 5 rige para todo feminicidio, no solo para los agravados.'),
   ('puede aprobarse si la familia de la víctima es reparada, porque la oposición de las víctimas desaparece cuando reciben una indemnización integral del acusado', 'La reparación no levanta la prohibición legal de pactar sobre los hechos imputados.'),
   ('debe aprobarse, porque en la etapa del juicio todo acusado tiene derecho a una rebaja de la tercera parte, y la Ley 1761 solo impide el principio de oportunidad', 'La ley limita expresamente los preacuerdos en el feminicidio; no hay un derecho a la rebaja pactada.')],
  'Ley 1761 de 2015, arts. 2 y 5; Ley 906 de 2004, art. 351', lib='L1761', d=3, b=5, f='mejor', r='Feminicidio: no se pacta sobre los hechos; solo un medio del beneficio.'),

 MQ('M42q20', 'En Valledupar, un hombre fue condenado por feminicidio tras matar a su compañera, que tenía cinco meses de embarazo, hecho que él conocía y que quedó probado en el juicio. Al dosificar la pena, el juez partió del rango del artículo 104A del Código Penal, de 250 a 500 meses, y se ubicó en el cuarto mínimo, porque «el embarazo ya fue tenido en cuenta como prueba del contexto de violencia».',
  'Según el artículo 104B del Código Penal, adicionado por la Ley 1761 de 2015, el procurador judicial debe pedir en la apelación que la pena se dosifique',
  ('dentro del rango de 500 a 600 meses de prisión, porque el embarazo de la víctima es una agravante del feminicidio que cambia los extremos de la pena', 'El art. 104B, lit. b, agrava el feminicidio cuando la víctima está embarazada y fija la pena entre 500 y 600 meses.'),
  [('dentro del mismo rango de 250 a 500 meses, pero en el cuarto máximo, porque el embarazo es solo un criterio de mayor punibilidad dentro del tipo básico', 'El embarazo no es un criterio genérico: es una agravante específica que cambia el rango de pena.'),
   ('con un aumento de la tercera parte sobre la pena ya impuesta, porque las agravantes específicas del feminicidio se aplican como un incremento porcentual', 'La ley no fija un incremento porcentual: establece un nuevo rango de 500 a 600 meses.'),
   ('en el rango de 400 a 600 meses de prisión, porque el feminicidio agravado comparte los extremos punitivos del homicidio agravado previstos en el artículo 104 del Código Penal', 'El rango del feminicidio agravado es de 500 a 600 meses, propio del art. 104B.')],
  'Código Penal, arts. 104A y 104B (Ley 1761 de 2015, arts. 2 y 3)', lib='L1761', d=3, b=4, f='contrastado', r='Feminicidio con víctima embarazada: 500 a 600 meses.'),

 MQ('M42q21', 'En Montería, una madre demandó alimentos para su hija de 3 años. El padre, mototaxista, afirma que no tiene ingresos fijos y no aportó prueba alguna de lo que gana; la madre tampoco pudo probarlo. La jueza de familia, en el auto que corrió traslado de la demanda, se abstuvo de fijar cuota provisional «hasta tener certeza sobre la capacidad económica del demandado», pese a que el registro civil prueba la paternidad.',
  'De acuerdo con el artículo 129 de la Ley 1098 de 2006, el procurador judicial de familia debe pedir que',
  ('se fije ya la cuota provisional, porque hay prueba del vínculo y, sin prueba de la solvencia, se presume que el padre devenga al menos el salario mínimo', 'El art. 129 ordena fijar la cuota provisional en el auto que corre traslado si hay prueba del vínculo y presume, sin prueba de solvencia, un ingreso de al menos el salario mínimo.'),
  [('se mantenga la abstención, porque fijar una cuota sin prueba de los ingresos del padre vulnera su mínimo vital y su derecho de defensa dentro del proceso', 'La ley resolvió el problema con la presunción de salario mínimo; la defensa se ejerce en el proceso.'),
   ('se ordene un peritaje contable antes de fijar cualquier cuota, porque la presunción legal de ingresos solo se aplica a los trabajadores vinculados con contrato de trabajo', 'La presunción opera para todo alimentante sin prueba de solvencia, con o sin contrato.'),
   ('se fije una cuota provisional equivalente al 50 % del salario mínimo, porque ese es el tope de embargo que la ley permite sobre los ingresos del alimentante', 'El 50 % es un tope de embargo del salario del asalariado, no el monto de la cuota.')],
  'Ley 1098 de 2006, arts. 24 y 129; Código Civil, art. 421', lib='L1098', d=3, b=4, f='mejor', r='Sin prueba de ingresos: se presume al menos el salario mínimo.'),

 MQ('M42q22', 'En Barrancabermeja, el juez de familia ordenó a una empresa petrolera descontar del salario de un trabajador el 30 % para la cuota de sus dos hijos y consignarlo a órdenes del juzgado. Durante cinco meses la empresa no hizo el descuento «por un error del área de nómina», y el trabajador tampoco pagó. Ahora el trabajador fue despedido y no tiene bienes. La madre pregunta a la Procuraduría quién responde por esos cinco meses.',
  'Conforme al artículo 130 de la Ley 1098 de 2006, el procurador judicial debe orientar a la madre en el sentido de que',
  ('la empresa responde solidariamente por las cantidades que dejó de descontar, lo cual se decide por incidente dentro del mismo proceso de alimentos', 'El art. 130 hace al empleador o pagador responsable solidario de lo no descontado y prevé un incidente en el mismo proceso.'),
  [('solo el padre responde, porque la obligación alimentaria es personal e intransmisible y no puede trasladarse a un tercero ajeno a la relación de familia', 'La ley hace responsable solidario al empleador que incumple la orden de descuento.'),
   ('la empresa responde, pero la madre debe iniciar un proceso ordinario laboral contra ella, porque el juez de familia no tiene competencia sobre el empleador', 'La responsabilidad se declara por incidente en el mismo proceso de alimentos.'),
   ('la empresa responde solo por una multa a favor del Estado, porque el incumplimiento de órdenes judiciales se sanciona con multa y no con el pago de la deuda', 'La consecuencia legal es la responsabilidad solidaria por lo no descontado.')],
  'Ley 1098 de 2006, art. 130', lib='L1098', d=3, b=4, f='quien', r='Empleador que no descuenta: responde solidariamente, por incidente.'),

 MQ('M42q23', 'En Riohacha, un padre debe tres meses consecutivos de la cuota alimentaria fijada en sentencia para su hijo. La madre informó al juzgado que el padre prepara un viaje de trabajo a Panamá y que no tiene bienes embargables en Colombia. El juez considera que solo puede adelantar la ejecución y esperar el resultado de las medidas de embargo.',
  'De acuerdo con el artículo 129 de la Ley 1098 de 2006, el procurador judicial debe pedir al juez que, además de la ejecución,',
  ('dé aviso para impedir la salida del país del padre hasta que preste garantía suficiente, y ordene su reporte a las centrales de riesgo', 'Con mora de más de un mes, el art. 129 ordena impedir la salida del país hasta que preste garantía suficiente y reportar al deudor a las centrales de riesgo.'),
  [('ordene la retención de su pasaporte por la Policía, porque la mora de más de dos meses permite la retención de documentos de identidad del deudor', 'La ley prevé el impedimento de salida del país, no la retención de documentos.'),
   ('ordene su arresto inmediato por desacato, porque la mora de tres meses en la cuota alimentaria se sanciona con arresto de 30 a 45 días', 'El arresto de 30 a 45 días es una sanción de la Ley 294 por incumplir medidas de protección.'),
   ('compulse copias a la Fiscalía y espere el resultado del proceso penal, porque solo una condena por inasistencia alimentaria permite restringir la salida del país', 'La restricción de salida procede por la sola mora de más de un mes, sin esperar el proceso penal.')],
  'Ley 1098 de 2006, art. 129', lib='L1098', d=2, b=3, f='quesigue', r='Mora de más de un mes: impedimento de salida del país y centrales de riesgo.'),

 MQ('M42q24', 'En Tunja, una mujer demandó el divorcio por los ultrajes y el trato cruel de su esposo durante quince años, y pidió alimentos a su favor. Probó insultos, control de su dinero y que el esposo la obligó a dejar su empleo. El juez de familia decretó el divorcio, pero negó los alimentos porque en una ocasión ella le respondió con insultos, lo que a su juicio revelaba «violencia recíproca» que impedía declarar un cónyuge culpable.',
  'Atendiendo a la sentencia T-012 de 2016 y al Código Civil, el procurador judicial debe sostener en la apelación que',
  ('el juez debió valorar el contexto de violencia con perspectiva de género, incluida la económica, y fijar alimentos a la cónyuge inocente', 'La T-012 de 2016 encontró defectos fáctico y sustantivo en negar alimentos por una supuesta violencia recíproca; el art. 411, num. 4, del CC los reconoce al cónyuge sin culpa.'),
  [('la negativa es correcta, porque en el divorcio los alimentos entre cónyuges solo proceden cuando el demandado acepta su culpa en la contestación de la demanda', 'El juez declara la culpa con base en la prueba, sin requerir la aceptación del demandado.'),
   ('los alimentos deben pedirse en un proceso separado, porque la sentencia de divorcio solo resuelve el vínculo y la liquidación de la sociedad conyugal', 'Los alimentos a favor del cónyuge inocente se resuelven en el mismo proceso de divorcio.'),
   ('la negativa es correcta, porque la respuesta verbal de la mujer configura también la causal de ultrajes y hace a ambos cónyuges culpables por igual', 'Equiparar una reacción aislada con años de violencia es el error que la Corte reprochó.')],
  'Corte Constitucional, T-012 de 2016; Código Civil, arts. 154, num. 3, y 411, num. 4', lib='T012_16', d=3, b=5, f='mejor', r='No hay «violencia recíproca» automática: contexto, perspectiva de género y alimentos al inocente.'),

 MQ('M42q25', 'En Bogotá, una mujer obtuvo el divorcio por la causal de ultrajes y trato cruel, con prueba de años de violencia física y psicológica por parte de su esposo. En la demanda pidió que se le repararan los daños causados por esa violencia. El juez de familia negó esa pretensión porque «la indemnización de perjuicios es un asunto civil que debe tramitarse ante el juez civil en un proceso de responsabilidad».',
  'Atendiendo a la sentencia SU-080 de 2020, al intervenir en la apelación contra esa negativa, el procurador judicial debe sostener que',
  ('el juez de familia puede pronunciarse sobre la reparación en el mismo proceso, porque remitir a la víctima a otro juicio la revictimiza', 'La SU-080 de 2020 consideró obligatoria la reparación de la víctima de violencia intrafamiliar y que enviarla a un proceso civil separado la revictimiza; el juez de familia puede usar el art. 281 del CGP.'),
  [('la decisión es correcta, porque el principio de congruencia impide al juez de familia decidir sobre perjuicios que no son propios del estado civil de las personas', 'La Corte señaló que el juez de familia puede pronunciarse sobre la reparación en el divorcio.'),
   ('la reparación solo procede si la mujer presenta antes una denuncia penal, porque los perjuicios por violencia se reparan en el incidente de reparación integral', 'La reparación de la víctima no depende de un proceso penal previo.'),
   ('el juez de familia debe ordenar el pago de una suma fija de diez salarios mínimos, porque esa es la tarifa legal de reparación en los divorcios por maltrato', 'No existe una tarifa legal de reparación; el daño se valora en cada caso.')],
  'Corte Constitucional, SU-080 de 2020; CP, art. 42; CGP, art. 281', lib='SU080_20', d=3, b=5, f='mejor', r='Reparación de la víctima de violencia: en el mismo proceso de familia.', v=False),

 MQ('M42q26', 'En Santa Marta, una mujer convivió once años con su compañero, con quien adquirió una casa y un vehículo a nombre de él. Se separaron de manera física y definitiva el miércoles 3 de marzo de 2027, cuando él se fue a vivir con otra persona. El miércoles 3 de noviembre de 2027 ella demandó la declaración de la unión marital y la disolución y liquidación de la sociedad patrimonial. El demandado propuso la excepción de prescripción.',
  'Conforme al artículo 8 de la Ley 54 de 1990, el procurador judicial que interviene en el proceso debe conceptuar que la excepción',
  ('no prospera, porque la disolución y liquidación prescribe en un año desde la separación física y definitiva, y la demanda llegó a los ocho meses', 'El año corre desde el 3 de marzo de 2027 y vencería el 3 de marzo de 2028; la demanda del 3 de noviembre de 2027 es oportuna.'),
  [('prospera, porque el término para reclamar la sociedad patrimonial es de seis meses contados desde el día en que los compañeros dejaron de convivir bajo el mismo techo', 'La ley fija un año, no seis meses.'),
   ('prospera, porque la prescripción se cuenta desde el inicio de la convivencia y en este caso habían pasado once años cuando se presentó la demanda', 'El año se cuenta desde la separación física y definitiva, no desde el inicio de la unión.'),
   ('no prospera, porque la acción de disolución y liquidación de la sociedad patrimonial es imprescriptible mientras ninguno de los compañeros haya muerto', 'La ley sí fija un término de un año, aunque aquí no ha vencido.')],
  'Ley 54 de 1990, arts. 2 y 8; Ley 4 de 1913, art. 59', lib='L54', d=3, b=4, f='calculo', r='Disolución y liquidación de la sociedad patrimonial: un año desde la separación física y definitiva.'),

 MQ('M42q27', 'En el mismo caso de Santa Marta, suponga que la mujer presentó la demanda el miércoles 3 de mayo de 2028, catorce meses después de la separación física y definitiva del 3 de marzo de 2027. Pidió la declaración de la unión marital y la disolución y liquidación de la sociedad patrimonial. El demandado alegó la prescripción de «todas las pretensiones de la demanda».',
  'De acuerdo con el artículo 8 de la Ley 54 de 1990, el procurador judicial debe conceptuar que la prescripción',
  ('prospera frente a la disolución y liquidación de la sociedad patrimonial, porque el año venció el 3 de marzo de 2028, pero no alcanza la declaración de la unión', 'El art. 8 limita la prescripción de un año a las acciones de disolución y liquidación de la sociedad patrimonial; vencido el 3 de marzo de 2028, esas pretensiones están prescritas.'),
  [('prospera frente a todas las pretensiones, porque vencido el año desde la separación física tampoco puede declararse la existencia de la unión marital de hecho', 'La norma se refiere a la disolución y liquidación de la sociedad patrimonial, no a la declaración de la unión.'),
   ('no prospera, porque el año se cuenta desde el día en que el demandado formalizó su nueva convivencia ante notario y no desde la separación física', 'El año corre desde la separación física y definitiva, el matrimonio con tercero o la muerte; una nueva unión no es matrimonio.'),
   ('no prospera, porque el término de un año se suspende mientras los bienes sociales estén a nombre de uno solo de los compañeros y no se haya inscrito la unión', 'La ley no prevé esa suspensión por la titularidad de los bienes.')],
  'Ley 54 de 1990, art. 8; Ley 4 de 1913, art. 59', lib='L54', d=3, b=5, f='contrastado', r='Vencido el año, prescribe la sociedad patrimonial, no la declaración de la unión.'),

 MQ('M42q28', 'En Florencia, una adolescente de 16 años convive desde hace un año con un hombre de 24, con quien tiene una hija de tres meses. El hombre pidió a una notaría elevar a escritura pública la «unión marital de hecho» con el consentimiento de la madre de la adolescente. La notaría consultó a la Procuraduría, y el procurador judicial de familia revisa la solicitud con el texto vigente de la Ley 54 de 1990.',
  'Conforme al artículo 1 de la Ley 54 de 1990, modificado por la Ley 2447 de 2025, el procurador judicial debe responder que',
  ('no puede declararse la unión, porque exige dos personas mayores de 18 años, y que el caso de la adolescente debe informarse para restablecer sus derechos', 'La Ley 2447 de 2025 exige que ambos sean mayores de 18 años; la convivencia con una persona menor de edad no es unión marital y activa el restablecimiento de derechos.'),
  [('puede declararse la unión con el consentimiento de la madre, porque la representante legal suple la falta de edad de la adolescente para todos los actos civiles', 'El consentimiento de los padres no habilita una unión que la ley ya no reconoce con menores de edad.'),
   ('puede declararse la unión, porque la hija común demuestra la comunidad de vida permanente y singular que la ley exige, sin importar la edad de los compañeros', 'Desde la Ley 2447 la mayoría de edad de ambos es requisito de la unión marital.'),
   ('la notaría debe declararla, pero solo con efectos patrimoniales y una vez la adolescente cumpla 18 años, porque antes la sociedad patrimonial queda en suspenso', 'La ley no prevé una declaración con efectos diferidos: la convivencia con una menor de edad no es unión marital.')],
  'Ley 54 de 1990, arts. 1 (mod. Ley 2447 de 2025) y 4 (mod. Ley 979 de 2005)', lib='L54', d=3, b=4, f='quepasa', r='Unión marital: solo entre mayores de 18; con una adolescente, restablecimiento de derechos.'),
]
PACK = MOD('M42', '42', 'Familia y mujer: alimentos, custodia, violencia intrafamiliar y violencias contra la mujer',
  'Alimentos y conciliación, trámite de violencia intrafamiliar ante la comisaría, perspectiva de género, feminicidio y unión marital de hecho, desde la intervención del procurador judicial',
  '#FCE4EC', 'oficial', [2, 5, 7, 10], 'Procuradurías judiciales para la defensa de los derechos de la infancia, la adolescencia y la familia · Funciones 2, 5, 7 y 10', 3,
  LECC, MAPA, QS, FICHAS)

EX = {
'M42q01': '''**La regla.** El derecho de pedir alimentos **no puede transmitirse por causa de muerte, venderse, cederse ni renunciarse**, y el deudor no puede oponer compensación (Ley 1098 de 2006, art. 133; Código Civil, art. 424). La fijación de la cuota es conciliable (Ley 2220 de 2022, art. 69) y entre los conciliadores en asuntos de familia están los agentes del Ministerio Público (art. 12).

**Interpretación.** Conciliar no es disponer de todo. El conciliador controla la legalidad del acuerdo y no puede dejar en el acta una cláusula con objeto ilícito. Los alimentos del niño son de orden público: protegen su desarrollo integral (Ley 1098, art. 24) y su interés superior prevalece (CP, art. 44).

**En este caso.** La entrega del apartamento puede valer como forma de cumplir una parte de la obligación (por ejemplo, la habitación), pero no como precio para extinguir para siempre la cuota futura. La procuradora debe abstenerse de consignar la renuncia y proponer una fórmula lícita: cuota periódica, reajuste anual y, si se quiere, el inmueble como aporte a la vivienda del niño.

**Las trampas.** «La conciliación es un acuerdo de voluntades» es verdad a medias: la voluntad no alcanza derechos irrenunciables. Ningún juez puede homologar una renuncia prohibida. Proponer una fórmula ilegal no es, por sí, un delito: la reacción correcta es corregir el acuerdo.''',
'M42q02': '''**La regla.** Junto a la prohibición de renunciar al derecho de pedir alimentos, la ley trae una **excepción expresa**: las **pensiones alimenticias atrasadas** pueden **renunciarse o compensarse**, y el derecho a cobrarlas puede transmitirse, venderse o cederse con autorización judicial (Ley 1098 de 2006, art. 133; Código Civil, art. 426).

**Interpretación.** La diferencia tiene sentido: lo futuro asegura la subsistencia del niño y por eso no se negocia; lo ya vencido es un crédito que puede transarse. Aun así, el conciliador vigila que el acuerdo, en su conjunto, proteja el interés superior del niño.

**En este caso.** La madre condona cuatro meses vencidos a cambio de una cuota mayor, con descuento por nómina y reajuste: la fórmula mejora la situación del niño. La conciliadora puede dejarla en el acta.

**Las trampas.** Es el caso contrastado del anterior: «todo lo de alimentos es irrenunciable» olvida la excepción legal. La caución de dos años es para levantar el embargo (art. 129), no para conciliar. Cuatro meses no producen prescripción: la renuncia vale por la excepción, no porque la deuda se haya extinguido.''',
'M42q03': '''**La regla.** La mujer víctima de violencia tiene derecho a **decidir voluntariamente si puede ser confrontada con el agresor** en cualquiera de los espacios de atención y en los procedimientos administrativos, judiciales o de otro tipo (Ley 1257 de 2008, art. 8, lit. k). La Ley 294 de 1996 (art. 14) pide a la autoridad procurar fórmulas de solución al conflicto.

**Interpretación.** Las dos normas se armonizan: procurar soluciones nunca autoriza a imponer un careo ni una «conciliación» frente a frente que la víctima rechaza. Si la víctima es mujer, la comisaría aplica también los parámetros de la Ley 1257 (Ley 2126 de 2021, art. 16). Forzar el encuentro reproduce la relación de poder y puede revictimizar.

**En este caso.** La mujer expresó por escrito su miedo y su negativa. El procurador pide que la audiencia se realice sin confrontación (en salas separadas o en momentos distintos) y que el trámite siga hasta la decisión sobre la medida.

**Las trampas.** Su negativa no es causa de archivo. El deber de avenimiento no prevalece sobre un derecho expreso de la víctima. El agresor se defiende en la audiencia sin necesidad de careo.''',
'M42q04': '''**La regla.** Si hay al menos **indicios leves**, la autoridad dicta medidas provisionales de protección **dentro de las cuatro horas hábiles** siguientes a la petición, y contra ellas no procede recurso (Ley 294 de 1996, art. 11). La audiencia se celebra **entre los 5 y los 10 días** siguientes a la presentación de la petición (art. 12). Los días de la ley son hábiles (Ley 4 de 1913, art. 62).

**Interpretación.** Los términos son garantías de la víctima: la congestión del despacho no los suspende ni los amplía. La provisional no exige oír al agresor.

**Paso a paso.** Petición: lunes 6 de septiembre de 2027 a las 9:00 a. m. Medidas provisionales: ese mismo día, dentro de las cuatro horas hábiles. Audiencia: quinto día hábil, lunes 13 de septiembre; décimo día hábil, lunes 20 de septiembre de 2027. El 15 de octubre está fuera de la ventana.

**En este caso.** Con dictamen de lesiones y mensajes de amenaza había mucho más que indicios leves. El procurador exige las medidas provisionales de inmediato (por ejemplo, el desalojo o la prohibición de acercarse) y una nueva fecha de audiencia entre el 13 y el 20 de septiembre.

**Las trampas.** Los diez días son el límite de la audiencia, no el plazo de las provisionales. Fijar la audiencia «dentro del mes» no tiene base legal.''',
'M42q05': '''**La regla.** La petición de medida de protección se presenta **a más tardar dentro de los treinta días siguientes al acaecimiento** de los hechos (Ley 294 de 1996, art. 9). Las comisarías conocen la violencia en el contexto familiar **aunque agresor y víctima no convivan** (Ley 2126 de 2021, art. 5).

**Interpretación.** En la violencia continuada, cada nuevo hecho abre el término. Los hechos anteriores no se descartan: sirven para valorar el contexto, la gravedad y el riesgo. Con la Ley 2126, la expareja que ya no convive sigue dentro del contexto familiar.

**En este caso.** El último hecho ocurrió el 20 de septiembre de 2027 y la petición se presentó el 4 de octubre, catorce días calendario después: dentro de los treinta días se cuenten como se cuenten. El procurador sostiene que la petición es procedente y pide que se tramite valorando también las amenazas de febrero y la persecución de mayo.

**Las trampas.** Contar desde el primer hecho. Excluir los hechos anteriores de toda valoración. Enviar el caso a la inspección de policía porque no hay convivencia.''',
'M42q06': '''**La regla.** El incumplimiento de las medidas de protección se sanciona, **la primera vez, con multa de 2 a 10 SMLMV**; si el incumplimiento **se repite dentro de los dos años siguientes**, con **arresto de 30 a 45 días** (Ley 294 de 1996, art. 7). El funcionario que expidió la orden conserva competencia para su cumplimiento y tramita la audiencia de sanciones, pero el **arresto lo ordena el juez de familia** (o promiscuo de familia; en su defecto, el civil o promiscuo municipal) **a solicitud del comisario**, y el juez decide **dentro de las 48 horas** (art. 17). Esas solicitudes tienen trámite preferente (Ley 2126 de 2021, art. 16, par. 3).

**Interpretación.** El orden es: multa la primera vez; arresto en la reincidencia. Privar de la libertad es una decisión reservada al juez.

**Paso a paso.** Primera sanción: 15 de marzo de 2027. Nuevo incumplimiento: 12 de enero de 2028, menos de diez meses después: dentro de los dos años.

**En este caso.** Probado el nuevo incumplimiento, el comisario impone la sanción de arresto y solicita al juez de familia que la ordene.

**Las trampas.** Una «nueva multa» desconoce la reincidencia. El comisario no ordena el arresto por sí mismo. La remisión a la Fiscalía no sustituye la sanción del art. 7.''',
'M42q07': '''**La regla.** La multa por el primer incumplimiento es **convertible en arresto** y debe consignarse **dentro de los cinco días** siguientes a su imposición. La conversión se adopta **de plano mediante auto que solo tiene reposición**, a razón de **tres días de arresto por cada salario mínimo** (Ley 294 de 1996, art. 7, mod. Ley 575 de 2000).

**Interpretación.** La tasa de conversión es fija y la ley excluye la apelación del auto de conversión, para que la sanción sea eficaz.

**Paso a paso.** Multa: 4 SMLMV. Conversión: 4 × 3 = **12 días** de arresto. La comisaria calculó un día por salario (4 días): error de cálculo.

**En este caso.** El procurador advierte que la conversión debe corregirse a doce días y que la apelación es improcedente, por lo cual no suspende nada; el hombre solo podía pedir reposición. La ejecución del arresto se surte con la intervención del juez de familia (art. 17).

**Las trampas.** Los 30 a 45 días son de la reincidencia, no de la conversión. La ley dice expresamente que la multa es convertible en arresto, así que no se limita al cobro coactivo. No hay efecto suspensivo porque no hay apelación.''',
'M42q08': '''**La regla.** La decisión definitiva del comisario de familia (o del juez civil o promiscuo municipal) es **apelable ante el juez de familia o promiscuo de familia**, y el recurso se concede **en efecto devolutivo** (Ley 294 de 1996, art. 18, mod. Ley 575 de 2000). El desalojo es una de las medidas definitivas posibles (art. 5, lit. a, mod. Ley 2197 de 2022).

**Interpretación.** El efecto devolutivo significa que la decisión se cumple mientras el superior resuelve. Es coherente con la finalidad de la medida: si la apelación suspendiera el desalojo, la víctima seguiría expuesta durante el recurso.

**En este caso.** La orden de desalojo debe ejecutarse por la Policía, aunque el esposo haya apelado.

**Las trampas.** No hay un efecto suspensivo especial por tratarse de la vivienda. La medida definitiva sí es apelable; lo que no tiene recurso es la provisional (art. 11). La apelación no va al juez civil municipal sino al juez de familia.''',
'M42q09': '''**La regla.** Si el agresor no comparece a la audiencia, **se entiende que acepta los cargos**. Las partes pueden excusarse **una sola vez**, antes o durante la audiencia, con justa causa; aceptada la excusa, la nueva audiencia se fija **dentro de los cinco días siguientes** (Ley 294 de 1996, art. 15, mod. Ley 575 de 2000).

**Interpretación.** La regla impide que el agresor dilate la protección con aplazamientos sucesivos. La defensa técnica no es obligatoria en este trámite.

**En este caso.** La incapacidad médica ya se aceptó como única excusa. El segundo escrito no puede aceptarse: si el hombre no comparece, se tiene por aceptados los cargos y el comisario decide. Como la víctima es una persona mayor, se aplica además el régimen de protección de las personas adultas mayores (Ley 2126 de 2021, art. 16).

**Las trampas.** No hay una segunda excusa por intermedio del apoderado. La edad de la víctima no traslada el trámite al juez penal; los hechos se remiten a la Fiscalía, pero la protección sigue en la comisaría.''',
'M42q10': '''**La regla.** Las autoridades de familia deben decidir los casos de violencia con **perspectiva de género**: valorar el contexto, evitar estereotipos y no tratar como «violencia mutua» la reacción de la víctima a una agresión sistemática (Corte Constitucional, T-338 de 2018). La violencia contra la mujer incluye el daño psicológico y el económico (Ley 1257 de 2008, art. 2) y la Constitución ordena sancionar toda forma de violencia en la familia (CP, art. 42).

**Interpretación.** En la T-338 de 2018, la Corte dejó sin efecto la parte de una decisión de familia que impuso a la madre una multa de tres salarios mínimos al lado del agresor, porque se desconoció el contexto de violencia y se incurrió en defecto fáctico; ordenó decidir de nuevo con enfoque de género.

**En este caso.** El video muestra un episodio aislado y una reacción después de que la mujer fue acorralada; la prueba de años de insultos y control económico muestra quién ejerce la violencia. El procurador pide revocar la sanción impuesta a la mujer y mantener la medida respecto del compañero.

**Las trampas.** «La violencia se sanciona sin distinción de género» desconoce el deber de mirar el contexto. Reducir la multa a la mitad sigue tratando a la víctima como agresora. No existe una regla que traslade la competencia cuando «ambos» se agreden.''',
'M42q11': '''**La regla.** La violencia psicológica es violencia contra la mujer (Ley 1257 de 2008, arts. 2 y 3). La Corte Constitucional (T-338 de 2018) pidió **flexibilizar la carga probatoria** en los casos de violencia intrafamiliar: la violencia psicológica suele ocurrir **en privado y sin testigos**, por lo que el **relato de la víctima** tiene un peso especial y debe valorarse con las demás pruebas, sin estereotipos.

**Interpretación.** El trámite de protección no es un juicio penal: no exige certeza más allá de toda duda; para las provisionales bastan indicios leves (Ley 294, art. 11). La declaración detallada y coherente de la víctima, más el informe del equipo de la comisaría, es prueba suficiente para valorar la medida.

**En este caso.** El comisario exigió testigos y lesiones, requisitos que la ley no pide. El procurador sostiene que con el relato y el informe psicológico puede dictarse la medida.

**Las trampas.** Confundir la medida de protección con una condena y trasladar la presunción de inocencia. Exigir dictamen de medicina legal para la violencia psicológica. Descalificar el informe del equipo interdisciplinario de la comisaría.''',
'M42q12': '''**La regla.** Cualquier víctima de violencia en el contexto familiar puede pedir **ante cualquier comisaría de familia** una medida de protección inmediata, sin perjuicio de las denuncias penales. Si la petición llega a una comisaría **de otra jurisdicción**, esta **adopta las medidas provisionales y remite** el asunto (Ley 2126 de 2021, art. 20).

**Interpretación.** La regla responde a la realidad: la víctima huye del lugar de los hechos y necesita protección donde está. La competencia territorial no puede convertirse en una barrera. La autoridad que recibe protege primero y remite después.

**En este caso.** La comisaría de Medellín debía dictar las medidas provisionales (por ejemplo, prohibición de acercarse a la víctima y a los niños) y remitir luego el trámite a la comisaría de Rionegro para la medida definitiva.

**Las trampas.** Devolver a la víctima sin medidas es la conducta que la ley prohíbe. La comisaría receptora no conserva todo el trámite. El juez civil o promiscuo municipal solo conoce donde no hay comisario (par. 1).''',
'M42q13': '''**La regla.** Donde **no haya comisario de familia**, es competente para las medidas de protección el **juez civil municipal o promiscuo municipal**; si hay varios, el asunto se reparte (Ley 2126 de 2021, art. 20, par. 1).

**Interpretación.** La competencia subsidiaria está en el juez del mismo municipio para que la víctima no tenga que desplazarse. La ausencia de comisaría es, además, un incumplimiento del municipio que el Ministerio Público puede poner de presente.

**En este caso.** El procurador orienta a la mujer para que presente la petición ante el juez promiscuo municipal del municipio, que debe dictar las medidas provisionales con la urgencia del caso (amenaza con arma).

**Las trampas.** Exigirle ir a la capital desconoce la regla de competencia. El inspector de policía no es la autoridad subsidiaria en este trámite. El personero es agente del Ministerio Público, pero no dicta medidas de protección.''',
'M42q14': '''**La regla.** En la medida definitiva de protección, la autoridad puede **decidir provisionalmente el régimen de visitas, la guarda y custodia de los hijos**, **sin perjuicio de la competencia** de las autoridades civiles, que pueden **ratificarlas o modificarlas** (Ley 294 de 1996, art. 5, lit. h, mod. Ley 2197 de 2022).

**Interpretación.** La decisión del comisario es provisional y sirve para proteger a los niños mientras el juez define lo definitivo. Por eso la demanda de custodia en curso no le quita competencia ni la decisión hace tránsito a cosa juzgada.

**En este caso.** El procurador sostiene que el comisario actuó dentro de sus facultades, y que el juez de familia, en el proceso de custodia, podrá ratificar o modificar la custodia y las visitas supervisadas. Recuerda también que el padre que incumpla los alimentos no será escuchado en la reclamación de custodia (Ley 1098, art. 129), si es el caso.

**Las trampas.** «Competencia exclusiva del juez» ignora el literal h. La decisión no es definitiva. No se requiere conciliación previa para decidir la custodia como medida de protección.''',
'M42q15': '''**La regla.** El tratamiento reeducativo y terapéutico del agresor, **a su costa**, es **obligatorio** cuando el maltrato o el daño en el cuerpo o la salud genera **incapacidad médico-legal igual o superior a 30 días**, deformidad, **perturbación funcional** o psíquica, o pérdida anatómica o funcional; en los demás casos es potestativo (Ley 294 de 1996, art. 5, lit. d, mod. Ley 2197 de 2022).

**Interpretación.** La ley quitó aquí la discrecionalidad: ante daños graves, la autoridad debe ordenarlo. La conveniencia laboral del agresor no es un criterio.

**En este caso.** Hubo 35 días de incapacidad y perturbación funcional: concurren dos de los supuestos. El procurador pide en la apelación que se adicione la medida con el tratamiento obligatorio a costa del agresor. Además, el caso debe estar remitido a la Fiscalía (par. 3).

**Las trampas.** La aceptación del agresor no es requisito. El tratamiento no corre a cargo del Estado. La gravedad penal del hecho no excluye la medida de protección: ambas vías corren en paralelo.''',
'M42q16': '''**La regla.** Entre las medidas de protección está la **prohibición al agresor de enajenar o gravar bienes sujetos a registro** cuando hay **sociedad conyugal o patrimonial vigente**; esa medida **será decretada por la autoridad judicial**, que oficia a las entidades competentes (Ley 294 de 1996, art. 5, lit. l, mod. Ley 2197 de 2022). La autoridad sí puede **decidir provisionalmente el uso y disfrute de la vivienda familiar** (lit. k).

**Interpretación.** La regla especial del literal l prevalece sobre la cláusula general del literal n («cualquier otra medida»). Por eso el comisario no puede ordenar el registro de la prohibición, pero tiene herramientas propias para proteger la vivienda de la víctima.

**En este caso.** El procurador advierte que la orden de abstenerse de vender y el oficio al registro exceden la competencia de la comisaria; recomienda que la víctima solicite la medida al juez (por ejemplo, en el proceso de divorcio, donde el juez puede decretar estas medidas: art. 5, par. 1) y que la comisaria decida el uso de la vivienda.

**Las trampas.** La sociedad conyugal vigente es el presupuesto, no un obstáculo. El notario no dicta medidas de protección.''',
'M42q17': '''**La regla.** Las medidas de atención de la Ley 1257 de 2008, entre ellas la **habitación y alimentación** de la víctima, se otorgan **hasta por seis meses, prorrogables hasta por seis meses más siempre que la situación lo amerite** (art. 19, par. 1). Las comisarías aplican estas medidas cuando la víctima es mujer (Ley 2126 de 2021, art. 16).

**Interpretación.** El límite de seis meses no es absoluto: la ley prevé una prórroga condicionada a la situación de la víctima. La evaluación de riesgo es la prueba que justifica prorrogar.

**En este caso.** El agresor sigue libre, la ha buscado dos veces y el riesgo es alto: la situación amerita la prórroga. El procurador pide que se extienda la medida hasta por seis meses más, a favor de la mujer y de sus hijas.

**Las trampas.** «La ley solo permite seis meses» omite la prórroga. Tampoco es indefinida. No hay una prórroga «corta» de un mes ni una prohibición de prorrogar el alojamiento.''',
'M42q18': '''**La regla.** La autoridad competente debe **remitir todos los casos de violencia intrafamiliar a la Fiscalía General de la Nación** para la investigación del delito y de los delitos conexos (Ley 294 de 1996, art. 5, par. 3, mod. Ley 2197 de 2022). La medida de protección se pide **sin perjuicio de las denuncias penales** (Ley 2126 de 2021, art. 20).

**Interpretación.** La remisión es un deber de la autoridad, no una facultad que dependa de la víctima. La protección administrativa y la investigación penal corren por caminos distintos y complementarios.

**En este caso.** La comisaria debió remitir el caso aunque la víctima le pidiera no hacerlo. El procurador le advierte el deber incumplido, pide que se remita de inmediato y evalúa si hay lugar a la actuación disciplinaria. Debe explicarse a la víctima, con información clara, qué significa la remisión (Ley 1257, art. 8).

**Las trampas.** Supeditar la remisión a la voluntad o a la firma de la víctima. Remitir a la Policía, que ejecuta medidas pero no investiga. Archivar el expediente como si la protección agotara el caso.''',
'M42q19': '''**La regla.** A quien incurra en feminicidio **solo se le podrá aplicar un medio del beneficio** del art. 351 de la Ley 906 de 2004, y **no podrán celebrarse preacuerdos sobre los hechos imputados y sus consecuencias** (Ley 1761 de 2015, art. 5). El feminicidio está tipificado en el art. 104A del Código Penal, con pena de 250 a 500 meses.

**Interpretación.** La ley quiso impedir que el feminicidio se negocie como un homicidio común: la calificación jurídica y los hechos que la sustentan quedan por fuera de la negociación. La reparación económica no levanta la prohibición.

**En este caso.** El preacuerdo suprime la calificación de feminicidio (un pacto sobre los hechos imputados y sus consecuencias) y concede una rebaja de la tercera parte. El procurador conceptúa que no puede aprobarse.

**Las trampas.** Creer que la restricción solo rige para los feminicidios agravados. Creer que la reparación a la familia la levanta. Hablar de un «derecho» del acusado a la rebaja pactada.''',
'M42q20': '''**La regla.** El feminicidio (art. 104A del Código Penal, 250 a 500 meses) se **agrava** y la pena pasa a **500 a 600 meses** de prisión, entre otros casos, cuando la víctima es **menor de 18 años o mayor de 60, o está embarazada** (art. 104B, lit. b, adicionado por la Ley 1761 de 2015, art. 3).

**Interpretación.** Las circunstancias del art. 104B no son criterios genéricos de dosificación dentro del tipo básico: crean un nuevo marco punitivo. La pena se individualiza dentro de ese rango.

**En este caso.** El embarazo estaba probado y el autor lo conocía. El juez debió partir del rango de 500 a 600 meses. El procurador lo pide en la apelación.

**Las trampas.** Ubicarse en el cuarto máximo del tipo básico (el embarazo cambia el rango, no el cuarto). Aplicar un aumento porcentual. Usar los extremos del homicidio agravado del art. 104, que no son los del feminicidio agravado.''',
'M42q21': '''**La regla.** En el auto que corre traslado de la demanda, el juez **fija cuota provisional** de alimentos siempre que haya **prueba del vínculo**. Si no hay prueba de la solvencia del alimentante, el juez puede estimarla por su patrimonio, posición social y costumbres, y **en todo caso se presume que devenga al menos el salario mínimo legal** (Ley 1098 de 2006, art. 129). Los alimentos se deben desde la primera demanda (Código Civil, art. 421).

**Interpretación.** La presunción evita que la falta de prueba de ingresos (frecuente en el trabajo informal) deje al niño sin alimentos mientras dura el proceso.

**En este caso.** El registro civil prueba la paternidad y nadie probó los ingresos del padre. La jueza debía fijar la cuota provisional con base en la presunción. El procurador lo pide.

**Las trampas.** Invocar el mínimo vital del padre para no fijar nada. Restringir la presunción a los asalariados. Confundir el tope de embargo del 50 % del salario (art. 130) con el monto de la cuota.''',
'M42q22': '''**La regla.** Cuando el obligado es asalariado, el juez puede ordenar al pagador o patrono **descontar y consignar** a órdenes del juzgado hasta el 50 % del salario y de las prestaciones sociales. El **incumplimiento** de esa orden hace al empleador o pagador **responsable solidario** de las cantidades no descontadas, lo que se resuelve **por incidente dentro del mismo proceso** (Ley 1098 de 2006, art. 130).

**Interpretación.** La solidaridad del empleador asegura la eficacia de la orden de descuento: quien la desatiende asume la deuda que dejó de retener.

**En este caso.** La empresa no descontó durante cinco meses «por un error de nómina», que no la exime. El procurador orienta a la madre para que promueva el incidente en el mismo proceso de alimentos contra la empresa, por las sumas no descontadas.

**Las trampas.** El carácter personal de la obligación no impide la responsabilidad solidaria que la ley impone al empleador. No hace falta un proceso laboral aparte. La consecuencia no es una multa a favor del Estado.''',
'M42q23': '''**La regla.** Cuando el obligado incurre en **mora de más de un mes** en la cuota alimentaria, el juez que conoce o conoció del proceso de alimentos, o el de la ejecución, **da aviso a la autoridad competente para impedirle la salida del país** hasta que preste **garantía suficiente** del cumplimiento, y el deudor **será reportado a las centrales de riesgo** (Ley 1098 de 2006, art. 129).

**Interpretación.** Son medidas que operan por la sola mora, sin esperar el resultado del embargo ni del proceso penal, y que buscan presionar el pago.

**En este caso.** El padre debe tres meses y prepara un viaje al exterior sin dejar bienes. El procurador pide al juez el aviso para impedir la salida del país hasta que preste garantía y el reporte a las centrales.

**Las trampas.** La ley no autoriza la retención del pasaporte. El arresto de 30 a 45 días es de la Ley 294 (violencia intrafamiliar), no del proceso de alimentos. No se requiere condena por inasistencia alimentaria.''',
'M42q24': '''**La regla.** Son causales de divorcio, entre otras, **los ultrajes, el trato cruel y los maltratamientos de obra** (Código Civil, art. 154, num. 3). Se deben alimentos **al cónyuge divorciado sin su culpa, a cargo del cónyuge culpable** (art. 411, num. 4).

**Interpretación.** La Corte Constitucional (T-012 de 2016) estudió un divorcio en el que se negaron los alimentos a la cónyuge alegando una «violencia recíproca». Encontró **defectos fáctico y sustantivo**: el juez no valoró el contexto de violencia, incluida la **violencia económica**, ni aplicó **perspectiva de género**, y equiparó reacciones aisladas de la víctima con un patrón sistemático del agresor.

**En este caso.** La mujer probó quince años de insultos, control del dinero y la obligación de dejar su empleo. Una respuesta verbal aislada no la convierte en cónyuge culpable. El procurador pide en la apelación que se le reconozcan los alimentos a cargo del esposo.

**Las trampas.** Exigir la aceptación de culpa del demandado. Remitir los alimentos a otro proceso. Declarar culpables a ambos por una reacción de la víctima. (Se leyeron los hechos y las consideraciones de la T-012 de 2016; no su parte resolutiva.)''',
'M42q25': '''**La regla.** La Constitución ordena sancionar toda forma de violencia en la familia (CP, art. 42), y la Convención de Belém do Pará (art. 7, lit. g) obliga a asegurar a la mujer víctima el acceso efectivo a la reparación. El juez de familia tiene facultades para decidir más allá de lo pedido en los asuntos de familia (CGP, art. 281).

**Interpretación.** En la SU-080 de 2020, la Corte Constitucional consideró que la reparación de la víctima de violencia intrafamiliar es obligatoria y que enviarla a un proceso civil separado la **revictimiza** y desconoce el **plazo razonable**; el juez de familia, con perspectiva de género, puede pronunciarse sobre la reparación dentro del divorcio.

**En este caso.** El juez negó la pretensión por tratarla como un asunto civil ajeno. El procurador sostiene que puede y debe decidirse en el mismo proceso de familia.

**Las trampas.** La congruencia no impide al juez de familia decidir la reparación. No se exige una denuncia penal previa. No existe una tarifa legal de diez salarios. (Se leyeron las consideraciones de la SU-080 de 2020; su parte resolutiva y el alcance exacto del exhorto al Congreso no se leyeron, por lo que el caso queda marcado como no verificado del todo.)''',
'M42q26': '''**La regla.** Las acciones para obtener la **disolución y liquidación de la sociedad patrimonial** entre compañeros permanentes **prescriben en un año** contado desde la **separación física y definitiva**, el matrimonio con terceros o la muerte de uno o de ambos compañeros (Ley 54 de 1990, art. 8). Los plazos de años se cuentan por el calendario (Ley 4 de 1913, art. 59).

**Interpretación.** El punto de partida es un hecho (la separación física y definitiva), no la demanda ni el inicio de la unión. Once años de convivencia superan de sobra los dos años que exige la presunción de sociedad patrimonial (art. 2).

**Paso a paso.** Separación: miércoles 3 de marzo de 2027. Un año: viernes 3 de marzo de 2028. Demanda: 3 de noviembre de 2027, a los ocho meses: dentro del término.

**En este caso.** El procurador conceptúa que la excepción de prescripción no prospera.

**Las trampas.** No hay un término de seis meses. El término no corre desde el inicio de la convivencia. Tampoco es imprescriptible: hay un año, que aquí no venció.''',
'M42q27': '''**La regla.** El art. 8 de la Ley 54 de 1990 somete a la prescripción de **un año** las acciones para obtener la **disolución y liquidación de la sociedad patrimonial**, contado desde la separación física y definitiva, el matrimonio con terceros o la muerte. La existencia de la unión puede declararse por escritura, acta de conciliación o sentencia (art. 4).

**Interpretación.** La norma habla de la sociedad patrimonial, no de la declaración de existencia de la unión marital, por lo que la excepción no puede extenderse a esta pretensión con base en el art. 8.

**Paso a paso.** Separación: 3 de marzo de 2027. Vencimiento del año: viernes 3 de marzo de 2028. Demanda: miércoles 3 de mayo de 2028, dos meses después del vencimiento.

**En este caso.** El procurador conceptúa que la prescripción prospera frente a la disolución y liquidación de la sociedad patrimonial, y que no alcanza la pretensión de declarar la existencia de la unión.

**Las trampas.** Es el caso contrastado del anterior: catorce meses en lugar de ocho. Extender la prescripción a todas las pretensiones. Contar desde una nueva convivencia (que no es matrimonio con tercero). Inventar una suspensión por la titularidad de los bienes.''',
'M42q28': '''**La regla.** La unión marital de hecho la forman **dos personas mayores de 18 años** que, sin estar casadas entre sí, hacen una comunidad de vida permanente y singular (Ley 54 de 1990, art. 1, mod. Ley 2447 de 2025). La convivencia con una persona menor de edad no constituye unión marital y da lugar al **restablecimiento de sus derechos**. La existencia de la unión se declara por escritura, acta de conciliación o sentencia (art. 4).

**Interpretación.** La reforma busca proteger a niñas y adolescentes de uniones tempranas: el consentimiento de los padres no suple el requisito de edad, y la hija común no convierte la convivencia en unión marital.

**En este caso.** El procurador responde que la notaría no puede elevar a escritura la unión y que la situación de la adolescente de 16 años y de su bebé debe ponerse en conocimiento de la autoridad administrativa (defensoría de familia) para verificar y restablecer sus derechos (Ley 1098 de 2006, arts. 50 a 52).

**Las trampas.** El consentimiento de la madre no habilita la unión. La hija común no reemplaza el requisito de edad. No existe una declaración con efectos diferidos hasta los 18 años.''',
}

ENSAYOS = [E('P42', 'g2', 'Violencia en la pareja, alimentos y perspectiva de género: el procurador judicial entre la comisaría y el juzgado de familia', ['M42'], 8, '''
## Por qué esta lectura

Los casos de familia del examen mezclan casi siempre tres planos: la protección urgente de la víctima ante la comisaría, las obligaciones económicas (alimentos, vivienda, bienes) y la decisión judicial de fondo (divorcio, custodia, sociedad patrimonial). El procurador judicial interviene en los tres y el examen mide si sabe qué norma gobierna cada momento. Esta lectura sigue un caso con el método de trabajo del agente del Ministerio Público: hechos, problema jurídico, norma y jurisprudencia, valoración probatoria y decisión.

## Los hechos

Una mujer de Villavicencio, casada hace doce años, con dos hijos de 6 y 10 años, se presenta en la comisaría de familia el lunes 6 de septiembre de 2027. Relata que su esposo la insulta a diario, controla todo el dinero, la obligó a dejar su empleo y la víspera la empujó contra una pared delante de los niños; trae un dictamen con cinco días de incapacidad. El esposo tiene salario fijo en una empresa. La casa familiar, adquirida durante el matrimonio, está a nombre de él, y ella teme que la venda. El comisario no dicta medidas provisionales y fija audiencia para el mes siguiente; en la audiencia, el esposo muestra un audio en que ella le grita, y el comisario sanciona «a ambos» por violencia mutua.

## El problema jurídico

Hay cuatro preguntas. Primera: qué debía hacer el comisario el día de la petición y en qué plazo debía citar a audiencia. Segunda: si podía sancionar a la mujer igual que al esposo. Tercera: qué medidas económicas protegen a la mujer y a los niños y quién las decreta. Cuarta: qué debe asegurar el procurador en el divorcio posterior.

## La norma y la jurisprudencia

**Trámite de protección.** La víctima puede pedir la medida ante cualquier comisaría (Ley 2126 de 2021, art. 20), a más tardar dentro de los treinta días siguientes a los hechos (Ley 294 de 1996, art. 9). Con indicios leves, las medidas provisionales se dictan dentro de las cuatro horas hábiles siguientes y no tienen recurso (art. 11). La audiencia se celebra entre los 5 y los 10 días siguientes a la petición (art. 12). La decisión definitiva es apelable ante el juez de familia en efecto devolutivo (art. 18), y todos los casos se remiten a la Fiscalía (art. 5, par. 3).

**Medidas.** El art. 5 de la Ley 294, en la redacción de la Ley 2197 de 2022, permite el desalojo, la prohibición de acercarse, el tratamiento reeducativo (obligatorio con incapacidad de 30 días o más), la decisión provisional de custodia, visitas, alimentos y vivienda, y la prohibición de enajenar bienes sujetos a registro, que decreta la autoridad judicial.

**Perspectiva de género.** La Ley 1257 de 2008 reconoce la violencia psicológica y económica (arts. 2 y 3) y el derecho de la víctima a no ser confrontada contra su voluntad (art. 8, lit. k). La Corte Constitucional exigió flexibilizar la carga probatoria y no equiparar la reacción de la víctima con la agresión (T-338 de 2018), consideró defectuosa la negativa de alimentos a la cónyuge víctima por una supuesta «violencia recíproca» (T-012 de 2016) y señaló que la reparación de la víctima puede decidirse en el proceso de familia, sin enviarla a otro juicio (SU-080 de 2020).

**Alimentos.** Se deben al cónyuge inocente a cargo del culpable (Código Civil, art. 411, num. 4) y a los hijos (Ley 1098 de 2006, art. 24). El juez fija cuota provisional al correr traslado de la demanda; si el obligado es asalariado, ordena el descuento de hasta el 50 % del salario, y el empleador que no descuenta responde solidariamente (arts. 129 y 130). El derecho a alimentos futuros es irrenunciable; las pensiones atrasadas, no (art. 133).

## La valoración probatoria

El procurador lee el expediente completo, no el episodio aislado. El dictamen, el relato detallado, el control del dinero y la renuncia forzada al empleo dibujan un patrón de violencia física, psicológica y económica. El audio en que la mujer grita, sin contexto, no prueba una violencia mutua: la Corte ha advertido que la reacción defensiva de la víctima no la convierte en agresora. El dicho de la víctima tiene peso, porque la violencia psicológica suele ocurrir sin testigos.

## La decisión del procurador

**El primer día.** El procurador exige las medidas provisionales de inmediato: con un dictamen de lesiones había más que indicios leves. Pide fijar la audiencia entre el lunes 13 y el lunes 20 de septiembre de 2027 (quinto y décimo día hábil desde la petición), y que el caso se remita a la Fiscalía.

**En la apelación.** Pide revocar la sanción impuesta a la mujer, mantener la medida contra el esposo y adicionar la decisión provisional sobre la custodia de los niños, las visitas y el uso de la vivienda familiar. Advierte que la prohibición de vender la casa debe pedirse al juez, por ejemplo dentro del divorcio, donde el juez puede decretar estas medidas (art. 5, par. 1).

**En el divorcio.** Interviene para que la causal de ultrajes y trato cruel (Código Civil, art. 154, num. 3) se valore con perspectiva de género, para que se fijen alimentos a cargo del esposo a favor de la mujer y de los hijos, con descuento por nómina, y para que el juez se pronuncie sobre la reparación de la víctima sin remitirla a otro proceso. Si en una conciliación se propone renunciar a la cuota futura de los niños a cambio de un bien, se opone: lo futuro es irrenunciable.

## Lo que el examen pregunta en esta zona

Las trampas que más se repiten: confundir el plazo de las provisionales (cuatro horas hábiles) con el de la audiencia (5 a 10 días); creer que el comisario ordena el arresto (lo ordena el juez de familia a su solicitud, en 48 horas); suponer que la apelación suspende el desalojo; pensar que el comisario puede prohibir la venta de bienes; tratar como violencia mutua la defensa de la víctima; confundir lo irrenunciable (alimentos futuros) con lo renunciable (pensiones atrasadas); y, en la unión marital, contar el año de prescripción desde la demanda y no desde la separación física y definitiva, o aceptar como unión la convivencia con una persona menor de 18 años.
''')]
