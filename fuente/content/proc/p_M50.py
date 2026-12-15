# -*- coding: utf-8 -*-
"""Módulo M50 · Arbitramento, amigable composición y otros mecanismos alternativos.
Fuentes leídas el 15 dic. 2026:
- Ley 1563 de 2012 (Estatuto de Arbitraje), arts. 1 a 12, 14, 16, 20 a 22, 24, 27 a 33, 35 a 37, 39 a 50 y 59 a 61: https://funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=48366
- Notas de vigencia de la Ley 1563 (Alcaldía de Bogotá, régimen legal): https://www.alcaldiabogota.gov.co/sisjur/normas/Norma1.jsp?i=48366
- Ley 2540 de 2025 (arbitraje ejecutivo): https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=263541
- Corte Constitucional, C-1436 de 2000: https://www.corteconstitucional.gov.co/relatoria/2000/C-1436-00.htm
- Corte Constitucional, C-572A de 2014: https://www.corteconstitucional.gov.co/relatoria/2014/C-572A-14.htm
- Código Civil, arts. 2469 a 2487: https://cancilleria.gov.co/sites/default/files/Normograma/docs/codigo_civil_pr077.htm
- CPACA, art. 176: https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr004.htm
- Ley 80 de 1993, arts. 68 a 72 (notas de derogatoria): https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/ley_0080_1993_pr001.pdf
- Decreto 1069 de 2015, arts. 2.2.4.3.1.1.2, 2.2.4.3.1.2.2 y 2.2.4.3.1.2.5: https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/decreto_1069_2015_pr019.pdf
Casos y textos propios. Fechas calculadas con tools/festivos.py."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

LIB = [
 LB("L1563", "Ley 1563 de 2012 (Estatuto de Arbitraje Nacional e Internacional)", "Arbitraje, recurso de anulación, Ministerio Público y amigable composición", "Función Pública · Gestor Normativo",
    "https://funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=48366",
    [("Art. 1", "El arbitraje es un mecanismo alternativo en el que las partes defieren a árbitros la solución de controversias sobre asuntos de libre disposición o autorizados por la ley; el laudo puede ser en derecho, en equidad o técnico. Si interviene una entidad pública o quien desempeñe funciones administrativas y la controversia surge de contratos estatales (celebración, ejecución, terminación, liquidación, incluidas las consecuencias económicas de los actos expedidos en ejercicio de facultades excepcionales), el laudo debe proferirse en derecho."),
     ("Art. 2", "El arbitraje es ad hoc (lo conducen los árbitros) o institucional (lo administra un centro); en silencio de las partes es institucional. Es de mayor cuantía si las pretensiones superan 400 SMMLV."),
     ("Art. 3", "El pacto arbitral es un negocio jurídico por el que las partes someten o se obligan a someter a árbitros controversias presentes o futuras; implica renunciar a acudir a los jueces; puede ser compromiso o cláusula compromisoria; si no se indica, el laudo es en derecho. Parágrafo: si una parte invoca el pacto en la demanda o su contestación y la otra no lo niega expresamente, se tiene por probado."),
     ("Arts. 4 y 5", "La cláusula compromisoria puede estar en el contrato o en documento separado que identifique con precisión a las partes y el contrato; es autónoma: la inexistencia, ineficacia o invalidez del contrato no la afecta, y esas controversias pueden someterse a arbitraje."),
     ("Art. 6", "El compromiso puede constar en cualquier documento, indica las partes y las controversias y, si hay proceso en curso, lo señala; las partes pueden ampliar o restringir las pretensiones."),
     ("Arts. 7 y 8", "Número impar de árbitros; en silencio, tres, salvo menor cuantía (árbitro único). En arbitraje en derecho el árbitro debe reunir al menos los requisitos de magistrado de tribunal superior. Ningún árbitro o secretario puede actuar simultáneamente en más de cinco tribunales en que intervenga una entidad pública."),
     ("Art. 10", "Sin plazo pactado, el proceso dura seis meses desde la finalización de la primera audiencia de trámite, plazo dentro del cual se resuelven también las aclaraciones, correcciones o adiciones; puede prorrogarse una o varias veces sin exceder en total seis meses, a solicitud de las partes o de apoderados con facultad expresa."),
     ("Art. 11", "Suspensión por solicitud conjunta de las partes (en total no más de 120 días), por impedimento o recusación y por falta de un árbitro hasta su reemplazo; los días se suman al término; no hay suspensión por prejudicialidad."),
     ("Art. 16", "Árbitros y secretarios: causales de impedimento y recusación de los jueces, inhabilidades, prohibiciones y conflictos del régimen disciplinario y, si es parte el Estado, también las del CPACA; los designados por las partes de común acuerdo solo pueden ser recusados por causales sobrevinientes."),
     ("Art. 24", "Audiencia de conciliación: el tribunal puede proponer fórmulas; el acuerdo aprobado por auto hace tránsito a cosa juzgada. El Ministerio Público y la Agencia Nacional de Defensa Jurídica del Estado pueden intervenir activamente."),
     ("Arts. 29 y 30", "El tribunal decide sobre su propia competencia en la primera audiencia de trámite, por auto que solo admite reposición; el término del proceso corre desde que concluye esa audiencia."),
     ("Art. 35", "El tribunal cesa en sus funciones, entre otras causas, por vencimiento del término o de su prórroga, por ejecutoria del laudo o de la providencia que resuelve su aclaración, y por interposición del recurso de anulación."),
     ("Art. 40", "El recurso extraordinario de anulación se interpone ante el tribunal arbitral, sustentado, dentro de los 30 días siguientes a la notificación del laudo o de la providencia que resuelva su aclaración, corrección o adición; se corre traslado por 15 días."),
     ("Art. 41", "Causales: 1) inexistencia, invalidez o inoponibilidad del pacto arbitral; 2) caducidad de la acción, falta de jurisdicción o de competencia; 3) no haberse constituido el tribunal en forma legal; 4) indebida representación o falta de notificación o emplazamiento no saneadas; 5) negarse sin fundamento a decretar una prueba pedida oportunamente o no practicar una decretada, si se alegó en reposición y pudo incidir; 6) laudo proferido después del término; 7) fallar en conciencia o equidad debiendo ser en derecho, si aparece manifiesto; 8) disposiciones contradictorias, errores aritméticos u omisiones en la parte resolutiva, alegados ante el tribunal; 9) decidir sobre aspectos no sujetos a los árbitros, conceder más de lo pedido o no decidir lo sometido. Las causales 1, 2 y 3 solo se invocan si se hicieron valer por reposición contra el auto de asunción de competencia; la 6, si se alegó oportunamente ante el tribunal."),
     ("Art. 42", "Se rechaza de plano el recurso extemporáneo, no sustentado o por causales ajenas; la sentencia se dicta dentro de los tres meses siguientes; el recurso no suspende el cumplimiento del laudo, salvo que la entidad pública condenada solicite la suspensión; el juez de anulación no se pronuncia sobre el fondo ni califica las valoraciones probatorias o interpretaciones del tribunal."),
     ("Arts. 43 y 44", "Si prospera una de las causales 1 a 7 se anula el laudo; con las 8 y 9 se corrige o adiciona. Causales 1 y 2: el expediente pasa al juez competente; causales 3 a 7: el interesado puede convocar un nuevo tribunal, y la prescripción se tiene por interrumpida si lo pide dentro de los tres meses siguientes a la ejecutoria de la sentencia. Si el recurso no prospera, se condena en costas al recurrente, salvo que lo haya interpuesto el Ministerio Público."),
     ("Arts. 45 y 46", "Procede revisión contra el laudo y la sentencia de anulación por las causales del estatuto procesal. Competencia: anulación ante la Sala Civil del tribunal superior del lugar del arbitraje y revisión ante la Sala Civil de la Corte Suprema; si interviene una entidad pública o quien desempeñe funciones administrativas, ambas corresponden a la Sección Tercera de la Sala de lo Contencioso Administrativo del Consejo de Estado."),
     ("Art. 49", "El Ministerio Público está facultado para actuar en los procesos arbitrales y en los trámites de amigable composición en que intervenga una entidad pública o quien desempeñe funciones administrativas, en defensa del orden jurídico, del patrimonio público y de los derechos y garantías fundamentales; el centro o los amigables componedores informan a la PGN, y a la Agencia Nacional de Defensa Jurídica del Estado, la fecha de instalación del tribunal o de la diligencia de apertura."),
     ("Arts. 59 a 61", "Amigable composición: las partes (particulares, entidades públicas o quienes cumplan funciones administrativas) delegan en un tercero la facultad de definir, con fuerza vinculante, una controversia contractual de libre disposición. El amigable componedor obra como mandatario de las partes; su decisión produce los efectos legales de la transacción y, salvo convención en contrario, se funda en la equidad. No necesita ser abogado salvo pacto; en silencio, es uno solo.")],
    vig="Rige desde el 12 de octubre de 2012 y derogó, entre otros, los arts. 70 a 72 de la Ley 80 de 1993. La C-572A de 2014 declaró inexequible la palabra «absoluta» del num. 1 del art. 41. La Ley 2540 de 2025 (arbitraje ejecutivo) remite a la Ley 1563 sin modificar expresamente los artículos usados aquí.", v=True),
 LB("C1436", "Sentencia C-1436 de 2000 de la Corte Constitucional", "Límites materiales del arbitraje con el Estado", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2000/C-1436-00.htm",
    [("Decisión", "Declaró exequibles los arts. 70 y 71 de la Ley 80 de 1993 en el entendido de que los árbitros no tienen competencia para pronunciarse sobre los actos administrativos dictados en ejercicio de los poderes excepcionales."),
     ("Subregla", "El control de legalidad de los actos administrativos es exclusivo de la jurisdicción de lo contencioso administrativo; los árbitros pueden decidir los aspectos patrimoniales que tengan causa en un acto, pero no la legalidad de la caducidad, la terminación, la modificación o la interpretación unilaterales.")], v=True),
 LB("C572A", "Sentencia C-572A de 2014 de la Corte Constitucional", "Causal 1 de anulación del laudo", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2014/C-572A-14.htm",
    [("Decisión", "Declaró inexequible la expresión «absoluta» del num. 1 del art. 41 de la Ley 1563 de 2012: la causal comprende la invalidez del pacto arbitral, no solo la absoluta.")], v=True),
 LB("CCTRANS", "Código Civil, arts. 2469 a 2487 (transacción)", "El contrato de transacción", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/codigo_civil_pr077.htm",
    [("Art. 2469", "La transacción es un contrato en que las partes terminan extrajudicialmente un litigio pendiente o precaven uno eventual; no lo es la renuncia de un derecho que no se disputa."),
     ("Arts. 2470 y 2471", "Solo transige quien es capaz de disponer de los objetos comprendidos; el mandatario necesita poder especial que especifique los bienes, derechos y acciones."),
     ("Arts. 2472 y 2473", "Se puede transigir la acción civil que nace de un delito, sin perjuicio de la acción penal; no se transige sobre el estado civil."),
     ("Arts. 2475 a 2478", "No vale la transacción sobre derechos ajenos o inexistentes; es nula la obtenida con títulos falsificados, dolo o violencia, la celebrada sobre un título nulo (salvo que se haya tratado expresamente la nulidad) y la de un litigio ya terminado por sentencia ejecutoriada que una parte ignoraba."),
     ("Arts. 2483 y 2484", "Produce el efecto de cosa juzgada en última instancia, sin perjuicio de su nulidad o rescisión; solo surte efecto entre los contratantes.")], v=True),
 LB("L1437P2", "Ley 1437 de 2011 (CPACA), parte segunda, reformada por la Ley 2080 de 2021", "Allanamiento y transacción en el proceso", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr004.htm",
    [("Art. 176", "Para allanarse a pretensiones conciliables, la Nación requiere autorización del Gobierno Nacional y las demás entidades, autorización previa, expresa y escrita del ministro, jefe de departamento administrativo, gobernador o alcalde, o de la autoridad que las represente; en los órganos autónomos, del servidor de mayor jerarquía. Con las mismas formalidades puede terminarse el proceso por transacción.")], v=True),
 LB("D1069C", "Decreto 1069 de 2015, arts. 2.2.4.3.1.2.1 y ss. (comités de conciliación, antes Decreto 1716 de 2009)", "Comités de conciliación y mecanismos alternativos", "Cancillería · Normograma",
    "https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/decreto_1069_2015_pr019.pdf",
    [("Art. 2.2.4.3.1.1.2, par. 4", "La conciliación extrajudicial no es requisito para acudir a los tribunales de arbitramento por controversias de contratos estatales."),
     ("Art. 2.2.4.3.1.2.2", "El comité de conciliación decide, en cada caso, sobre la procedencia de la conciliación o de cualquier otro medio alternativo de solución de conflictos."),
     ("Art. 2.2.4.3.1.2.5, num. 4", "Fija directrices institucionales para la aplicación de los mecanismos de arreglo directo, como la transacción y la conciliación, sin perjuicio del estudio de cada caso.")], v=True),
 LB("L80A", "Ley 80 de 1993, arts. 68 a 72 (notas de derogatoria)", "Solución de controversias contractuales antes de la Ley 1563", "Cancillería · Normograma",
    "https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/ley_0080_1993_pr001.pdf",
    [("Arts. 70 a 72", "La cláusula compromisoria, el compromiso y el recurso de anulación de la Ley 80 fueron derogados por el art. 118 de la Ley 1563 de 2012, vigente desde el 12 de octubre de 2012; hoy rige el Estatuto de Arbitraje.")], v=True),
 LB("L2540", "Ley 2540 de 2025 (arbitraje para procesos ejecutivos)", "Arbitraje ejecutivo", "Función Pública · Gestor Normativo",
    "https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=263541",
    [("Objeto y relación con la Ley 1563", "Introduce el arbitraje institucional para procesos ejecutivos; remite a la Ley 1563 (pacto arbitral, anulación y revisión) sin modificar expresamente sus artículos; rige seis meses después de su promulgación.")],
    nota="Se cita como contexto; no se usa para resolver los casos del módulo.", v=True),
 LB("L2220", "Ley 2220 de 2022 (Estatuto de Conciliación)", "Conciliación extrajudicial y arbitraje con el Estado", "Cancillería · Normograma",
    "https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/ley_2220_2022.pdf",
    [("Art. 92", "Cuando los asuntos sean conciliables, la conciliación extrajudicial es requisito de procedibilidad de las demandas de nulidad y restablecimiento del derecho, reparación directa y controversias contractuales; también lo es cuando ambas partes son entidades públicas."),
     ("Art. 93", "La conciliación extrajudicial en asuntos contencioso administrativos no es necesaria para acudir ante tribunales arbitrales encargados de resolver controversias derivadas de contratos estatales.")], v=True),
]

LECCIONES = [
 L('M50l1', 'El arbitraje y el pacto arbitral cuando hay una entidad pública', '''
La Constitución permite que los particulares sean investidos transitoriamente de la función de administrar justicia como **árbitros habilitados por las partes** (CP, art. 116). La **Ley 1563 de 2012** (Estatuto de Arbitraje) rige desde el **12 de octubre de 2012** y derogó las normas de arbitraje de la Ley 80 de 1993 (arts. 70 a 72).

**Qué es (art. 1).** Las partes defieren a árbitros controversias sobre asuntos de **libre disposición** o que la ley autorice. El laudo puede ser **en derecho, en equidad o técnico**. Regla especial: si interviene una **entidad pública** o quien desempeñe funciones administrativas y la controversia viene de un **contrato estatal**, el laudo **debe ser en derecho**, aunque la cláusula diga otra cosa.

**Clases (art. 2).** Ad hoc (lo conducen los árbitros) o institucional (lo administra un centro); en silencio, institucional. Mayor cuantía: más de **400 SMMLV**.

**El pacto arbitral (arts. 3 a 6).**

| Figura | Cuándo | Rasgo clave |
|---|---|---|
| **Cláusula compromisoria** | Antes del conflicto, en el contrato o en documento separado | Si es separado, debe identificar con precisión partes y contrato (art. 4) |
| **Compromiso** | Con el conflicto ya existente | Indica partes y controversias; si hay proceso en curso, lo señala (art. 6) |

- El pacto implica **renunciar a los jueces**; si no se dice la clase de laudo, es en derecho (art. 3).
- **Autonomía (art. 5):** la invalidez del contrato no arrastra la cláusula; los árbitros pueden decidir sobre esa invalidez.
- **Prueba (art. 3, par.):** si una parte invoca el pacto en la demanda o en la contestación y la otra **no lo niega expresamente**, se tiene por probado.

**Árbitros (arts. 7, 8 y 16).** Número impar; en silencio, **tres** (uno en menor cuantía). En derecho, requisitos de magistrado de tribunal superior. Nadie puede ser árbitro o secretario a la vez en **más de cinco** tribunales con entidad pública. Si el Estado es parte, se suman las causales de impedimento del **CPACA**.

**El límite de fondo (C-1436 de 2000).** Los árbitros **no** juzgan la **legalidad** de los actos administrativos expedidos en ejercicio de **poderes excepcionales** (caducidad, terminación, modificación o interpretación unilaterales). Sí deciden sus **consecuencias económicas**, como recoge el art. 1 de la Ley 1563.

> Para recordarlo: **con el Estado, laudo en derecho; los árbitros miden la plata del acto excepcional, nunca su legalidad.**
''', rec='Entidad pública + contrato estatal = laudo en derecho. Pacto: cláusula (antes) o compromiso (después). Cláusula autónoma. Legalidad de actos excepcionales: solo el juez administrativo (C-1436/00).', trampa='Aceptar un laudo «en equidad» pactado con una entidad pública, o dejar que los árbitros anulen la caducidad del contrato.', fuentes=['L1563', 'C1436', 'CPDER', 'L80A']),
 L('M50l2', 'El proceso arbitral y la intervención del Ministerio Público', '''
**Base de la intervención.** El Ministerio Público **está facultado para actuar** en los procesos arbitrales y en las amigables composiciones en que intervenga una **entidad pública** o quien desempeñe funciones administrativas, en defensa del **orden jurídico, el patrimonio público y los derechos y garantías fundamentales**. Para eso, el centro o los amigables componedores le **informan** a la PGN, y a la Agencia Nacional de Defensa Jurídica del Estado, la fecha de instalación o de apertura (Ley 1563, art. 49).

**Momentos clave para el procurador:**

| Momento | Regla | Qué hacer |
|---|---|---|
| Antes de demandar | La conciliación extrajudicial **no** es requisito para ir al arbitraje de contratos estatales (Ley 2220, art. 93; D. 1069, 2.2.4.3.1.1.2) | No exigirla como presupuesto |
| Audiencia de conciliación | El MP y la ANDJE **pueden intervenir activamente**; el acuerdo aprobado hace tránsito a cosa juzgada (art. 24) | Verificar respaldo probatorio y decisión del comité de conciliación |
| Primera audiencia de trámite | El tribunal decide su **competencia**; el auto **solo admite reposición** (arts. 29 y 30) | Si el tribunal asume lo que no es arbitrable, **reponer**: sin ello no podrá alegarse después en anulación |
| Término | **Seis meses** desde que termina la primera audiencia de trámite; prórrogas hasta **seis meses más** en total (art. 10) | Vigilar el vencimiento |
| Suspensiones | Las pedidas por las partes, máximo **120 días** en total; **no hay suspensión por prejudicialidad** (art. 11) | Oponerse a suspensiones ilegales |
| Laudo | Aclaración, corrección o adición dentro de cinco días (art. 39) | Pedirlas a tiempo |

**Conciliación con el Estado dentro del arbitraje.** El comité de conciliación decide en cada caso sobre la conciliación **o cualquier otro medio alternativo** (D. 1069, art. 2.2.4.3.1.2.2). El procurador pide que obre esa decisión y que el acuerdo tenga sustento probatorio: un acuerdo que lesiona el patrimonio público no debe aprobarse.

**Cesación del tribunal (art. 35):** vencimiento del término o de su prórroga, ejecutoria del laudo, interposición del recurso de anulación, entre otras.

> Para recordarlo: **el procurador llega a la instalación, cuida la conciliación, repone la competencia indebida y vigila el reloj de seis meses.**
''', rec='Art. 49: MP facultado si hay entidad pública. Competencia: reposición en la primera audiencia de trámite. Término: 6 meses + prórrogas hasta 6. Sin suspensión por prejudicialidad.', trampa='Guardar silencio cuando el tribunal asume competencia sobre la legalidad de un acto excepcional y pretender después alegarlo en anulación.', fuentes=['L1563', 'L1564', 'L2220', 'D1069C']),
 L('M50l3', 'El recurso extraordinario de anulación y la revisión', '''
**Qué es.** Un recurso **extraordinario** contra el laudo, por **causales taxativas**. El juez de anulación **no** decide el fondo ni califica las valoraciones probatorias o las interpretaciones del tribunal (art. 42).

**Cómo y cuándo (art. 40).** Ante el **propio tribunal arbitral**, **sustentado**, dentro de los **30 días** siguientes a la notificación del laudo o de la providencia que resuelve su aclaración, corrección o adición. Los días son hábiles (Ley 4 de 1913, art. 62). Traslado a la contraparte por 15 días.

**Causales (art. 41):**
1. Inexistencia, invalidez o inoponibilidad del pacto (la C-572A de 2014 retiró la palabra «absoluta»).
2. Caducidad, falta de jurisdicción o de competencia.
3. Tribunal no constituido en forma legal.
4. Indebida representación o falta de notificación no saneadas.
5. Negar sin fundamento una prueba pedida a tiempo o no practicar una decretada, si se alegó en reposición y pudo incidir.
6. Laudo después del término.
7. Fallar en equidad debiendo ser en derecho, si es manifiesto.
8. Contradicciones o errores aritméticos en la parte resolutiva, alegados ante el tribunal.
9. Decidir lo no sometido, dar más de lo pedido o dejar de decidir.

**Cargas previas.** Las causales **1, 2 y 3** solo se invocan si se alegaron por **reposición contra el auto de asunción de competencia**; la **6**, si se alegó oportunamente ante el tribunal.

**Competencia (art. 46).** Regla general: Sala Civil del **tribunal superior** del lugar (anulación) y Sala Civil de la **Corte Suprema** (revisión). Si interviene una **entidad pública** o quien desempeñe funciones administrativas: **Consejo de Estado, Sección Tercera**, para ambas.

**Efectos (arts. 42 a 44).** El recurso **no suspende** el cumplimiento, salvo que **la entidad pública condenada** pida la suspensión. Causales 1 a 7: se anula; 8 y 9: se corrige o adiciona. Con las 1 y 2, el expediente pasa al **juez competente**; con las 3 a 7, puede convocarse **nuevo tribunal**, y la prescripción se tiene por interrumpida si se pide dentro de los **tres meses** siguientes a la ejecutoria. Si el recurso fracasa hay costas, **salvo que lo haya interpuesto el Ministerio Público**.

**Revisión (art. 45).** Contra el laudo y la sentencia de anulación, por las causales del estatuto procesal.

> Para recordarlo: **30 días hábiles ante el mismo tribunal, causales cerradas, nada de fondo; con el Estado, Consejo de Estado.**
''', rec='Anulación: 30 días ante el tribunal arbitral; 9 causales; 1-3 exigen reposición previa; no revisa fondo ni pruebas. Entidad pública: Consejo de Estado, Sección Tercera. MP sin costas.', trampa='Usar la anulación para discutir cómo valoró el tribunal un dictamen, o llevarla a la Sala Civil cuando hay una entidad pública.', fuentes=['L1563', 'C572A']),
 L('M50l4', 'Amigable composición, transacción y su relación con la conciliación', '''
**Amigable composición (Ley 1563, arts. 59 a 61).** Las partes, incluidas las **entidades públicas**, delegan en un tercero la facultad de **definir con fuerza vinculante** una controversia contractual de libre disposición. El amigable componedor actúa como **mandatario** de las partes y puede precisar el alcance de las obligaciones, establecer si hubo incumplimiento y decidir sobre responsabilidades. Su decisión produce los **efectos de la transacción** y, salvo pacto, se funda en la **equidad**. No necesita ser abogado, salvo pacto; en silencio, es **uno**. El Ministerio Público puede actuar si interviene una entidad pública (art. 49).

**Transacción (Código Civil, arts. 2469 y ss.).**

| Regla | Artículo |
|---|---|
| Termina un litigio pendiente o precave uno eventual | 2469 |
| Solo transige quien puede disponer; el mandatario, con poder especial | 2470 y 2471 |
| La acción civil de un delito se transige sin perjuicio de la penal | 2472 |
| No vale sobre derechos ajenos o inexistentes | 2475 |
| Nula por títulos falsos, dolo o violencia, o sobre título nulo | 2476 y 2477 |
| Cosa juzgada en última instancia; solo entre los contratantes | 2483 y 2484 |

**Transacción de entidades públicas.** En el proceso contencioso, la entidad solo puede terminar el proceso por transacción con las **mismas formalidades del allanamiento**: autorización **previa, expresa y escrita** del ministro, jefe de departamento, gobernador o alcalde, o del Gobierno Nacional si es la Nación (CPACA, art. 176). El **comité de conciliación** decide sobre la procedencia de la conciliación **o de cualquier otro medio alternativo** y fija directrices para la transacción (D. 1069, arts. 2.2.4.3.1.2.2 y 2.2.4.3.1.2.5).

**Cómo se diferencian:**

| | Conciliación contencioso administrativa | Transacción | Amigable composición | Arbitraje |
|---|---|---|---|---|
| Quién define | Las partes, ante el agente del MP | Las partes | Un tercero mandatario | Árbitros (jueces transitorios) |
| Control | Aprobación judicial | Formalidades del art. 176 si hay proceso | Efectos de transacción | Anulación y revisión |
| Criterio | Derecho | Acuerdo | Equidad, salvo pacto | Derecho si es contrato estatal |

> Para recordarlo: **el componedor decide como mandatario y su decisión vale como transacción; la entidad no transige sin autorización escrita ni sobre derechos que no existen.**
''', rec='Amigable composición: mandatario, efectos de transacción, equidad salvo pacto, no es laudo. Transacción de entidades: art. 176 CPACA y comité de conciliación. Nula sobre derechos inexistentes o con títulos falsos.', trampa='Interponer recurso de anulación contra la decisión de un amigable componedor, o aceptar que un secretario transija sin autorización escrita del alcalde.', fuentes=['L1563', 'CCTRANS', 'L1437P2', 'D1069C', 'L2220']),
]

MAPA = T('Arbitraje y otros mecanismos con el Estado',
  T('!Arbitraje', 'Pacto: cláusula o compromiso', 'Entidad pública: laudo en derecho', 'Sin legalidad de actos excepcionales (C-1436/00)'),
  T('!Ministerio Público', 'Art. 49: facultado si hay entidad pública', 'Conciliación en el tribunal (art. 24)', 'Reposición contra la competencia'),
  T('!Anulación', '30 días ante el tribunal', 'Nueve causales taxativas', 'Consejo de Estado si hay entidad'),
  T('!Amigable composición', 'Mandatario de las partes', 'Efectos de transacción', 'Equidad salvo pacto'),
  T('!Transacción', 'CC 2469 y ss.', 'CPACA 176: autorización escrita', 'Comité de conciliación'))

QS1 = [
 MQ('M50q01', 'Una gobernación y un contratista de vías firmaron en 2025 un contrato de obra con cláusula compromisoria que dice: «los árbitros fallarán en equidad, según su leal saber y entender». Surge una disputa por mayores cantidades de obra y el contratista convoca tribunal en Cartagena. En la primera audiencia de trámite, el Procurador 175 Judicial II para Asuntos Administrativos interviene. El contratista insiste en que «lo pactado es ley para las partes».',
   'De acuerdo con el artículo 1 de la Ley 1563 de 2012, la intervención más ajustada del procurador es pedir que el tribunal',
  ('deje claro que decidirá en derecho, porque con entidad pública y contrato estatal el laudo debe ser en derecho aunque se pacte otra cosa', 'Correcto. Art. 1: cuando interviene una entidad pública en controversias de contratos estatales, el laudo debe proferirse en derecho.'),
  [('respete el fallo en equidad, porque la autonomía de la voluntad permite a la gobernación escoger el tipo de laudo que mejor le convenga', 'La regla especial del art. 1 no cede ante el pacto.'),
   ('se declare incompetente, porque una cláusula que ordena fallar en equidad es inexistente y deja sin efecto todo el pacto arbitral del contrato', 'La cláusula vale; lo que no vale es el criterio de equidad, que se reemplaza por el derecho.'),
   ('decida en forma técnica, porque las mayores cantidades de obra son un asunto de ingeniería que no puede resolverse con normas jurídicas', 'Con entidad pública y contrato estatal, el laudo es en derecho, no técnico.')],
  'Ley 1563 de 2012, arts. 1, 3 y 41, num. 7', lib='L1563', d=3, b=5, f='mejor', r='Entidad pública + contrato estatal: laudo en derecho, diga lo que diga la cláusula.'),

 MQ('M50q02', 'En un tribunal de arbitraje en Medellín entre un municipio y un consorcio, el consorcio pide que se declare la nulidad de la resolución con la que el municipio declaró la caducidad del contrato y que se le paguen los perjuicios. En la primera audiencia de trámite, el tribunal se declara competente «para todas las pretensiones». La Procuradora 32 Judicial II Administrativa está presente. El contrato vale 12.000 millones de pesos.',
   'De acuerdo con los artículos 30 y 41 de la Ley 1563 de 2012 y la sentencia C-1436 de 2000, lo que debe hacer la procuradora en esa audiencia es',
  ('interponer reposición contra el auto que asumió competencia sobre la legalidad de la caducidad, porque sin ella no podrá alegarse después en anulación', 'Correcto. Los árbitros no juzgan la legalidad de actos de poderes excepcionales (C-1436/00); la causal 2 exige reposición previa contra el auto de competencia.'),
  [('esperar el laudo y, si anula la caducidad, interponer el recurso de anulación por falta de competencia, que puede alegarse en cualquier momento', 'Las causales 1 a 3 exigen haberse alegado por reposición contra el auto de asunción de competencia.'),
   ('pedir que se suspenda el proceso arbitral hasta que el juez administrativo decida sobre la caducidad, porque se trata de una cuestión prejudicial del litigio', 'No hay suspensión por prejudicialidad (art. 11).'),
   ('apelar el auto ante el Consejo de Estado, porque las decisiones de los tribunales arbitrales con entidades públicas admiten siempre la apelación', 'El auto de competencia solo admite reposición (art. 30).')],
  'Ley 1563 de 2012, arts. 1, 11, 30 y 41; Corte Constitucional, C-1436 de 2000', lib='C1436', d=3, b=5, f='quesigue', r='Competencia indebida: reponer en la primera audiencia de trámite o perder la causal.'),

 MQ('M50q03', 'El mismo tribunal de Medellín, con un hecho distinto: la Procuradora 32 Judicial II interpuso a tiempo reposición contra el auto de competencia y el tribunal la negó. El laudo, notificado en septiembre de 2027, declaró nula la resolución de caducidad y condenó al municipio a pagar 4.000 millones de pesos. El municipio no quiere recurrir porque su alcalde prefiere pagar. La procuradora considera que se violó el orden jurídico.',
   'Según los artículos 41, 43 y 46 de la Ley 1563 de 2012, frente al laudo condenatorio lo más ajustado es que la procuradora',
  ('interponga el recurso de anulación por falta de competencia ante el tribunal arbitral, para que lo decida la Sección Tercera del Consejo de Estado', 'Correcto. Causal 2, con reposición previa; con entidad pública conoce el Consejo de Estado, Sección Tercera; el MP no paga costas si fracasa.'),
  [('se abstenga de recurrir, porque el recurso de anulación solo puede interponerlo la parte vencida en el proceso arbitral y nunca el agente del Ministerio Público', 'Falso: el art. 43 prevé el recurso interpuesto por el MP y lo exonera de costas.'),
   ('interponga el recurso ante la Sala Civil del Tribunal Superior de Medellín, porque allí funcionó el tribunal de arbitraje que dictó el laudo', 'Con entidad pública, la competencia es del Consejo de Estado (art. 46).'),
   ('presente una demanda de nulidad simple contra el laudo, porque los laudos con entidades públicas son actos administrativos controlables', 'El laudo es una decisión jurisdiccional; se impugna por anulación, no por nulidad simple.')],
  'Ley 1563 de 2012, arts. 41, 43, 46 y 49', lib='L1563', d=3, b=5, f='contrastado', r='Laudo con entidad pública: anulación ante el tribunal arbitral, la decide el Consejo de Estado.'),

 MQ('M50q04', 'En un arbitraje en Barranquilla entre una ESE departamental y una firma de ingeniería, el laudo se notificó en audiencia el lunes 23 de agosto de 2027. El Procurador 15 Judicial II pidió una aclaración, que el tribunal resolvió por auto notificado el lunes 6 de septiembre de 2027. La ESE dice que «el plazo para anular ya está corriendo desde agosto». El laudo tiene 140 páginas.',
   'Conforme al artículo 40 de la Ley 1563 de 2012 y al cómputo en días hábiles, el último día para interponer el recurso de anulación es el',
  ('19 de octubre de 2027, porque los 30 días hábiles corren desde la notificación del auto que resolvió la aclaración, sin contar el festivo del 18', 'Correcto. Art. 40: el término corre desde la notificación de la providencia que resuelve la aclaración; 30 días hábiles desde el 7 de septiembre terminan el 19 de octubre.'),
  [('4 de octubre de 2027, porque el término de 30 días hábiles corre siempre desde la notificación del laudo, aunque luego alguien pida su aclaración', 'Desconoce que el término corre desde la providencia que resuelve la aclaración.'),
   ('6 de octubre de 2027, porque el recurso de anulación tiene un término de 30 días calendario desde la notificación del auto de aclaración', 'Los días se cuentan hábiles.'),
   ('18 de octubre de 2027, porque al contar los 30 días hábiles desde el auto de aclaración el lunes festivo se computa como día hábil', 'El 18 de octubre de 2027 es festivo y no se cuenta.')],
  'Ley 1563 de 2012, art. 40; Ley 4 de 1913, art. 62', lib='L1563', d=3, b=3, f='calculo', r='Anulación: 30 días hábiles desde la notificación del laudo o de su aclaración.'),

 MQ('M50q05', 'Una empresa social del Estado de Popayán y un proveedor de equipos médicos resolvieron su controversia contractual en un tribunal de arbitraje. El proveedor perdió y quiere anular el laudo. Su abogado radica el recurso directamente en la Sala Civil del Tribunal Superior de Popayán, «donde funcionó el tribunal». El Procurador 41 Judicial II, que intervino en el arbitraje, revisa la actuación. La ESE tiene 600 trabajadores.',
   'Conforme a los artículos 40 y 46 de la Ley 1563 de 2012, el procurador debe advertir al apoderado que el recurso',
  ('se interpone ante el tribunal arbitral y lo decide la Sección Tercera del Consejo de Estado, porque en el arbitraje intervino una entidad pública', 'Correcto. Art. 40: se interpone ante el tribunal arbitral; art. 46: con entidad pública, Consejo de Estado, Sección Tercera.'),
  [('quedó bien presentado, porque la anulación de todo laudo corresponde a la Sala Civil del tribunal superior del lugar donde funcionó el tribunal', 'Esa es la regla general, desplazada cuando interviene una entidad pública.'),
   ('debe presentarse ante el Tribunal Administrativo del Cauca, porque los laudos en que es parte una entidad territorial los anula ese tribunal', 'La competencia es del Consejo de Estado, no del tribunal administrativo.'),
   ('debe presentarse ante la Sala Civil de la Corte Suprema de Justicia, porque la anulación de laudos es siempre de competencia de esa Corte', 'La Corte Suprema conoce de la revisión en la regla general, no de la anulación con entidad pública.')],
  'Ley 1563 de 2012, arts. 40 y 46', lib='L1563', d=3, b=4, f='quien', r='Con entidad pública: se radica ante el tribunal arbitral y decide el Consejo de Estado.'),

 MQ('M50q06', 'El mismo caso de Popayán, con un hecho distinto: la controversia no fue con la ESE sino entre el proveedor de equipos y un distribuidor privado, ambos sociedades comerciales sin funciones administrativas, por un contrato de suministro entre ellos. El laudo condenó al distribuidor. Un estudiante de la judicatura de la Procuraduría pregunta ante quién se decide la anulación.',
   'Según el artículo 46 de la Ley 1563 de 2012, el recurso de anulación contra este laudo entre particulares lo decide',
  ('la Sala Civil del tribunal superior del lugar donde funcionó el tribunal, porque no intervino entidad pública ni quien cumpla funciones administrativas', 'Correcto. Regla general del art. 46: Sala Civil del tribunal superior del lugar.'),
  [('la Sección Tercera del Consejo de Estado, porque el proveedor también contrata con entidades públicas y eso atrae siempre la competencia de lo contencioso administrativo', 'Lo que cuenta es quién intervino en este arbitraje, no con quién contrata el proveedor.'),
   ('la Sala Civil de la Corte Suprema de Justicia, porque a ella corresponden tanto la anulación como la revisión de los laudos entre particulares', 'La Corte Suprema conoce de la revisión, no de la anulación.'),
   ('el juez civil del circuito de Popayán, porque la anulación de laudos entre comerciantes se tramita como un proceso declarativo ordinario', 'La anulación es un recurso extraordinario ante el tribunal superior.')],
  'Ley 1563 de 2012, art. 46', lib='L1563', d=3, b=4, f='contrastado', r='Sin entidad pública: anulación en la Sala Civil del tribunal superior; revisión en la Corte Suprema.'),

 MQ('M50q07', 'Un laudo de un tribunal en Bucaramanga condenó a un municipio a pagar 2.300 millones de pesos a un contratista. El municipio interpuso a tiempo el recurso de anulación, pero no pidió la suspensión del cumplimiento. El contratista inicia la ejecución del laudo. El alcalde pregunta al Procurador 159 Judicial I para Asuntos Administrativos si «el solo recurso frena el cobro».',
   'Según el artículo 42 de la Ley 1563 de 2012, la respuesta más ajustada del procurador al alcalde del municipio es que',
  ('el recurso no suspende el cumplimiento del laudo, porque la suspensión procede solo si la entidad pública condenada la solicita', 'Correcto. Art. 42: la interposición y el trámite no suspenden el cumplimiento, salvo que la entidad pública condenada pida la suspensión.'),
  [('el recurso suspende automáticamente el cumplimiento, porque todo laudo contra una entidad pública queda en suspenso mientras se decide la anulación', 'La suspensión no es automática: depende de la solicitud de la entidad.'),
   ('el cumplimiento se suspende solo si el municipio presta una caución, porque así lo exige la ley para todos los recurrentes en anulación', 'El art. 42 no exige caución a la entidad pública que pide la suspensión.'),
   ('el laudo no puede ejecutarse hasta que el Consejo de Estado lo confirme, porque los laudos con entidades públicas requieren aprobación', 'No existe aprobación posterior del laudo; el laudo es ejecutable.')],
  'Ley 1563 de 2012, arts. 42 y 43', lib='L1563', d=3, b=4, f='quepasa', r='Anulación no suspende; solo la entidad pública condenada puede pedir la suspensión.'),

 MQ('M50q08', 'Un tribunal arbitral en Pereira condenó a una empresa de servicios públicos oficial a pagar sobrecostos a un contratista, con base en un dictamen pericial que la empresa considera errado. El apoderado de la empresa pide a la Procuradora 22 Judicial II que coadyuve el recurso de anulación «por indebida valoración del dictamen». Durante el proceso, el dictamen se trasladó a las partes y la empresa presentó su propia experticia.',
   'De acuerdo con los artículos 41 y 42 de la Ley 1563 de 2012, frente a esa petición, lo más ajustado es que la procuradora',
  ('no coadyuve ese cargo, porque el juez de anulación no puede calificar las valoraciones probatorias del tribunal y ese reparo no es causal', 'Correcto. Art. 42: el juez de anulación no califica las valoraciones probatorias; la valoración de un dictamen no está entre las causales del art. 41.'),
  [('coadyuve el recurso por la causal de no practicar pruebas, porque valorar mal un dictamen equivale a negar la prueba solicitada por la empresa', 'La causal 5 es negar o no practicar una prueba, no valorarla de cierta manera.'),
   ('coadyuve el recurso, porque el recurso de anulación permite al Consejo de Estado revisar de nuevo todas las pruebas y fallar el fondo del asunto', 'La anulación no es una segunda instancia.'),
   ('pida al tribunal que repita el dictamen, porque el Ministerio Público puede exigir una nueva pericia aun después de proferido el laudo arbitral', 'Proferido el laudo, el tribunal solo aclara, corrige o adiciona; no reabre pruebas.')],
  'Ley 1563 de 2012, arts. 31, 41 y 42', lib='L1563', d=3, b=5, f='mejor', r='Anulación no es segunda instancia: no se discute cómo se valoraron las pruebas.'),

 MQ('M50q09', 'El mismo arbitraje de Pereira, con un hecho distinto: la empresa oficial pidió oportunamente un dictamen sobre los sobrecostos, el tribunal lo negó sin dar ninguna razón legal, la empresa interpuso reposición alegando la negativa y el tribunal la rechazó. El laudo se apoyó solo en la pericia del contratista. La Procuradora 22 Judicial II estudia si interviene en el recurso de anulación.',
   'Según el numeral 5 del artículo 41 de la Ley 1563 de 2012, la procuradora puede apoyar el recurso porque',
  ('se negó sin fundamento una prueba pedida a tiempo, se alegó en reposición y pudo incidir en la decisión, como lo exige la causal', 'Correcto. Concurren los tres elementos de la causal 5.'),
  [('el laudo valoró mal la pericia del contratista, y la causal 5 permite al juez de anulación revisar el peso que se le dio a cada prueba', 'Sigue siendo valoración; la causal 5 se refiere a negar o no practicar la prueba.'),
   ('todo laudo apoyado en una sola pericia es nulo, porque los tribunales con entidades públicas deben decretar al menos dos dictámenes', 'Requisito inexistente.'),
   ('la negativa a decretar pruebas es una causal que no requiere haber sido alegada antes, de modo que basta con invocarla en el recurso', 'La causal exige que se haya hecho valer en reposición.')],
  'Ley 1563 de 2012, arts. 41, num. 5, y 42', lib='L1563', d=3, b=5, f='contrastado', r='Prueba negada sin fundamento + reposición + incidencia = causal 5.'),

 MQ('M50q10', 'En un arbitraje en Bogotá entre una entidad nacional y un consorcio, la primera audiencia de trámite terminó el 15 de febrero de 2027. El pacto no fijó plazo. Las partes prorrogaron el término tres meses y no hubo suspensiones. El laudo se profirió el 10 de diciembre de 2027. El 22 de noviembre el Procurador 128 Judicial II había advertido por escrito al tribunal que el término estaba vencido. El laudo condena a la entidad.',
   'Conforme a los artículos 10, 35 y 41 de la Ley 1563 de 2012, la actuación más ajustada del procurador es',
  ('interponer anulación por haberse proferido el laudo después del término, pues lo alegó a tiempo ante el tribunal, como exige la causal 6', 'Correcto. Seis meses desde el 15 de febrero más tres de prórroga vencían a mediados de noviembre; el laudo del 10 de diciembre es extemporáneo y la causal se alegó oportunamente.'),
  [('aceptar el laudo, porque los términos arbitrales son orientadores y el tribunal conserva su competencia hasta que profiera la decisión final', 'Falso: el vencimiento del término hace cesar las funciones del tribunal (art. 35).'),
   ('interponer anulación por la causal 6 aunque nadie la haya alegado antes, porque el vencimiento del término es un vicio que no requiere alegación previa', 'Aquí sí se alegó, pero la razón es falsa: la causal 6 exige alegación oportuna ante el tribunal.'),
   ('pedir al tribunal una nueva prórroga de seis meses, porque las prórrogas pueden sumar hasta doce meses si las partes lo solicitan', 'Las prórrogas no pueden exceder seis meses en total y requieren solicitud de las partes.')],
  'Ley 1563 de 2012, arts. 10, 35, 41, num. 6, y 48', lib='L1563', d=3, b=4, f='calculo', r='Laudo tardío: causal 6, siempre que se haya alegado ante el tribunal.'),

 MQ('M50q11', 'En un arbitraje en Villavicencio entre una gobernación y un contratista, el término de seis meses va a vencer y las partes, por medio de sus apoderados con facultad expresa, piden una prórroga de ocho meses porque falta una inspección judicial. El tribunal pregunta la opinión de la Procuradora 94 Judicial II. La gobernación cambió de abogado en marzo.',
   'De acuerdo con el artículo 10 de la Ley 1563 de 2012, al dar su opinión sobre la solicitud, la procuradora debe señalar que',
  ('el tribunal solo puede prorrogar hasta seis meses en total, a solicitud de las partes, porque la ley limita la suma de las prórrogas', 'Correcto. Art. 10: prórrogas una o varias veces, sin que el total exceda seis meses, a solicitud de las partes o apoderados con facultad expresa.'),
  [('el tribunal puede conceder los ocho meses, porque el término arbitral se prorroga libremente cuando las partes lo piden de común acuerdo', 'Excede el límite legal de seis meses.'),
   ('no procede ninguna prórroga, porque en los arbitrajes con entidades públicas el término de seis meses es improrrogable por mandato legal', 'Falso: la ley permite prórrogas también con entidades públicas.'),
   ('la prórroga solo la puede conceder el Consejo de Estado, porque cuando hay entidad pública el término lo controla el juez de anulación', 'La prórroga la decide el tribunal a solicitud de las partes.')],
  'Ley 1563 de 2012, art. 10', lib='L1563', d=3, b=4, f='cuando', r='Prórroga arbitral: a pedido de las partes, hasta seis meses en total.'),

 MQ('M50q12', 'En un arbitraje en Cúcuta, un municipio demandado pide suspender el proceso hasta que la Fiscalía termine una investigación penal contra el exsecretario que firmó el contrato, porque «el resultado penal define si hubo sobrecostos». El contratista se opone. El Procurador 98 Judicial I para Asuntos Administrativos interviene. Faltan dos meses para que venza el término del proceso.',
   'Según el artículo 11 de la Ley 1563 de 2012, frente a la solicitud del municipio, el procurador debe sostener que',
  ('no procede la suspensión, porque el estatuto excluye la suspensión por prejudicialidad, y lo penal puede valorarse con las pruebas del proceso', 'Correcto. Art. 11: no hay suspensión por prejudicialidad; solo las causales que la ley enumera.'),
  [('procede la suspensión, porque toda investigación penal relacionada con el contrato obliga a detener el arbitraje hasta que haya sentencia penal', 'Contradice la exclusión expresa del art. 11.'),
   ('procede la suspensión si la pide el municipio, porque las entidades públicas pueden suspender el proceso arbitral sin el acuerdo del contratista', 'La suspensión por voluntad requiere solicitud conjunta de las partes.'),
   ('el tribunal debe declararse incompetente, porque la existencia de un posible delito excluye el asunto de la competencia de los árbitros', 'Lo penal es independiente; los aspectos patrimoniales siguen siendo arbitrables.')],
  'Ley 1563 de 2012, art. 11', lib='L1563', d=3, b=4, f='quepasa', r='En arbitraje no hay suspensión por prejudicialidad.'),

 MQ('M50q13', 'El Procurador 32 Judicial II para Asuntos Administrativos de Ibagué se entera por la prensa, en abril de 2027, de que hace dos meses se instaló un tribunal de arbitraje entre el departamento y un concesionario de transporte. El centro de arbitraje no informó a la Procuraduría la fecha de instalación. Las pretensiones superan 30.000 millones de pesos y ya se surtió la audiencia de conciliación.',
   'De acuerdo con el artículo 49 de la Ley 1563 de 2012, ante la falta de aviso del centro, lo más ajustado es que el procurador',
  ('pida al tribunal que lo reconozca y le dé acceso al expediente para actuar desde ese momento, porque la ley lo faculta cuando hay entidad pública', 'Correcto. El art. 49 faculta al MP para actuar en defensa del orden jurídico y del patrimonio público; el aviso es el medio para que pueda hacerlo, y su omisión no lo excluye.'),
  [('se abstenga de intervenir, porque el Ministerio Público solo puede actuar en el arbitraje si el centro lo informó antes de la audiencia de instalación', 'La facultad no depende de haber sido avisado; el aviso es un deber del centro.'),
   ('pida que se declare la nulidad de todo lo actuado, porque la falta de aviso a la Procuraduría vicia de pleno derecho el proceso arbitral', 'El art. 49 no establece esa sanción; la falta de aviso no está entre las causales de anulación.'),
   ('presente una tutela para que el centro repita la instalación, porque solo así puede el Ministerio Público hacerse parte en el proceso', 'Vía innecesaria: puede solicitar directamente su reconocimiento.')],
  'Ley 1563 de 2012, arts. 41 y 49', lib='L1563', d=3, b=5, f='quesigue', r='Sin aviso, el MP igual llega: pide reconocimiento y actúa desde ese momento.'),

 MQ('M50q14', 'En la audiencia de conciliación de un arbitraje en Santa Marta, el apoderado de un distrito ofrece pagar al contratista el 100 % de lo pedido, incluidos 900 millones de pesos por «obras adicionales» que no tienen orden escrita, acta de recibo ni soporte en el expediente. No presenta el acta del comité de conciliación. El contratista acepta. La Procuradora 159 Judicial II interviene.',
   'Con base en el artículo 24 de la Ley 1563 de 2012 y el artículo 2.2.4.3.1.2.2 del Decreto 1069 de 2015, la intervención más ajustada de la procuradora es',
  ('oponerse a que se apruebe el acuerdo, porque no hay decisión del comité de conciliación ni soporte de las obras, y se lesionaría el patrimonio público', 'Correcto. El MP puede intervenir activamente (art. 24); el comité decide la procedencia de la conciliación y el acuerdo debe tener respaldo probatorio.'),
  [('avalar el acuerdo, porque la voluntad de las partes ante el tribunal arbitral basta para que el acuerdo haga tránsito a cosa juzgada', 'El acuerdo de una entidad pública exige decisión del comité y no puede lesionar el patrimonio público.'),
   ('guardar silencio, porque en la audiencia de conciliación arbitral el Ministerio Público solo puede intervenir si se lo pide el tribunal', 'Falso: puede intervenir activamente.'),
   ('pedir que el acuerdo se remita a un juez administrativo para su aprobación, porque la conciliación arbitral con entidades sigue la Ley 2220', 'La conciliación dentro del arbitraje la aprueba el tribunal por auto (art. 24); el defecto aquí es de fondo.')],
  'Ley 1563 de 2012, art. 24; Decreto 1069 de 2015, art. 2.2.4.3.1.2.2', lib='L1563', d=3, b=5, f='mejor', r='Conciliación arbitral con el Estado: acta del comité y prueba; sin ellas, el MP se opone.'),
]

QS2 = [
 MQ('M50q15', 'Un contratista de interventoría radica en Neiva una demanda arbitral contra el departamento del Huila por el saldo de la liquidación de su contrato, que tiene cláusula compromisoria. El apoderado del departamento propone como excepción previa que «no se agotó la conciliación extrajudicial ante la Procuraduría, requisito de procedibilidad en las controversias contractuales». El tribunal pide concepto al Procurador 90 Judicial I Administrativo.',
   'De acuerdo con los artículos 92 y 93 de la Ley 2220 de 2022, el concepto más ajustado del procurador es que',
  ('la excepción no prospera, porque la conciliación extrajudicial no es necesaria para acudir a tribunales arbitrales en controversias de contratos estatales', 'Correcto. Art. 93 de la Ley 2220: no es necesaria para acudir ante tribunales arbitrales de contratos estatales; el art. 92 la exige ante el juez.'),
  [('la excepción prospera, porque la conciliación es requisito de procedibilidad de toda controversia contractual, se tramite ante un juez o ante un tribunal de árbitros', 'El art. 92 se refiere a las demandas ante la jurisdicción; el art. 93 excluye el arbitraje.'),
   ('la excepción prospera solo si el departamento demuestra que su comité de conciliación habría aprobado un acuerdo con el contratista', 'Requisito inventado; la conciliación previa no es exigible ante árbitros.'),
   ('el tribunal debe suspender el proceso y remitir a las partes a la Procuraduría para que agoten la conciliación antes de seguir', 'No hay suspensión por esa causa: la conciliación previa no se requiere.')],
  'Ley 2220 de 2022, arts. 92 y 93; Ley 1563 de 2012, art. 24', lib='L2220', d=3, b=3, f='quepasa', r='Ante el juez, conciliación previa; ante árbitros por contratos estatales, no.'),

 MQ('M50q16', 'Una sociedad demandó a un instituto descentralizado de Manizales ante un tribunal arbitral e invocó la cláusula compromisoria del contrato. Al contestar, el instituto no negó el pacto y se defendió en el fondo. En la primera audiencia de trámite nadie repuso el auto de competencia. Perdido el proceso, el nuevo jefe jurídico pide a la Procuradora 29 Judicial II que apoye la anulación porque «el contrato firmado no trae cláusula arbitral».',
   'Según los artículos 3 y 41 de la Ley 1563 de 2012, la respuesta más ajustada de la procuradora es que',
  ('la causal no es viable, porque el pacto se tuvo por probado al no negarse y la inexistencia del pacto exigía reposición contra el auto de competencia', 'Correcto. Parágrafo del art. 3: si una parte invoca el pacto y la otra no lo niega expresamente, se tiene por probado; además, la causal 1 exige reposición previa.'),
  [('la causal es viable, porque la inexistencia del pacto arbitral es un vicio absoluto que puede alegarse en cualquier tiempo y por cualquier sujeto interesado', 'La causal 1 exige haberse alegado por reposición, y aquí el pacto se tuvo por probado.'),
   ('la causal es viable solo si la procuradora la propone, porque el Ministerio Público no está sujeto a los requisitos previos de las causales', 'El parágrafo del art. 41 no exceptúa al Ministerio Público.'),
   ('el instituto debe demandar la nulidad del laudo ante el juez administrativo, porque sin cláusula escrita el tribunal no fue un juez sino un tercero', 'El laudo solo se impugna por anulación (o revisión), no por demanda de nulidad.')],
  'Ley 1563 de 2012, arts. 3, par., 30 y 41, par.', lib='L1563', d=3, b=5, f='mejor', r='Pacto invocado y no negado = probado; y la causal 1 exige reposición.'),

 MQ('M50q17', 'En un arbitraje en Tunja, una empresa industrial y comercial del Estado sostiene que el contrato de suministro que firmó es absolutamente nulo por objeto ilícito y que, por eso, «la cláusula compromisoria cae con el contrato y los árbitros no pueden decidir nada». El contratista responde que precisamente quiere que se discuta la validez. El Procurador 62 Judicial II Administrativo debe fijar posición en la primera audiencia de trámite.',
   'De acuerdo con el artículo 5 de la Ley 1563 de 2012, la posición más ajustada del procurador sobre la competencia es que',
  ('el tribunal es competente, porque la cláusula es autónoma y la invalidez del contrato puede someterse a los árbitros sin que afecte el pacto', 'Correcto. Art. 5: la inexistencia, ineficacia o invalidez del contrato no afecta la cláusula compromisoria y puede ser objeto del arbitraje.'),
  [('el tribunal es incompetente, porque la nulidad absoluta del contrato arrastra todas sus cláusulas, incluida la compromisoria', 'Contradice la autonomía del pacto arbitral.'),
   ('el tribunal solo puede decidir la nulidad si las partes firman antes un compromiso nuevo, porque la cláusula compromisoria original no cubre la validez del contrato', 'La cláusula autónoma ya permite discutir la validez.'),
   ('la nulidad absoluta solo puede declararla el juez administrativo, porque es un asunto de orden público excluido del arbitraje', 'La ley permite expresamente someter la validez del contrato a los árbitros.')],
  'Ley 1563 de 2012, arts. 4 y 5', lib='L1563', d=3, b=4, f='mejor', r='Autonomía del pacto: el contrato nulo no se lleva la cláusula.'),

 MQ('M50q18', 'Un municipio de Antioquia y un consorcio firmaron, un mes después del contrato de obra, un documento aparte titulado «acuerdo de arbitraje» que dice: «Las diferencias entre el municipio y el consorcio se resolverán por árbitros». No menciona ningún contrato y el municipio tiene otros tres contratos con el mismo consorcio. Un procurador judicial revisa el documento antes de la instalación.',
   'Según el artículo 4 de la Ley 1563 de 2012, el reparo principal del procurador es que la cláusula en documento separado',
  ('debe indicar en forma precisa el contrato al que se refiere, y este documento no lo identifica entre los varios contratos existentes', 'Correcto. Art. 4: la cláusula en documento separado debe expresar las partes y precisar el contrato.'),
  [('es inválida en todos los casos, porque la cláusula compromisoria solo puede pactarse dentro del mismo texto del contrato estatal al que accede', 'La ley admite el documento separado.'),
   ('debe estar autorizada por el concejo municipal, porque toda cláusula arbitral de un municipio requiere un acuerdo del concejo', 'Requisito que la ley no exige.'),
   ('debe otorgarse ante notario, porque la cláusula en documento separado es un negocio solemne que exige escritura pública', 'La ley no exige escritura pública.')],
  'Ley 1563 de 2012, arts. 3 y 4', lib='L1563', d=2, b=2, f='quepasa', r='Cláusula en documento aparte: partes y contrato precisos.'),

 MQ('M50q19', 'Ante el Tribunal Administrativo de Nariño cursa desde 2026 una demanda de controversias contractuales de un contratista contra el departamento. En 2027, las partes quieren llevar el litigio a un tribunal de arbitraje en Pasto mediante un compromiso. El contrato no tenía cláusula compromisoria. La Procuradora 37 Judicial II Administrativa, que actúa en el proceso, revisa el borrador del compromiso.',
   'Conforme al artículo 6 de la Ley 1563 de 2012 y al artículo 2.2.4.3.1.2.2 del Decreto 1069 de 2015, lo más ajustado es que la procuradora advierta que el compromiso',
  ('es posible aunque haya proceso, pero debe indicar ese proceso y el comité de conciliación del departamento debe decidir antes si acude a ese mecanismo', 'Correcto. El compromiso cabe con proceso en curso y debe indicarlo; el comité decide la procedencia de los medios alternativos.'),
  [('es imposible, porque una vez admitida la demanda por el juez administrativo las partes pierden la posibilidad de acudir a los árbitros', 'El compromiso procede aunque el conflicto ya esté ante un juez.'),
   ('es válido sin más requisitos, porque el gobernador como representante legal puede pactar el arbitraje sin decisión de ningún comité', 'La entidad debe pasar la decisión por su comité de conciliación.'),
   ('solo es posible si el tribunal administrativo lo aprueba por auto, porque el juez debe autorizar que el litigio salga de su despacho', 'La ley no exige autorización judicial; basta indicar el proceso en el compromiso.')],
  'Ley 1563 de 2012, art. 6; Decreto 1069 de 2015, art. 2.2.4.3.1.2.2', lib='L1563', d=3, b=4, f='quesigue', r='Compromiso con proceso en curso: se indica el proceso y decide el comité.'),

 MQ('M50q20', 'Un distrito de la costa y un contratista pactaron arbitraje sin decir cuántos árbitros habría. Las pretensiones del contratista equivalen a unos 900 SMMLV. El centro de arbitraje designa un solo árbitro «para ahorrar costos» y propone un abogado con dos años de experiencia. La Procuradora 12 Judicial II Administrativa asiste a la instalación. El laudo deberá ser en derecho.',
   'De acuerdo con los artículos 2 y 7 de la Ley 1563 de 2012, la objeción más ajustada de la procuradora es que',
  ('deben ser tres árbitros, porque el asunto es de mayor cuantía y el pacto calla, y cada uno debe reunir los requisitos de magistrado', 'Correcto. En silencio del pacto, tres árbitros salvo menor cuantía; mayor cuantía es más de 400 SMMLV; en derecho, requisitos de magistrado de tribunal superior.'),
  [('basta un árbitro, porque el centro puede fijar libremente el número de árbitros cuando el pacto no lo dice para reducir costos', 'En silencio, la ley fija tres, salvo menor cuantía.'),
   ('basta un árbitro, porque en todo arbitraje con entidades públicas el tribunal es unipersonal, sin importar la cuantía de las pretensiones', 'No existe esa regla.'),
   ('deben ser cinco árbitros, porque cuando interviene una entidad pública el número de árbitros se aumenta para garantizar imparcialidad', 'Confunde con el límite de cinco tribunales del art. 8.')],
  'Ley 1563 de 2012, arts. 2 y 7', lib='L1563', d=3, b=3, f='quien', r='Pacto mudo: tres árbitros, salvo menor cuantía (hasta 400 SMMLV).'),

 MQ('M50q21', 'En la instalación de un tribunal arbitral en Montería entre la gobernación y un concesionario, el Procurador 124 Judicial II revisa las declaraciones de los árbitros. Uno de ellos informa que hoy integra otros cinco tribunales en curso en los que es parte una entidad pública. Las partes dicen que «no les importa». El árbitro fue escogido por sorteo del centro.',
   'Según los artículos 8 y 16 de la Ley 1563 de 2012, frente a esa declaración del árbitro, lo más ajustado es que el procurador',
  ('advierta que ese árbitro no puede actuar, porque nadie puede ser árbitro a la vez en más de cinco tribunales en que intervenga una entidad pública', 'Correcto. Art. 8: tope de cinco tribunales simultáneos con entidad pública; el límite no lo dispensan las partes.'),
  [('acepte la designación, porque el límite de cinco tribunales solo se aplica a los secretarios de los tribunales y no a los árbitros que deciden el litigio', 'El límite cubre árbitros y secretarios.'),
   ('acepte la designación, porque las partes pueden renunciar al límite de tribunales simultáneos si lo manifiestan en la instalación', 'La regla protege el interés público, no es renunciable por las partes.'),
   ('pida que se reduzca su remuneración a la mitad, porque el exceso de tribunales simultáneos solo afecta el valor de los honorarios', 'No es una regla sobre honorarios.')],
  'Ley 1563 de 2012, arts. 8 y 16', lib='L1563', d=3, b=4, f='mejor', r='Máximo cinco tribunales simultáneos con entidad pública por árbitro o secretario.'),

 MQ('M50q22', 'Un municipio y un contratista de alumbrado público pactaron que un amigable componedor definiría las diferencias del contrato. El amigable componedor, ingeniero eléctrico, decidió en equidad que el municipio debía pagar 380 millones de pesos. El municipio quiere interponer «recurso de anulación de laudo» ante el Consejo de Estado y pide el concepto del Procurador 81 Judicial I Administrativo, que actuó en el trámite.',
   'Conforme a los artículos 59 y 60 de la Ley 1563 de 2012, el concepto más ajustado del procurador sobre ese recurso es que',
  ('la decisión no es un laudo arbitral sino la de un mandatario con efectos de transacción, por lo que no cabe el recurso de anulación de laudos', 'Correcto. El amigable componedor obra como mandatario y su decisión produce los efectos de la transacción; no es un laudo.'),
  [('procede el recurso de anulación ante el Consejo de Estado, porque la decisión del amigable componedor equivale a un laudo arbitral proferido en equidad', 'Confunde amigable composición con arbitraje.'),
   ('la decisión es nula, porque el amigable componedor debía ser abogado y fallar en derecho por haber una entidad pública', 'Salvo pacto, no necesita ser abogado y decide en equidad.'),
   ('la decisión no obliga al municipio, porque la amigable composición es una simple recomendación sin fuerza vinculante', 'La amigable composición define la controversia con fuerza vinculante.')],
  'Ley 1563 de 2012, arts. 59 a 61', lib='L1563', d=3, b=4, f='quepasa', r='Amigable composición: mandato con efectos de transacción, no laudo.'),

 MQ('M50q23', 'En el contrato de mantenimiento de una red de acueducto, una empresa oficial y su contratista pactaron acudir a amigable composición, sin decir cuántos componedores ni con qué criterio decidirían. La empresa propone tres abogados que fallen «en derecho estricto». El contratista propone un único ingeniero hidráulico. Un procurador judicial administrativo debe dar su opinión.',
   'Según los artículos 60 y 61 de la Ley 1563 de 2012, a falta de acuerdo entre la empresa y el contratista, la regla es que',
  ('habrá un solo amigable componedor, que no requiere ser abogado y decidirá en equidad, aunque puede usar reglas de derecho', 'Correcto. En silencio, uno; no tiene que ser abogado; salvo pacto, decide en equidad.'),
  [('habrá tres amigables componedores abogados, porque cuando es parte una entidad pública la decisión debe ser siempre en derecho', 'Esa regla es del arbitraje (art. 1), no de la amigable composición.'),
   ('habrá tantos componedores como partes, porque cada una designa al suyo para que defienda sus intereses ante la otra', 'El componedor es mandatario de ambas partes; en silencio, es uno.'),
   ('el contrato debe ir al juez, porque sin fijar número y criterio la cláusula de amigable composición es ineficaz', 'La ley suple el silencio de las partes.')],
  'Ley 1563 de 2012, arts. 60 y 61', lib='L1563', d=2, b=2, f='quepasa', r='Amigable componedor: uno, no necesariamente abogado, en equidad.'),

 MQ('M50q24', 'En un proceso de reparación directa ante el Juzgado 3 Administrativo de Valledupar, el apoderado del municipio presenta con la familia demandante un escrito de transacción por 250 millones de pesos y pide terminar el proceso. Anexa su poder general, pero no la autorización del alcalde ni el acta del comité de conciliación. La Procuradora 185 Judicial I Administrativa interviene.',
   'Con base en el artículo 176 del CPACA y el artículo 2.2.4.3.1.2.2 del Decreto 1069 de 2015, la intervención más ajustada de la procuradora es',
  ('pedir que no se acepte la transacción, porque requiere autorización previa, expresa y escrita del alcalde y la decisión del comité de conciliación', 'Correcto. Art. 176 CPACA: la transacción exige las mismas formalidades del allanamiento; el comité decide la procedencia de los mecanismos alternativos.'),
  [('pedir que se acepte, porque el poder general del abogado incluye la facultad de transigir en nombre del municipio sin otros requisitos', 'El CPACA exige autorización expresa y escrita del representante.'),
   ('pedir que se acepte, porque la transacción es un contrato entre las partes en el que el juez y el Ministerio Público no pueden intervenir', 'El juez verifica los requisitos para terminar el proceso y el MP vela por el patrimonio público.'),
   ('pedir que se remita la transacción al Consejo de Estado, porque los acuerdos de las entidades territoriales necesitan aprobación de ese tribunal', 'No existe esa aprobación.')],
  'Ley 1437 de 2011, art. 176; Decreto 1069 de 2015, art. 2.2.4.3.1.2.2', lib='L1437P2', d=3, b=4, f='mejor', r='Transacción en el proceso: autorización escrita del representante y comité.'),

 MQ('M50q25', 'Un departamento firmó en junio de 2027 una transacción con un contratista: pagaría 600 millones de pesos para «precaver el litigio» por la liquidación del contrato. Ninguno de los dos sabía que en mayo había quedado ejecutoriada una sentencia del Consejo de Estado que ya había definido esa liquidación a favor del departamento. El Procurador 46 Judicial II Administrativo conoce el caso.',
   'De acuerdo con los artículos 2469 y 2475 a 2478 del Código Civil, la conclusión más ajustada es que la transacción',
  ('es nula, porque se celebró sobre un litigio ya terminado por sentencia ejecutoriada que las partes ignoraban, y debe pedirse que no se pague', 'Correcto. Es nula la transacción de un litigio ya terminado por sentencia ejecutoriada que se ignoraba.'),
  [('es válida, porque produce efectos de cosa juzgada y prevalece sobre la sentencia del Consejo de Estado por ser posterior', 'La transacción no puede recaer sobre un litigio ya decidido que se ignoraba.'),
   ('es válida, porque solo es nula la transacción celebrada con títulos falsificados o con violencia contra una de las partes', 'El Código Civil prevé otras causas de nulidad, como esta.'),
   ('es anulable solo por el contratista, porque la sentencia favoreció al departamento y este no puede alegar a su favor un error que también cometió', 'La nulidad protege a la parte que ignoraba la sentencia; aquí el departamento paga lo que no debe.')],
  'Código Civil, arts. 2469 y 2475 a 2478', lib='CCTRANS', d=3, b=4, f='quepasa', r='Transacción sobre litigio ya fallado y que se ignoraba: nula.'),

 MQ('M50q26', 'Un conductor de una empresa oficial de transporte de Armenia atropelló a un peatón. La empresa y la víctima firmaron una transacción por los perjuicios. Luego el defensor del conductor pide archivar la investigación penal «porque la víctima ya transigió». La Procuradora 113 Judicial II Penal actúa en el proceso.',
   'Según el artículo 2472 del Código Civil, frente a la solicitud de archivo, la posición más ajustada de la procuradora es que',
  ('la transacción recae sobre la acción civil del delito, pero deja intacta la acción penal, que el juez debe decidir según las reglas penales', 'Correcto. Se puede transigir la acción civil que nace del delito, sin perjuicio de la acción penal.'),
  [('la transacción extingue la acción penal, porque la víctima renunció a todo reclamo derivado de los hechos al firmarla', 'La transacción no dispone de la acción penal.'),
   ('la transacción es nula, porque la acción civil que nace de un delito no puede ser objeto de ninguna transacción entre particulares', 'El art. 2472 permite expresamente transigirla.'),
   ('la transacción obliga al juez penal a absolver, porque produce efectos de cosa juzgada respecto de todos los que intervinieron en los hechos', 'La transacción solo surte efecto entre los contratantes (art. 2484).')],
  'Código Civil, arts. 2472 y 2484', lib='CCTRANS', d=3, b=3, f='quepasa', r='Se transige lo civil del delito; lo penal sigue.'),

 MQ('M50q27', 'Un año después de ejecutoriado un laudo que condenó a la Agencia Nacional de Infraestructura a pagar a un concesionario, aparecen pruebas de que un perito del proceso fue condenado por falso testimonio por su dictamen. La Procuraduría Delegada estudia el recurso de revisión. Un asesor sostiene que «la revisión de laudos la decide siempre la Sala Civil de la Corte Suprema».',
   'Conforme a los artículos 45 y 46 de la Ley 1563 de 2012, la respuesta correcta es que la revisión de este laudo',
  ('la conoce la Sección Tercera del Consejo de Estado, porque intervino una entidad pública, y procede por las causales del estatuto procesal', 'Correcto. Art. 46: con entidad pública, anulación y revisión van al Consejo de Estado, Sección Tercera.'),
  [('la conoce la Sala Civil de la Corte Suprema de Justicia, porque esa Corte decide la revisión de todos los laudos sin importar quiénes fueron las partes del arbitraje', 'Esa es la regla general, que cambia cuando interviene una entidad pública.'),
   ('no procede, porque contra los laudos arbitrales solo cabe el recurso extraordinario de anulación y nunca el recurso de revisión', 'El art. 45 prevé la revisión contra el laudo.'),
   ('la conoce el mismo tribunal arbitral, que debe reinstalarse para revisar su propio laudo con las nuevas pruebas que aparecieron', 'El tribunal cesó en sus funciones; la revisión es judicial.')],
  'Ley 1563 de 2012, arts. 45 y 46', lib='L1563', d=3, b=4, f='quien', r='Revisión con entidad pública: Consejo de Estado, Sección Tercera.'),

 MQ('M50q28', 'El Consejo de Estado anuló un laudo entre un departamento y un contratista porque se profirió después del término legal, causal que el Ministerio Público había alegado ante el tribunal. La sentencia de anulación quedó ejecutoriada el 10 de mayo de 2027. El contratista pregunta si perdió su reclamación, cuya prescripción vencía en marzo de 2027. Un procurador judicial administrativo responde.',
   'Según los artículos 43 y 44 de la Ley 1563 de 2012, la respuesta más ajustada del procurador es que el contratista',
  ('puede convocar un nuevo tribunal, y la prescripción se tiene por interrumpida si lo pide dentro de los tres meses siguientes a la ejecutoria', 'Correcto. Anulado por las causales 3 a 7, se puede convocar un nuevo tribunal; si se pide dentro de tres meses desde la ejecutoria, la prescripción se tiene por interrumpida.'),
  [('perdió la reclamación, porque la anulación del laudo deja sin efecto la demanda arbitral y la prescripción ya se había cumplido en marzo de 2027', 'La ley protege la interrupción si se acude dentro de los tres meses.'),
   ('debe esperar a que el Consejo de Estado remita el expediente al juez competente, porque así ocurre con todas las causales', 'La remisión al juez opera con las causales 1 y 2; con la 6 se convoca un nuevo tribunal.'),
   ('puede pedir al Consejo de Estado que decida el fondo, porque al anular el laudo el juez de anulación asume la controversia', 'El juez de anulación no decide el fondo.')],
  'Ley 1563 de 2012, arts. 41, num. 6, 43 y 44', lib='L1563', d=3, b=4, f='quesigue', r='Anulado por las causales 3 a 7: nuevo tribunal dentro de tres meses.'),
]

FICHAS = [
 C('¿Cuándo debe ser en derecho el laudo?', 'Cuando interviene una entidad pública o quien desempeñe funciones administrativas y la controversia surge de un contrato estatal, aunque el pacto diga otra cosa.', 'Ley 1563, art. 1'),
 C('¿Qué no pueden decidir los árbitros en contratos estatales?', 'La legalidad de los actos dictados en ejercicio de poderes excepcionales (caducidad, terminación, modificación e interpretación unilaterales); sí sus efectos económicos.', 'C-1436 de 2000; Ley 1563, art. 1'),
 C('¿Qué recurso cabe contra el auto que asume competencia?', 'Solo reposición; y sin ella no pueden alegarse después las causales 1, 2 y 3 de anulación.', 'Ley 1563, arts. 30 y 41, par.'),
 C('¿Cuánto dura el proceso arbitral sin plazo pactado?', 'Seis meses desde que termina la primera audiencia de trámite; prórrogas a pedido de las partes, sin exceder seis meses en total.', 'Ley 1563, art. 10'),
 C('¿Hay suspensión por prejudicialidad en el arbitraje?', 'No. Solo por solicitud conjunta (máx. 120 días), impedimento o recusación y falta de un árbitro.', 'Ley 1563, art. 11'),
 C('¿Cuál es el término del recurso de anulación y ante quién se presenta?', 'Treinta días desde la notificación del laudo o de la providencia que resuelve su aclaración, corrección o adición; ante el tribunal arbitral y sustentado.', 'Ley 1563, art. 40'),
 C('¿Quién decide la anulación y la revisión?', 'Regla general: Sala Civil del tribunal superior (anulación) y Sala Civil de la Corte Suprema (revisión). Con entidad pública: Consejo de Estado, Sección Tercera, ambas.', 'Ley 1563, art. 46'),
 C('¿Suspende el recurso de anulación el cumplimiento del laudo?', 'No, salvo que la entidad pública condenada solicite la suspensión.', 'Ley 1563, art. 42'),
 C('¿Qué pasa si prospera la anulación?', 'Causales 1 y 2: el expediente va al juez competente. Causales 3 a 7: se puede convocar nuevo tribunal (prescripción interrumpida si se pide en tres meses). Causales 8 y 9: se corrige o adiciona.', 'Ley 1563, arts. 43 y 44'),
 C('¿En qué funda su actuación el Ministerio Público en el arbitraje?', 'Está facultado para actuar en arbitrajes y amigables composiciones con entidad pública, en defensa del orden jurídico, el patrimonio público y los derechos fundamentales; puede intervenir activamente en la conciliación.', 'Ley 1563, arts. 24 y 49'),
 C('¿Qué es la amigable composición?', 'Las partes delegan en un tercero, mandatario suyo, la definición vinculante de una controversia contractual de libre disposición; su decisión tiene efectos de transacción y, salvo pacto, se funda en la equidad.', 'Ley 1563, arts. 59 y 60'),
 C('¿Qué requiere una entidad para transigir en un proceso contencioso?', 'Autorización previa, expresa y escrita del ministro, jefe de departamento, gobernador o alcalde (o de quien la represente), y la decisión del comité de conciliación.', 'CPACA, art. 176; D. 1069 de 2015'),
 C('¿Hay que conciliar antes de ir a un tribunal arbitral por un contrato estatal?', 'No: la conciliación extrajudicial no es necesaria para acudir a tribunales arbitrales de contratos estatales, aunque sí es requisito ante el juez.', 'Ley 2220, arts. 92 y 93'),
]

PACK = MOD('M50', '50', 'Arbitramento, amigable composición y otros mecanismos alternativos',
  'Ley 1563 de 2012 con el Estado como parte: pacto arbitral, proceso, intervención del Ministerio Público, recurso de anulación y revisión; amigable composición, transacción y su relación con la conciliación',
  '#F4EDE4', 'oficial', [7, 2],
  'Funciones 7 y 2 de la OPEC: intervención del Ministerio Público en los procesos arbitrales y en los mecanismos alternativos en que es parte una entidad pública, en defensa del orden jurídico y del patrimonio público', 2,
  LECCIONES, MAPA, QS1 + QS2, FICHAS)

EX = {
'M50q01': '''**La regla.** El artículo 1 de la Ley 1563 de 2012 permite laudos en derecho, en equidad o técnicos, pero fija una excepción: cuando interviene una entidad pública o quien desempeñe funciones administrativas y la controversia surge de un contrato estatal, el laudo debe proferirse en derecho.

**Interpretación.** Es una norma imperativa que limita la autonomía de la voluntad: la cláusula sigue valiendo como pacto arbitral, pero el criterio de decisión pactado («equidad») se tiene por no escrito y lo reemplaza el derecho.

**En este caso.** La gobernación es entidad pública y la disputa por mayores cantidades nace de un contrato de obra estatal. El procurador debe pedir en la primera audiencia de trámite que el tribunal deje claro que fallará en derecho; así evita, además, un laudo anulable por la causal 7 del art. 41 (fallar en equidad debiendo ser en derecho).

**Las trampas.** Creer que la cláusula entera es nula (el pacto se mantiene), o que la complejidad técnica autoriza un laudo técnico cuando la ley exige uno en derecho.''',
'M50q02': '''**La regla.** El tribunal decide sobre su propia competencia en la primera audiencia de trámite, por auto que solo admite reposición (Ley 1563, art. 30). Las causales 1, 2 y 3 de anulación solo pueden invocarse si se hicieron valer por reposición contra ese auto (art. 41, par.). La C-1436 de 2000 excluyó de los árbitros el juicio de legalidad de los actos dictados en ejercicio de poderes excepcionales.

**Interpretación.** El control de legalidad de la caducidad es exclusivo de la jurisdicción contenciosa; los árbitros solo pueden decidir los efectos económicos (art. 1). Si el tribunal asume competencia sobre la legalidad, hay falta de competencia (causal 2), y esa causal se pierde si no se repone a tiempo.

**En este caso.** La procuradora debe reponer ya el auto en cuanto asumió competencia sobre la nulidad de la resolución de caducidad. Es la única forma de conservar el cargo para un eventual recurso de anulación.

**Las trampas.** Esperar al laudo (la causal ya no podrá alegarse), pedir suspensión por prejudicialidad (no existe en arbitraje, art. 11) o «apelar» el auto (solo cabe reposición).''',
'M50q03': '''**La regla.** El recurso de anulación se interpone ante el tribunal arbitral dentro de los 30 días siguientes a la notificación del laudo (Ley 1563, art. 40). Con entidad pública lo decide la Sección Tercera del Consejo de Estado (art. 46). El art. 43 prevé el recurso interpuesto por el Ministerio Público y lo exonera de la condena en costas si no prospera; el art. 49 lo faculta para actuar en defensa del orden jurídico y del patrimonio público.

**Interpretación.** El Ministerio Público no depende de la voluntad de la entidad: su legitimación es propia. Como repuso a tiempo el auto de competencia, la causal 2 (falta de competencia) está disponible.

**En este caso.** El laudo juzgó la legalidad de un acto de caducidad, materia excluida por la C-1436 de 2000. La procuradora debe interponer y sustentar la anulación ante el tribunal, aunque el alcalde no quiera recurrir. Comparado con el caso anterior, aquí la reposición previa abre la puerta que allá se cerraba.

**Las trampas.** Pensar que solo la parte vencida recurre, radicar en la Sala Civil del tribunal superior o intentar una nulidad simple contra el laudo.''',
'M50q04': '''**La regla.** El recurso de anulación se interpone dentro de los 30 días siguientes a la notificación del laudo **o de la providencia que resuelva sobre su aclaración, corrección o adición** (Ley 1563, art. 40). Los términos de días en la ley son hábiles (Ley 4 de 1913, art. 62).

**Interpretación.** Si se pide aclaración, el término se cuenta desde la notificación del auto que la resuelve, no desde el laudo.

**Paso a paso.** 1) Auto de aclaración notificado el lunes 6 de septiembre de 2027. 2) El término corre desde el martes 7. 3) Se excluyen sábados, domingos y el lunes festivo 18 de octubre (traslado del 12 de octubre). 4) El día hábil número 30 es el martes 19 de octubre de 2027.

**En este caso.** El último día es el 19 de octubre de 2027. Si se hubiera contado desde el laudo (23 de agosto), el término habría terminado el 4 de octubre; por eso la ESE se equivoca.

**Las trampas.** Contar desde el laudo, contar días calendario (6 de octubre) o computar como hábil el festivo del 18 de octubre.''',
'M50q05': '''**La regla.** El recurso de anulación se interpone por escrito y sustentado ante el tribunal arbitral (Ley 1563, art. 40). La regla general de competencia es la Sala Civil del tribunal superior del lugar del arbitraje, pero si interviene una entidad pública o quien desempeñe funciones administrativas, conoce la Sección Tercera de la Sala de lo Contencioso Administrativo del Consejo de Estado (art. 46).

**Interpretación.** Son dos datos distintos: dónde se radica (ante el propio tribunal arbitral, que remite el expediente) y quién decide (el juez de anulación). La presencia de una ESE, entidad pública, desplaza la competencia hacia el Consejo de Estado.

**En este caso.** El abogado del proveedor erró dos veces: radicó directamente ante un juez y escogió la Sala Civil. El procurador debe advertir que el recurso se presenta ante el tribunal arbitral, dentro de los 30 días, para que lo decida la Sección Tercera.

**Las trampas.** Aplicar la regla general sin mirar las partes, enviar el recurso al Tribunal Administrativo del Cauca o confundir la anulación con la revisión ante la Corte Suprema.''',
'M50q06': '''**La regla.** Según el art. 46 de la Ley 1563, la anulación corresponde a la Sala Civil del tribunal superior del distrito judicial del lugar donde funcionó el tribunal arbitral, y la revisión a la Sala Civil de la Corte Suprema de Justicia; solo cuando interviene una entidad pública o quien ejerce funciones administrativas ambas pasan al Consejo de Estado.

**Interpretación.** El criterio es subjetivo y se mira en el arbitraje concreto: quién fue parte en él, no con quién contratan las partes en otros negocios.

**En este caso.** El suministro fue entre dos sociedades comerciales sin funciones administrativas. Por eso la anulación la decide la Sala Civil del Tribunal Superior de Popayán. Al compararlo con el caso anterior (ESE como parte), se ve que basta el cambio de una parte para que cambie el juez de anulación.

**Las trampas.** Atraer la competencia al Consejo de Estado porque una parte contrata con el Estado en otros negocios, enviar la anulación a la Corte Suprema (que conoce la revisión) o tramitarla como proceso ordinario ante un juez civil del circuito.''',
'M50q07': '''**La regla.** La interposición y el trámite del recurso de anulación no suspenden el cumplimiento del laudo, salvo que la entidad pública condenada solicite la suspensión (Ley 1563, art. 42).

**Interpretación.** La suspensión es una prerrogativa de la entidad pública condenada que se activa a petición suya; no opera de oficio ni por el solo hecho de recurrir. Para los particulares la regla es la ejecución inmediata.

**En este caso.** El municipio recurrió, pero no pidió la suspensión, de modo que el contratista puede ejecutar el laudo. El procurador debe responder al alcalde que el recurso por sí solo no frena el cobro y que, si la entidad quiere evitarlo, debe solicitar la suspensión en el trámite del recurso.

**Las trampas.** Suponer una suspensión automática, exigir una caución que la ley no impone a la entidad pública o imaginar que el laudo necesita confirmación del Consejo de Estado para ejecutarse.''',
'M50q08': '''**La regla.** El juez de anulación no se pronuncia sobre el fondo de la controversia ni califica o modifica los criterios, motivaciones, valoraciones probatorias o interpretaciones del tribunal arbitral (Ley 1563, art. 42). Las causales son taxativas (art. 41) y el recurso por causales distintas se rechaza de plano.

**Interpretación.** La anulación es un control de errores de procedimiento y de límites del poder arbitral, no una segunda instancia. La causal 5 se refiere a negar una prueba o dejar de practicarla, no a cómo se apreció.

**En este caso.** La empresa tuvo el dictamen, lo contradijo y aportó su propia experticia; el reparo es que el tribunal le creyó más al perito del contratista. Eso es valoración probatoria. La procuradora no debe coadyuvar ese cargo, aunque puede revisar si existe otra causal real.

**Las trampas.** Disfrazar la valoración como prueba no practicada, pedir que el Consejo de Estado vuelva a pesar las pruebas o pretender una nueva pericia después del laudo.''',
'M50q09': '''**La regla.** Causal 5 del art. 41 de la Ley 1563: haberse negado el decreto de una prueba pedida oportunamente o haberse dejado de practicar una decretada, sin fundamento legal, siempre que se hubiere invocado por la parte en el recurso de reposición contra el auto que la negó y que pudiera tener incidencia en la decisión.

**Interpretación.** Son tres elementos acumulativos: negativa sin fundamento legal de una prueba pedida a tiempo, alegación en reposición e incidencia posible en el laudo. No basta uno solo.

**En este caso.** A diferencia del caso anterior, la empresa no se queja de la valoración: el tribunal le negó el dictamen sin razón legal, la empresa lo alegó en reposición y el laudo se apoyó solo en la pericia contraria, de modo que la prueba podía cambiar el resultado. La procuradora puede apoyar el recurso por la causal 5.

**Las trampas.** Confundir esta causal con la valoración probatoria, inventar un mínimo de dictámenes o creer que la causal no exige alegación previa.''',
'M50q10': '''**La regla.** Sin plazo pactado, el proceso dura seis meses desde que termina la primera audiencia de trámite; las prórrogas, a solicitud de las partes, no pueden superar seis meses en total (Ley 1563, art. 10). El tribunal cesa al vencer el término (art. 35). La causal 6 de anulación (laudo después del término) solo procede si se alegó oportunamente ante el tribunal (art. 41, par.).

**Interpretación.** Los términos en meses se cuentan por el calendario; si el último día es inhábil, el término se extiende al siguiente día hábil.

**Paso a paso.** 1) Primera audiencia de trámite terminada el 15 de febrero de 2027. 2) Seis meses: 15 de agosto de 2027, domingo, y el lunes 16 es festivo, así que el término inicial llega al martes 17 de agosto. 3) Prórroga de tres meses: el término se extiende hasta mediados de noviembre (a más tardar el 17 de noviembre de 2027). 4) No hubo suspensiones. 5) El laudo del 10 de diciembre es extemporáneo.

**En este caso.** El procurador alegó el vencimiento por escrito el 22 de noviembre, antes del laudo, así que la causal 6 está disponible: debe interponer la anulación.

**Las trampas.** Creer que el tribunal conserva competencia hasta fallar, sostener que la causal 6 no exige alegación previa o pedir prórrogas que excedan seis meses.''',
'M50q11': '''**La regla.** El término del proceso arbitral puede prorrogarse una o varias veces, sin que el total de las prórrogas exceda seis meses, a solicitud de las partes o de sus apoderados con facultad expresa para ello (Ley 1563, art. 10).

**Interpretación.** La prórroga no es libre: la ley fija un tope objetivo que protege la temporalidad de la justicia arbitral, y ese tope no lo amplía el acuerdo de las partes. La facultad expresa del apoderado es requisito de forma.

**En este caso.** La solicitud viene de apoderados con facultad expresa, lo que es correcto, pero pide ocho meses. La procuradora debe advertir que el tribunal solo puede conceder hasta seis meses en total, y planear la inspección judicial dentro de ese límite.

**Las trampas.** Creer que el acuerdo de las partes permite superar el tope, que con entidades públicas el término es improrrogable o que la prórroga la decide el juez de anulación.''',
'M50q12': '''**La regla.** El art. 11 de la Ley 1563 enumera las causas de suspensión del proceso arbitral (solicitud conjunta de las partes hasta 120 días en total, impedimento o recusación, falta de un árbitro) y dispone expresamente que no habrá suspensión por prejudicialidad.

**Interpretación.** El legislador quiso que el término corto del arbitraje no quede atado a otros procesos. Lo que se discuta en otra jurisdicción puede llegar al arbitraje como prueba, pero no detiene el trámite.

**En este caso.** El municipio pide suspender hasta que termine la investigación penal contra el exsecretario. El procurador debe sostener que no procede: la ley excluye la prejudicialidad y la suspensión voluntaria exige solicitud conjunta, que no existe porque el contratista se opone. Los aspectos patrimoniales del contrato siguen siendo arbitrables.

**Las trampas.** Creer que toda investigación penal obliga a suspender, que la entidad pública puede suspender sola o que un posible delito saca el asunto de la competencia de los árbitros.''',
'M50q13': '''**La regla.** El Ministerio Público está facultado para actuar en los procesos arbitrales en que intervenga una entidad pública o quien desempeñe funciones administrativas, en defensa del orden jurídico, del patrimonio público y de los derechos fundamentales; el centro de arbitraje debe informar a la PGN la fecha de instalación del tribunal (Ley 1563, art. 49).

**Interpretación.** El aviso es un deber del centro que sirve para que el Ministerio Público pueda actuar; su omisión no extingue la facultad legal de intervenir ni la condiciona. La ley tampoco convierte la falta de aviso en causal de anulación.

**En este caso.** Hay un departamento como parte y pretensiones muy altas. El procurador debe presentarse ante el tribunal, pedir que lo reconozca, acceder al expediente y actuar desde ese momento, sin pretender reabrir lo surtido.

**Las trampas.** Creer que sin aviso previo no puede intervenir, pedir una nulidad que la ley no prevé o acudir a una tutela innecesaria.''',
'M50q14': '''**La regla.** En la audiencia de conciliación del proceso arbitral, el Ministerio Público y la Agencia Nacional de Defensa Jurídica del Estado pueden intervenir activamente; el acuerdo aprobado por auto hace tránsito a cosa juzgada (Ley 1563, art. 24). El comité de conciliación de la entidad decide, en cada caso, sobre la procedencia de la conciliación o de cualquier otro medio alternativo (Decreto 1069 de 2015, art. 2.2.4.3.1.2.2).

**Interpretación.** Como el acuerdo aprobado tiene efectos de cosa juzgada, el control debe hacerse antes de la aprobación: decisión del comité y respaldo probatorio de lo que se reconoce.

**En este caso.** El distrito ofrece pagar el 100 %, incluidos 900 millones por obras sin orden escrita, sin acta de recibo y sin decisión del comité. La procuradora debe oponerse a la aprobación por falta de decisión del comité y de soporte, porque el acuerdo lesionaría el patrimonio público.

**Las trampas.** Creer que basta la voluntad de las partes, que el Ministerio Público solo habla si lo invitan o que el acuerdo debe ir a un juez administrativo: lo aprueba el tribunal, y el defecto aquí es de fondo.''',
'M50q15': '''**La regla.** Cuando los asuntos son conciliables, la conciliación extrajudicial es requisito de procedibilidad de las demandas de nulidad y restablecimiento del derecho, reparación directa y controversias contractuales (Ley 2220 de 2022, art. 92). Pero no es necesaria para acudir ante tribunales arbitrales encargados de resolver controversias derivadas de contratos estatales (art. 93).

**Interpretación.** El requisito de procedibilidad se dirige a la demanda ante la jurisdicción contenciosa. El arbitraje tiene su propia audiencia de conciliación dentro del proceso (Ley 1563, art. 24), donde puede intervenir el Ministerio Público.

**En este caso.** El contratista acudió al tribunal arbitral pactado. La excepción del departamento no prospera, y el procurador debe conceptuar así; la oportunidad de conciliar llegará en la audiencia de conciliación del arbitraje.

**Las trampas.** Extender el art. 92 al arbitraje, inventar requisitos sobre el comité como condición de la demanda arbitral o pedir que el tribunal suspenda el proceso para conciliar.''',
'M50q16': '''**La regla.** Si en la demanda o en su contestación una parte invoca el pacto arbitral y la otra no lo niega expresamente ante los árbitros, se entiende válidamente probada su existencia (Ley 1563, art. 3, par.). Además, la causal 1 de anulación (inexistencia, invalidez o inoponibilidad del pacto) solo se puede invocar si se hizo valer por reposición contra el auto de asunción de competencia (art. 41, par.).

**Interpretación.** La conducta procesal crea el pacto como hecho probado, y la falta de reposición cierra la causal. Son dos barreras independientes, y aquí operan ambas.

**En este caso.** El instituto contestó sin negar el pacto y nadie repuso el auto de competencia. La procuradora debe explicar que el cargo no es viable; el Ministerio Público tampoco está exento de esa carga.

**Las trampas.** Tratar la inexistencia del pacto como vicio alegable en cualquier tiempo, creer que el Ministerio Público escapa a los requisitos del parágrafo o pensar que el laudo se ataca con una demanda de nulidad.''',
'M50q17': '''**La regla.** La cláusula compromisoria es autónoma respecto del contrato: la inexistencia, ineficacia o invalidez del contrato no la afecta, y pueden someterse a arbitraje los procesos en que se debata la existencia, eficacia o validez del contrato (Ley 1563, art. 5).

**Interpretación.** La autonomía impide que una parte bloquee el arbitraje alegando la nulidad del contrato. Los árbitros pueden declarar nulo el contrato y, aun así, su decisión es válida.

**En este caso.** La empresa estatal alega nulidad absoluta por objeto ilícito para negar la competencia. El procurador debe sostener que el tribunal es competente para decidir la validez. En el fondo, si hay objeto ilícito, puede pedir que se declare la nulidad, de modo que la defensa del orden jurídico se hace dentro del arbitraje.

**Las trampas.** Afirmar que la nulidad arrastra la cláusula, exigir un compromiso nuevo para discutir la validez o reservar la nulidad absoluta al juez administrativo.''',
'M50q18': '''**La regla.** La cláusula compromisoria puede formar parte del contrato o constar en documento separado; en este último caso, el documento debe expresar el nombre de las partes e indicar en forma precisa el contrato al que se refiere (Ley 1563, art. 4).

**Interpretación.** La precisión evita que un pacto genérico se extienda a negocios que las partes no quisieron someter a árbitros, lo que implicaría renunciar sin querer a la jurisdicción.

**En este caso.** El documento nombra a las partes, pero no identifica ningún contrato, y existen cuatro contratos entre ellas. Ese es el reparo principal: hay que precisar el contrato. Si no se hace, el pacto puede ser atacado y, con él, la competencia del tribunal.

**Las trampas.** Creer que el documento separado nunca vale o inventar requisitos como la autorización del concejo o la escritura pública.''',
'M50q19': '''**La regla.** El compromiso es el negocio por el cual las partes someten a árbitros un conflicto presente, aun cuando esté en conocimiento de una autoridad judicial; debe indicar las partes y las controversias y, si hay proceso en curso, identificarlo (Ley 1563, arts. 3 y 6). El comité de conciliación decide sobre la procedencia de la conciliación o de cualquier otro medio alternativo de solución de conflictos (Decreto 1069 de 2015, art. 2.2.4.3.1.2.2).

**Interpretación.** El proceso judicial en curso no impide el compromiso. Lo que sí exige la entidad pública es una decisión institucional: la del comité de conciliación sobre si conviene acudir a ese mecanismo.

**En este caso.** La procuradora debe advertir que el compromiso es posible, que debe indicar el proceso que cursa en el Tribunal Administrativo de Nariño y que el departamento necesita la decisión previa de su comité.

**Las trampas.** Creer que la admisión de la demanda cierra la vía arbitral, suponer que el gobernador puede pactar sin pasar por el comité o exigir aprobación judicial del compromiso.''',
'M50q20': '''**La regla.** El número de árbitros es impar; si nada se dice, serán tres, salvo en los procesos de menor cuantía, en los que habrá uno solo (Ley 1563, art. 7). El arbitraje es de mayor cuantía cuando las pretensiones superan 400 SMMLV (art. 2). En el arbitraje en derecho el árbitro debe reunir al menos los requisitos para ser magistrado de tribunal superior de distrito judicial (art. 7).

**Interpretación.** El número de árbitros y sus calidades son garantías del debido proceso. No dependen de la comodidad del centro ni de los costos.

**En este caso.** Las pretensiones equivalen a unos 900 SMMLV: es de mayor cuantía. Como el pacto calla, el tribunal debe ser de tres árbitros, y cada uno debe cumplir las calidades de magistrado de tribunal. La procuradora debe objetar la designación unipersonal; un tribunal mal integrado arriesga la causal 3 de anulación.

**Las trampas.** Dejar el número a criterio del centro, inventar tribunales unipersonales para entidades o confundir el número de árbitros con el tope de cinco tribunales simultáneos.''',
'M50q21': '''**La regla.** Nadie puede actuar simultáneamente como árbitro o secretario en más de cinco tribunales en que intervenga como parte una entidad pública o quien ejerza funciones administrativas (Ley 1563, art. 8). A árbitros y secretarios se les aplican también las inhabilidades, prohibiciones y conflictos de intereses del régimen legal, y las del CPACA si es parte el Estado (art. 16).

**Interpretación.** El tope busca dedicación, transparencia e independencia en los arbitrajes con el Estado. Protege el interés público, por lo que no queda a disposición de las partes.

**En este caso.** El árbitro ya integra cinco tribunales con entidades públicas; este sería el sexto. El procurador debe advertir que no puede actuar en este tribunal y pedir que se le reemplace, aunque las partes digan que no les importa.

**Las trampas.** Limitar la regla a los secretarios, creer que las partes pueden renunciar a ella o tratarla como un asunto de honorarios.''',
'M50q22': '''**La regla.** En la amigable composición, las partes delegan en un tercero la facultad de definir, con fuerza vinculante, una controversia contractual de libre disposición (Ley 1563, art. 59). El amigable componedor obra como mandatario de las partes, y su decisión produce los efectos legales propios de la transacción; salvo convención en contrario, se funda en la equidad (art. 60). El Ministerio Público también puede actuar en estos trámites (art. 49).

**Interpretación.** La decisión del componedor es un acto negocial, no un laudo, y por eso no tiene el recurso de anulación de laudos. Se discute como se discute una transacción, ante el juez del contrato.

**En este caso.** El municipio no puede interponer recurso de anulación de laudo. Si cree que hay un vicio, tendrá que plantearlo por las vías propias de un acto con efectos de transacción. El procurador debe conceptuar así.

**Las trampas.** Asimilar la amigable composición al arbitraje en equidad, exigir que el componedor sea abogado o negarle fuerza vinculante.''',
'M50q23': '''**La regla.** Salvo convención en contrario, la decisión del amigable componedor se funda en la equidad, sin perjuicio de que use reglas de derecho si lo estima conveniente (Ley 1563, art. 60). El componedor puede ser singular o plural; a falta de acuerdo, será uno solo, y no se exige que sea abogado salvo pacto (art. 61).

**Interpretación.** A diferencia del arbitraje con el Estado, aquí no rige la obligación de decidir en derecho del art. 1, porque el componedor es un mandatario y no un juez.

**En este caso.** Como el contrato calla, la regla legal es un componedor, que puede ser el ingeniero hidráulico y que decidirá en equidad. La empresa puede negociar otra cosa, pero no imponerla.

**Las trampas.** Trasladar la regla del laudo en derecho, imaginar un componedor por cada parte o declarar ineficaz el pacto por silencio sobre número y criterio.''',
'M50q24': '''**La regla.** Para allanarse, y con las mismas formalidades para terminar el proceso por transacción, las entidades necesitan autorización previa, expresa y escrita del ministro, jefe de departamento administrativo, gobernador o alcalde, o de quien las represente (CPACA, art. 176). El comité de conciliación decide la procedencia de la conciliación o de cualquier otro medio alternativo (Decreto 1069 de 2015, art. 2.2.4.3.1.2.2), y fija directrices sobre la transacción (art. 2.2.4.3.1.2.5, num. 4).

**Interpretación.** El poder general del abogado no basta para disponer del patrimonio público: la ley pide una autorización específica del representante legal y una decisión del comité.

**En este caso.** El apoderado transige 250 millones sin autorización del alcalde ni acta del comité. La procuradora debe pedir que no se acepte la terminación por transacción mientras no se acrediten esos requisitos.

**Las trampas.** Creer que el poder general incluye la facultad de transigir, sostener que el juez y el Ministerio Público no controlan la transacción o inventar una aprobación del Consejo de Estado.''',
'M50q25': '''**La regla.** La transacción termina un litigio pendiente o precave uno eventual (Código Civil, art. 2469). Es nula la transacción de un litigio que ya estaba terminado por sentencia ejecutoriada, si las partes, o una de ellas, lo ignoraban (arts. 2475 a 2478).

**Interpretación.** Sin litigio vivo no hay objeto que transigir: lo que ya decidió el juez no puede volver a negociarse sin saberlo. Para la entidad pública, esto toca directamente el patrimonio público.

**En este caso.** La sentencia del Consejo de Estado quedó ejecutoriada en mayo y definió la liquidación a favor del departamento. La transacción de junio, celebrada sin conocerla, es nula. El procurador debe pedir que no se pague y, si ya se pagó, impulsar las acciones para recuperar lo pagado.

**Las trampas.** Creer que la cosa juzgada de la transacción prevalece sobre la sentencia, reducir las nulidades a la falsificación o la violencia, o pensar que el departamento no puede alegar una nulidad que lo protege.''',
'M50q26': '''**La regla.** Se puede transigir sobre la acción civil que nace de un delito, pero sin perjuicio de la acción criminal (Código Civil, art. 2472). La transacción solo surte efecto entre los contratantes (art. 2484).

**Interpretación.** La víctima dispone de su derecho a la reparación, que es patrimonial; no dispone de la acción penal, que es pública. El acuerdo puede incidir en lo penal solo por las vías que prevé la ley procesal penal, no por la transacción civil misma.

**En este caso.** La transacción entre la empresa oficial y la víctima es válida en cuanto a los perjuicios, pero no obliga al archivo. La procuradora debe oponerse a que se archive con ese solo argumento.

**Las trampas.** Creer que la transacción extingue la acción penal, que la acción civil del delito es intransigible o que la cosa juzgada de la transacción vincula al juez penal.''',
'M50q27': '''**La regla.** Contra el laudo arbitral y contra la sentencia que resuelve la anulación procede el recurso de revisión por las causales y en los términos del estatuto procesal (Ley 1563, art. 45). Conoce la Sala Civil de la Corte Suprema de Justicia, salvo que intervenga una entidad pública o quien desempeñe funciones administrativas: entonces la revisión, como la anulación, corresponde a la Sección Tercera del Consejo de Estado (art. 46).

**Interpretación.** La revisión es una acción extraordinaria contra decisiones ejecutoriadas, distinta de la anulación. La competencia sigue el mismo criterio subjetivo.

**En este caso.** La parte condenada es la Agencia Nacional de Infraestructura, entidad pública. La revisión, que podría fundarse en la condena penal del perito, corresponde al Consejo de Estado, Sección Tercera; el asesor se equivoca al aplicar la regla general.

**Las trampas.** Creer que la Corte Suprema conoce siempre de la revisión, negar que proceda contra laudos o suponer que el tribunal arbitral, ya disuelto, revisa su propio laudo.''',
'M50q28': '''**La regla.** Si prospera alguna de las causales 1 a 7 del art. 41, se anula el laudo. Con las causales 1 y 2, el expediente pasa al juez competente; con las causales 3 a 7, el interesado puede convocar un nuevo tribunal (Ley 1563, art. 43). Si lo pide dentro de los tres meses siguientes a la ejecutoria de la sentencia de anulación, la prescripción se tiene por interrumpida (art. 44).

**Interpretación.** La ley evita que la víctima de un laudo anulado por un defecto del tribunal pierda su derecho por el paso del tiempo, siempre que actúe con rapidez.

**En este caso.** El laudo se anuló por la causal 6 (laudo tardío). El contratista puede convocar un nuevo tribunal; si lo hace antes del 10 de agosto de 2027, tres meses después de la ejecutoria del 10 de mayo, la prescripción de marzo no lo afecta.

**Las trampas.** Dar por perdida la reclamación, aplicar la remisión al juez propia de las causales 1 y 2 o pedir que el juez de anulación decida el fondo, cosa que el art. 42 prohíbe.''',
}

ENSAYOS = [E('P50', 'g2', 'Un arbitraje con el Estado, de la cláusula al recurso de anulación', ['M50'], 8, '''
Este caso recorre lo que el examen pregunta sobre arbitraje con entidades públicas: **qué puede decidir el tribunal**, **cómo y cuándo interviene el Ministerio Público** y **qué hacer con el laudo**. Al final se contrasta con la amigable composición y la transacción. Los hechos y los nombres son inventados.

## Los hechos
El departamento de Sierra Alta contrató en 2025 la construcción de un puente con el consorcio Puentes del Río. El contrato dice: «Las diferencias se resolverán por árbitros que fallarán en equidad». En 2026 el departamento declaró la caducidad del contrato. El consorcio convoca un tribunal arbitral en 2027 y pide dos cosas: que se anule la resolución de caducidad y que se le paguen 6.000 millones por obras ejecutadas y perjuicios. El centro de arbitraje no informa a la Procuraduría la fecha de instalación. El procurador judicial administrativo se entera por la prensa.

## Primer paso: llegar al proceso
La falta de aviso no excluye al Ministerio Público. El art. 49 de la Ley 1563 de 2012 lo faculta para actuar en los arbitrajes en que interviene una entidad pública, en defensa del orden jurídico, del patrimonio público y de los derechos fundamentales; el aviso del centro es un deber que sirve para que actúe, no una condición. El procurador pide su reconocimiento y estudia el expediente.

## Segundo paso: la primera audiencia de trámite
Es la audiencia decisiva, por tres razones:
- **Criterio del laudo.** Con entidad pública y contrato estatal, el laudo debe ser en derecho (art. 1), aunque la cláusula diga «equidad». El procurador pide que el tribunal lo deje claro; si no, el laudo quedaría expuesto a la causal 7.
- **Competencia.** Los árbitros pueden decidir los efectos económicos de la caducidad, pero no la legalidad de la resolución (C-1436 de 2000; art. 1 de la Ley 1563). Si el tribunal se declara competente para todo, el procurador debe interponer **reposición**, único recurso contra ese auto (art. 30). Sin ella, la causal 2 (falta de competencia) no podrá alegarse en anulación (art. 41, par.).
- **Término.** Desde que termina esta audiencia corren los seis meses del art. 10. El procurador anota la fecha, porque las prórrogas a pedido de las partes no pueden superar seis meses en total, y el laudo tardío solo se anula si alguien lo alegó a tiempo ante el tribunal (causal 6).

Tampoco cabe pedir suspensión hasta que el juez administrativo decida sobre la caducidad: el art. 11 excluye la suspensión por prejudicialidad.

## Tercer paso: la conciliación dentro del arbitraje
El consorcio no tuvo que conciliar antes de demandar: la conciliación extrajudicial no es necesaria para acudir a tribunales arbitrales por contratos estatales (Ley 2220, art. 93), aunque sí lo es ante el juez (art. 92). En la audiencia de conciliación del arbitraje (art. 24 de la Ley 1563), el apoderado del departamento ofrece pagar 4.000 millones. El procurador interviene activamente: pide el acta del comité de conciliación, que decide la procedencia de la conciliación y de los demás mecanismos (Decreto 1069 de 2015, art. 2.2.4.3.1.2.2), y verifica que cada suma tenga soporte (actas de obra, recibos). Como el acuerdo aprobado hace tránsito a cosa juzgada, el control debe hacerse antes. Sin acta y sin prueba, se opone.

## Cuarto paso: el laudo y la anulación
Supongamos que no hubo acuerdo y que el laudo anuló la resolución de caducidad y condenó al departamento. El gobernador no quiere recurrir. El Ministerio Público sí puede hacerlo, y no paga costas si pierde (art. 43).
- **Dónde y cuándo.** Ante el propio tribunal arbitral, por escrito y sustentado, dentro de los 30 días hábiles siguientes a la notificación del laudo o del auto que resuelva su aclaración, corrección o adición (art. 40).
- **Quién decide.** Con entidad pública, la Sección Tercera del Consejo de Estado (art. 46); entre particulares, la Sala Civil del tribunal superior.
- **Qué se puede alegar.** Solo las causales del art. 41. Aquí, la causal 2 (falta de competencia sobre la legalidad de la caducidad), porque se repuso a tiempo. No sirve alegar que el tribunal valoró mal un dictamen: el juez de anulación no revisa valoraciones probatorias ni el fondo (art. 42).
- **Efectos.** El recurso no suspende el cumplimiento del laudo, salvo que la entidad condenada lo pida (art. 42). Si prospera la causal 2, el expediente va al juez competente; si prosperara una de las causales 3 a 7, el interesado podría convocar un nuevo tribunal, con la prescripción interrumpida si lo pide dentro de tres meses (arts. 43 y 44). Contra el laudo y la sentencia de anulación cabe, además, la revisión (art. 45), también ante el Consejo de Estado.

## Contraste: amigable composición y transacción
Si las partes hubieran pactado amigable composición, el tercero obraría como mandatario de ambas; su decisión tendría efectos de transacción y, salvo pacto, se fundaría en la equidad, y el componedor no tendría que ser abogado (arts. 59 a 61). No hay recurso de anulación contra esa decisión, porque no es un laudo, aunque el Ministerio Público también puede actuar en el trámite (art. 49).

Si el departamento quisiera transigir dentro de un proceso contencioso, necesitaría autorización previa, expresa y escrita del gobernador (CPACA, art. 176) y la decisión del comité. La transacción es nula si recae sobre un litigio ya terminado por sentencia ejecutoriada que se ignoraba, y sobre la acción civil de un delito solo vale sin perjuicio de la acción penal (Código Civil, arts. 2472 y 2475 a 2478).

## Lo que debe quedar
- En la primera audiencia de trámite se juega casi todo: laudo en derecho, reposición sobre la competencia y fecha de inicio del término.
- La conciliación arbitral con el Estado exige decisión del comité y prueba; el Ministerio Público interviene activamente.
- La anulación se presenta ante el tribunal arbitral, en 30 días, por causales taxativas; con entidad pública la decide el Consejo de Estado.
- La amigable composición es un mandato con efectos de transacción, no un laudo.

> Para recordarlo: **derecho, reposición, término; comité y prueba; 30 días ante el tribunal, Consejo de Estado decide.**
''')]
