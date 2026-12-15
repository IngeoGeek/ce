# -*- coding: utf-8 -*-
"""Módulo M37 · Responsabilidad del Estado y responsabilidad civil contractual y extracontractual.
Fuentes leídas el 15 dic. 2026:
- Código Civil, Cancillería (normograma): https://cancilleria.gov.co/sites/default/files/Normograma/docs/codigo_civil_pr001.htm (arts. 63 y 64),
  https://cancilleria.gov.co/sites/default/files/Normograma/docs/codigo_civil_pr047.htm (art. 1546),
  https://cancilleria.gov.co/sites/default/files/Normograma/docs/codigo_civil_pr049.htm (arts. 1585 a 1617),
  https://cancilleria.gov.co/sites/default/files/Normograma/docs/codigo_civil_pr073.htm (arts. 2341 a 2358).
- Ley 678 de 2001 (texto con Ley 2195 de 2022), Función Pública: https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=4164
- Ley 80 de 1993, Función Pública: https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=304 (arts. 4, num. 8; 5, num. 1; 13 y 27)
- Corte Constitucional, C-333 de 1996: https://www.corteconstitucional.gov.co/relatoria/1996/C-333-96.htm
- Consejo de Estado, Sección Tercera, Sala Plena, 19 abr. 2012, rad. 19001-23-31-000-1999-00815-01(21515), en el normograma de la PGN:
  https://apps.procuraduria.gov.co/Normograma/compilacion/docs/19001-23-31-000-1999-00815-01(21515).htm
- Consejo de Estado, Sección Tercera, Sala Plena, 29 nov. 2021, rad. 18001-23-31-000-2006-00178-01(46681):
  https://www.consejodeestado.gov.co/documentos/boletines/251/18001-23-31-000-2006-00178-01(46681).pdf
- Corte Suprema de Justicia, Sala de Casación Civil, SC4420-2020 (17 nov. 2020), rad. 68001-31-03-010-2011-00093-01:
  https://cortesuprema.gov.co/corte/wp-content/uploads/2020/12/SC4420-2020-2011-00093-01_1_.pdf
- CGP (arts. 167 y 206), Cancillería: https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012_pr004.htm y _pr005.htm
Casos y textos propios. Fechas calculadas con tools/festivos.py y datetime."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

LIB = [
 LB("CCIV", "Código Civil (Ley 84 de 1873)", "Culpa, fuerza mayor, contratos, indemnización de perjuicios y responsabilidad extracontractual", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/codigo_civil_pr049.htm",
    [("Art. 63", "Distingue culpa grave (no manejar los negocios ajenos ni con el cuidado que aun las personas negligentes ponen en los suyos; en materia civil equivale al dolo), culpa leve (falta de la diligencia ordinaria; es la que se entiende cuando la ley habla de culpa sin más) y culpa levísima (falta de la esmerada diligencia de un hombre juicioso en sus negocios importantes). El dolo es la intención positiva de inferir injuria a la persona o propiedad de otro."),
     ("Art. 64", "Fuerza mayor o caso fortuito es el imprevisto al que no es posible resistir; trae como ejemplos el naufragio, el terremoto, el apresamiento de enemigos y los actos de autoridad ejercidos por un funcionario público."),
     ("Art. 1546", "En los contratos bilaterales va envuelta la condición resolutoria en caso de no cumplirse por uno de los contratantes lo pactado; el otro puede pedir a su arbitrio la resolución o el cumplimiento del contrato, en ambos casos con indemnización de perjuicios."),
     ("Art. 1602", "Todo contrato legalmente celebrado es una ley para los contratantes y no puede ser invalidado sino por su consentimiento mutuo o por causas legales."),
     ("Art. 1603", "Los contratos deben ejecutarse de buena fe y obligan a lo que en ellos se expresa y a todas las cosas que emanan de la naturaleza de la obligación o que por ley le pertenecen."),
     ("Art. 1604", "El deudor responde de la culpa lata en los contratos que solo benefician al acreedor; de la leve en los que se hacen para beneficio recíproco, y de la levísima en los que solo benefician al deudor. No responde del caso fortuito, salvo que esté en mora o que el caso haya sobrevenido por su culpa. La prueba de la diligencia incumbe al que debió emplearla y la del caso fortuito al que lo alega. Todo ello sin perjuicio de las leyes especiales y de las estipulaciones de las partes."),
     ("Art. 1608", "El deudor está en mora cuando no cumple dentro del término estipulado (salvo que la ley exija requerimiento), cuando la cosa no se ha dado o ejecutado dentro del tiempo en que podía hacerse y lo dejó pasar, y en los demás casos cuando ha sido judicialmente reconvenido."),
     ("Art. 1613", "La indemnización de perjuicios comprende el daño emergente y el lucro cesante, ya provengan de no haberse cumplido la obligación, de haberse cumplido imperfectamente o de haberse retardado el cumplimiento; se exceptúan los casos en que la ley la limita al daño emergente."),
     ("Art. 1614", "Daño emergente es el perjuicio o la pérdida que proviene de no haberse cumplido la obligación, de haberse cumplido imperfectamente o de haberse retardado; lucro cesante es la ganancia o provecho que deja de reportarse por las mismas causas."),
     ("Art. 1615", "Se debe la indemnización de perjuicios desde que el deudor se ha constituido en mora, o, si la obligación es de no hacer, desde el momento de la contravención."),
     ("Art. 1616", "Si no se puede imputar dolo al deudor, solo responde de los perjuicios que se previeron o pudieron preverse al tiempo del contrato; si hay dolo, responde de todos los que fueron consecuencia inmediata o directa del incumplimiento o del retardo. La mora producida por fuerza mayor o caso fortuito no da lugar a indemnización. Las partes pueden modificar estas reglas."),
     ("Art. 1617", "En las obligaciones de pagar una suma de dinero, la mora da lugar a intereses: los convencionales si son superiores al legal, o el legal, que es del seis por ciento anual; el acreedor que solo cobra intereses no tiene que justificar perjuicios."),
     ("Art. 2341", "El que ha cometido un delito o culpa que ha inferido daño a otro está obligado a la indemnización, sin perjuicio de la pena principal que la ley imponga."),
     ("Art. 2344", "Si un delito o culpa ha sido cometido por dos o más personas, cada una es solidariamente responsable de todo el perjuicio, salvo las excepciones de los arts. 2350 y 2355; todo fraude o dolo cometido por dos o más personas produce la acción solidaria."),
     ("Art. 2346", "Los menores de diez años y los dementes no son capaces de cometer delito o culpa; de los daños que causen responden quienes los tienen a cargo, si pudiere imputárseles negligencia."),
     ("Art. 2347", "Toda persona responde del hecho propio y del de quienes estuvieren a su cuidado; los padres responden solidariamente del hecho de los hijos menores que habiten en la misma casa, y los directores de colegios, los empleadores y los artesanos responden de manera semejante; cesa la responsabilidad si con la autoridad y el cuidado que su calidad les confiere no hubieren podido impedir el hecho."),
     ("Art. 2348", "Los padres son siempre responsables del daño causado por las culpas o delitos de sus hijos menores que conocidamente provengan de mala educación o de hábitos viciosos que les han dejado adquirir."),
     ("Art. 2349", "Los empleadores responden del daño causado por sus trabajadores con ocasión de su servicio, aunque el hecho no se haya ejecutado a su vista; no responden si se prueba que en tal ocasión los trabajadores se comportaron de un modo impropio que los empleadores no tenían medio de prever o impedir empleando el cuidado ordinario y la autoridad competente."),
     ("Art. 2356", "Por regla general todo daño que pueda imputarse a malicia o negligencia de otra persona debe ser reparado por esta; son ejemplos el disparo imprudente de un arma de fuego, la remoción sin precauciones de las losas de una acequia o cañería en calle o camino y el mal estado de un acueducto o fuente que atraviesa un camino. Es la norma de las actividades peligrosas."),
     ("Art. 2357", "La apreciación del daño está sujeta a reducción si el que lo ha sufrido se expuso a él imprudentemente."),
     ("Art. 2358", "Las acciones para la reparación del daño contra los que sean punibles por el delito o culpa prescriben en los términos del Código Penal para la prescripción de la pena principal; las que pueden ejercerse contra terceros responsables prescriben en tres años contados desde la perpetración del acto.")],
    vig="En el art. 2349 los términos «amos» y «criados» se leen hoy como empleadores y trabajadores, según el texto del normograma.", v=True),
 LB("L678", "Ley 678 de 2001 (acción de repetición y llamamiento en garantía con fines de repetición), modificada por la Ley 2195 de 2022", "Repetición contra servidores y exservidores", "Función Pública · Gestor Normativo",
    "https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=4164",
    [("Art. 2", "La acción de repetición es una acción civil de carácter patrimonial contra el servidor o exservidor público (o el particular que cumple funciones públicas) que, por su conducta dolosa o gravemente culposa, dio lugar a que el Estado pagara una condena, una conciliación u otra forma de terminación de un conflicto. Puede usarse también el llamamiento en garantía."),
     ("Art. 4", "Las entidades públicas deben ejercer la acción de repetición o el llamamiento en garantía cuando el daño se originó en conducta dolosa o gravemente culposa de sus agentes; no hacerlo es falta disciplinaria. El comité de conciliación (o el representante legal si no lo hay) decide y deja constancia motivada."),
     ("Art. 5 (mod. Ley 2195 de 2022)", "Hay dolo cuando el agente quiere la realización de un hecho ajeno a las finalidades del servicio. Se presume, entre otros casos, cuando el acto fue anulado por desviación de poder o por falta o falsa motivación, o cuando el agente fue condenado penal o disciplinariamente a título de dolo por los mismos daños."),
     ("Art. 6 (mod. Ley 2195 de 2022)", "Hay culpa grave presunta cuando el daño es consecuencia de una infracción directa a la Constitución o a la ley, o de una inexcusable omisión o extralimitación en el ejercicio de las funciones."),
     ("Art. 8 (mod. Ley 2195 de 2022)", "La entidad directamente perjudicada debe ejercer la acción dentro de los seis meses siguientes al pago total o al de la última cuota; si no lo hace, puede ejercerla el Ministerio Público y también el Ministerio de Justicia por medio de la Agencia Nacional de Defensa Jurídica del Estado. Cualquier persona puede pedir a las entidades que la ejerzan. No hacerlo es falta disciplinaria del representante legal."),
     ("Art. 11 (mod. Ley 2195 de 2022)", "La acción de repetición caduca al vencimiento de cinco años contados a partir del día siguiente a la fecha del pago o, a más tardar, desde el vencimiento del plazo que tiene la administración para pagar condenas según el art. 192 del CPACA."),
     ("Art. 19", "En los procesos de responsabilidad contra el Estado (contractuales, reparación directa y nulidad y restablecimiento), la entidad directamente perjudicada o el Ministerio Público pueden llamar en garantía al agente presuntamente responsable, para que en el mismo proceso se decida la responsabilidad de la administración y la del funcionario."),
     ("Art. 20", "El llamamiento en garantía con fines de repetición lo puede formular la entidad demandada o el Ministerio Público hasta antes de que finalice el período probatorio.")],
    vig="Arts. 5, 6, 8 y 11 con el texto que les dio la Ley 2195 de 2022; la C-484 de 2002 declaró inexequibles apartes de los arts. 14 y 20 (el texto leído no permite identificar cuáles).", v=True),
 LB("L80", "Ley 80 de 1993 (Estatuto General de Contratación de la Administración Pública)", "Normas aplicables y equilibrio del contrato estatal", "Función Pública · Gestor Normativo",
    "https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=304",
    [("Art. 4, num. 8", "Si no se han pactado intereses moratorios, se aplica la tasa equivalente al doble del interés legal civil."),
     ("Art. 5, num. 1", "El contratista tiene derecho a recibir oportunamente la remuneración pactada y a que su valor intrínseco no se altere; si sobrevienen situaciones imprevistas no imputables a él, a que se restablezca el equilibrio hasta un punto de no pérdida; si el desequilibrio obedece a incumplimiento de la entidad, a que se restablezca la ecuación surgida al momento del nacimiento del contrato."),
     ("Art. 13", "Los contratos de las entidades estatales se rigen por las disposiciones comerciales y civiles pertinentes, salvo en las materias particularmente reguladas en esta ley."),
     ("Art. 27", "En los contratos estatales se mantiene la igualdad o equivalencia entre derechos y obligaciones surgida al proponer o contratar; si se rompe por causas no imputables a quien resulte afectado, las partes adoptan en el menor tiempo posible las medidas para restablecerla.")], v=True),
 LB("C333", "Corte Constitucional, sentencia C-333 de 1996", "Daño antijurídico y alcance del art. 90 de la Constitución", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/1996/C-333-96.htm",
    [("Decisión", "Declaró exequible la primera frase del art. 50 de la Ley 80 de 1993 (responsabilidad de las entidades frente a sus contratistas), en el entendido de que no excluye la aplicación directa del art. 90 de la Constitución a los contratos."),
     ("Daño antijurídico", "Es el perjuicio provocado a una persona que no tiene el deber jurídico de soportarlo; no exige que la conducta estatal sea ilícita, pero sí que el daño sea imputable al Estado."),
     ("Alcance del art. 90", "Consagra un régimen general de responsabilidad patrimonial del Estado que comprende la responsabilidad extracontractual, la precontractual y la contractual.")], v=True),
 LB("J21515", "Consejo de Estado, Sección Tercera, Sala Plena, sentencia de 19 de abril de 2012, rad. 19001-23-31-000-1999-00815-01(21515), C. P. Hernán Andrade Rincón", "Unificación: el juez elige el título de imputación según lo probado", "Normograma de la PGN",
    "https://apps.procuraduria.gov.co/Normograma/compilacion/docs/19001-23-31-000-1999-00815-01(21515).htm",
    [("Hechos", "Ataque guerrillero del 19 de mayo de 1999 contra la estación de policía de Silvia (Cauca); la vivienda colindante sufrió daños. No se probó falla del servicio."),
     ("Subregla", "La Constitución no privilegió ningún régimen de responsabilidad en particular; corresponde al juez encontrar, según la realidad probatoria y los principios constitucionales, el título de imputación (falla del servicio, daño especial u otro) que fundamente su fallo."),
     ("Daño especial", "Se aplicó el daño especial, fundado en la solidaridad, la equidad y el rompimiento del equilibrio de las cargas públicas: la víctima no tenía el deber de soportar el daño aunque no hubiera conducta reprochable de la Policía."),
     ("Hecho de un tercero", "En ese contexto de conflicto armado el hecho del tercero no exoneró al Estado, porque no resulta aceptable que el Estado deje abandonadas a las víctimas.")], v=True),
 LB("J46681", "Consejo de Estado, Sección Tercera, Sala Plena, sentencia de 29 de noviembre de 2021, rad. 18001-23-31-000-2006-00178-01(46681), C. P. Martín Bermúdez Muñoz", "Unificación: prueba y tasación del perjuicio moral por privación injusta de la libertad", "Consejo de Estado",
    "https://www.consejodeestado.gov.co/documentos/boletines/251/18001-23-31-000-2006-00178-01(46681).pdf",
    [("Presunción", "El perjuicio moral se presume para la víctima directa, su cónyuge o compañero permanente y sus parientes en primer grado; para las víctimas indirectas más allá del primer grado la prueba del parentesco no basta y el perjuicio debe acreditarse con otros medios."),
     ("Topes", "Lo reconocido al cónyuge, compañero y parientes en primer grado no excede el 50 % de lo que se reconozca a la víctima directa, y lo de los demás reclamantes, el 30 %."),
     ("Antecedente", "Recoge la tabla de la sentencia de unificación de 28 de agosto de 2014, rad. 36149, que fijaba niveles por grado de parentesco (hasta 100 SMLMV en el nivel 1).")], v=True),
 LB("SC4420", "Corte Suprema de Justicia, Sala de Casación Civil, sentencia SC4420-2020 de 17 de noviembre de 2020, rad. 68001-31-03-010-2011-00093-01, M. P. Luis Armando Tolosa Villabona", "Actividades peligrosas (art. 2356 CC) y concurrencia de actividades", "Corte Suprema de Justicia",
    "https://cortesuprema.gov.co/corte/wp-content/uploads/2020/12/SC4420-2020-2011-00093-01_1_.pdf",
    [("Régimen", "La responsabilidad por actividades peligrosas es en sustancia objetiva: la víctima prueba la actividad, el daño y el nexo causal; la culpa no es elemento para estructurarla ni para exonerarse."),
     ("Exoneración", "El demandado no se libera probando diligencia o cuidado; solo con una causa extraña: fuerza mayor o caso fortuito, hecho de un tercero o hecho exclusivo de la víctima."),
     ("Concurrencia", "Cuando concurren actividades peligrosas se descartan las tesis de neutralización o compensación de presunciones: el juez examina la conducta objetiva y la contribución causal de cada parte; si la víctima concurre, el deber de reparar subsiste en la medida de la contribución del demandado al daño."),
     ("Aclaración de voto", "Un magistrado sostuvo que la culpa sigue siendo elemento del régimen del art. 2356.")], v=True),
 LB("L1564", "Ley 1564 de 2012 (Código General del Proceso)", "Prueba del daño y juramento estimatorio", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012_pr005.htm",
    [("Art. 167", "Incumbe a las partes probar el supuesto de hecho de las normas cuyo efecto persiguen; el juez puede distribuir la carga y exigir la prueba a la parte en mejor posición de aportarla; los hechos notorios y las afirmaciones o negaciones indefinidas no requieren prueba."),
     ("Art. 206 (mod. Ley 1743 de 2014, art. 13)", "Quien pretenda una indemnización, compensación o el pago de frutos o mejoras debe estimarla razonadamente bajo juramento, discriminando cada concepto; la estimación hace prueba de su monto mientras no sea objetada de forma razonada en el traslado. Si hay objeción, se dan cinco días para aportar o pedir pruebas; si la estimación es notoriamente injusta, ilegal o sospechosa de fraude o colusión, el juez decreta pruebas de oficio. No se puede reconocer suma superior a la estimada, salvo perjuicios posteriores a la demanda o si hay objeción. Si la cantidad estimada excede en más del 50 % a la probada, quien la hizo paga el 10 % de la diferencia al Consejo Superior de la Judicatura; si se niegan las pretensiones por falta de prueba de los perjuicios por conducta negligente o temeraria, la sanción es del 5 % del valor pretendido. No aplica a los perjuicios extrapatrimoniales ni cuando quien reclama es incapaz.")], v=True),
]

PACK = MOD('M37', '37', 'Responsabilidad del Estado y responsabilidad civil contractual y extracontractual',
  'Art. 90 de la Constitución, títulos de imputación, Código Civil (contratos, perjuicios, actividades peligrosas, prescripción), eximentes, prueba del daño y repetición, desde la silla del agente del Ministerio Público',
  '#F5E6EE', 'inferido', [2, 3, 7],
  'Conocimiento derivado de las funciones 2 (intervención), 3 (acciones en defensa del patrimonio público) y 7 (conciliación)', 3,
  [L('M37l1', 'El artículo 90 y los títulos de imputación', '''
**La cláusula general.** El Estado responde patrimonialmente por los **daños antijurídicos** que le sean **imputables**, causados por la acción o la omisión de las autoridades públicas; si la condena obedece a la conducta **dolosa o gravemente culposa** de un agente, el Estado **debe repetir** contra él (CP, art. 90).

| Elemento | Qué significa | Dónde se prueba |
|---|---|---|
| **Daño antijurídico** | Perjuicio que la víctima **no tiene el deber jurídico de soportar**, aunque la actuación estatal sea lícita (C-333 de 1996) | Certeza y cuantía del daño |
| **Imputación** | Atribución del daño al Estado por un **título jurídico** | Hechos, nexo y título |

La C-333 de 1996 añadió dos ideas que el examen usa: el art. 90 es un **régimen general** que cubre la responsabilidad **extracontractual, precontractual y contractual**, y la antijuridicidad está en el **daño**, no necesariamente en la conducta.

**Los títulos de imputación.** El Consejo de Estado, en Sala Plena de la Sección Tercera (sentencia de **19 de abril de 2012, rad. 21515**), unificó que la Constitución **no privilegió ningún régimen**: corresponde al juez escoger, según la **realidad probatoria**, el título que fundamente el fallo.

- **Falla del servicio:** el servicio no funcionó, funcionó mal o tarde; hay que probar la irregularidad (en el caso de 2012 se descartó porque no se probó omisión ni aviso previo del ataque).
- **Daño especial:** actuación legítima que impone a una persona una carga **excepcional** que rompe la igualdad frente a las cargas públicas; se funda en la **solidaridad** y la **equidad**. Fue el título aplicado a la casa vecina de la estación de policía atacada en Silvia (Cauca).
- **Riesgo excepcional:** el Estado crea un riesgo de especial gravedad; en la sentencia de 2012 se mencionó como tesis usada antes y cuestionada, y no se aplicó.

**Cómo lo usa el procurador judicial.** En el concepto de una reparación directa no se encasilla en el título que eligió el demandante: identifica los hechos **probados** y propone el título que mejor los explica. En conciliación hace lo mismo para medir la **probabilidad de condena** y decidir si avala el acuerdo.

> Para recordarlo: **daño que no se debe soportar + imputación; el título lo escoge el juez según la prueba.**
''', rec='Art. 90: daño antijurídico imputable y repetición por dolo o culpa grave. Ningún título es obligatorio: falla, daño especial o riesgo según lo probado (rad. 21515 de 2012).', trampa='Creer que sin falla del servicio no hay responsabilidad, o que el juez queda atado al título que invocó la demanda.', fuentes=['CPDER', 'C333', 'J21515', 'L1437P2']),
   L('M37l2', 'La responsabilidad contractual en el Código Civil', '''
**El contrato es ley para las partes** y solo se invalida por mutuo consentimiento o causa legal (CC, art. 1602); se ejecuta de **buena fe** y obliga también a lo que emana de la naturaleza de la obligación (art. 1603). En los contratos estatales estas reglas civiles y comerciales rigen **salvo** lo que regula especialmente la Ley 80 de 1993 (art. 13).

**Grados de culpa (art. 1604, con las definiciones del art. 63):**

| El contrato beneficia a | El deudor responde de | Ejemplo |
|---|---|---|
| Solo al acreedor | Culpa **grave** (lata) | Depósito gratuito |
| Ambas partes | Culpa **leve** | Compraventa, arrendamiento |
| Solo al deudor | Culpa **levísima** | Comodato (préstamo de uso gratuito) |

La **prueba de la diligencia** corresponde a quien debió emplearla, y la del **caso fortuito** a quien lo alega. El deudor no responde del caso fortuito, salvo que esté **en mora** o que el caso sobrevenga por su culpa.

**Los perjuicios (arts. 1613 a 1617):**
- **Daño emergente:** la pérdida (lo que salió del patrimonio). **Lucro cesante:** la ganancia que dejó de entrar (art. 1614).
- Se deben **desde la mora** (art. 1615), y hay mora cuando vence el plazo pactado, salvo que la ley exija requerimiento (art. 1608).
- **Previsibilidad (art. 1616):** sin dolo, solo los perjuicios **previstos o previsibles al contratar**; con dolo, todos los que sean consecuencia **inmediata o directa**. La mora por fuerza mayor no genera indemnización.
- Obligaciones de dinero: intereses de mora sin necesidad de probar perjuicio (art. 1617). En contratos estatales sin pacto de intereses moratorios, el doble del interés legal civil (Ley 80, art. 4, num. 8).

**Condición resolutoria tácita (art. 1546):** en los contratos bilaterales, si una parte incumple, la otra **elige** entre la resolución y el cumplimiento, **en ambos casos con indemnización de perjuicios**.

**Equilibrio del contrato estatal:** imprevistos no imputables al contratista dan derecho a volver a un **punto de no pérdida**; el incumplimiento de la entidad, a restablecer la **ecuación original** (Ley 80, arts. 5, num. 1, y 27).

> Para recordarlo: **¿a quién beneficia el contrato? define la culpa; ¿hubo dolo? define cuánto se paga.**
''', rec='Beneficio del acreedor: culpa grave; recíproco: leve; del deudor: levísima. Sin dolo, solo perjuicios previsibles al contratar. Art. 1546: resolución o cumplimiento, siempre con perjuicios.', trampa='Conceder lucro cesante imprevisible a un deudor que incumplió sin dolo, o creer que quien pide la resolución pierde el derecho a los perjuicios.', fuentes=['CCIV', 'L80']),
   L('M37l3', 'La responsabilidad extracontractual y sus eximentes', '''
**Regla base:** quien por delito o culpa causa daño a otro debe indemnizar (CC, art. 2341). Si son dos o más, cada uno responde **solidariamente de todo el perjuicio** (art. 2344).

**Responsabilidad por el hecho ajeno:**
- Responden los padres por los hijos menores que habitan con ellos, los directores de colegios, los empleadores, etc., salvo que con su autoridad y cuidado no hubieran podido impedir el hecho (art. 2347). Los menores de diez años no cometen culpa: responden quienes los tienen a cargo si hubo negligencia (art. 2346).
- El **empleador** responde del daño que causen sus trabajadores **con ocasión del servicio**; se libera solo si prueba que el trabajador se comportó de modo **impropio** que no podía prever ni impedir con el cuidado ordinario (art. 2349).

**Actividades peligrosas (art. 2356).** La Corte Suprema, en la **SC4420-2020**, explicó que se trata en sustancia de un régimen **objetivo**: la víctima prueba la actividad, el daño y el nexo; el demandado **no se libera probando diligencia**, sino con una **causa extraña**. Si concurren dos actividades peligrosas (dos vehículos), el juez mira la conducta objetiva y la **contribución causal** de cada uno: no hay «neutralización de presunciones».

**Eximentes (causa extraña):**

| Eximente | Requisitos | Efecto |
|---|---|---|
| Fuerza mayor o caso fortuito | Imprevisto al que no es posible resistir (art. 64) | Exonera si fue la causa |
| Hecho exclusivo de la víctima | La conducta de la víctima explica todo el daño | Exonera |
| Concurrencia de la víctima | Se expuso imprudentemente | **Reduce** la indemnización (art. 2357) |
| Hecho de un tercero | Exclusivo, imprevisible e irresistible para el demandado | Exonera |

**Prescripción (art. 2358):** contra los autores punibles, en el término de prescripción de la pena principal del Código Penal; **contra los terceros responsables** (empleador, padres), **tres años desde la perpetración del acto**.

**Cómo lo usa el procurador judicial civil.** Cuando la Nación o una entidad territorial es parte, su intervención es obligatoria (CGP, art. 46, num. 4). Si la entidad es la demandante (por ejemplo, un municipio cuyo puente o bus dañó un particular), el procurador revisa título, eximentes, prescripción y cuantía para defender el patrimonio público sin pedir lo que no está probado.

> Para recordarlo: **en actividad peligrosa la diligencia no salva; solo la causa extraña.**
''', rec='Art. 2356: régimen objetivo, se exonera solo con causa extraña (SC4420-2020). Art. 2357: reducción por exposición imprudente. Art. 2358: tres años contra terceros responsables.', trampa='Aceptar que la empresa se exonere probando que hizo mantenimiento, o aplicar a la empresa empleadora el término penal de prescripción del conductor.', fuentes=['CCIV', 'SC4420', 'L1564']),
   L('M37l4', 'Prueba del daño, conciliación y repetición: la tarea del procurador', '''
**El daño se prueba; no se presume (salvo excepciones).** Quien pide indemnización prueba el supuesto de hecho (CGP, art. 167). En lo civil, la cuantía se estima **bajo juramento y discriminada**; si no se objeta razonadamente, hace prueba; si se objeta, se dan cinco días para probar; y si lo estimado supera en más del **50 %** lo probado, quien juró paga el **10 % de la diferencia** (art. 206). El juramento no aplica a perjuicios extrapatrimoniales.

**Perjuicio moral.** En privación injusta de la libertad, la Sala Plena de la Sección Tercera (rad. **46681**, 29 nov. 2021) unificó que el perjuicio moral **se presume** para la víctima directa, el cónyuge o compañero y los parientes en **primer grado**; los demás deben **probarlo**. Fijó topes: 50 % y 30 % de lo reconocido a la víctima directa.

**En la conciliación extrajudicial.** El agente del Ministerio Público vela porque el acuerdo no lesione el patrimonio público ni el orden jurídico y tenga **respaldo probatorio** (Ley 2220, art. 95); puede **pedir pruebas** y pedir al comité de conciliación que **reconsidere** cuando hay alta probabilidad de condena o jurisprudencia unificada (art. 98; CPACA, art. 303, par.). Si el juez aprueba un acuerdo sin soporte, **solo el Ministerio Público** puede apelar el auto que aprueba la conciliación (CPACA, art. 243).

| Rubro pedido | Pregunta del procurador |
|---|---|
| Daño emergente | ¿Hay facturas, peritaje o cotizaciones idóneas? |
| Lucro cesante | ¿Está probado el ingreso o solo se afirma? |
| Moral | ¿Hay presunción o debe probarse la afectación? |

**Repetición (CP, art. 90; Ley 678 de 2001, mod. Ley 2195 de 2022).**
- La entidad la ejerce dentro de los **seis meses** siguientes al pago total o de la última cuota; **si no lo hace, puede ejercerla el Ministerio Público** (art. 8).
- **Caducidad:** cinco años desde el día siguiente al pago (art. 11).
- **Dolo presunto**, entre otros, si el acto fue anulado por **desviación de poder** o por falta o falsa motivación (art. 5); **culpa grave presunta** por infracción directa de la Constitución o la ley o inexcusable omisión o extralimitación (art. 6).
- El Ministerio Público puede **llamar en garantía** al agente dentro del proceso de responsabilidad, hasta antes de que termine el período probatorio (arts. 19 y 20).

> Para recordarlo: **sin prueba no hay rubro; con pago hecho, seis meses para la entidad y luego el Ministerio Público.**
''', rec='Ley 2220, art. 95: respaldo probatorio. CPACA, art. 243: solo el Ministerio Público apela el auto que aprueba la conciliación. Ley 678: seis meses para la entidad, luego el Ministerio Público; caducidad de cinco años.', trampa='Avalar un lucro cesante sostenido solo en una declaración de los familiares, o creer que la repetición es facultativa para la entidad.', fuentes=['L2220', 'L1437P2', 'L678', 'J46681', 'L1564']),
  ],
  T('Responsabilidad patrimonial', T('!Estado (CP, art. 90)', 'Daño antijurídico', 'Imputación', 'Títulos: falla, daño especial, riesgo', 'Repetición (Ley 678)'),
    T('!Contractual (CC)', 'Culpa según beneficio (1604)', 'Perjuicios previsibles (1616)', 'Resolución o cumplimiento (1546)'),
    T('!Extracontractual (CC)', 'Hecho propio y ajeno (2341, 2347, 2349)', 'Actividades peligrosas (2356)', 'Prescripción (2358)'),
    T('!Eximentes', 'Fuerza mayor (64)', 'Hecho de la víctima (2357)', 'Hecho de un tercero'),
    T('!Procurador', 'Prueba del daño', 'Respaldo probatorio en la conciliación', 'Apelar la aprobación sin soporte')),
  [MQ('M37q01', 'En el Tribunal Administrativo del Cauca, con sede en Popayán, se tramita la apelación de una reparación directa: en 2024 un grupo armado atacó con cilindros la estación de policía de un corregimiento y destruyó la casa vecina de una modista. No hay prueba de amenazas previas ni de aviso a la Policía. La demanda alegó falla del servicio; el juez negó porque no se probó ninguna omisión. La modista vive hoy en arriendo con sus dos nietos.',
     'Según el artículo 90 de la Constitución y la sentencia de unificación de la Sección Tercera de 19 de abril de 2012 (rad. 21515), el concepto del procurador judicial ante el tribunal debe sostener que',
     ('procede revocar y condenar por daño especial, porque el ataque a un objetivo estatal impuso a la vecina una carga excepcional sin falla probada', 'Correcto. La subregla de 2012 permite al juez escoger el título según lo probado; sin falla, el daño especial explica la condena por ruptura de las cargas públicas.'),
     [('debe confirmarse la sentencia, porque sin prueba de una omisión de la Policía no existe título jurídico para imputar al Estado el daño de la vivienda', 'Regla general mal aplicada: la falla no es el único título; la Constitución no privilegió ninguno.'),
      ('debe confirmarse la sentencia, porque el ataque es un hecho de un tercero que rompe el nexo causal y libera a la Nación de toda responsabilidad', 'En la sentencia de 2012 el hecho del tercero no exoneró en el contexto del conflicto armado.'),
      ('procede decretar la nulidad de lo actuado, porque el juez no podía fallar sin que el demandante hubiera invocado de manera expresa el daño especial', 'El juez encuentra el fundamento jurídico; no hay nulidad por el título invocado.')],
     'CP, art. 90; Consejo de Estado, Sección Tercera, Sala Plena, 19 abr. 2012, rad. 21515', lib='J21515', d=3, b=5, f='mejor', r='Sin falla probada no se acaba el caso: el daño especial puede explicar la condena.'),

   MQ('M37q02', 'Mismo ataque a la estación del corregimiento caucano, pero ahora el expediente muestra que tres semanas antes la Defensoría emitió una alerta temprana sobre un ataque inminente, que el comandante la recibió y que no pidió refuerzos ni evacuó a los vecinos. La demanda invocó solo daño especial. La apoderada de la Policía alega en la apelación que el tribunal no puede hablar de falla porque nadie la pidió.',
     'De acuerdo con el artículo 90 de la Constitución y la sentencia de unificación de 19 de abril de 2012 (rad. 21515), el procurador judicial en su concepto debe proponer que',
     ('se condene por falla del servicio, porque la omisión frente a la alerta está probada y el título lo fija el juez según los hechos probados', 'Correcto. El título lo determina la realidad probatoria; aquí la omisión está acreditada y la falla es el título más ajustado.'),
     [('se niegue la condena, porque al invocarse el daño especial el demandante renunció a que se estudiara cualquier irregularidad de la Policía', 'No hay renuncia: el juez encuentra los fundamentos jurídicos del fallo.'),
      ('se condene solo por daño especial, porque la falla del servicio exige que la víctima la haya alegado y probado desde la demanda inicial', 'Confunde los hechos alegados con el título jurídico que el juez escoge.'),
      ('se compulsen copias y se suspenda el proceso, porque la omisión del comandante debe decidirse primero en el proceso disciplinario', 'El disciplinario no es prejudicial a la reparación directa.')],
     'CP, art. 90; Consejo de Estado, Sección Tercera, Sala Plena, 19 abr. 2012, rad. 21515', lib='J21515', d=3, b=5, f='contrastado', r='Con alerta ignorada, el título que explica los hechos es la falla del servicio.'),

   MQ('M37q03', 'Ante la Procuraduría Judicial I para Asuntos Administrativos de Barranquilla se concilia la muerte de un mototaxista atropellado por una volqueta del distrito. El comité aprobó pagar 80 SMLMV por perjuicios morales a la esposa y a la madre, y $310 millones de lucro cesante calculados sobre un ingreso de $3,5 millones mensuales. La única prueba del ingreso es una declaración extrajuicio de la esposa; la moto era alquilada.',
     'Conforme a los artículos 95 y 98 de la Ley 2220 de 2022 y al artículo 1614 del Código Civil, la actuación más ajustada del procurador judicial es',
     ('pedir pruebas del ingreso y, si no se allegan, dejar constancia de que el lucro cesante carece de respaldo probatorio y no avalar ese rubro', 'Correcto. El agente verifica respaldo probatorio de cada rubro y puede pedir pruebas; la declaración de un interesado no acredita el ingreso.'),
     [('avalar el acuerdo completo, porque la decisión del comité de conciliación es autónoma y el agente no puede revisar los rubros que la entidad aceptó', 'El agente sí controla el respaldo probatorio y la protección del patrimonio público.'),
      ('declarar fallida la conciliación, porque los perjuicios morales por muerte no son conciliables y solo puede reconocerlos el juez administrativo', 'Los perjuicios morales sí se concilian; el problema está en el lucro cesante.'),
      ('fijar él mismo el lucro cesante con base en un salario mínimo, porque el conciliador puede sustituir la fórmula del comité por una más prudente', 'El agente propone y controla, pero no impone una cifra en lugar de las partes.')],
     'Ley 2220 de 2022, arts. 95 y 98; Código Civil, art. 1614', lib='L2220', d=3, b=5, f='mejor', r='Cada rubro necesita prueba: la declaración del interesado no basta para el lucro cesante.'),

   MQ('M37q04', 'En el Juzgado Administrativo de Ibagué, una ferretería demanda al municipio porque una obra de alcantarillado dejó su local sin acceso cuatro meses y una retroexcavadora rompió la fachada. Aporta factura de reparación de la fachada por $18 millones, un dictamen contable con libros de los tres años anteriores que muestra caída de ventas, y una cotización de vitrinas nuevas que nunca compró. El dueño también reclama que su hijo dejó de estudiar.',
     'Atendiendo al artículo 1614 del Código Civil y al artículo 167 del CGP, el procurador judicial en su concepto debe señalar que están probados',
     ('el daño emergente de la fachada y el lucro cesante de las ventas, porque la factura y el dictamen contable soportan cada rubro con certeza', 'Correcto. La factura prueba la pérdida (daño emergente) y el dictamen con contabilidad la ganancia dejada de percibir (lucro cesante).'),
     [('el daño emergente de la fachada y el de las vitrinas, porque una cotización basta para demostrar la pérdida aunque el gasto no se haya hecho', 'Una cotización de algo que no se compró ni era necesario no prueba una pérdida cierta.'),
      ('solo el lucro cesante por las ventas, porque la fachada rota es un daño a la cosa que se repara por la vía de la acción de grupo de los comerciantes', 'La fachada es daño emergente reclamable en la reparación directa individual.'),
      ('todos los rubros pedidos, porque en reparación directa el perjuicio material se presume cuando el daño proviene de una obra pública municipal', 'El perjuicio material no se presume: debe probarse.')],
     'Código Civil, art. 1614; CGP, art. 167; CPACA, art. 140', lib='CCIV', d=3, b=4, f='comprension', r='Lo que salió del patrimonio y lo que dejó de entrar: ambos con prueba cierta.'),

   MQ('M37q05', 'El municipio de Zipaquirá demanda en proceso verbal a una empresa de transporte porque el 14 de marzo de 2023 un bus suyo, conducido por un empleado, derribó la portada del cementerio municipal. El municipio pidió conciliación el 20 de febrero de 2026; la constancia de no acuerdo se expidió el 10 de abril y la demanda se radicó el 24 de abril. El auto admisorio se notificó por estado al municipio el 8 de mayo y a la empresa el 1 de julio de 2026. La empresa alega prescripción.',
     'Con base en los artículos 2349 y 2358 del Código Civil, el artículo 56 de la Ley 2220 de 2022 y el artículo 94 del CGP, el procurador judicial debe conceptuar que la acción contra la empresa',
     ('no prescribió, porque la conciliación suspendió los tres años y la demanda, notificada dentro del año, los interrumpió a tiempo', 'Correcto. Faltaban 22 días al pedir conciliación; se reanudaron tras la constancia y la demanda llegó antes; la notificación dentro del año retrotrae la interrupción.'),
     [('prescribió el 14 de marzo de 2026, porque la solicitud de conciliación no afecta los términos de prescripción civil, sino solo la caducidad', 'La solicitud suspende la prescripción o la caducidad (Ley 2220, art. 56).'),
      ('no prescribió, porque contra la empresa rige el mismo término penal que se aplicaría al conductor como autor directo del hecho dañoso', 'El término penal es para el autor punible; contra el tercero responsable son tres años.'),
      ('prescribió, porque la interrupción solo se produce el día en que se notifica a la empresa y para el 1 de julio ya habían corrido más de tres años', 'Si se notifica dentro del año, la interrupción se produce con la presentación de la demanda.')],
     'Código Civil, arts. 2349 y 2358; Ley 2220 de 2022, art. 56; CGP, art. 94', lib='CCIV', d=3, b=4, f='calculo', r='Tercero responsable: tres años; la conciliación suspende y la demanda notificada a tiempo interrumpe.'),

   MQ('M37q06', 'Mismo caso del municipio de Zipaquirá contra la empresa de transporte por la portada del cementerio, con iguales fechas de conciliación (20 de febrero a 10 de abril de 2026), de demanda (24 de abril) y de notificación por estado al municipio (8 de mayo). La diferencia: la empresa no fue notificada sino el 15 de junio de 2027, porque el municipio tardó en tramitar la citación. La empresa alegó la prescripción al contestar.',
     'Con base en el artículo 2358 del Código Civil, el artículo 56 de la Ley 2220 de 2022 y el artículo 94 del CGP, el procurador judicial debe conceptuar que la acción contra la empresa',
     ('prescribió, porque al notificarse después del año la interrupción opera solo desde el 15 de junio de 2027, con los tres años ya cumplidos', 'Correcto. Fuera del año, los efectos de la demanda se producen con la notificación al demandado, y para entonces el término había vencido.'),
     [('no prescribió, porque la sola presentación de la demanda el 24 de abril de 2026 interrumpe la prescripción sin importar cuándo se notifique', 'La interrupción con la presentación exige notificar dentro del año.'),
      ('no prescribió, porque el término de un año para notificar se suspendió mientras el municipio tramitaba la citación de la empresa demandada', 'La demora del demandante no suspende el año del art. 94.'),
      ('no puede declararse, porque la prescripción en favor de un particular nunca opera contra una entidad territorial que defiende bienes públicos', 'No hay tal regla para una acción indemnizatoria del municipio.')],
     'Código Civil, art. 2358; Ley 2220 de 2022, art. 56; CGP, art. 94', lib='L1564', d=3, b=4, f='contrastado', r='Si no se notifica dentro del año, la demanda interrumpe solo cuando se notifica.'),

   MQ('M37q07', 'El municipio de Garzón demanda a una constructora privada porque sus obreros, al excavar un lote vecino para un edificio, rompieron la tubería principal que surte la escuela municipal y la dejaron sin agua dos semanas. La constructora reconoce que los obreros excavaban según los planos, pero alega que los contrató con exámenes y referencias y que el maestro de obra era muy experimentado. La escuela tiene 430 estudiantes.',
     'Según los artículos 2347 y 2349 del Código Civil, la posición más ajustada del procurador judicial que interviene en el proceso es que la constructora',
     ('responde, porque el daño se causó con ocasión del servicio y solo se libera probando una conducta impropia que no podía prever ni impedir', 'Correcto. Excavar según los planos es el servicio mismo; el cuidado al contratar no es la causal de exoneración del art. 2349.'),
     [('se exonera, porque probó que eligió con cuidado a sus trabajadores y en la responsabilidad por el hecho ajeno basta demostrar diligencia al contratar', 'La exoneración exige conducta impropia imprevisible, no diligencia en la elección.'),
      ('no responde, porque la acción debía dirigirse solo contra los obreros que rompieron la tubería, únicos autores materiales del daño causado', 'El empleador responde por el hecho de sus trabajadores con ocasión del servicio.'),
      ('responde solo por la mitad, porque concurren su culpa y la de los obreros y el art. 2344 divide el perjuicio entre los coautores del hecho', 'El art. 2344 establece solidaridad por el todo, no división.')],
     'Código Civil, arts. 2347 y 2349', lib='CCIV', d=3, b=4, f='mejor', r='Daño con ocasión del servicio: el empleador responde salvo conducta impropia imprevisible.'),

   MQ('M37q08', 'En Sogamoso una volqueta del municipio, conducida a exceso de velocidad por un funcionario, chocó en una intersección con un bus privado que pasó el semáforo en rojo. El municipio demanda a la empresa del bus por los daños de la volqueta. Un informe técnico concluye que ambas conductas contribuyeron al choque. El apoderado del municipio pide condena total y el de la empresa pide absolución por «neutralización de las presunciones».',
     'Conforme a los artículos 2356 y 2357 del Código Civil y la sentencia SC4420-2020 de la Corte Suprema, el procurador judicial debe conceptuar que procede',
     ('una condena reducida según la contribución causal de cada conducta, porque al concurrir actividades peligrosas se pondera la incidencia de cada una', 'Correcto. La SC4420-2020 descarta la neutralización y manda medir la contribución de cada parte; la concurrencia de la víctima reduce.'),
     [('la absolución de la empresa, porque cuando ambas partes ejercen actividades peligrosas las presunciones se neutralizan y el municipio debe probar culpa', 'La Corte rechazó expresamente la tesis de la neutralización de presunciones.'),
      ('la condena total de la empresa, porque pasó el semáforo en rojo y la culpa del conductor municipal no tiene relevancia en el régimen del art. 2356', 'La conducta de la víctima que concurre sí importa: reduce la indemnización.'),
      ('la absolución de la empresa, porque el exceso de velocidad del funcionario es un hecho exclusivo de la víctima que rompe del todo el nexo causal', 'No es exclusivo: el informe muestra que ambas conductas contribuyeron.')],
     'Código Civil, arts. 2356 y 2357; Corte Suprema, SC4420-2020', lib='SC4420', d=3, b=5, f='mejor', r='Dos actividades peligrosas: se mide la contribución de cada una; no hay neutralización.'),

   MQ('M37q09', 'En Funza una tubería de gas de una empresa privada explotó frente al salón comunal del municipio y destruyó su fachada y ventanería. El municipio demanda. La empresa prueba con certificados que hizo el mantenimiento preventivo dos meses antes, que su personal estaba capacitado y que cumplió el reglamento técnico; no explica la causa de la fuga. Ese día había feria y la plaza estaba llena.',
     'Según el artículo 2356 del Código Civil y la sentencia SC4420-2020 de la Corte Suprema, el procurador judicial debe conceptuar que la empresa',
     ('responde, porque en la actividad peligrosa la diligencia no exonera y la empresa no probó ninguna causa extraña que explique la explosión', 'Correcto. Solo la fuerza mayor, el hecho de un tercero o el hecho exclusivo de la víctima liberan; el cuidado no basta.'),
     [('se exonera, porque al probar mantenimiento y cumplimiento del reglamento desvirtuó la presunción de culpa que pesaba en su contra por el gas', 'La diligencia no libera en el régimen de actividades peligrosas.'),
      ('se exonera, porque una fuga de causa desconocida es por definición un caso fortuito que la empresa no podía prever ni resistir con su cuidado', 'La causa desconocida no prueba un hecho imprevisible e irresistible.'),
      ('responde solo si el municipio prueba la negligencia concreta del técnico, porque la culpa sigue siendo el elemento central del art. 2356 vigente', 'La víctima prueba actividad, daño y nexo; no la culpa.')],
     'Código Civil, art. 2356; Corte Suprema, SC4420-2020', lib='SC4420', d=3, b=5, f='quepasa', r='Actividad peligrosa: el cuidado no salva; la causa extraña sí.'),

   MQ('M37q10', 'Misma explosión de gas frente al salón comunal de Funza, pero ahora el proceso penal y un peritaje acreditan que la fuga la provocó un tercero que, de madrugada y sin relación con la empresa, perforó la tubería enterrada para hacer una conexión clandestina, rompió el sello de seguridad y huyó. La empresa tenía la red señalizada y bajo monitoreo; la fuga estalló minutos después de la perforación.',
     'De acuerdo con el artículo 2356 del Código Civil y la sentencia SC4420-2020 de la Corte Suprema, el procurador judicial debe conceptuar que la empresa',
     ('se exonera, porque está probado un hecho exclusivo de un tercero, imprevisible e irresistible para ella, causa determinante del daño', 'Correcto. El hecho de un tercero es causa extraña cuando explica por sí solo el daño y la empresa no podía preverlo ni resistirlo.'),
     [('responde, porque en las actividades peligrosas el guardián responde siempre y ninguna causa ajena puede liberarlo de la reparación del daño causado', 'La responsabilidad objetiva admite causa extraña.'),
      ('responde solidariamente con el tercero, porque el art. 2344 hace responsable de todo el perjuicio a quienes intervienen en la producción del daño', 'La solidaridad supone que ambos sean responsables; aquí la empresa no lo es.'),
      ('se exonera, porque demostró que su red estaba señalizada y vigilada, y esa diligencia es suficiente para desvirtuar la responsabilidad', 'Llega a la conclusión correcta por la razón equivocada: la diligencia no exonera.')],
     'Código Civil, arts. 2344 y 2356; Corte Suprema, SC4420-2020', lib='SC4420', d=3, b=5, f='contrastado', r='Causa extraña probada (tercero exclusivo) sí exonera; la diligencia no.'),

   MQ('M37q11', 'En Cúcuta un municipio entregó en comodato gratuito una buseta a una fundación para transportar a adultos mayores. La fundación la dejó estacionada de noche en una vía sin vigilancia y se la robaron; el contrato le imponía guardarla en un parqueadero cerrado. En la conciliación ante la procuraduría judicial administrativa, la fundación dice que solo responde si actuó con culpa grave, porque no es una empresa.',
     'Según el artículo 13 de la Ley 80 de 1993 y los artículos 63 y 1604 del Código Civil, el procurador judicial debe advertir que la fundación',
     ('responde hasta de la culpa levísima, porque el comodato solo la beneficia a ella y además incumplió el deber de guardarlo en lugar cerrado', 'Correcto. En los contratos que solo benefician al deudor se responde de la culpa levísima; el contrato estatal se rige por esas reglas civiles.'),
     [('responde solo de la culpa grave, porque el préstamo gratuito beneficia al municipio que cumple su función social con los adultos mayores', 'El comodato beneficia al comodatario, no al comodante.'),
      ('no responde, porque el robo es un hecho de un tercero que constituye fuerza mayor y libera al deudor aunque estuviera incumpliendo el contrato', 'El caso fortuito no libera si sobrevino por culpa del deudor.'),
      ('responde de la culpa leve, porque en los contratos estatales la Ley 80 impone siempre ese grado de diligencia a todos los contratistas', 'La Ley 80 remite a las reglas civiles; no fija un grado único.')],
     'Ley 80 de 1993, art. 13; Código Civil, arts. 63 y 1604', lib='CCIV', d=3, b=4, f='mejor', r='Contrato que solo beneficia al deudor (comodato): culpa levísima.'),

   MQ('M37q12', 'Un proveedor de computadores de Montería pide conciliar con la gobernación por el pago tardío de un contrato: la entidad pagó seis meses después del plazo pactado, sin intereses de mora pactados. El proveedor reclama intereses y, además, $200 millones por la utilidad de una licitación de otra entidad en la que no pudo participar por falta de liquidez. Nada en el contrato aludía a esa licitación y no hay indicio de dolo.',
     'Conforme al artículo 1616 del Código Civil y al numeral 8 del artículo 4 de la Ley 80 de 1993, el procurador judicial debe considerar ajustada una fórmula que reconozca',
     ('los intereses de mora con la tasa supletiva de la Ley 80 y no la licitación, porque sin dolo solo se pagan los perjuicios previsibles al contratar', 'Correcto. La mora en dinero causa intereses sin probar perjuicio; la licitación frustrada no era previsible al contratar.'),
     [('los intereses y la utilidad de la licitación, porque todo perjuicio que sea consecuencia directa del incumplimiento debe indemnizarse siempre y en todo caso', 'Eso rige con dolo; sin dolo solo lo previsible.'),
      ('solo la utilidad de la licitación, porque los intereses de mora requieren pacto expreso en el contrato estatal para poder reconocerse', 'A falta de pacto, la Ley 80 fija una tasa supletiva.'),
      ('nada, porque el pago tardío de una entidad pública obedece a trámites presupuestales que constituyen fuerza mayor para la administración', 'Los trámites internos no son un imprevisto irresistible.')],
     'Código Civil, arts. 1616 y 1617; Ley 80 de 1993, art. 4, num. 8', lib='CCIV', d=3, b=5, f='mejor', r='Sin dolo: solo lo previsible al contratar; en dinero, intereses sin probar perjuicio.'),

   MQ('M37q13', 'En Tunja una señora de 82 años vendió su casa a un comerciante por $400 millones; recibió $160 millones y el saldo debía pagarse el 30 de junio de 2026, pero no se pagó. Interviene la procuraduría judicial para asuntos civiles por la situación de vulnerabilidad de la vendedora. El comprador sostiene que ella ya no puede pedir la resolución porque recibió parte del precio y que, si la pide, no tiene derecho a perjuicios.',
     'De acuerdo con los artículos 1546 y 1608 del Código Civil, el procurador judicial debe sostener que la vendedora',
     ('puede escoger entre la resolución y el cumplimiento, y en cualquiera de los dos casos tiene derecho a la indemnización de perjuicios', 'Correcto. La condición resolutoria tácita da la opción al contratante cumplido, siempre con perjuicios.'),
     [('solo puede pedir el cumplimiento, porque el pago parcial convalidó el contrato y extinguió la condición resolutoria tácita del art. 1546', 'El pago parcial no extingue la opción del contratante cumplido.'),
      ('puede pedir la resolución, pero sin perjuicios, porque la indemnización solo acompaña a la pretensión de cumplimiento forzado del contrato', 'El art. 1546 dice «en uno u otro caso con indemnización de perjuicios».'),
      ('debe requerir primero judicialmente al comprador, porque sin reconvención judicial no hay mora en los contratos de compraventa', 'Con plazo estipulado vencido, la mora se produce sin requerimiento.')],
     'Código Civil, arts. 1546 y 1608', lib='CCIV', d=3, b=4, f='mejor', r='Art. 1546: resolución o cumplimiento, a elección, y siempre con perjuicios.'),

   MQ('M37q14', 'Un estudiante de judicatura de la Procuraduría Judicial I de Pereira prepara un cuadro para una capacitación. Pone como ejemplo a un transportador que debía entregar repuestos a una planta y llegó tarde: la planta pagó $12 millones a un taller para un arreglo provisional y dejó de producir tres días, lo que le hizo perder $45 millones de utilidad comprobada. El estudiante clasificó ambos valores como lucro cesante.',
     'De acuerdo con los artículos 1613 y 1614 del Código Civil, la corrección que debe hacer el procurador al cuadro es que',
     ('los $12 millones son daño emergente y los $45 millones lucro cesante, porque uno salió del patrimonio y el otro dejó de entrar', 'Correcto. Daño emergente es la pérdida; lucro cesante, el provecho que deja de reportarse.'),
     [('ambos son daño emergente, porque cualquier valor que la planta tenga que asumir por el retardo es una pérdida y no una ganancia frustrada', 'La utilidad no producida es lucro cesante.'),
      ('los $12 millones son lucro cesante y los $45 millones daño emergente, porque lo que se pagó al taller era una inversión con retorno', 'Invierte las categorías del art. 1614.'),
      ('ninguno se indemniza, porque el retardo en el cumplimiento solo da lugar a intereses y no a daño emergente ni a lucro cesante', 'El art. 1613 incluye expresamente el retardo.')],
     'Código Civil, arts. 1613 y 1614', lib='CCIV', d=2, b=3, f='comprension', r='Lo que sale: daño emergente; lo que no entra: lucro cesante.'),

   MQ('M37q15', 'El 15 de marzo de 2022 el distrito de Riohacha pagó en un solo contado una condena de nulidad y restablecimiento: el juez anuló una declaratoria de insubsistencia por desviación de poder, pues el alcalde la firmó para dar el cargo a un aliado político. La sentencia quedó ejecutoriada el 1 de febrero de 2022. En diciembre de 2026 la procuradora judicial revisa el caso y encuentra que el comité de conciliación nunca estudió la repetición.',
     'De acuerdo con el artículo 90 de la Constitución y los artículos 4, 5 y 8 de la Ley 678 de 2001 (modificados por la Ley 2195 de 2022), la actuación más ajustada de la procuradora es',
     ('promover la repetición contra el exalcalde, porque la entidad dejó vencer sus seis meses y la anulación por desviación de poder hace presumir el dolo', 'Correcto. Vencidos los seis meses, el Ministerio Público puede demandar; el dolo se presume por la causal de anulación.'),
     [('pedir al comité que estudie la repetición, porque solo la entidad perjudicada está legitimada para demandar al servidor que causó el pago', 'Vencido el plazo de la entidad, el Ministerio Público está legitimado.'),
      ('archivar la revisión, porque la acción de repetición es facultativa y el comité puede abstenerse de ejercerla por razones de conveniencia', 'Es obligatoria; no ejercerla es falta disciplinaria.'),
      ('iniciar un proceso de responsabilidad fiscal contra el exalcalde, porque el pago de las condenas judiciales se recupera siempre por la vía del control fiscal', 'El instrumento del art. 90 para recuperar el pago es la repetición.')],
     'CP, art. 90; Ley 678 de 2001, arts. 4, 5 y 8 (mod. Ley 2195 de 2022)', lib='L678', d=3, b=5, f='mejor', r='Seis meses para la entidad; después, el Ministerio Público demanda.'),

   MQ('M37q16', 'Mismo pago de Riohacha: la condena quedó ejecutoriada el 1 de febrero de 2022 y el distrito la pagó completa y a tiempo el 15 de marzo de 2022. El apoderado del exalcalde, en una reunión previa con la procuradora en diciembre de 2026, sostiene que la repetición ya caducó porque el término se cuenta desde la ejecutoria de la sentencia condenatoria y no desde el pago. El exalcalde vive hoy en Valledupar.',
     'Conforme al artículo 11 de la Ley 678 de 2001, modificado por la Ley 2195 de 2022, la procuradora debe concluir que la acción',
     ('no ha caducado, porque los cinco años corren desde el día siguiente al pago oportuno y en diciembre de 2026 todavía hay tiempo para demandar', 'Correcto. Pagado el 15 de marzo de 2022, el término corre desde el 16 de marzo de 2022 y llega a marzo de 2027.'),
     [('caducó, porque el término de la repetición se cuenta desde la ejecutoria de la sentencia y desde febrero de 2022 ya pasaron más de cuatro años completos', 'El art. 11 cuenta desde el día siguiente al pago.'),
      ('caducó, porque la entidad tenía seis meses desde el pago y, vencidos, se extingue también la posibilidad de que cualquier otro demande', 'Los seis meses son para la entidad; luego puede demandar el Ministerio Público dentro de la caducidad.'),
      ('no caduca nunca, porque la acción de repetición protege el patrimonio público y las acciones de ese tipo son imprescriptibles en Colombia', 'La ley fija una caducidad de cinco años.')],
     'Ley 678 de 2001, arts. 8 y 11 (mod. Ley 2195 de 2022)', lib='L678', d=3, b=4, f='calculo', r='Repetición: cinco años desde el día siguiente al pago.'),

   MQ('M37q17', 'En el Juzgado Administrativo de Armenia avanza una reparación directa por la muerte de un peatón atropellado por una patrulla. En el expediente hay prueba de alcoholemia positiva del patrullero, tomada esa noche, y una sanción disciplinaria en firme por conducir embriagado. La Nación no llamó en garantía al patrullero. El juez acaba de decretar pruebas y faltan los testimonios. La familia del peatón tiene un pequeño negocio de arepas.',
     'De acuerdo con los artículos 19 y 20 de la Ley 678 de 2001 y el artículo 303 del CPACA, la actuación más ajustada del procurador judicial es',
     ('llamar en garantía al patrullero con fines de repetición antes de que termine el período probatorio, para definir allí su responsabilidad', 'Correcto. El Ministerio Público puede formular el llamamiento hasta antes de que finalice el período probatorio.'),
     [('esperar la sentencia y luego pedir a la Nación que demande en repetición, porque el llamamiento en garantía solo lo puede formular la entidad demandada', 'El Ministerio Público también está facultado para llamar en garantía.'),
      ('pedir la nulidad de lo actuado, porque la falta de vinculación del patrullero desde la demanda impide dictar sentencia válida contra la Nación', 'La no vinculación del agente no genera nulidad del proceso contra la entidad.'),
      ('solicitar que se condene directamente al patrullero y se absuelva a la Nación, porque su embriaguez es un hecho personal que rompe la imputación', 'La conducta del agente en servicio no excluye la imputación al Estado.')],
     'Ley 678 de 2001, arts. 19 y 20; CPACA, art. 303', lib='L678', d=3, b=5, f='mejor', r='El procurador puede llamar en garantía al agente hasta que termine el período probatorio.'),

   MQ('M37q18', 'En Yopal un contratista de pavimentación pide conciliar con el departamento: el precio del asfalto subió 60 % por un hecho internacional imprevisto posterior a la firma, no imputable a ninguna de las partes. Pide el pago de la diferencia de costos más la utilidad del 10 % que había calculado. La entidad responde que el art. 90 de la Constitución solo cubre daños extracontractuales y que nada debe.',
     'Con base en la sentencia C-333 de 1996 y en los artículos 5 (numeral 1) y 27 de la Ley 80 de 1993, el procurador judicial debe considerar que',
     ('procede volver a un punto de no pérdida, porque el imprevisto no es imputable a la entidad y el art. 90 también rige en lo contractual', 'Correcto. La C-333 extendió el art. 90 a lo contractual; por imprevistos no imputables el contratista vuelve a no perder, sin la utilidad.'),
     [('procede pagar la diferencia y la utilidad completa, porque todo desequilibrio obliga a restablecer la ecuación económica que existía al contratar', 'La ecuación original se restablece si el desequilibrio viene del incumplimiento de la entidad.'),
      ('no procede pago alguno, porque la responsabilidad del Estado del art. 90 de la Constitución no se aplica a las relaciones contractuales', 'La C-333 de 1996 dijo lo contrario.'),
      ('no procede pago alguno, porque un alza de precios es un riesgo normal que el contratista asume siempre al presentar su oferta en la licitación', 'Aquí el alza fue imprevista y extraordinaria, no un riesgo normal asumido.')],
     'Corte Constitucional, C-333 de 1996; Ley 80 de 1993, arts. 5, num. 1, y 27', lib='L80', d=3, b=5, f='mejor', r='Imprevisto no imputable: punto de no pérdida; incumplimiento de la entidad: ecuación original.'),

   MQ('M37q19', 'Ante la Procuraduría Judicial I Administrativa de Santa Marta se concilia una privación injusta de la libertad: un pescador estuvo detenido 20 meses y fue absuelto. El comité ofrece a la víctima, a su compañera y a sus dos hijas el perjuicio moral, y también 100 SMLMV a un primo que vivía en otro barrio. Para el primo solo se aportó el registro civil que prueba el parentesco; nadie declaró sobre su relación con el pescador.',
     'Según la sentencia de unificación de la Sección Tercera de 29 de noviembre de 2021 (rad. 46681) y el artículo 95 de la Ley 2220 de 2022, el procurador judicial debe advertir que',
     ('el rubro del primo carece de respaldo, porque fuera del primer grado el parentesco no hace presumir el perjuicio moral y no hay otra prueba', 'Correcto. La presunción cubre a la víctima, su compañera y parientes en primer grado; el primo debe probar y, además, no puede recibir lo mismo que la víctima.'),
     [('el acuerdo es correcto, porque el registro civil de cualquier pariente hasta el cuarto grado basta para presumir el perjuicio moral por la detención', 'La unificación de 2021 limitó la presunción al primer grado.'),
      ('el rubro de las hijas carece de respaldo, porque los perjuicios morales de las víctimas indirectas siempre exigen prueba testimonial de la aflicción', 'Para los parientes en primer grado el perjuicio se presume.'),
      ('nada puede conciliarse, porque la privación injusta de la libertad es un asunto penal que solo puede liquidar el juez de ejecución de penas', 'Es una reparación directa conciliable ante el Ministerio Público.')],
     'Consejo de Estado, Sección Tercera, Sala Plena, 29 nov. 2021, rad. 46681; Ley 2220 de 2022, art. 95', lib='J46681', d=3, b=5, f='mejor', r='Privación injusta: el moral se presume hasta el primer grado; los demás lo prueban.'),

   MQ('M37q20', 'En Mocoa un tramo de una vía municipal se desplomó tras un aguacero y arrastró una camioneta; murió su conductor. Seis meses antes la corporación autónoma regional había enviado al alcalde un informe que señalaba el talud como zona de amenaza alta y recomendaba obras de contención y cierre preventivo. El municipio no hizo nada. En la conciliación, su apoderado propone no pagar porque la lluvia fue fuerza mayor.',
     'Conforme al artículo 64 del Código Civil y al artículo 90 de la Constitución, el procurador judicial debe advertir al comité que',
     ('no hay fuerza mayor, porque el desplome era previsible por el informe recibido y omitir las obras es una falla del servicio imputable al municipio', 'Correcto. La fuerza mayor exige un imprevisto irresistible; un riesgo advertido y no atendido no es imprevisto.'),
     [('hay fuerza mayor, porque los fenómenos de la naturaleza son por definición irresistibles y liberan siempre al Estado de responsabilidad por sus efectos', 'Lo natural no basta: falta la imprevisibilidad.'),
      ('hay fuerza mayor parcial, de modo que el municipio debe pagar solo la mitad, porque la lluvia y la omisión concurrieron en igual medida al resultado', 'La fuerza mayor no se configura; no hay base para reducir a la mitad.'),
      ('la responsabilidad es de la corporación autónoma regional, porque fue ella la que identificó la amenaza y no ejecutó directamente las obras', 'La vía y su mantenimiento eran del municipio, que fue advertido.')],
     'Código Civil, art. 64; CP, art. 90', lib='CCIV', d=3, b=5, f='mejor', r='Riesgo advertido no es imprevisto: no hay fuerza mayor.'),

   MQ('M37q21', 'Mismo desplome de la vía municipal de Mocoa, pero ahora no existía ningún informe de riesgo; el talud había sido revisado un mes antes sin hallazgos, el IDEAM certificó una lluvia muy superior a cualquier registro histórico de la zona y el municipio cerró la vía una hora antes del colapso, con vallas y agentes. El conductor quitó las vallas y entró. Su familia pide conciliar.',
     'De acuerdo con los artículos 64 y 2357 del Código Civil y el artículo 95 de la Ley 2220 de 2022, el procurador judicial debe considerar que',
     ('no hay respaldo para un pago, porque se probó un evento imprevisible e irresistible y el hecho de la víctima, que entró pese al cierre', 'Correcto. Con causa extraña probada no hay responsabilidad que conciliar; avalar un pago lesionaría el patrimonio público.'),
     [('debe avalarse un pago total, porque la muerte de una persona en una vía municipal genera responsabilidad objetiva sin que puedan alegarse eximentes', 'Las eximentes operan; la responsabilidad no es automática.'),
      ('debe avalarse un pago reducido a la mitad, porque la culpa de la víctima siempre se compensa con la del municipio en partes iguales', 'No hay culpa municipal probada que compensar.'),
      ('debe declararse no conciliable el asunto, porque la fuerza mayor es una cuestión que solo puede decidir el juez y nunca el comité de la entidad', 'El asunto es conciliable; lo que falta es respaldo para pagar.')],
     'Código Civil, arts. 64 y 2357; Ley 2220 de 2022, art. 95', lib='CCIV', d=3, b=5, f='contrastado', r='Imprevisible, irresistible y víctima que entra pese al cierre: no hay qué pagar.'),

   MQ('M37q22', 'En Arauca se concilia el daño a cinco casas vecinas de un batallón atacado con explosivos por un grupo armado. No hubo aviso previo ni falla probada. El comité del Ministerio de Defensa decidió no conciliar porque «el ataque es un hecho de un tercero que exonera». Los convocantes aportaron avalúos de los daños y fotos. Uno de ellos es concejal del municipio.',
     'Con base en la sentencia de unificación de 19 de abril de 2012 (rad. 21515), el artículo 98 de la Ley 2220 de 2022 y el parágrafo del artículo 303 del CPACA, la actuación más ajustada del procurador judicial es',
     ('suspender la audiencia y pedir al comité que reconsidere, porque la jurisprudencia unificada imputa estos daños por daño especial pese al tercero', 'Correcto. Con jurisprudencia unificada y alta probabilidad de condena, el agente puede pedir la reconsideración.'),
     [('expedir de inmediato la constancia de no acuerdo, porque la decisión del comité de conciliación es definitiva y el agente no puede pedir que se revise', 'El agente sí puede pedir la reconsideración.'),
      ('aprobar el acuerdo en lugar del comité, porque el procurador puede imponer la fórmula cuando la entidad se aparta de la jurisprudencia', 'El agente no sustituye la voluntad de la entidad ni aprueba acuerdos.'),
      ('declarar no conciliable el asunto, porque los daños causados por grupos armados se reparan solo por la vía administrativa de víctimas', 'El daño es reclamable en reparación directa y es conciliable.')],
     'Consejo de Estado, rad. 21515 de 2012; Ley 2220 de 2022, art. 98; CPACA, art. 303, par.', lib='J21515', d=3, b=5, f='mejor', r='Jurisprudencia unificada y comité que se niega: se suspende y se pide reconsiderar.'),

   MQ('M37q23', 'En Turbo el municipio demanda a una naviera privada porque un buque mal maniobrado destruyó parte del muelle municipal. En la demanda juró que el daño valía $900 millones, discriminados por concepto. La naviera objetó razonadamente la estimación al contestar. Tras el dictamen pericial, el daño probado es de $400 millones. El apoderado del municipio pide condena por los $900 millones jurados.',
     'De acuerdo con el artículo 206 del CGP, modificado por la Ley 1743 de 2014, el procurador judicial debe conceptuar que procede',
     ('condenar por los $400 millones probados, con sanción para el municipio del 10 % de la diferencia, porque lo jurado superó en más del 50 % lo probado', 'Correcto. Objetado el juramento, vale lo probado; como $900 excede en 125 % a $400, opera la sanción del 10 % de $500 millones.'),
     [('condenar por los $900 millones, porque el juramento estimatorio hace prueba de la cuantía y el juez no puede reconocer una suma diferente de la jurada', 'Hace prueba solo si no se objeta; aquí se objetó.'),
      ('condenar por los $400 millones sin ninguna sanción, porque la sanción del juramento no se aplica cuando quien estimó es una entidad pública', 'La ley no exceptúa a las entidades públicas.'),
      ('negar la condena, porque al no coincidir lo jurado con lo probado el demandante pierde el derecho a cualquier indemnización por el muelle', 'La diferencia no extingue el derecho; se condena por lo probado.')],
     'CGP, art. 206 (mod. Ley 1743 de 2014)', lib='L1564', d=3, b=4, f='calculo', r='Juramento objetado: vale lo probado; si se exagera más del 50 %, 10 % de la diferencia.'),

   MQ('M37q24', 'En Medellín una ESE departamental convoca a conciliar a un proveedor que debía entregar un equipo de rayos X el 1 de marzo de 2026 y lo entregó el 1 de junio. El contrato no exige requerimiento para la mora. La ESE pide como perjuicio el arriendo de un equipo sustituto desde el 15 de enero de 2026, «porque desde entonces se veía venir el retraso». La ESE presta servicios en tres municipios.',
     'Conforme a los artículos 1608 y 1615 del Código Civil, aplicables por el artículo 13 de la Ley 80 de 1993, el procurador judicial debe advertir que el arriendo del equipo sustituto',
     ('solo es indemnizable desde el 1 de marzo de 2026, porque los perjuicios se deben desde la mora, que surgió al vencer el plazo sin entrega', 'Correcto. Con plazo pactado, la mora nace a su vencimiento, y desde ella se deben los perjuicios.'),
     [('es indemnizable desde el 15 de enero, porque basta que el incumplimiento sea previsible para que el deudor responda de los perjuicios anticipados', 'Antes del vencimiento no hay mora ni incumplimiento.'),
      ('no es indemnizable, porque la ESE debía requerir judicialmente al proveedor y sin esa reconvención nunca se constituyó la mora del contratista', 'Con plazo estipulado no se requiere reconvención, salvo norma que la exija.'),
      ('solo es indemnizable desde el 1 de junio, porque los perjuicios por el retardo se causan únicamente desde la fecha en que el deudor cumple', 'Invierte la regla: el retardo se indemniza desde la mora hasta el cumplimiento.')],
     'Código Civil, arts. 1608 y 1615; Ley 80 de 1993, art. 13', lib='CCIV', d=3, b=4, f='cuando', r='Perjuicios desde la mora; con plazo vencido hay mora sin requerimiento.'),

   MQ('M37q25', 'En Caucasia dos empresas privadas, una contratista y su subcontratista, instalaban fibra óptica y por descuido de ambas perforaron la tubería del acueducto municipal; el daño costó $240 millones. El municipio demandó solo a la contratista, que tiene mayor solvencia. La contratista contesta que, a lo sumo, debe la mitad, y que la otra mitad debe cobrarse a la subcontratista en otro proceso.',
     'Según el artículo 2344 del Código Civil, el procurador judicial que interviene en el proceso debe conceptuar que la contratista',
     ('responde por los $240 millones, porque si dos o más cometen la culpa cada uno es solidariamente responsable de todo el perjuicio', 'Correcto. La solidaridad permite al municipio cobrar todo a una; la contratista puede luego repetir contra la subcontratista.'),
     [('responde por $120 millones, porque la culpa compartida divide el perjuicio en partes iguales entre los coautores frente a la víctima', 'Frente a la víctima no hay división: hay solidaridad.'),
      ('no responde, porque la demanda debió dirigirse contra ambas empresas y la falta de una de ellas impide fallar el fondo del asunto', 'Siendo solidarias, el acreedor puede demandar a cualquiera.'),
      ('responde según el porcentaje de su participación en el contrato de fibra, porque así lo ordena la regla especial de los edificios del art. 2350', 'El art. 2350 es una excepción para la ruina de edificios, ajena al caso.')],
     'Código Civil, arts. 2344 y 2350', lib='CCIV', d=3, b=4, f='quepasa', r='Varios culpables: cada uno responde por todo frente a la víctima.'),

   MQ('M37q26', 'En Florencia un adolescente de 15 años que vive con sus padres rompió a pedradas, junto con otros jóvenes, las luminarias de un parque municipal recién inaugurado. El municipio demandó a los padres. Ellos alegan que su hijo ya tiene edad para responder solo y que no estaban presentes. No hay prueba de que hubieran intentado impedirlo ni de que les fuera imposible. El parque costó $2.000 millones.',
     'De acuerdo con los artículos 2346 y 2347 del Código Civil, el procurador judicial debe conceptuar que los padres',
     ('responden, porque el hijo menor habita con ellos y no probaron que con su autoridad y cuidado les fuera imposible impedir el hecho', 'Correcto. Los padres responden por el hijo menor que habita con ellos, salvo que prueben que no pudieron impedirlo.'),
     [('no responden, porque el adolescente es mayor de diez años, es capaz de culpa y por eso solo él debe responder con su patrimonio', 'Que el menor sea capaz de culpa no excluye la responsabilidad de los padres.'),
      ('no responden, porque no estaban presentes cuando ocurrió el daño y la responsabilidad por el hecho ajeno exige presencia del guardián', 'La ley no exige presencia; exige probar la imposibilidad de impedirlo.'),
      ('responden solo si el municipio prueba que educaron mal al hijo, porque la responsabilidad de los padres depende siempre de esa prueba', 'Esa es una hipótesis adicional; la regla general del art. 2347 basta.')],
     'Código Civil, arts. 2346, 2347 y 2348', lib='CCIV', d=2, b=3, f='quepasa', r='Hijo menor que vive con los padres: ellos responden salvo que prueben que no podían impedirlo.'),

   MQ('M37q27', 'La Procuraduría Judicial I Administrativa de Quibdó participó en una conciliación por inundaciones: el municipio aceptó pagar $600 millones por cultivos perdidos, sin ningún peritaje ni prueba de áreas sembradas; el procurador dejó constancia en el acta de su desacuerdo por falta de prueba. El juez aprobó el acuerdo. El apoderado del municipio, satisfecho, no piensa recurrir. El auto aprobatorio acaba de notificarse.',
     'De acuerdo con el artículo 243 del CPACA (modificado por la Ley 2080 de 2021) y el artículo 95 de la Ley 2220 de 2022, la actuación más ajustada del procurador es',
     ('apelar el auto que aprobó el acuerdo, porque es el único legitimado para hacerlo y el acuerdo carece de respaldo probatorio suficiente', 'Correcto. El auto que aprueba la conciliación solo puede apelarlo el Ministerio Público.'),
     [('pedir al apoderado del municipio que apele, porque el Ministerio Público no es parte en la conciliación y no puede recurrir lo que decida el juez', 'Ocurre lo contrario: solo el Ministerio Público apela el auto aprobatorio.'),
      ('presentar una acción de tutela contra el auto, porque las decisiones del juez sobre conciliaciones no admiten ningún recurso ordinario', 'Existe el recurso de apelación, que excluye la tutela.'),
      ('promover de inmediato la repetición contra el alcalde, porque el acuerdo aprobado ya produjo un daño al patrimonio que debe recuperarse', 'Aún no hay pago; lo oportuno es impugnar el auto.')],
     'CPACA, art. 243 (mod. Ley 2080 de 2021, art. 62); Ley 2220 de 2022, arts. 95 y 113', lib='L1437P2', d=3, b=5, f='mejor', r='El auto que aprueba la conciliación solo lo apela el Ministerio Público.'),

   MQ('M37q28', 'En Leticia el municipio ejecutó, con todos los permisos y por orden judicial, la demolición de un puente peatonal que amenazaba ruina. Durante dos años no construyó el reemplazo y una tienda de víveres que dependía del paso quedó aislada y cerró. En la conciliación, el comité dice que no hay daño antijurídico porque la demolición fue legal y ordenada por un juez.',
     'Según el artículo 90 de la Constitución y la sentencia C-333 de 1996, el procurador judicial debe advertir que',
     ('la licitud de la actuación no descarta el daño antijurídico, porque este se define por la carga que la víctima no debía soportar', 'Correcto. La antijuridicidad está en el daño, no necesariamente en la conducta.'),
     [('la licitud de la actuación descarta el daño antijurídico, porque el Estado solo responde cuando actúa de manera contraria a la ley o al reglamento', 'Confunde ilicitud de la conducta con antijuridicidad del daño.'),
      ('la orden judicial traslada toda la responsabilidad a la Rama Judicial, que es la única que puede ser convocada a conciliar por este daño', 'La demolición y la falta de reemplazo son actuaciones del municipio.'),
      ('el daño solo es indemnizable si se prueba dolo del alcalde, porque sin dolo no surge la obligación de reparar en cabeza del municipio', 'El dolo o la culpa grave importan para la repetición, no para la responsabilidad del Estado.')],
     'CP, art. 90; Corte Constitucional, C-333 de 1996', lib='C333', d=2, b=4, f='comprension', r='La antijuridicidad está en el daño, no en la conducta.'),
  ],
  [C('¿Qué es daño antijurídico?', 'El perjuicio que la víctima no tiene el deber jurídico de soportar, aunque la conducta estatal sea lícita.', 'CP, art. 90; C-333 de 1996'),
   C('¿El art. 90 cubre la responsabilidad contractual?', 'Sí: es un régimen general que comprende lo extracontractual, lo precontractual y lo contractual.', 'C-333 de 1996'),
   C('¿Qué título de imputación debe usar el juez?', 'El que corresponda a la realidad probatoria; la Constitución no privilegió ninguno.', 'Consejo de Estado, rad. 21515 de 2012'),
   C('Grado de culpa en el comodato', 'Levísima: el contrato solo beneficia al deudor (comodatario).', 'CC, arts. 63 y 1604'),
   C('Perjuicios del deudor que incumple sin dolo', 'Solo los previstos o previsibles al tiempo del contrato; con dolo, todos los directos.', 'CC, art. 1616'),
   C('¿Desde cuándo se deben los perjuicios?', 'Desde la mora; con plazo estipulado vencido hay mora sin requerimiento.', 'CC, arts. 1608 y 1615'),
   C('Art. 1546 en una frase', 'Ante el incumplimiento, el contratante cumplido elige resolución o cumplimiento, siempre con perjuicios.', 'CC, art. 1546'),
   C('¿Cómo se exonera quien ejerce una actividad peligrosa?', 'Solo con causa extraña: fuerza mayor, hecho de un tercero o hecho exclusivo de la víctima; la diligencia no basta.', 'CC, art. 2356; SC4420-2020'),
   C('Prescripción contra el empleador o los padres', 'Tres años desde la perpetración del acto.', 'CC, art. 2358'),
   C('Juramento estimatorio objetado', 'Vale lo probado; si lo jurado supera en más del 50 % lo probado, sanción del 10 % de la diferencia.', 'CGP, art. 206'),
   C('Perjuicio moral por privación injusta: ¿a quién se presume?', 'A la víctima directa, cónyuge o compañero y parientes en primer grado; los demás deben probarlo.', 'Consejo de Estado, rad. 46681 de 2021'),
   C('¿Quién puede apelar el auto que aprueba una conciliación administrativa?', 'Solo el Ministerio Público.', 'CPACA, art. 243'),
   C('Repetición: plazo de la entidad y caducidad', 'Seis meses desde el pago para la entidad; luego puede el Ministerio Público; caducidad de cinco años desde el día siguiente al pago.', 'Ley 678 de 2001, arts. 8 y 11'),
  ])

EX = {
'M37q01': '''**La regla.** El Estado responde por los daños antijurídicos que le sean imputables (CP, art. 90). La Sala Plena de la Sección Tercera del Consejo de Estado (19 abr. 2012, rad. 21515) unificó que la Constitución no privilegió ningún régimen: el juez escoge el título según la realidad probatoria.

**Interpretación.** Si no hay falla probada, el estudio no termina. El daño especial explica la responsabilidad cuando una actuación legítima o un ataque contra un objetivo estatal impone a un particular una carga excepcional que rompe la igualdad frente a las cargas públicas, con fundamento en la solidaridad y la equidad.

**En este caso.** No hubo aviso ni omisión, pero la casa quedó destruida por estar junto a la estación atacada: es el mismo patrón del caso de Silvia (Cauca) que resolvió la unificación. El concepto debe pedir revocar y condenar por daño especial.

**Las trampas.** Confirmar por falta de falla aplica la regla general como si fuera la única. El hecho del tercero no exoneró en el contexto del conflicto armado. Y no hay nulidad por el título: el juez encuentra el fundamento jurídico del fallo.''',
'M37q02': '''**La regla.** La sentencia de unificación de 2012 (rad. 21515) dice que corresponde al juez encontrar los fundamentos jurídicos del fallo y escoger el título de imputación que corresponda a lo probado; la Constitución no privilegió ninguno (CP, art. 90).

**Interpretación.** El demandante narra hechos; el título es una calificación jurídica. Cuando la prueba muestra una irregularidad del servicio, la falla es el título natural, y es preferible al daño especial porque pone en evidencia la conducta que debe corregirse y abre la puerta a la repetición si hubo dolo o culpa grave.

**En este caso.** La alerta temprana recibida y no atendida es una omisión probada. El procurador propone condenar por falla, aunque la demanda haya hablado de daño especial.

**Las trampas.** No hay «renuncia» por invocar un título. Tampoco se exige que la víctima nombre la falla desde la demanda. Y el disciplinario contra el comandante no suspende la reparación directa: son procesos independientes.''',
'M37q03': '''**La regla.** El agente del Ministerio Público vela porque el acuerdo no lesione el patrimonio público ni el orden jurídico y porque tenga **respaldo probatorio** (Ley 2220, art. 95); entre sus atribuciones está **pedir pruebas** (art. 98). El lucro cesante es la ganancia que deja de reportarse (CC, art. 1614) y debe probarse.

**Interpretación.** El control se hace rubro por rubro. El perjuicio moral de la esposa y la madre por la muerte tiene sustento en el parentesco; el lucro cesante exige prueba del ingreso de la víctima. Una declaración extrajuicio de quien recibirá el dinero tiene poco valor y no reemplaza la prueba de la actividad productiva y de su ingreso.

**En este caso.** Lo prudente es pedir pruebas (planillas, certificaciones, declaración de renta, testigos sin interés) y, si no llegan, dejar constancia de que ese rubro no tiene soporte y no avalarlo.

**Las trampas.** El comité decide si concilia, pero el agente controla la legalidad y el respaldo del acuerdo. Los perjuicios morales sí son conciliables. Y el procurador no impone cifras: propone fórmulas y controla.''',
'M37q04': '''**La regla.** El daño emergente es la pérdida que sale del patrimonio; el lucro cesante, la ganancia que deja de entrar (CC, art. 1614). Quien pide prueba el supuesto de hecho (CGP, art. 167). La reparación directa persigue el daño antijurídico (CPACA, art. 140).

**Interpretación.** El daño debe ser cierto. Una factura de una reparación hecha prueba una pérdida; un dictamen contable apoyado en libros de varios años prueba ventas dejadas de hacer. Una cotización de algo que no se compró ni se necesitaba no prueba pérdida alguna, y el abandono de los estudios del hijo no tiene relación probada con la obra.

**En este caso.** Están probados el daño emergente de la fachada ($18 millones) y el lucro cesante por las ventas perdidas que muestra el dictamen. Las vitrinas y la queja por el hijo quedan sin soporte.

**Las trampas.** El perjuicio material no se presume. La fachada no se reclama por acción de grupo: es un daño individual que cabe en la reparación directa. Y la cotización no reemplaza la prueba de un gasto efectivo.''',
'M37q05': '''**La regla.** Contra los terceros responsables (como el empleador del art. 2349) la acción prescribe en **tres años** desde la perpetración del acto (CC, art. 2358). La solicitud de conciliación extrajudicial **suspende** la prescripción hasta la constancia (Ley 2220, art. 56). La demanda **interrumpe** la prescripción si el admisorio se notifica al demandado dentro del **año** siguiente a la notificación al demandante (CGP, art. 94).

**Paso a paso.** Hecho: 14 mar. 2023 → tres años: 14 mar. 2026. Solicitud: 20 feb. 2026, cuando faltaban 22 días. Constancia: 10 abr. 2026; los 22 días se reanudan y llegan hasta el 2 may. 2026. Demanda: 24 abr. 2026, antes de ese límite. Notificación al municipio: 8 may. 2026; a la empresa: 1 jul. 2026, dentro del año. La interrupción opera desde la presentación de la demanda.

**Interpretación.** Los tres efectos se combinan: suspensión por la conciliación, presentación oportuna y notificación dentro del año.

**En este caso.** No hay prescripción.

**Las trampas.** La suspensión cubre la prescripción, no solo la caducidad. El término penal es para el autor punible, no para el tercero responsable. Y si la notificación es dentro del año, la interrupción no espera a la notificación.''',
'M37q06': '''**La regla.** La presentación de la demanda interrumpe la prescripción solo si el admisorio se notifica al demandado dentro del año contado desde el día siguiente a la notificación al demandante; pasado ese año, los efectos se producen con la notificación al demandado (CGP, art. 94). Contra el tercero responsable rigen tres años (CC, art. 2358).

**Paso a paso.** Con la suspensión por la conciliación, el término vencía el 2 may. 2026. El año del art. 94 corrió desde el 9 may. 2026 y vencía el 9 may. 2027, domingo; como el lunes 10 fue festivo, se extendió al martes 11 may. 2027 (CGP, art. 118). La empresa se notificó el 15 jun. 2027: fuera del año. La interrupción opera ese día, cuando el término ya había vencido.

**Interpretación.** Es el mismo caso de la pregunta anterior con un solo hecho cambiado: la demora del demandante en notificar.

**En este caso.** La prescripción alegada por la empresa debe prosperar.

**Las trampas.** La sola presentación no basta. La demora del municipio no suspende el año. Y no existe una regla que impida a un particular alegar prescripción frente a una entidad territorial en una acción indemnizatoria.''',
'M37q07': '''**La regla.** Toda persona responde del hecho de quienes están a su cuidado (CC, art. 2347). El empleador responde del daño que causen sus trabajadores **con ocasión del servicio**, y solo se libera si prueba que se comportaron de un modo **impropio** que no tenía medio de prever o impedir con el cuidado ordinario y la autoridad competente (art. 2349). Varios culpables responden solidariamente (art. 2344).

**Interpretación.** La causal de exoneración mira la conducta del trabajador en la ocasión del daño, no el cuidado con que se le contrató. Si el trabajador hacía exactamente la tarea encomendada, no hay conducta impropia.

**En este caso.** Los obreros excavaban según los planos de la constructora: el daño ocurrió con ocasión del servicio. La constructora responde por la tubería de la escuela.

**Las trampas.** La «diligencia en la elección» no es la causal del art. 2349. Demandar solo a los obreros es posible, pero no excluye al empleador. Y la culpa compartida genera solidaridad por el todo, no división por mitades.''',
'M37q08': '''**La regla.** El art. 2356 del Código Civil rige las actividades peligrosas. La Corte Suprema, en la SC4420-2020, explicó que el régimen es en sustancia objetivo y que, cuando concurren actividades peligrosas, no hay neutralización ni compensación de presunciones: el juez analiza la conducta objetiva y la contribución causal de cada parte. Si la víctima se expuso imprudentemente, la indemnización se reduce (art. 2357).

**Interpretación.** El caso tiene dos vehículos en marcha. La pregunta no es quién «tenía la presunción», sino cuánto contribuyó cada conducta al choque.

**En este caso.** El informe técnico muestra que el bus pasó en rojo y la volqueta iba con exceso de velocidad: hay concausa. Procede condenar a la empresa, pero reducir la indemnización en la proporción en que la conducta del conductor municipal contribuyó.

**Las trampas.** La neutralización de presunciones fue descartada por la Corte. La culpa de la víctima sí importa en el art. 2356. Y no hay hecho exclusivo de la víctima cuando ambas conductas contribuyeron.''',
'M37q09': '''**La regla.** En las actividades peligrosas (CC, art. 2356) la víctima prueba la actividad, el daño y el nexo causal; el demandado no se exonera probando diligencia o cuidado, sino solo con una causa extraña: fuerza mayor o caso fortuito, hecho de un tercero o hecho exclusivo de la víctima (Corte Suprema, SC4420-2020).

**Interpretación.** La conducción de gas por tubería es una actividad peligrosa. Los certificados de mantenimiento y capacitación muestran cuidado, pero el cuidado no es la causal que libera. Una causa desconocida no se convierte en fuerza mayor: quien alega el caso fortuito debe probar el hecho imprevisible e irresistible (CC, art. 1604, aplicado como principio probatorio, y art. 64).

**En este caso.** La empresa no explicó la causa de la fuga ni probó un hecho externo: responde por la fachada y la ventanería del salón comunal.

**Las trampas.** Hablar de «desvirtuar la presunción de culpa» es la tesis que la Corte abandonó. Exigir al municipio prueba de la negligencia del técnico invierte la carga. La feria es un dato de relleno.''',
'M37q10': '''**La regla.** El hecho de un tercero exonera cuando es la causa exclusiva del daño y resulta imprevisible e irresistible para el demandado (SC4420-2020; CC, art. 64). La solidaridad del art. 2344 supone que ambos sean responsables.

**Interpretación.** Es el caso anterior con un hecho cambiado: ahora está probada una causa extraña. La conexión clandestina, hecha de madrugada, rompiendo el sello y sin relación con la empresa, explica la explosión minutos después.

**En este caso.** La empresa se exonera por el hecho exclusivo de un tercero. El municipio podrá dirigirse contra ese tercero, identificado en el proceso penal.

**Las trampas.** La opción que exonera «porque la red estaba señalizada y vigilada» llega a la misma conclusión con una razón equivocada: la diligencia no es causal de exoneración en actividades peligrosas; lo es la causa extraña. Decir que el guardián responde siempre desconoce que el régimen objetivo admite causa extraña. Y la solidaridad no aplica a quien no es responsable.''',
'M37q11': '''**La regla.** Los contratos estatales se rigen por las normas civiles y comerciales, salvo lo regulado especialmente en la Ley 80 (art. 13). El deudor responde de la culpa levísima en los contratos que solo lo benefician a él (CC, art. 1604), y la culpa levísima es la falta de la esmerada diligencia de un hombre juicioso en sus negocios importantes (art. 63). El caso fortuito no libera si sobrevino por culpa del deudor (art. 1604).

**Interpretación.** El comodato es préstamo de uso gratuito: lo aprovecha el comodatario. Que la fundación cumpla fines sociales no cambia la estructura del contrato.

**En este caso.** La fundación responde hasta de la culpa levísima y, además, violó una obligación expresa: guardar la buseta en un parqueadero cerrado. El robo, facilitado por ese incumplimiento, no la libera.

**Las trampas.** El comodato no beneficia al comodante. El robo no es fuerza mayor cuando el deudor creó la oportunidad. La Ley 80 no fija un grado único de culpa: remite al Código Civil.''',
'M37q12': '''**La regla.** En las obligaciones de dinero la mora causa intereses sin que el acreedor deba justificar perjuicios (CC, art. 1617); en los contratos estatales sin pacto de intereses moratorios, la Ley 80 fija como tasa supletiva el doble del interés legal civil (art. 4, num. 8). Si no se puede imputar dolo al deudor, este solo responde de los perjuicios previstos o previsibles al contratar (CC, art. 1616).

**Interpretación.** La regla de previsibilidad limita el lucro cesante. Una licitación ajena, de la que nada se dijo al contratar, no era un perjuicio que la gobernación pudiera prever.

**En este caso.** La fórmula ajustada reconoce los intereses de mora por los seis meses de retraso y excluye la utilidad de la licitación frustrada.

**Las trampas.** «Todo perjuicio directo» es la regla para el deudor doloso, no para el que incumple sin dolo. Los intereses no requieren pacto expreso. Y los trámites presupuestales internos no son un imprevisto irresistible.''',
'M37q13': '''**La regla.** En los contratos bilaterales va envuelta la condición resolutoria por incumplimiento: el otro contratante puede pedir **a su arbitrio** la resolución o el cumplimiento, **en uno u otro caso con indemnización de perjuicios** (CC, art. 1546). El deudor está en mora cuando no cumple dentro del término estipulado, salvo que la ley exija requerimiento (art. 1608).

**Interpretación.** El pago parcial no convierte el contrato en irresoluble ni elimina la opción del contratante cumplido. Al resolverse, las partes vuelven al estado anterior (restituciones mutuas) y el incumplido indemniza.

**En este caso.** El saldo vencía el 30 de junio de 2026 y no se pagó: hay mora sin necesidad de requerimiento. La vendedora elige entre resolver (recuperar la casa, restituyendo lo recibido) o exigir el saldo, y en ambos casos reclama perjuicios.

**Las trampas.** El pago parcial no extingue la condición resolutoria. Los perjuicios acompañan las dos pretensiones. Con plazo estipulado no se necesita reconvención judicial.''',
'M37q14': '''**La regla.** La indemnización comprende el daño emergente y el lucro cesante, ya provengan del incumplimiento, del cumplimiento imperfecto o del **retardo** (CC, art. 1613). Daño emergente es el perjuicio o la pérdida; lucro cesante, la ganancia o provecho que deja de reportarse (art. 1614).

**Interpretación.** La pregunta útil es si el dinero **salió** del patrimonio o **dejó de entrar**. El pago al taller para el arreglo provisional salió del patrimonio de la planta; la utilidad de tres días sin producción nunca entró.

**En este caso.** Los $12 millones son daño emergente y los $45 millones, lucro cesante. Ambos se indemnizan si están probados, como aquí (la utilidad es «comprobada»).

**Las trampas.** No todo lo que se paga por el retardo es lucro cesante. Invertir las categorías es el error más frecuente en los cuadros de estudio. Y el retardo no da solo intereses: el art. 1613 lo incluye expresamente entre las fuentes de perjuicios.''',
'M37q15': '''**La regla.** Si el Estado paga por la conducta dolosa o gravemente culposa de un agente, debe repetir contra él (CP, art. 90). La entidad debe ejercer la acción dentro de los seis meses siguientes al pago total; si no lo hace, puede ejercerla el Ministerio Público (Ley 678, art. 8, mod. Ley 2195 de 2022). No ejercerla es falta disciplinaria (art. 4). Se presume el dolo cuando el acto fue anulado por desviación de poder (art. 5).

**Interpretación.** La repetición es obligatoria. El procurador judicial, que defiende el patrimonio público, tiene legitimación propia cuando la entidad deja vencer su plazo.

**En este caso.** El pago fue en marzo de 2022; los seis meses vencieron en septiembre de 2022. La procuradora puede demandar al exalcalde y apoyarse en la presunción de dolo derivada de la anulación por desviación de poder.

**Las trampas.** La entidad no es la única legitimada. La repetición no es facultativa ni de conveniencia. Y el control fiscal no es el medio que la Constitución prevé para recuperar lo pagado por condenas.''',
'M37q16': '''**La regla.** La acción de repetición caduca a los **cinco años** contados a partir del día siguiente a la fecha del pago o, a más tardar, desde el vencimiento del plazo que tiene la administración para pagar condenas (Ley 678, art. 11, mod. Ley 2195 de 2022). La entidad tiene seis meses para demandar; vencidos, puede hacerlo el Ministerio Público (art. 8).

**Paso a paso.** Pago completo y oportuno: martes 15 mar. 2022. El término corre desde el 16 mar. 2022. Cinco años llegan a marzo de 2027. En diciembre de 2026 la acción está vigente, con un margen de unos tres meses.

**Interpretación.** El punto de partida es el pago, no la ejecutoria. Los seis meses del art. 8 son una carga de la entidad y no extinguen la acción del Ministerio Público.

**En este caso.** La procuradora puede y debe demandar pronto.

**Las trampas.** Contar desde la ejecutoria adelanta el vencimiento sin base legal. Confundir los seis meses con la caducidad deja sin protección el patrimonio. Y la repetición no es imprescriptible: tiene caducidad legal.''',
'M37q17': '''**La regla.** En la reparación directa, la entidad directamente perjudicada **o el Ministerio Público** pueden llamar en garantía al agente presuntamente responsable, para que en el mismo proceso se decida su responsabilidad (Ley 678, art. 19), hasta antes de que finalice el período probatorio (art. 20). El CPACA confirma que el Ministerio Público puede pedir la vinculación de servidores cuya conducta dolosa o gravemente culposa originó la demanda (art. 303).

**Interpretación.** El llamamiento evita un segundo proceso y aprovecha la prueba ya recaudada. La alcoholemia positiva y la sanción disciplinaria en firme son indicios fuertes de dolo o culpa grave.

**En este caso.** Las pruebas están decretadas pero el período probatorio no ha terminado: el procurador está a tiempo de llamar en garantía al patrullero.

**Las trampas.** El Ministerio Público sí está facultado. La no vinculación del agente no anula el proceso contra la Nación. Y la embriaguez del patrullero en servicio no rompe la imputación al Estado: abre la repetición.''',
'M37q18': '''**La regla.** El art. 90 de la Constitución es una cláusula general que también se aplica a la responsabilidad contractual (C-333 de 1996). Si sobrevienen situaciones imprevistas no imputables al contratista, este tiene derecho a que se restablezca el equilibrio hasta un **punto de no pérdida**; si el desequilibrio obedece al incumplimiento de la entidad, a la **ecuación original** (Ley 80, art. 5, num. 1). Las partes deben restablecer la equivalencia rota por causas no imputables al afectado (art. 27).

**Interpretación.** La causa del desequilibrio define el alcance de lo que se paga. El hecho internacional imprevisto no es culpa de nadie: se cubre la pérdida, no la utilidad esperada.

**En este caso.** La fórmula ajustada reconoce el mayor costo del asfalto hasta un punto de no pérdida y excluye el 10 % de utilidad.

**Las trampas.** Pagar la utilidad aplica la regla del incumplimiento de la entidad. Negar el art. 90 en lo contractual contradice la C-333. Y un alza extraordinaria e imprevista no es el riesgo normal asumido en la oferta.''',
'M37q19': '''**La regla.** En la privación injusta de la libertad, la Sala Plena de la Sección Tercera (29 nov. 2021, rad. 46681) unificó que el perjuicio moral se presume para la víctima directa, su cónyuge o compañero permanente y sus parientes en primer grado; para los demás la prueba del parentesco no basta. Lo de los demás reclamantes no excede el 30 % de lo reconocido a la víctima directa. El acuerdo debe tener respaldo probatorio (Ley 2220, art. 95).

**Interpretación.** El primo es pariente en cuarto grado: necesita prueba de la afectación (testigos, cercanía, dependencia). Además, aun probada, su indemnización tiene tope inferior a la de la víctima.

**En este caso.** El rubro de 100 SMLMV para el primo carece de soporte y supera el tope. Los de la compañera y las hijas se apoyan en la presunción.

**Las trampas.** La presunción ya no llega al cuarto grado. Las hijas no necesitan prueba testimonial de la aflicción. Y la reparación por privación injusta es un asunto de reparación directa, conciliable ante el Ministerio Público.''',
'M37q20': '''**La regla.** Fuerza mayor o caso fortuito es el imprevisto al que no es posible resistir (CC, art. 64): deben concurrir imprevisibilidad e irresistibilidad. El Estado responde por los daños antijurídicos imputables a la acción u omisión de sus autoridades (CP, art. 90).

**Interpretación.** Un fenómeno natural no es por sí solo fuerza mayor. Si el riesgo fue advertido técnicamente y la autoridad no hizo lo recomendado, el evento era previsible y el daño se imputa a la omisión.

**En este caso.** El informe de la corporación autónoma regional calificó el talud como amenaza alta y recomendó obras y cierre. El municipio no hizo nada. Hay falla del servicio, y el procurador debe advertirlo al comité para que evalúe la alta probabilidad de condena.

**Las trampas.** Lo natural no es sinónimo de irresistible e imprevisto. No existe una «fuerza mayor parcial» que divida la condena por mitades. Y la corporación que advirtió el riesgo no es la responsable de la vía municipal.''',
'M37q21': '''**La regla.** La fuerza mayor exige un hecho imprevisible e irresistible (CC, art. 64). La exposición imprudente de la víctima reduce la indemnización y, si es la causa exclusiva, la excluye (art. 2357 y la regla del hecho exclusivo de la víctima). El agente del Ministerio Público solo avala acuerdos con respaldo probatorio y que no lesionen el patrimonio público (Ley 2220, art. 95).

**Interpretación.** Es el caso anterior con los hechos cambiados: sin informe de riesgo, con revisión reciente sin hallazgos, lluvia sin precedentes certificada por el IDEAM y cierre oportuno de la vía. Además, el conductor retiró las vallas.

**En este caso.** No hay daño imputable al municipio. Un pago no tendría respaldo y lesionaría el patrimonio público. El procurador debe advertirlo y no avalar el acuerdo.

**Las trampas.** La responsabilidad del Estado no es automática por ocurrir el daño en una vía pública. La culpa de la víctima no se «compensa» por mitades cuando no hay culpa del municipio. Y el asunto es conciliable: lo que falta es fundamento para pagar.''',
'M37q22': '''**La regla.** El agente del Ministerio Público puede pedir al comité de conciliación que reconsidere su decisión cuando hay alta probabilidad de condena o sentencias de unificación aplicables (Ley 2220, art. 98); el CPACA prevé que, si hay jurisprudencia unificada y la entidad se niega a conciliar, el agente suspende la audiencia para que el comité reconsidere (art. 303, par.). La sentencia de unificación de 2012 (rad. 21515) imputó por daño especial los daños a la casa vecina de una estación atacada y no aceptó el hecho del tercero como eximente.

**Interpretación.** El agente no impone el acuerdo, pero sí debe poner a la entidad frente al riesgo de una condena previsible.

**En este caso.** Ataque a un batallón, casas vecinas, avalúos aportados: el patrón es el de la unificación. Lo ajustado es suspender y pedir reconsideración.

**Las trampas.** La decisión del comité no es inmodificable. El procurador no aprueba acuerdos en lugar de la entidad. Y el daño es reclamable en reparación directa y conciliable; que uno de los vecinos sea concejal es un dato de relleno.''',
'M37q23': '''**La regla.** Quien pide indemnización la estima bajo juramento y discriminada; la estimación prueba el monto mientras no se objete razonadamente; objetada, se prueba. Si la cantidad estimada excede en más del 50 % la probada, quien la hizo paga el 10 % de la diferencia (CGP, art. 206, mod. Ley 1743 de 2014).

**Paso a paso.** Jurado: $900 millones. Probado: $400 millones. Exceso: $500 millones, es decir, 125 % de lo probado (más del 50 %). Sanción: 10 % de $500 millones = $50 millones a cargo del municipio, que es quien juró.

**Interpretación.** El juramento es un medio de prueba que pierde fuerza con la objeción razonada. La sanción no distingue entre particulares y entidades.

**En este caso.** La condena debe ser por $400 millones, y el procurador debe advertir el riesgo de la sanción para el patrimonio municipal (y la conveniencia de estimar con rigor en el futuro).

**Las trampas.** Condenar por lo jurado ignora la objeción. No hay excepción para entidades públicas. Y la diferencia no hace perder el derecho a lo probado.''',
'M37q24': '''**La regla.** Se debe la indemnización de perjuicios desde que el deudor se ha constituido en mora (CC, art. 1615). El deudor está en mora cuando no cumple dentro del término estipulado, salvo que la ley exija requerimiento (art. 1608). Estas reglas se aplican al contrato estatal (Ley 80, art. 13).

**Interpretación.** Antes del vencimiento del plazo no hay incumplimiento: hay, a lo sumo, un temor de retraso. Si la entidad decidió arrendar un equipo antes del vencimiento, ese gasto no proviene del retardo.

**En este caso.** El plazo vencía el 1 de marzo de 2026; desde ese día hay mora y desde ese día se indemniza el arriendo del equipo sustituto, hasta la entrega del 1 de junio.

**Las trampas.** La previsibilidad del art. 1616 mide qué perjuicios se indemnizan, no desde cuándo. Con plazo estipulado no hace falta reconvención judicial. Y la regla no es indemnizar desde el cumplimiento, sino desde la mora hasta el cumplimiento.''',
'M37q25': '''**La regla.** Si un delito o culpa ha sido cometido por dos o más personas, cada una es **solidariamente responsable de todo el perjuicio**, salvo las excepciones de los arts. 2350 (ruina de edificios) y 2355 (cosas que caen de la parte superior de un edificio) (CC, art. 2344).

**Interpretación.** La solidaridad protege a la víctima: puede cobrar el total a cualquiera de los responsables. La distribución interna entre ellos se arregla después, entre los deudores.

**En este caso.** El municipio puede cobrar los $240 millones a la contratista. Esta, si paga, podrá dirigirse contra la subcontratista por su parte.

**Las trampas.** La división por mitades confunde la relación interna con la externa. No se exige demandar a todos los coautores. Y el art. 2350, que reparte por cuotas en la ruina de edificios, es una excepción que no aplica a una tubería perforada.''',
'M37q26': '''**La regla.** Los menores de diez años no son capaces de culpa; de sus daños responden quienes los tienen a cargo si hubo negligencia (CC, art. 2346). Los padres responden del hecho de los hijos menores que habiten en la misma casa, y cesa su responsabilidad si con la autoridad y el cuidado que su calidad les confiere no hubieran podido impedir el hecho (art. 2347). Además responden siempre por los daños que provengan de mala educación o hábitos viciosos que les dejaron adquirir (art. 2348).

**Interpretación.** Que el adolescente sea capaz de culpa permite demandarlo a él, pero no excluye la responsabilidad de los padres. La carga de probar la imposibilidad de impedir el hecho es de ellos.

**En este caso.** El hijo de 15 años vive con sus padres y no probaron nada sobre la imposibilidad de impedir el daño: responden frente al municipio.

**Las trampas.** La ley no exige que los padres estuvieran presentes. La prueba de la mala educación es necesaria solo para el supuesto especial del art. 2348, no para la regla general del art. 2347.''',
'M37q27': '''**La regla.** El auto que aprueba una conciliación es apelable, pero **solo puede apelarlo el Ministerio Público** (CPACA, art. 243, mod. Ley 2080 de 2021, art. 62). El agente vela porque el acuerdo tenga respaldo probatorio y no lesione el patrimonio público (Ley 2220, art. 95), y el auto que decide la aprobación es apelable (art. 113).

**Interpretación.** Las partes que acordaron no tienen interés en atacar la aprobación; por eso la ley reserva el recurso al Ministerio Público, guardián del patrimonio público y de la legalidad.

**En este caso.** El procurador ya dejó constancia de su desacuerdo por falta de prueba. Notificado el auto, lo que corresponde es apelarlo dentro del término y sustentar la falta de respaldo probatorio de los $600 millones.

**Las trampas.** El Ministerio Público no es un convidado de piedra: es el único legitimado para apelar la aprobación. Existiendo apelación, la tutela es improcedente. Y la repetición presupone un pago ya hecho por dolo o culpa grave de un agente.''',
'M37q28': '''**La regla.** El Estado responde por los daños antijurídicos que le sean imputables (CP, art. 90). La C-333 de 1996 definió el daño antijurídico como el perjuicio que la persona no tiene el deber jurídico de soportar, y precisó que no exige que la conducta del Estado sea ilícita.

**Interpretación.** La antijuridicidad se predica del daño, no de la conducta. Una actuación lícita puede imponer a un particular una carga excepcional. El dolo o la culpa grave del alcalde importan para la repetición, no para la responsabilidad del municipio.

**En este caso.** La demolición fue legal, pero dejar dos años sin reemplazo un paso del que dependía la tienda pudo imponerle una carga que no tenía que soportar. El comité no puede descartar la responsabilidad solo porque la demolición fue lícita; debe estudiar el daño y su imputación.

**Las trampas.** Confundir ilicitud de la conducta con antijuridicidad del daño. Trasladar la responsabilidad a la Rama Judicial, cuando la orden solo autorizó la demolición y la omisión posterior es del municipio. Y exigir dolo del alcalde para que responda el municipio.''',
}

ENSAYOS = [E('P37', 'g2', 'Una conciliación por la muerte de un motociclista: qué avala y qué no avala el procurador', ['M37'], 7, '''
El agente del Ministerio Público no es un notario de acuerdos. Cuando una entidad decide pagar, el procurador judicial verifica que exista responsabilidad, que cada rubro esté probado y que el dinero público se entregue por una razón jurídica. Esta lectura resuelve un caso completo con el método **hechos → problema jurídico → norma y jurisprudencia → valoración probatoria → decisión**.

## Los hechos

Usted es procurador judicial I para asuntos administrativos en Valledupar. Recibe una solicitud de conciliación de la familia de un motociclista de 34 años que murió el 6 de septiembre de 2025, a las 9:40 p. m., al caer en una zanja abierta por el municipio para cambiar una tubería. Los convocantes son la compañera permanente, dos hijos menores, la madre y un hermano.

El expediente trae: el informe policial de tránsito, que dice que la zanja no tenía vallas ni luces; fotos tomadas por vecinos esa noche; el contrato de obra del municipio, que obligaba al contratista a señalizar día y noche; el dictamen de medicina legal, con alcoholemia **positiva en grado 1** del motociclista; certificados laborales que muestran que trabajaba como mecánico con un ingreso de $2,4 millones mensuales y aportes a seguridad social; los registros civiles de todos los convocantes; y una declaración extrajuicio del hermano, que dice que «sufrió mucho».

El comité de conciliación del municipio decidió conciliar así: 100 SMLMV de perjuicio moral para cada uno de los cinco convocantes y el 100 % del lucro cesante liquidado sobre el ingreso certificado.

## Paso 1: el problema jurídico

Hay tres preguntas: **¿hay responsabilidad del municipio?, ¿hubo participación de la víctima que reduzca la indemnización?, ¿cada rubro tiene respaldo probatorio?** El procurador no las responde por intuición: responde con la norma y con la prueba, porque la Ley 2220 de 2022 le encarga velar porque el acuerdo no lesione el patrimonio público ni el orden jurídico y porque tenga **respaldo probatorio** (art. 95), y le permite **pedir pruebas** y pedir al comité que reconsidere (art. 98).

## Paso 2: la norma y la jurisprudencia

- **Art. 90 de la Constitución:** el Estado responde por los daños antijurídicos que le sean imputables, causados por la acción o la omisión de sus autoridades. La C-333 de 1996 define el daño antijurídico como el que la víctima no tiene el deber jurídico de soportar.
- **Título de imputación:** la Sala Plena de la Sección Tercera (19 abr. 2012, rad. 21515) unificó que la Constitución no privilegió ningún régimen; el título se escoge según la prueba. Aquí la prueba apunta a una **falla del servicio**: una obra pública abierta de noche sin señalización.
- **Participación de la víctima:** el art. 2357 del Código Civil dispone que la apreciación del daño está sujeta a reducción si quien lo sufrió se expuso a él imprudentemente. La concurrencia no exonera: reduce.
- **Perjuicios materiales:** el lucro cesante es la ganancia que deja de reportarse (CC, art. 1614) y debe estar probado.
- **Perjuicio moral:** en la jurisprudencia de unificación de la Sección Tercera los niveles se fijan según la cercanía con la víctima, y en materia de privación injusta de la libertad la sentencia de 29 de noviembre de 2021 (rad. 46681) limitó la presunción al cónyuge o compañero y a los parientes en primer grado. Para esta lectura basta una idea segura: **el parentesco cercano permite inferir el dolor; los parientes más lejanos necesitan otra prueba**, y la cifra de cada nivel no puede ser la misma para todos sin justificación.

## Paso 3: la valoración probatoria

**Responsabilidad.** El informe de tránsito y las fotos coinciden: la zanja no tenía vallas ni luces. El contrato muestra que la señalización era una obligación de la obra municipal. Que la ejecutara un contratista no cambia el análisis frente a la víctima: la obra es pública y el municipio, dueño de ella, debía vigilar que se cumpliera la señalización. La falla está probada.

**Concurrencia.** La alcoholemia positiva es un hecho probado. ¿Fue la causa exclusiva? No: aun un conductor sobrio, de noche, difícilmente ve una zanja sin luces. ¿Contribuyó? Es razonable sostener que redujo la capacidad de reacción. La consecuencia es una **reducción** de la indemnización, no una exoneración. Un acuerdo que paga el 100 % ignora una prueba que el juez tendría en cuenta.

**Lucro cesante.** Aquí sí hay respaldo: certificados laborales y aportes a seguridad social. La liquidación debe partir del ingreso probado y descontar la parte que la víctima destinaba a sí misma, según la técnica que use el juez; el procurador verifica que la fórmula no infle la base.

**Perjuicio moral.** La compañera, los hijos y la madre tienen registros civiles que prueban la cercanía. El hermano también prueba el parentesco, pero recibe lo mismo que la compañera y los hijos sin ninguna razón: su único soporte adicional es su propia declaración. Pagar 100 SMLMV a cada uno, sin distinguir niveles, no tiene sustento.

## Paso 4: la decisión

El procurador:

1. **Deja constancia** de que la responsabilidad del municipio está soportada por falla del servicio.
2. **Pide al comité que reconsidere** dos puntos: la reducción por la concurrencia de la víctima (art. 2357 CC) y la tasación diferenciada del perjuicio moral según la cercanía de cada convocante, con prueba adicional para el hermano.
3. **Suspende** la audiencia para ese fin (Ley 2220, art. 98).
4. Si el comité mantiene la fórmula sin soporte, **no la avala** en esos rubros y deja constancia en el acta. Y si el juez la aprueba de todos modos, recuerda que **solo el Ministerio Público puede apelar el auto que aprueba la conciliación** (CPACA, art. 243).
5. Advierte al comité que, si se paga por la omisión de servidores que actuaron con culpa grave (por ejemplo, el supervisor que no exigió la señalización), debe estudiar la **repetición** dentro de los seis meses siguientes al pago; si no lo hace, puede ejercerla el Ministerio Público (Ley 678 de 2001, art. 8, mod. Ley 2195 de 2022).

## Lo que debe quedar

Conciliar no es pagar todo lo pedido. El procurador avala el acuerdo cuando la responsabilidad es probable y cada rubro tiene prueba; pide reconsiderar lo que no la tiene; y deja constancia cuando el dinero público se entrega sin razón jurídica. **Responsabilidad probada, concurrencia valorada, rubro por rubro con soporte**: esa es la fórmula.
''')]
