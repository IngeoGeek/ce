# -*- coding: utf-8 -*-
"""Módulo M51 · Oralidad y redacción jurídica: el concepto y la intervención oral del Ministerio Público.
Fuentes leídas el 15 dic. 2026:
- CGP (Ley 1564 de 2012), Normograma de la Cancillería: https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012.htm (art. 46),
  .../ley_1564_2012_pr002.htm (arts. 103, 107 y 118), .../ley_1564_2012_pr007.htm (arts. 318 y 322), .../ley_1564_2012_pr009.htm (arts. 372 y 373).
- CPACA: https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr004.htm (arts. 180, 181 y 182) y Ley 2080 de 2021
  (arts. 39 a 42): https://cancilleria.gov.co/normograma/compilacion/docs/ley_2080_2021.htm
- Ley 906 de 2004, Normograma de la Cancillería: .../ley_0906_2004_pr003.htm (arts. 153 a 155), .../ley_0906_2004_pr004.htm (arts. 176 a 179),
  .../ley_0906_2004_pr008.htm (arts. 357 a 361), .../ley_0906_2004_pr009.htm (arts. 372 a 404), .../ley_0906_2004_pr010.htm (arts. 437 a 447).
- Ley 2213 de 2022, Normograma de la PGN: https://apps.procuraduria.gov.co/normograma/compilacion/docs/ley_2213_2022.htm (arts. 1, 2, 3 y 7).
No se cita ninguna guía o manual de lenguaje claro: las pautas de redacción del módulo son propias y se apoyan en los criterios de desempeño del empleo.
Casos y textos propios. Fechas calculadas con tools/festivos.py."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

LIB = [
 LB("L1564", "Ley 1564 de 2012 (Código General del Proceso)", "Oralidad: audiencias, intervenciones y recursos en audiencia", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012_pr002.htm",
    [("Art. 107", "Las audiencias las preside el juez; su ausencia genera nulidad. Comienzan a la hora señalada aunque no estén las partes; quien llegue tarde las toma en el estado en que se encuentren. Se desarrollan sin interrupciones. Las intervenciones no excederán de veinte minutos, salvo norma en contrario; el juez, de oficio o a petición, puede ampliar el tiempo garantizando la igualdad, sin recurso. Se graban; son públicas; las intervenciones orales no pueden sustituirse por escritos. Parágrafo: las partes pueden participar por videoconferencia u otro medio técnico si por causa justificada el juez lo autoriza."),
     ("Art. 118", "Cómputo de términos: el término concedido en audiencia a quien estaba facultado para concurrir corre desde su otorgamiento; el concedido fuera de audiencia, desde el día siguiente a la notificación. En los términos de días no se cuentan los de vacancia judicial ni aquellos en que el juzgado permanezca cerrado."),
     ("Art. 318", "La reposición contra un auto dictado en audiencia debe interponerse en forma verbal inmediatamente se pronuncie el auto; fuera de audiencia, por escrito dentro de los tres días siguientes."),
     ("Art. 322", "La apelación contra la providencia dictada en audiencia se interpone en forma verbal inmediatamente después de pronunciada. Si se apela una sentencia, el apelante precisa los reparos concretos al interponer el recurso en la audiencia o dentro de los tres días siguientes a su finalización o a la notificación de la dictada por fuera de audiencia; sobre ellos versará la sustentación ante el superior. Si no se precisan, el recurso se declara desierto."),
     ("Art. 372, nums. 7 a 9", "En la audiencia inicial el juez interroga oficiosamente y de modo exhaustivo a las partes, fija el litigio, ejerce control de legalidad para sanear vicios y asegurar la sentencia de fondo (verificando la integración del litisconsorcio necesario) y, si no hay pruebas que practicar, dicta sentencia tras oír a las partes hasta por veinte minutos cada una."),
     ("Art. 373", "En la audiencia de instrucción y juzgamiento se practican las pruebas (peritos, testigos, demás pruebas), se oyen los alegatos, primero del demandante y luego del demandado y de las demás partes, hasta por veinte minutos cada uno, ampliables sin recurso, y se dicta sentencia oral, con receso hasta de dos horas. Si no es posible, el juez deja constancia de las razones, anuncia el sentido del fallo con una breve exposición de sus fundamentos y emite la decisión escrita dentro de los diez días siguientes."),
    ], vig="Texto del Normograma de la Cancillería (actualizado a julio de 2019).", v=True),
 LB("L1437P2", "Ley 1437 de 2011 (CPACA), parte segunda", "Audiencias del proceso contencioso administrativo", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr004.htm",
    [("Art. 180, nums. 5, 7 y 10", "En la audiencia inicial el juez decide los vicios y adopta las medidas de saneamiento necesarias para evitar sentencias inhibitorias; pregunta por los hechos en que hay acuerdo y fija el litigio; solo decreta las pruebas pedidas por las partes y terceros que sean necesarias para demostrar los hechos en que exista disconformidad."),
     ("Art. 181", "Audiencia de pruebas. Si el juez considera innecesaria la audiencia de alegaciones y juzgamiento, ordena presentar alegatos por escrito dentro de los diez días siguientes; en las mismas oportunidades señaladas para alegar puede el Ministerio Público presentar su concepto. La sentencia se dicta dentro de los veinte días siguientes al vencimiento de ese término."),
     ("Art. 182A (adic. Ley 2080, art. 42)", "Sentencia anticipada antes de la audiencia inicial cuando se trate de asuntos de puro derecho, no haya pruebas que practicar o solo se pidan las documentales aportadas sin tacha; el juez fija el litigio, decide sobre las pruebas y corre traslado para alegar por escrito como prevé el art. 181; la sentencia se dicta por escrito."),
     ("Art. 182, num. 1", "En la audiencia de alegaciones y juzgamiento se oye a las partes hasta por veinte minutos a cada una; también se oye al Ministerio Público cuando este a bien lo tenga."),
    ], v=True),
 LB("L906", "Ley 906 de 2004 (Código de Procedimiento Penal)", "Audiencias, interrogatorio cruzado, objeciones, alegatos y recursos", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_0906_2004_pr009.htm",
    [("Arts. 153 a 155", "Lo que no deba resolverse en la acusación, la preparatoria o el juicio se tramita en audiencia preliminar ante el juez de control de garantías (art. 154 enumera, entre otras, el control de legalidad de registros, allanamientos e interceptaciones, la prueba anticipada, las medidas de aseguramiento y la imputación). Las audiencias preliminares se hacen con presencia del imputado o de su defensor; la asistencia del Ministerio Público no es obligatoria. Son reservadas las de control de legalidad de allanamientos, registros, interceptaciones y vigilancia de personas, entre otras."),
     ("Arts. 176 a 178", "Recursos ordinarios: reposición (oral e inmediata en audiencia) y apelación. Se conceden en efecto suspensivo, entre otros, el auto que niega la práctica de prueba en el juicio oral y el que decide sobre la exclusión de una prueba del juicio oral. La apelación de autos se interpone, sustenta y se corre traslado a los no impugnantes en la respectiva audiencia."),
     ("Arts. 391 a 393", "El testigo es interrogado primero por quien lo ofreció (directo), sin preguntas sugestivas ni insinuación de respuestas; luego contrainterrogatorio, redirecto y nuevas preguntas de la otra parte. Las preguntas versan sobre hechos específicos; el juez prohíbe la pregunta sugestiva, capciosa o confusa y la que tienda a ofender al testigo. El contrainterrogatorio busca refutar lo contestado y puede usar declaraciones previas."),
     ("Art. 395", "La parte que no está interrogando o el Ministerio Público pueden oponerse a la pregunta del interrogador cuando viole alguna de las reglas o incurra en alguna prohibición; el juez decide inmediatamente si la oposición es fundada."),
     ("Art. 397", "El interrogatorio por el juez es excepcional. Terminados los interrogatorios de las partes, el juez y el Ministerio Público pueden hacer preguntas complementarias para el cabal entendimiento del caso."),
     ("Art. 443", "Alegatos: el fiscal expone primero; luego el representante de las víctimas, si lo hay, y el Ministerio Público, en ese orden; finalmente la defensa. Los argumentos de la defensa solo pueden ser controvertidos por la Fiscalía; en ese caso la defensa tiene réplica y siempre el último turno."),
    ], v=True),
 LB("L2213", "Ley 2213 de 2022 (uso de las TIC en las actuaciones judiciales)", "Audiencias virtuales y deberes digitales", "PGN · Normograma",
    "https://apps.procuraduria.gov.co/normograma/compilacion/docs/ley_2213_2022.htm",
    [("Art. 2", "Se utilizan los medios tecnológicos en todas las actuaciones, audiencias y diligencias cuando se disponga de ellos de manera idónea; no se exigen firmas manuscritas ni presentaciones personales; la población rural, los grupos étnicos, las personas con discapacidad y quienes tengan dificultades con lo digital pueden ser atendidos de forma presencial."),
     ("Art. 3 (deber de copia)", "Los sujetos procesales envían por el canal digital elegido un ejemplar de sus memoriales o actuaciones a los demás sujetos procesales, simultáneamente con copia incorporada al mensaje enviado a la autoridad judicial."),
     ("Art. 7 (detalle)", "Las audiencias se realizan por medios tecnológicos, permitiendo la presencia virtual o telefónica de todos los sujetos procesales, sin necesidad de la autorización del art. 107 del CGP. Excepcionalmente serán presenciales las audiencias de práctica de pruebas cuando la seguridad, la inmediación y la fidelidad lo exijan, de oficio o a solicitud motivada; en ese caso solo están obligados a ir el sujeto de prueba, quien pidió la presencialidad y el juez; los demás pueden asistir de forma presencial o virtual. En lo penal hay reglas especiales sobre presencialidad."),
    ], v=True),
]

LECC = [
 L('M51l1', 'La estructura del concepto y de la intervención del Ministerio Público', '''
El agente del Ministerio Público interviene en defensa del **orden jurídico, el patrimonio público y los derechos fundamentales** (CP, art. 277; CGP, art. 46; CPACA, art. 303; Ley 906, art. 111). Su concepto no es el escrito de un apoderado: no defiende a una parte, sino la legalidad. Los criterios de desempeño del empleo piden intervenciones con **identificación precisa del problema jurídico**, análisis de normas y jurisprudencia, **valoración probatoria** y **argumentación oral**.

**Estructura de seis pasos** (sirve para el concepto escrito y para el alegato oral):

| Paso | Qué contiene | Error típico |
|---|---|---|
| 1. Antecedentes | Lo indispensable: partes, pretensión, decisión recurrida, estado del proceso | Copiar la demanda y la contestación |
| 2. Problema jurídico | Una pregunta que contiene el **hecho decisivo** y la **norma** en disputa | Preguntas genéricas («¿tiene derecho?») |
| 3. Tesis | La respuesta, **anticipada** en una o dos frases | Dejar la conclusión para la última página |
| 4. Fundamentos | Normas y jurisprudencia aplicadas al caso: **subregla** y analogía de hechos | Transcribir artículos y sentencias sin aplicarlos |
| 5. Valoración probatoria | Qué hecho está probado, **con qué medio** y por qué se le cree; qué no está probado | «Está demostrado» sin decir con qué |
| 6. Solicitud concreta | Qué decisión pide, numeral por numeral (confirmar, revocar, declarar, negar) | «Que se haga justicia» |

**Cómo se formula un buen problema jurídico.** Contiene el hecho que decide y la regla que se discute: «¿Caducó el medio de control si la solicitud de conciliación, radicada antes del vencimiento, suspendió el término hasta la expedición de la constancia?». Lo que no decide (el municipio, la profesión del demandante) se queda en los antecedentes.

**Jurisprudencia.** Se cita para **aplicar una subregla**: se identifica la regla de decisión, se muestra que los hechos relevantes son análogos o se explica por qué el caso es distinto. Transcribir párrafos sin aplicarlos no es argumentar.

> Para recordarlo: **antecedentes breves, una pregunta, una respuesta, sus razones, sus pruebas y una petición que el juez pueda copiar en la parte resolutiva.**
''', rec='Seis pasos: antecedentes, problema jurídico (hecho decisivo + norma), tesis anticipada, fundamentos aplicados, valoración probatoria, solicitud concreta numeral por numeral.', trampa='Escribir como apoderado de una parte o terminar con una petición genérica que el juez no puede convertir en decisión.', fuentes=['CPDER', 'L1564', 'L1437P2', 'L906']),
 L('M51l2', 'Redacción jurídica: claridad, precisión y errores frecuentes', '''
**Claridad.** Una idea por párrafo; frases cortas; sujeto, verbo y complemento en orden; voz activa cuando importa quién actúa («el municipio no señalizó la obra», mejor que «no fue efectuada la señalización»). Las fechas, los términos y los artículos se escriben completos y exactos.

**Precisión: los términos no son sinónimos.**

| Se confunde | Diferencia | Norma |
|---|---|---|
| Caducidad / prescripción | El medio de control **caduca** (plazo para demandar); el derecho **prescribe** | CPACA, art. 164 |
| Inadmitir / rechazar | Se **inadmite** para corregir en diez días; se **rechaza** por caducidad, por no corregir o por no ser controlable | CPACA, arts. 169 y 170 |
| Exclusión / nulidad | Se **excluye** la prueba ilícita; la nulidad del proceso es excepcional | Ley 906, arts. 23 y 455 |
| Concepto / decisión | El Ministerio Público **solicita** y **conceptúa**; el juez **decide** | CGP, art. 46 |

**Errores frecuentes.**
- **Silla equivocada:** «solicitamos que se condene a nuestro favor», adjetivos contra una parte, tono de alegato de apoderado. El agente escribe en forma impersonal y neutral, en defensa del orden jurídico.
- **Relleno:** transcribir normas completas, repetir los hechos tres veces, citar sentencias sin decir para qué.
- **Conclusión escondida:** la tesis aparece en la última página.
- **Prueba sin fuente:** «está probado» sin indicar el medio.
- **Petición ambigua:** «que se tenga en cuenta lo expuesto».
- **Cambiar el sentido jurídico al simplificar:** reescribir no autoriza a convertir una solicitud en una orden ni a suprimir la fecha que decide el término.

**Concisión no es omisión.** Un concepto breve que omite la valoración de la prueba contraria es incompleto; uno largo que transcribe la demanda es ineficaz. El objetivo es que el juez encuentre en minutos el problema, la respuesta y la petición.

> Para recordarlo: **cada palabra técnica tiene un efecto jurídico; la claridad nunca puede cambiarlo.**
''', rec='Una idea por párrafo, voz activa, fechas y artículos exactos. Caducidad ≠ prescripción; inadmitir ≠ rechazar; excluir ≠ anular; el MP solicita, el juez decide.', trampa='Elegir la versión «más clara» que cambia el efecto jurídico (una orden donde había una solicitud, o sin la fecha que decide el término).', fuentes=['L1437P2', 'L906', 'L1564']),
 L('M51l3', 'Audiencias orales en el CGP y en el CPACA', '''
**CGP, art. 107.** Las audiencias las preside el juez (su ausencia genera **nulidad**), empiezan a la hora fijada aunque falten las partes y se desarrollan sin interrupciones. Cada intervención va **hasta veinte minutos**, salvo norma en contrario; el juez puede **ampliar** el tiempo, de oficio o a petición, sin recurso. Las intervenciones orales **no se sustituyen por escritos**. Se graban; el acta es mínima.

**Audiencia inicial (art. 372).** Interrogatorio oficioso y exhaustivo de las partes, conciliación, fijación del litigio, **control de legalidad** (sanear vicios y verificar el litisconsorcio necesario), decreto de pruebas y, si no hay pruebas, sentencia tras alegatos de veinte minutos.

**Instrucción y juzgamiento (art. 373).** Peritos, testigos y demás pruebas; alegatos hasta por veinte minutos; **sentencia oral**. Si no es posible, el juez deja constancia, **anuncia el sentido del fallo** con breve exposición y escribe la decisión en **diez días**.

**Recursos en audiencia.** Reposición: **verbal e inmediata** (art. 318). Apelación: verbal inmediatamente después de pronunciada la providencia; contra la sentencia, los **reparos concretos** se precisan en la audiencia o dentro de los **tres días siguientes a su finalización**; si no, el recurso se declara desierto (art. 322).

**CPACA (reformado por la Ley 2080 de 2021).**

| Audiencia | Lo que importa al agente |
|---|---|
| Inicial (art. 180) | Saneamiento para evitar fallos inhibitorios; fijación del litigio; pruebas solo sobre hechos en disconformidad |
| Pruebas (art. 181) | Si el juez prescinde de la audiencia de alegaciones, alegatos escritos en diez días y el **concepto del Ministerio Público en la misma oportunidad** |
| Alegaciones y juzgamiento (art. 182) | Veinte minutos por parte; se oye al Ministerio Público cuando lo estime |
| Sentencia anticipada (art. 182A) | Puro derecho, sin pruebas o solo documentales sin tacha |
| Autos en audiencia (art. 244) | La apelación se **interpone y sustenta oralmente** a continuación de la notificación en estrados |
| Segunda instancia (art. 247) | Concepto del MP desde que se admite el recurso hasta antes de que el expediente pase al despacho para sentencia |

**Ley 2213 de 2022.** Las audiencias son virtuales sin necesidad de la autorización del art. 107 del CGP (art. 7); excepcionalmente, la práctica de pruebas es presencial por seguridad, inmediación y fidelidad. Quien radica un memorial lo envía a los demás sujetos procesales con copia simultánea al despacho (art. 3).

> Para recordarlo: **en audiencia se habla, no se lee; se recurre en el acto; y el concepto escrito del MP va en la misma oportunidad de los alegatos.**
''', rec='CGP 107: 20 minutos ampliables, sin escritos. 318: reposición verbal inmediata. 322: reparos en audiencia o 3 días. 373: sentido del fallo y 10 días. CPACA 181: concepto en la oportunidad de alegar; 244: apelación oral en audiencia; 247: concepto hasta antes del paso a despacho.', trampa='Dejar para después, por escrito, el recurso contra un auto dictado en audiencia.', fuentes=['L1564', 'L1437P2', 'L2213']),
 L('M51l4', 'Audiencias penales y técnicas de argumentación oral', '''
**Audiencias preliminares (Ley 906, arts. 153 a 155).** Se tramitan ante el juez de control de garantías: control de legalidad de registros e interceptaciones, prueba anticipada, medidas de aseguramiento, imputación, entre otras. Requieren al imputado o su defensor; **la asistencia del Ministerio Público no es obligatoria**, pero su presencia se justifica cuando hay garantías en juego. Son **reservadas** las de control de legalidad de allanamientos, registros e interceptaciones.

**Preparatoria.** Las partes piden pruebas; el Ministerio Público, **excepcionalmente y al final**, una prueba de esencial influencia (art. 357); pide exclusiones y rechazos (art. 359).

**Juicio oral.**
- **Interrogatorio cruzado (arts. 391 a 393):** directo sin preguntas sugestivas; preguntas sobre hechos específicos; prohibidas las capciosas, confusas u ofensivas.
- **Objeciones (art. 395):** la parte que no interroga **o el Ministerio Público** se oponen a la pregunta que viola las reglas; el juez decide de inmediato. La objeción eficaz es **inmediata** (antes de la respuesta) y **nombra la causal** («objeción: pregunta sugestiva en directo»).
- **Preguntas del Ministerio Público (art. 397):** solo **complementarias**, cuando terminan los interrogatorios de las partes.
- **Alegatos (art. 443):** Fiscalía, víctima, **Ministerio Público** y defensa, en ese orden. Solo la Fiscalía puede controvertir a la defensa, que tiene la última palabra. El agente **no tiene réplica**: debe anticipar en su propio alegato los argumentos previsibles de la defensa.
- **Recursos (arts. 176 a 178):** la apelación de autos se interpone y sustenta **en la misma audiencia**; el auto sobre exclusión de una prueba del juicio se concede en efecto suspensivo.

**Técnica del alegato de conclusión del agente.**
1. **Apertura:** la tesis en una frase («la Fiscalía no probó más allá de toda duda que…»).
2. **Hechos probados en juicio**, elemento por elemento, con el medio de prueba practicado (no entrevistas que no ingresaron).
3. **Derecho:** tipo penal, estándar del art. 381, jurisprudencia aplicada.
4. **Refutación anticipada** de lo que dirá la defensa o la Fiscalía.
5. **Petición concreta:** condena o absolución (art. 111), por cada cargo.

> Para recordarlo: **objetar a tiempo y con causal; preguntar al final; alegar antes que la defensa y sin réplica; pedir en concreto.**
''', rec='Preliminares: MP no obligatorio; control de interceptaciones reservado. Objeción: inmediata y con causal; también el MP. Preguntas del MP: complementarias, al final. Alegatos: Fiscalía, víctima, MP, defensa; el MP sin réplica.', trampa='Interrumpir el interrogatorio directo para preguntar, o pretender replicar a la defensa en los alegatos.', fuentes=['L906']),
]

MAPA = T('El concepto y la intervención oral del Ministerio Público',
  T('!Estructura', 'Antecedentes breves', 'Problema jurídico: hecho decisivo + norma', 'Tesis anticipada', 'Fundamentos y subreglas', 'Valoración probatoria', 'Solicitud concreta'),
  T('!Redacción', 'Una idea por párrafo', 'Términos exactos: caducidad, rechazo, exclusión', 'Neutralidad: no es apoderado', 'Sin transcripciones'),
  T('!CGP y CPACA', 'CGP 107: 20 minutos, sin escritos', 'CGP 318 y 322: recursos en audiencia', 'CGP 372-373: control de legalidad y sentido del fallo', 'CPACA 180-182A y 244, 247', 'Ley 2213: virtualidad y copia'),
  T('!Penal', 'Preliminares: reserva, MP no obligatorio', 'Objeciones (395)', 'Preguntas complementarias (397)', 'Alegatos sin réplica del MP (443)', 'Apelación en la audiencia (178)'))

FICHAS = [
 C('¿Qué contiene un buen problema jurídico?', 'El hecho decisivo y la norma en disputa, formulados como una pregunta.', 'Criterio de desempeño (d)'),
 C('¿Dónde va la tesis del concepto?', 'Anticipada, después del problema jurídico, en una o dos frases.', 'Estructura del concepto'),
 C('¿Cuánto dura una intervención oral en el CGP?', 'Hasta veinte minutos, salvo norma en contrario; ampliable por el juez sin recurso.', 'CGP, art. 107'),
 C('¿Puede leerse un escrito en lugar de intervenir?', 'No; las intervenciones orales no pueden sustituirse por escritos.', 'CGP, art. 107'),
 C('¿Cómo se repone un auto dictado en audiencia?', 'En forma verbal, inmediatamente se pronuncia.', 'CGP, art. 318'),
 C('¿Hasta cuándo se precisan los reparos contra la sentencia dictada en audiencia?', 'En la audiencia o dentro de los tres días siguientes a su finalización.', 'CGP, art. 322'),
 C('¿Qué hace el juez civil si no puede dictar sentencia oral?', 'Deja constancia, anuncia el sentido del fallo y la dicta por escrito en diez días.', 'CGP, art. 373'),
 C('¿Cuándo presenta el MP su concepto si hay alegatos escritos en lo contencioso?', 'En la misma oportunidad señalada para alegar.', 'CPACA, art. 181'),
 C('¿Cómo se apela un auto dictado en audiencia en lo contencioso?', 'Se interpone y sustenta oralmente a continuación de su notificación en estrados.', 'CPACA, art. 244'),
 C('¿Necesita el MP autorización para conectarse virtualmente a una audiencia?', 'No; la Ley 2213 dispensa la autorización del art. 107 del CGP.', 'Ley 2213, art. 7'),
 C('¿Es obligatoria la asistencia del MP a las audiencias preliminares?', 'No; se requiere al imputado o su defensor.', 'Ley 906, art. 155'),
 C('¿Puede el MP objetar una pregunta en el juicio oral?', 'Sí, cuando viole las reglas del interrogatorio; el juez decide de inmediato.', 'Ley 906, art. 395'),
 C('¿Cuándo pregunta el MP a un testigo en el juicio?', 'Al terminar los interrogatorios de las partes, con preguntas complementarias.', 'Ley 906, art. 397'),
 C('¿En qué orden se alega en el juicio penal?', 'Fiscalía, víctima, Ministerio Público y defensa; solo la Fiscalía controvierte a la defensa.', 'Ley 906, art. 443'),
]

QS1 = [
 MQ('M51q01', 'Usted, procurador judicial ante el Tribunal Administrativo de Boyacá, en Tunja, prepara el concepto en la apelación de una sentencia que declaró la caducidad de una nulidad y restablecimiento. El demandante radicó la solicitud de conciliación dos días antes de vencer el término de cuatro meses; la constancia se expidió un mes después y la demanda se presentó al día siguiente. El demandante es docente de música. El juzgado contó la caducidad sin tener en cuenta la solicitud de conciliación.',
   'Para cumplir el criterio de identificación precisa del problema jurídico, la formulación más ajustada para el concepto del agente del Ministerio Público es',
   ('«¿Caducó el medio de control si la conciliación, pedida antes del vencimiento, suspendió el término hasta la constancia?»', 'Correcto: contiene el hecho decisivo (radicación oportuna) y la regla en disputa (suspensión de la caducidad, Ley 2220, art. 96).'),
   [('«¿Tiene derecho el docente demandante a que se anule el acto y se le restablezcan sus derechos laborales vulnerados?»', 'Es genérica: no identifica la cuestión que decidió el juzgado ni la norma discutida.'),
    ('«¿Debe el tribunal revisar todos los hechos de la demanda, las pruebas aportadas y los argumentos de las partes?»', 'No es un problema jurídico, sino una descripción del trabajo del tribunal.'),
    ('«¿Es el docente de música un servidor público con derecho a estabilidad, según su vinculación y funciones?»', 'Desplaza el debate hacia un punto que no fue el decidido y usa un dato de relleno.')],
   'Ley 2220 de 2022, art. 96; Ley 1437 de 2011, art. 164', lib='L2220', d=3, b=5, f='mejor', r='Problema jurídico = hecho decisivo + norma en disputa, en una pregunta.'),
 MQ('M51q02', 'En Riohacha, el procurador judicial concluye que la sentencia de primera instancia acertó al declarar la nulidad de un acto de insubsistencia, pero se equivocó al ordenar el pago de salarios por un periodo en que el demandante trabajó en otra entidad pública. El concepto ya tiene antecedentes, problema jurídico, tesis y fundamentos. La entidad apelante es una empresa departamental de licores. Falta redactar la solicitud final.',
   'Según la estructura del concepto del agente del Ministerio Público, la solicitud final más ajustada es',
   ('«Confirmar el numeral de la nulidad y modificar el del pago, para descontar el periodo laborado en otra entidad»', 'Correcto: es concreta, numeral por numeral, y el juez puede trasladarla a la parte resolutiva.'),
   [('«Que el honorable tribunal tenga en cuenta lo expuesto y adopte la decisión que en derecho corresponda en este proceso»', 'Petición genérica: no dice qué decisión pide el Ministerio Público.'),
    ('«Revocar integralmente la sentencia apelada y negar todas las pretensiones, por los errores advertidos en este concepto»', 'Contradice la propia tesis: la nulidad estaba bien declarada.'),
    ('«Ordenar a la empresa que reintegre al demandante y que la Procuraduría vigile el cumplimiento de la sentencia»', 'Pide algo no discutido y confunde el concepto con la vigilancia posterior.')],
   'Ley 1437 de 2011, arts. 247 y 303', lib='L1437P2', d=3, b=5, f='mejor', r='Solicitud final: concreta, numeral por numeral, coherente con la tesis.'),
 MQ('M51q03', 'En un juzgado administrativo de Montería, una sentencia de primera instancia fue apelada por el municipio dentro de los diez días siguientes a su notificación. El juzgado concedió el recurso y el tribunal lo admitió el 4 de octubre de 2027. El procurador judicial ante el tribunal quiere presentar su concepto escrito en la segunda instancia. El expediente aún no ha pasado al despacho para sentencia. El municipio tiene playas sobre el río Sinú.',
   'De acuerdo con el artículo 247 del CPACA, modificado por la Ley 2080 de 2021, el agente del Ministerio Público puede emitir concepto',
   ('desde que se admite el recurso de apelación y hasta antes de que el expediente pase al despacho para dictar sentencia', 'Correcto: es la oportunidad que fija el art. 247.'),
   [('solo dentro de los diez días siguientes a la notificación de la sentencia, porque es el mismo término de la apelación', 'Ese es el término para apelar, no para conceptuar en segunda instancia.'),
    ('solo en la audiencia de alegaciones de primera instancia, porque en segunda instancia no interviene el Ministerio Público', 'El Ministerio Público sí interviene en segunda instancia (art. 247).'),
    ('en cualquier momento hasta que se notifique la sentencia de segunda instancia, porque su intervención no tiene término', 'La intervención tiene un límite: el paso al despacho para sentencia.')],
   'Ley 1437 de 2011, art. 247 (mod. Ley 2080 de 2021, art. 67)', lib='L1437P2', d=2, b=3, f='cuando', r='Concepto en segunda instancia: desde la admisión hasta antes del paso a despacho.'),
 MQ('M51q04', 'Un sustanciador le entrega, en Pereira, el borrador de su concepto en una controversia contractual. La sección de pruebas dice: «Está plenamente demostrado que el contratista cumplió el objeto del contrato». En el expediente hay un acta de recibo a satisfacción firmada por el supervisor y un informe de la interventoría que señala faltantes en dos de los diez frentes de obra. El contrato era de pavimentación.',
   'Para que el concepto del agente del Ministerio Público cumpla el criterio de valoración probatoria, la corrección más ajustada es',
   ('indicar el acta y el informe, explicar cuál merece más crédito y por qué, y precisar qué frentes de obra quedaron probados', 'Correcto: se identifica el medio, se valora la prueba contraria y se delimita lo probado.'),
   [('mantener la frase y añadir «según las pruebas obrantes en el expediente», porque así queda claro que se revisaron', 'Sigue sin decir qué prueba sostiene el hecho ni cómo se resuelve la contradicción.'),
    ('citar solo el acta de recibo, porque el informe de interventoría contradice la tesis del concepto y debilita la conclusión', 'Omitir la prueba contraria es valorar de forma incompleta y parcial.'),
    ('transcribir íntegramente el acta y el informe, porque la valoración probatoria consiste en reproducir las pruebas', 'Transcribir no es valorar: falta explicar el mérito de cada prueba.')],
   'Ley 1564 de 2012, art. 176; Ley 1437 de 2011, art. 211', lib='L1564', d=3, b=5, f='mejor', r='«Está probado» siempre con el medio y con la prueba contraria valorada.'),
 MQ('M51q05', 'En Cúcuta, el procurador judicial cita en su concepto una sentencia de unificación del Consejo de Estado sobre el reconocimiento de un factor salarial. El borrador transcribe cuatro páginas de la sentencia y termina: «por lo anterior, debe accederse a las pretensiones». En la sentencia de unificación el demandante era docente oficial; en el caso actual es un empleado de la rama ejecutiva con un régimen distinto. La audiencia está fijada para el viernes.',
   'Para que el uso de la jurisprudencia en el concepto del agente del Ministerio Público sea riguroso, la corrección más ajustada es',
   ('identificar la subregla de la sentencia y explicar si el régimen distinto del empleado permite aplicarla al caso', 'Correcto: la jurisprudencia se aplica por su subregla y por la analogía de hechos relevantes, o se distingue.'),
   [('ampliar la transcripción con los salvamentos de voto, porque así el juez conoce el debate completo que se dio en la Sala', 'Más transcripción no resuelve si la subregla se aplica al caso.'),
    ('mantener la conclusión, porque una sentencia de unificación obliga en todo proceso sobre factores salariales', 'Obliga en casos análogos; el régimen distinto obliga a examinar si hay analogía.'),
    ('reemplazar la cita por el número de radicado y la fecha, porque basta identificar la sentencia sin necesidad de analizarla', 'Citar sin analizar no muestra por qué la regla decide el caso.')],
   'Ley 1437 de 2011, art. 303; criterio de desempeño (d)', lib='L1437P2', d=3, b=5, f='mejor', r='Jurisprudencia: subregla + analogía de hechos, o distinción.'),
 MQ('M51q06', 'En Ibagué, un borrador de concepto en una nulidad y restablecimiento dice: «El Ministerio Público solicita declarar la prescripción de la acción de nulidad y restablecimiento y, en consecuencia, inadmitir la demanda». El proceso está en la audiencia inicial y la demanda se presentó un mes después de vencido el término para demandar. El demandante es un bombero.',
   'Para que el concepto del agente del Ministerio Público use con precisión los términos del CPACA, la corrección más ajustada es',
   ('pedir que se declare probada la caducidad del medio de control, porque el término para demandar venció antes', 'Correcto: el medio de control caduca (art. 164) y, ya admitida y en audiencia inicial, se declara probada la excepción.'),
   [('pedir la prescripción extintiva del derecho, porque prescripción y caducidad son sinónimos en lo contencioso administrativo', 'No son sinónimos: el medio de control caduca; el derecho prescribe.'),
    ('mantener «inadmitir», porque la inadmisión es la consecuencia de presentar una demanda después de vencido el término legal', 'La inadmisión es para corregir defectos en diez días; la caducidad no se corrige.'),
    ('pedir que se rechace de plano la demanda por prescripción, porque el rechazo procede en cualquier etapa del proceso', 'Mantiene el término equivocado y el rechazo es para el momento de la admisión.')],
   'Ley 1437 de 2011, arts. 164, 169, 170, 180 y 182A', lib='L1437P2', d=3, b=4, f='mejor', r='En lo contencioso, el medio de control caduca; inadmitir es para corregir.'),
 MQ('M51q07', 'En Medellín, un párrafo del concepto dice: «No es menos cierto que no se puede desconocer que la entidad no omitió no notificar el acto, de cara a que, en el marco del día 14 de marzo de 2027, se surtiera lo pertinente conforme al artículo 67 del CPACA». El procurador judicial quiere reescribirlo con claridad, sin cambiar su sentido jurídico.',
   'La versión que cumple con la claridad exigida al concepto del Ministerio Público y conserva el efecto jurídico del párrafo original es',
   ('«La entidad notificó el acto el 14 de marzo de 2027, conforme al artículo 67 del CPACA»', 'Correcto: resuelve la doble negación («no omitió no notificar» = notificó) y conserva la fecha y la norma.'),
   [('«La entidad omitió notificar el acto el 14 de marzo de 2027, en contra del artículo 67 del CPACA»', 'Invierte el sentido: «no omitió no notificar» significa que sí notificó.'),
    ('«La entidad notificó el acto conforme a la ley, según lo pertinente, en el marco de lo previsto»', 'Suprime la fecha y la norma, que pueden decidir el término.'),
    ('«La Procuraduría ordena tener por notificado el acto el 14 de marzo de 2027 (CPACA, art. 67)»', 'Convierte un análisis en una orden que el MP no puede dar.')],
   'Ley 1437 de 2011, art. 67; criterio de desempeño (c)', lib='L1437P2', d=3, b=4, f='comprension', r='Claridad: quitar negaciones dobles sin perder fecha, norma ni sentido.'),
 MQ('M51q08', 'En Barranquilla, el borrador de un concepto en una reparación directa tiene 35 páginas: las primeras 20 transcriben la demanda y la contestación, siguen 10 de normas copiadas y la conclusión aparece en el último párrafo. La sustanciadora pregunta cómo reorganizarlo. El caso es por una inundación en un barrio cercano al arroyo.',
   'Según la estructura recomendada para el concepto del agente del Ministerio Público, la reorganización más ajustada es',
   ('antecedentes breves, problema jurídico, tesis anticipada, fundamentos, valoración probatoria y solicitud concreta', 'Correcto: es la estructura de seis pasos que permite al juez ubicar problema, respuesta y petición.'),
   [('dejar la transcripción completa y agregar un índice, porque el juez necesita conocer textualmente todo el expediente', 'El juez tiene el expediente; el concepto aporta análisis, no copia.'),
    ('poner primero las normas, después los hechos y al final la tesis, porque la conclusión debe sorprender al lector', 'La tesis se anticipa: el concepto no es un relato de suspenso.'),
    ('reducirlo a la solicitud final, porque el juez solo necesita saber qué pide el Ministerio Público y no por qué', 'Sin fundamentos ni valoración probatoria el concepto no es de calidad.')],
   'Ley 1437 de 2011, art. 303; criterios de desempeño (c) y (d)', lib='L1437P2', d=2, b=4, f='mejor', r='Concepto: corto en antecedentes, claro en tesis, completo en razones y concreto en petición.'),
 MQ('M51q09', 'En la audiencia de instrucción y juzgamiento de un proceso de pertenencia en Bogotá, en el que interviene el procurador judicial por estar involucrado un predio que podría ser baldío, el juez abre los alegatos. El procurador anuncia que leerá un documento escrito de 30 minutos y luego lo radicará. La apoderada de la demandante objeta. En la sala hay un grupo de estudiantes de derecho.',
   'De acuerdo con los artículos 107 y 373 del Código General del Proceso, la actuación correcta del agente del Ministerio Público es',
   ('intervenir oralmente y, si necesita más de veinte minutos, pedir que el juez amplíe el tiempo, sin sustituirlo por un escrito', 'Correcto: la oralidad es la regla; el tiempo puede ampliarse a petición, sin recurso.'),
   [('leer el documento completo, porque el Ministerio Público no está sujeto a los límites de tiempo que el código fija para las partes', 'El límite de veinte minutos se aplica a las intervenciones; la ampliación la decide el juez.'),
    ('radicar el escrito sin intervenir, porque el concepto escrito del Ministerio Público reemplaza la intervención en la audiencia', 'Las intervenciones orales no pueden sustituirse por escritos (art. 107).'),
    ('pedir la suspensión de la audiencia para presentar alegatos escritos en diez días, porque el caso es complejo', 'El CGP no prevé esa conversión: los alegatos se oyen en la audiencia.')],
   'Ley 1564 de 2012, arts. 46, 107 y 373', lib='L1564', d=3, b=5, f='mejor', r='En audiencia civil: se habla, no se lee; tiempo extra, se pide.'),
 MQ('M51q10', 'En un juzgado civil de Garzón se celebrará la audiencia inicial de un proceso en el que interviene el procurador judicial. El procurador tiene audiencia presencial en Pitalito una hora antes y pide conectarse de forma virtual. El juez responde que, según el parágrafo del artículo 107 del Código General del Proceso, solo autoriza la participación remota «por causa justificada» y que debe presentar prueba. Llueve en la vía.',
   'De acuerdo con el artículo 7 de la Ley 2213 de 2022, la respuesta más ajustada del agente del Ministerio Público es',
   ('advertir que las audiencias se hacen por medios tecnológicos sin necesidad de la autorización del artículo 107 del CGP', 'Correcto: la Ley 2213 hizo permanente la virtualidad y dispensó esa autorización.'),
   [('aceptar la exigencia y presentar prueba de la otra audiencia, porque el artículo 107 del CGP prevalece por ser código', 'La Ley 2213 es posterior y especial sobre el uso de las TIC en las audiencias.'),
    ('no asistir y enviar su concepto por correo, porque el Ministerio Público puede reemplazar su intervención con escritos', 'Las intervenciones orales no se sustituyen por escritos (art. 107).'),
    ('pedir el aplazamiento de la audiencia hasta tener agenda libre, porque sin el Ministerio Público no puede celebrarse', 'La audiencia se celebra a la hora fijada; el agente puede conectarse virtualmente.')],
   'Ley 2213 de 2022, art. 7; Ley 1564 de 2012, art. 107', lib='L2213', d=3, b=4, f='mejor', r='Audiencia virtual: la Ley 2213 no exige la autorización del art. 107.'),
 MQ('M51q11', 'En la audiencia inicial de un proceso de nulidad de un contrato de compraventa de un inmueble en Santa Marta, el procurador judicial advierte que el inmueble se vendió a dos hermanos y que solo uno de ellos fue demandado. La nulidad pedida afectaría a ambos. El juez se dispone a fijar el litigio. El inmueble queda frente al mar.',
   'De acuerdo con el artículo 372, numeral 8, del Código General del Proceso, la intervención más ajustada del agente del Ministerio Público es',
   ('pedir que, en el control de legalidad, el juez integre al otro comprador como litisconsorte necesario', 'Correcto: el control de legalidad incluye verificar la integración del litisconsorcio necesario.'),
   [('guardar silencio y apelar la sentencia, porque la falta de un litisconsorte solo puede alegarse después de que se dicte el fallo', 'El momento de sanearlo es el control de legalidad, para evitar nulidades.'),
    ('pedir la terminación del proceso, porque la falta de citación de un comprador vuelve inválida toda la demanda', 'La consecuencia es integrar el contradictorio, no terminar el proceso.'),
    ('pedir al juez que fije el litigio solo frente al hermano demandado, porque el otro no es parte y no puede afectarse', 'Una sentencia sobre la nulidad afectaría al otro comprador sin haber sido oído.')],
   'Ley 1564 de 2012, art. 372, num. 8', lib='L1564', d=3, b=5, f='mejor', r='Audiencia inicial: el control de legalidad es el momento de integrar al litisconsorte.'),
 MQ('M51q12', 'En Cartagena, al terminar la audiencia de instrucción y juzgamiento de un proceso en el que interviene el procurador judicial, el juez anuncia: «La sentencia se notificará más adelante por escrito», y levanta la sesión sin dejar constancia de las razones ni anunciar el sentido del fallo. Son las cuatro de la tarde. El procurador pide la palabra.',
   'De acuerdo con el artículo 373, numeral 5, del Código General del Proceso, la solicitud más ajustada del agente del Ministerio Público es',
   ('pedir que el juez deje constancia de sus razones, anuncie el sentido del fallo y lo escriba en los diez días siguientes', 'Correcto: es lo que exige el art. 373, num. 5, cuando no se puede dictar sentencia oral.'),
   [('aceptar la decisión, porque el juez puede escoger libremente entre dictar sentencia oral o escrita sin explicar sus razones', 'La sentencia oral es la regla; la escrita exige constancia, sentido del fallo y diez días.'),
    ('interponer apelación contra la sentencia anunciada, porque los reparos concretos deben presentarse antes de conocer el fallo', 'No se puede apelar una sentencia que no se ha dictado ni anunciado.'),
    ('pedir la nulidad de toda la audiencia, porque dictar la sentencia por escrito siempre genera nulidad del proceso', 'La ley prevé el sentido del fallo y la sentencia escrita; no hay nulidad automática.')],
   'Ley 1564 de 2012, art. 373, num. 5', lib='L1564', d=3, b=4, f='quesigue', r='Sin sentencia oral: constancia, sentido del fallo y escrito en diez días.'),
 MQ('M51q13', 'En Yopal, el juez civil del circuito dictó sentencia en la audiencia que terminó el martes 10 de agosto de 2027. El procurador judicial, que interviene en defensa de una comunidad campesina, interpuso apelación en ese momento y anunció que precisaría los reparos por escrito. El lunes 16 de agosto de 2027 es festivo y el juzgado funciona de lunes a viernes.',
   'De acuerdo con los artículos 118 y 322 del Código General del Proceso, el agente del Ministerio Público debía precisar los reparos concretos a más tardar el',
   ('viernes 13 de agosto de 2027, porque son tres días hábiles siguientes a la finalización de la audiencia', 'Correcto: 11, 12 y 13 de agosto.'),
   [('jueves 12 de agosto de 2027, porque el día en que terminó la audiencia se cuenta como el primero de los tres días', 'El término corre desde el día siguiente a la finalización.'),
    ('martes 17 de agosto de 2027, porque los tres días empiezan a contarse desde la ejecutoria de la sentencia apelada', 'No se cuentan desde la ejecutoria, sino desde la finalización de la audiencia.'),
    ('martes 24 de agosto de 2027, porque los reparos contra la sentencia se presentan en los diez días siguientes', 'Diez días es el término del CPACA para apelar sentencias, no el del CGP.')],
   'Ley 1564 de 2012, arts. 118 y 322', lib='L1564', d=3, b=3, f='calculo', r='Sentencia en audiencia: reparos en la audiencia o en los tres días siguientes.'),
 MQ('M51q14', 'En la audiencia inicial de un proceso de familia en Armenia, el procurador judicial había pedido el testimonio de la psicóloga del colegio de un niño. El juez, al decretar las pruebas, niega ese testimonio por considerarlo superfluo y continúa con la audiencia. El procurador considera que la psicóloga es la única que vio al niño a diario. La madre llegó tarde a la audiencia.',
   'De acuerdo con los artículos 107 y 318 del Código General del Proceso, la reacción más ajustada del agente del Ministerio Público es',
   ('interponer en ese momento y de viva voz la reposición, explicando por qué el testimonio no es superfluo', 'Correcto: contra el auto dictado en audiencia la reposición es verbal e inmediata.'),
   [('presentar por escrito la reposición dentro de los tres días siguientes, porque así puede sustentarla mejor', 'Ese término es para autos dictados fuera de audiencia.'),
    ('esperar a que termine la audiencia y dejar una constancia en el acta, porque el acta es el lugar de las objeciones', 'El acta es mínima y no reemplaza el recurso, que se pierde si no se interpone a tiempo.'),
    ('presentar una acción de tutela contra el auto, porque las decisiones sobre pruebas no tienen recursos en el proceso', 'Hay recurso ordinario; la tutela no lo sustituye.')],
   'Ley 1564 de 2012, arts. 107 y 318', lib='L1564', d=3, b=4, f='quesigue', r='Auto en audiencia: se recurre en el acto, de viva voz.'),
]

QS2 = [
 MQ('M51q15', 'En el Tribunal Administrativo del Cauca, en Popayán, se tramita la nulidad simple de un decreto departamental que fijó requisitos para un subsidio de transporte. El debate es si el gobernador tenía competencia para expedirlo; las partes solo aportaron documentos, que nadie tachó, y no pidieron otras pruebas. Aún no se ha fijado la audiencia inicial. El procurador judicial prepara su intervención.',
   'De acuerdo con los artículos 179 y 182A del CPACA, adicionados y modificados por la Ley 2080 de 2021, la solicitud más ajustada del agente del Ministerio Público es',
   ('pedir que se dicte sentencia anticipada antes de la audiencia inicial, porque es de puro derecho y solo hay documentos sin tacha', 'Correcto: es una de las causales del art. 182A; se corre traslado para alegar y la sentencia se dicta por escrito.'),
   [('pedir que se celebren las tres audiencias del proceso, porque la oralidad del CPACA impide decidir sin agotarlas todas', 'La Ley 2080 previó la sentencia anticipada para estos casos.'),
    ('pedir que se decreten testimonios de funcionarios de la gobernación, porque toda nulidad simple exige prueba testimonial del trámite', 'La competencia es un punto de derecho que se resuelve con los documentos.'),
    ('pedir que el proceso se archive por falta de pruebas, porque las partes no pidieron pruebas distintas de los documentos', 'La falta de otras pruebas no archiva el proceso: permite fallar anticipadamente.')],
   'Ley 1437 de 2011, arts. 179 y 182A (Ley 2080 de 2021, arts. 39 y 42)', lib='L1437P2', d=3, b=5, f='mejor', r='Puro derecho y documentos sin tacha: sentencia anticipada.'),
 MQ('M51q16', 'En la audiencia inicial de una reparación directa en el juzgado administrativo de Quibdó, el juez niega la inspección judicial que había pedido el procurador judicial al lugar donde se desplomó un muro de contención, y la notifica en estrados. El procurador considera que la inspección es indispensable. El apoderado de la familia no recurre. La audiencia es virtual.',
   'De acuerdo con los artículos 243 y 244 del CPACA, modificados por la Ley 2080 de 2021, la actuación más ajustada del agente del Ministerio Público es',
   ('interponer y sustentar en el acto la apelación, tras la notificación en estrados, porque el auto que niega pruebas es apelable', 'Correcto: el auto es apelable y, dictado en audiencia, el recurso se interpone y sustenta allí.'),
   [('presentar por escrito la apelación dentro de los tres días siguientes, porque la audiencia virtual no permite sustentar recursos', 'Los tres días son para autos notificados por estado; en audiencia, el recurso es oral e inmediato.'),
    ('abstenerse, porque si el apoderado de la familia no recurre, el Ministerio Público carece de interés para apelar ese auto de pruebas', 'El Ministerio Público pidió la prueba y actúa en defensa del orden jurídico; puede recurrir.'),
    ('esperar la sentencia y apelarla dentro de los diez días, porque los autos de pruebas solo se discuten junto con la sentencia', 'El auto que niega pruebas es apelable por sí mismo; esperar hace perder la oportunidad.')],
   'Ley 1437 de 2011, arts. 243, 244 y 303', lib='L1437P2', d=3, b=4, f='quesigue', r='Prueba negada en audiencia contenciosa: apelación oral y sustentada en el acto.'),
 MQ('M51q17', 'En el juzgado administrativo de Florencia, al terminar la audiencia de pruebas de una nulidad y restablecimiento, el juez consideró innecesaria la audiencia de alegaciones y ordenó presentar alegatos por escrito en diez días. El procurador judicial quiere presentar concepto, pero piensa hacerlo cuando el expediente ya esté para sentencia, para conocer antes los alegatos de las partes. El demandante es un guardabosques.',
   'De acuerdo con el artículo 181 del CPACA, el agente del Ministerio Público debe presentar su concepto',
   ('en la misma oportunidad señalada para alegar, es decir, dentro de los diez días que fijó el juez para los alegatos', 'Correcto: «en las mismas oportunidades señaladas para alegar podrá el Ministerio Público presentar el concepto».'),
   [('dentro de los veinte días que tiene el juez para dictar sentencia, porque así conoce primero los alegatos de las partes', 'Ese plazo es del juez para fallar, no del Ministerio Público para conceptuar.'),
    ('en una audiencia especial que debe convocarse para oír al Ministerio Público, porque su concepto siempre es oral', 'Si el juez prescindió de la audiencia, el concepto se presenta por escrito en la oportunidad de alegar.'),
    ('solo si el juez se lo pide expresamente, porque el concepto del Ministerio Público en lo contencioso es facultativo', 'Es facultativo, pero tiene una oportunidad fija, que no depende de la petición del juez.')],
   'Ley 1437 de 2011, art. 181', lib='L1437P2', d=2, b=3, f='cuando', r='Alegatos escritos: el concepto del MP, en la misma oportunidad.'),
 MQ('M51q18', 'En un proceso de nulidad y restablecimiento en el juzgado administrativo de Arauca, el procurador judicial presenta sus alegatos escritos solo al correo del juzgado. El apoderado de la entidad demandada pide que no se tengan en cuenta porque no se los enviaron. Las partes informaron sus canales digitales en la demanda y en la contestación. El juzgado tiene buen servicio de internet.',
   'De acuerdo con los artículos 2 y 3 de la Ley 2213 de 2022, para cumplir sus deberes como sujeto procesal, el agente del Ministerio Público debió',
   ('enviar el escrito a los canales digitales de los demás sujetos procesales, con copia simultánea al mensaje para el juzgado', 'Correcto: el deber de copia simultánea rige para todos los sujetos procesales.'),
   [('radicarlo solo en el juzgado, porque el Ministerio Público no es parte y no tiene deberes de comunicación con las partes', 'El deber es de los «sujetos procesales», y el Ministerio Público es sujeto procesal especial.'),
    ('entregarlo en físico en la secretaría, porque los alegatos del Ministerio Público no pueden enviarse por correo electrónico', 'La Ley 2213 ordena el uso de medios tecnológicos en todas las actuaciones.'),
    ('enviarlo a las partes solo cuando el juez lo ordene, porque la copia de memoriales es una decisión de cada despacho', 'La copia simultánea es un deber legal, no una orden del despacho.')],
   'Ley 2213 de 2022, arts. 2 y 3', lib='L2213', d=2, b=3, f='quepasa', r='Memorial digital: a todos los sujetos procesales, con copia al juzgado.'),
 MQ('M51q19', 'En Valledupar, el juez de control de garantías va a celebrar la audiencia de control de legalidad posterior de una interceptación de comunicaciones ordenada por la Fiscalía. Los familiares de la víctima y dos periodistas piden entrar a la sala. El procurador judicial asiste, aunque su presencia no es obligatoria, porque se discuten garantías del indiciado. El juez pregunta a los intervinientes su opinión.',
   'De acuerdo con el artículo 155 de la Ley 1906 de 2004, el agente del Ministerio Público debe sostener que la audiencia',
   ('es reservada, porque así lo prevé la ley para el control de legalidad posterior de las interceptaciones de comunicaciones', 'Correcto: el art. 155 declara reservadas esas audiencias.'),
   [('es pública, porque todas las audiencias del sistema acusatorio son públicas y la víctima tiene derecho a presenciarlas', 'El art. 155 establece excepciones a la publicidad, entre ellas esta.'),
    ('no puede celebrarse sin el Ministerio Público, porque su asistencia a las audiencias preliminares es obligatoria', 'Falso: la asistencia del Ministerio Público no es obligatoria.'),
    ('debe aplazarse hasta la audiencia de imputación, porque el control de la interceptación se hace junto con la imputación', 'El control de legalidad posterior es una audiencia preliminar propia.')],
   'Ley 906 de 2004, arts. 153, 154 y 155', lib='L906', d=3, b=4, f='comprension', r='Control de legalidad de interceptaciones: audiencia reservada.'),
 MQ('M51q20', 'En el juicio oral por homicidio en Sogamoso, la fiscal interroga en directo a su testigo principal y le pregunta: «¿Es cierto que usted vio al acusado salir corriendo con un cuchillo ensangrentado?». La defensa no reacciona. El procurador judicial advierte que la respuesta podría decidir el juicio. En la sala hay una pantalla para la prueba documental.',
   'De acuerdo con los artículos 391, 392 y 395 de la Ley 906 de 2004, la reacción más ajustada del agente del Ministerio Público es',
   ('oponerse de inmediato, antes de que el testigo responda, por tratarse de una pregunta sugestiva en el interrogatorio directo', 'Correcto: el Ministerio Público puede oponerse; la objeción es inmediata y nombra la causal.'),
   [('esperar a que el testigo responda y pedir luego la exclusión de su declaración completa, porque así se corrige la pregunta', 'La objeción eficaz se hace antes de la respuesta; la exclusión total no es el remedio.'),
    ('guardar silencio, porque la oposición a las preguntas corresponde solo a la parte que no está interrogando, es decir, la defensa', 'El art. 395 faculta expresamente al Ministerio Público.'),
    ('formular la objeción en su alegato de conclusión, porque allí se valoran los defectos de los interrogatorios', 'La oposición se resuelve en el momento; en el alegato ya es tarde para evitar la respuesta.')],
   'Ley 906 de 2004, arts. 391, 392 y 395', lib='L906', d=3, b=5, f='mejor', r='Objeción: a tiempo, con causal y también por el MP.'),
 MQ('M51q21', 'En el mismo juicio de Sogamoso, durante el interrogatorio directo de la Fiscalía a un perito balístico, el procurador judicial nota que el perito no ha explicado la distancia del disparo. Sin esperar, se pone de pie y empieza a hacerle sus propias preguntas mientras la fiscal todavía tiene la palabra. El juez lo interrumpe. La sesión se transmite por un canal institucional.',
   'De acuerdo con el artículo 397 de la Ley 906 de 2004, la actuación correcta del agente del Ministerio Público era',
   ('esperar a que terminen los interrogatorios de las partes y luego hacer preguntas complementarias para el cabal entendimiento', 'Correcto: el MP pregunta al final y solo en forma complementaria.'),
   [('preguntar en cualquier momento, porque el Ministerio Público no está sujeto a los turnos del interrogatorio cruzado', 'El art. 397 fija el momento: al terminar los interrogatorios de las partes.'),
    ('pedir a la fiscal que formule la pregunta por él, porque el Ministerio Público no puede preguntar a los testigos en el juicio', 'El Ministerio Público sí puede preguntar, con preguntas complementarias y al final.'),
    ('hacer un contrainterrogatorio completo después de la defensa, porque el Ministerio Público tiene un turno propio de contrainterrogatorio', 'No tiene turno de contrainterrogatorio; solo preguntas complementarias.')],
   'Ley 906 de 2004, arts. 391 y 397', lib='L906', d=3, b=4, f='quesigue', r='Las preguntas del MP: al final y complementarias.'),
 MQ('M51q22', 'Mismo juicio de Sogamoso. Esta vez el procurador judicial espera a que terminen el directo de la Fiscalía, el contrainterrogatorio de la defensa, el redirecto y las nuevas preguntas de la defensa. La distancia del disparo sigue sin aclararse y es determinante para saber si hubo legítima defensa. El procurador pide la palabra para preguntar.',
   'De acuerdo con el artículo 397 de la Ley 906 de 2004, la actuación más ajustada del agente del Ministerio Público es',
   ('hacer preguntas complementarias y concretas sobre la distancia del disparo, ahora que ya terminaron los interrogatorios', 'Correcto: es el momento y el alcance que prevé el art. 397.'),
   [('abstenerse, porque si las partes no aclararon un punto, el Ministerio Público no puede suplir su actividad probatoria', 'El art. 397 permite precisamente preguntas complementarias para el cabal entendimiento.'),
    ('pedir que se cite a un nuevo perito, porque el juez de conocimiento puede decretar pruebas de oficio para aclarar el punto', 'El juez no decreta pruebas de oficio (art. 361); el MP pregunta al perito presente.'),
    ('hacer un interrogatorio sobre toda la pericia desde el comienzo, porque el turno del Ministerio Público es un nuevo directo', 'Las preguntas son complementarias, no un nuevo interrogatorio completo.')],
   'Ley 906 de 2004, arts. 361 y 397', lib='L906', d=3, b=4, f='contrastado', r='Terminado el interrogatorio cruzado: el MP aclara con preguntas complementarias.'),
 MQ('M51q23', 'En el juicio por concierto para delinquir en Turbo, alegan la Fiscalía, el representante de las víctimas y el procurador judicial, que pide condena por uno de los dos cargos. Luego la defensa sostiene que las interceptaciones fueron ilegales, argumento que nadie había planteado. Cuando termina, el procurador pide la palabra para «replicar». La audiencia se hace en el auditorio del municipio.',
   'De acuerdo con el artículo 443 de la Ley 906 de 2004, la actuación correcta del agente del Ministerio Público es',
   ('abstenerse de replicar, porque los argumentos de la defensa solo pueden ser controvertidos por la Fiscalía, que acusa', 'Correcto: el MP no tiene réplica; debe anticipar los argumentos previsibles en su propio alegato.'),
   [('replicar por un tiempo igual al de la defensa, porque el Ministerio Público tiene derecho a controvertir todos los alegatos', 'Solo la Fiscalía puede controvertir los argumentos de la defensa.'),
    ('replicar y pedir que la defensa no tenga la última palabra, porque el Ministerio Público habla en defensa del orden jurídico', 'La defensa siempre dispone del último turno.'),
    ('pedir que se reabra el debate probatorio para practicar pruebas sobre las interceptaciones antes de que se anuncie el fallo', 'Los alegatos no reabren la práctica de pruebas; la legalidad se discutió en su momento.')],
   'Ley 906 de 2004, art. 443', lib='L906', d=3, b=4, f='quepasa', r='Alegatos penales: el MP no replica; anticipa.'),
 MQ('M51q24', 'En Caucasia, en un juicio por hurto calificado, la única prueba que vincula al acusado es el testimonio de un vigilante que, en juicio, dijo no estar seguro de reconocerlo por la oscuridad. La Fiscalía tiene una entrevista anterior del vigilante, más firme, pero no la incorporó ni la usó para impugnarlo. El procurador judicial prepara su alegato de conclusión. El acusado vende frutas en el mercado.',
   'De acuerdo con los artículos 7, 111, 379 y 381 de la Ley 906 de 2004, el alegato más ajustado del agente del Ministerio Público es',
   ('pedir la absolución, mostrando que la prueba practicada en juicio no alcanza el conocimiento más allá de toda duda', 'Correcto: el MP puede pedir absolución; solo vale lo practicado en juicio y la duda favorece al acusado.'),
   [('pedir la condena, apoyándose en la entrevista anterior del vigilante, porque es más firme que su testimonio en juicio', 'La entrevista no se incorporó: el juez solo valora la prueba practicada en su presencia.'),
    ('pedir la condena, porque el Ministerio Público debe apoyar la acusación de la Fiscalía para proteger a la víctima', 'El MP no es acusador: pide condena o absolución según la prueba.'),
    ('pedir la nulidad del juicio para que la Fiscalía incorpore la entrevista, porque la verdad debe prevalecer sobre las formas', 'No hay causal de nulidad; sería suplir la omisión probatoria de la acusación.')],
   'Ley 906 de 2004, arts. 7, 16, 111, 379 y 381', lib='L906', d=3, b=5, f='mejor', r='Alegato del MP: con lo probado en juicio; si hay duda, absolución.'),
 MQ('M51q25', 'En la audiencia preparatoria de un juicio por peculado en Magangué, el procurador judicial pidió excluir unos extractos bancarios obtenidos sin orden judicial. El juez niega la exclusión y los admite. La defensa, por estrategia, no recurre. El procurador considera que la decisión viola garantías fundamentales. La audiencia continúa con el decreto de las demás pruebas.',
   'De acuerdo con los artículos 176, 177 y 178 de la Ley 906 de 2004, la actuación más ajustada del agente del Ministerio Público es',
   ('interponer y sustentar en esa misma audiencia la apelación del auto que decidió la exclusión, concedida en efecto suspensivo', 'Correcto: la apelación se interpone y sustenta en la audiencia; ese auto se concede en efecto suspensivo.'),
   [('presentar la apelación por escrito dentro de los tres días siguientes, porque los autos sobre pruebas no se recurren en audiencia', 'La apelación de autos se interpone y sustenta en la respectiva audiencia.'),
    ('esperar la sentencia y apelarla, porque las decisiones sobre exclusión de pruebas solo se discuten con el fallo de primera instancia', 'El auto que decide la exclusión es apelable por sí mismo.'),
    ('abstenerse, porque si la defensa no recurre, el Ministerio Público no puede impugnar decisiones sobre las pruebas de la Fiscalía', 'El MP actúa en defensa del orden jurídico y de las garantías; puede recurrir.')],
   'Ley 906 de 2004, arts. 176, 177, 178 y 359', lib='L906', d=3, b=4, f='quesigue', r='Auto sobre exclusión: se apela en la misma audiencia; efecto suspensivo.'),
 MQ('M51q26', 'En el mismo proceso civil de Garzón en el que el procurador judicial se conectó virtualmente a la audiencia inicial, llega la audiencia de instrucción. El testigo principal, un anciano con dificultades de audición, declarará desde su casa por videollamada, y hay indicios de que otra persona le dicta las respuestas. Su testimonio es decisivo. El procurador interviene antes de que empiece la práctica de pruebas.',
   'De acuerdo con el artículo 7 de la Ley 2213 de 2022, la solicitud más ajustada del agente del Ministerio Público es',
   ('pedir, en forma motivada, que el testimonio se practique en forma presencial, porque la fidelidad y la inmediación lo exigen', 'Correcto: la ley prevé la presencialidad excepcional de la práctica de pruebas por seguridad, inmediación y fidelidad.'),
   [('pedir que se suspenda la audiencia hasta que el testigo aprenda a usar la plataforma, porque la virtualidad es obligatoria', 'La virtualidad no es absoluta; la ley prevé la presencialidad excepcional.'),
    ('pedir que se excluya el testimonio por ilícito, porque cualquier declaración por videollamada carece de valor probatorio', 'La declaración virtual es válida; el problema es la fidelidad en este caso concreto.'),
    ('pedir que el testigo envíe por escrito sus respuestas, porque así se evita que otra persona influya en el contenido de su declaración', 'Un escrito no garantiza inmediación ni elimina la influencia de terceros.')],
   'Ley 2213 de 2022, arts. 2 y 7', lib='L2213', d=3, b=5, f='contrastado', r='Virtual es la regla; presencial cuando la prueba lo exige, por petición motivada.'),
 MQ('M51q27', 'Mismo proceso de pertenencia en Bogotá. Esta vez el procurador judicial no lleva un escrito para leer: preparó un alegato oral, pero el caso tiene seis predios, tres dictámenes y una discusión sobre si el bien es baldío, y calcula que necesita treinta minutos. Antes de empezar, la apoderada de la demandante dice que el límite es de veinte minutos y que no puede excederse.',
   'De acuerdo con los artículos 107 y 373 del Código General del Proceso, la actuación más ajustada del agente del Ministerio Público es',
   ('pedir al juez, antes de empezar, que amplíe el tiempo de su intervención, lo que este decide garantizando la igualdad, sin recurso', 'Correcto: el límite admite ampliación de oficio o a petición, sin recurso.'),
   [('intervenir treinta minutos sin pedir nada, porque el límite de veinte minutos solo se aplica a los apoderados de las partes en litigio', 'El límite se aplica a las intervenciones; la ampliación la decide el juez.'),
    ('limitarse a veinte minutos y radicar después un escrito con el resto, porque el escrito complementa la intervención oral', 'Las intervenciones orales no pueden sustituirse ni completarse con escritos.'),
    ('apelar la decisión del juez si no amplía el tiempo, porque el límite de intervención afecta el derecho de defensa de las partes', 'Contra la decisión sobre el tiempo no procede recurso alguno.')],
   'Ley 1564 de 2012, arts. 107, num. 3, y 373, num. 4', lib='L1564', d=3, b=4, f='contrastado', r='¿Necesita más de veinte minutos? Pídalo antes; no hay recurso.'),
 MQ('M51q28', 'En Leticia, un sustanciador entrega el borrador del concepto del Ministerio Público en una acción de reparación directa contra una entidad nacional. El texto dice: «Solicitamos que se condene a la nefasta administración a pagarle a nuestro representado todo lo que le corresponde, pues es evidente su abuso». El procurador debe corregirlo antes de enviarlo. La entidad tiene sede en Bogotá.',
   'De acuerdo con el artículo 303 del CPACA, que define el papel del Ministerio Público, la corrección más ajustada del borrador es',
   ('redactar en forma impersonal y neutral, fundar la solicitud en las pruebas y normas y precisar los perjuicios que se piden', 'Correcto: el MP actúa como sujeto procesal especial en defensa del orden jurídico, no como apoderado.'),
   [('mantener el texto y suprimir solo el adjetivo «nefasta», porque basta eliminar las palabras ofensivas para que el escrito sea neutral', 'Sigue hablando como apoderado («nuestro representado») y sin precisar qué se pide.'),
    ('cambiar «solicitamos» por «ordenamos», porque el Ministerio Público actúa con autoridad propia frente a las entidades', 'El MP solicita; quien decide es el juez.'),
    ('mantener el tono, porque el Ministerio Público defiende a la víctima y su concepto debe mostrar convicción y firmeza', 'El MP no es apoderado de la víctima; su firmeza está en las razones, no en los adjetivos.')],
   'Ley 1437 de 2011, art. 303; Ley 1564 de 2012, art. 46', lib='L1437P2', d=3, b=5, f='mejor', r='El concepto no es un alegato de apoderado: neutral, fundado y concreto.'),
]

PACK = MOD('M51', '51', 'Oralidad y redacción jurídica: el concepto y la intervención oral del Ministerio Público',
  'Cómo se estructura y redacta el concepto, y cómo interviene oralmente el agente del Ministerio Público en las audiencias civiles, contencioso administrativas, virtuales y penales: tiempos, recursos en audiencia, objeciones, preguntas complementarias y alegatos',
  '#E4F2EF', 'oficial', [2, 12, 18],
  'Criterios de desempeño: intervenciones claras, con problema jurídico preciso, valoración probatoria y argumentación oral · Funciones 2, 12 y 18', 3,
  LECC, MAPA, QS1 + QS2, FICHAS)

EX = {
'M51q01': '''**La regla.** El concepto del agente del Ministerio Público debe identificar con precisión el problema jurídico. Un problema jurídico bien formulado contiene el **hecho decisivo** y la **norma en disputa**. Aquí la norma es la suspensión de la caducidad por la solicitud de conciliación extrajudicial (Ley 2220 de 2022, art. 96) frente al término de cuatro meses del CPACA (art. 164, num. 2, lit. d).

**Interpretación.** El problema jurídico de segunda instancia lo fija lo que decidió el juez y lo que se apeló: el juzgado declaró la caducidad sin contar la suspensión. La pregunta debe permitir una respuesta de sí o no que decida el recurso.

**En este caso.** La radicación oportuna de la conciliación y la presentación de la demanda al día siguiente de la constancia son los hechos que deciden. La única pregunta que los contiene es la que interroga por la suspensión del término.

**Las trampas.** La pregunta por el «derecho» del docente es genérica; la que describe el trabajo del tribunal no es un problema; la que trae la estabilidad del docente desvía el debate y usa un dato de relleno (la música).''',
'M51q02': '''**La regla.** La solicitud final del concepto debe ser **concreta**: dice qué hace el juez con cada numeral de la decisión (confirmar, revocar, modificar, adicionar). El Ministerio Público actúa como sujeto procesal especial en defensa del orden jurídico (CPACA, art. 303) y su petición debe poder trasladarse a la parte resolutiva.

**Interpretación.** La solicitud tiene que ser coherente con la tesis. Si la tesis es que la nulidad está bien declarada y el pago está mal liquidado, la petición separa los dos numerales.

**En este caso.** Se confirma el numeral de la nulidad y se modifica el del pago para descontar el periodo en que el demandante trabajó en otra entidad pública.

**Las trampas.** «Lo que en derecho corresponda» no pide nada. La revocatoria total contradice la propia tesis. El reintegro y la vigilancia no estaban en discusión: piden algo distinto de lo apelado.''',
'M51q03': '''**La regla.** En la apelación de sentencias, el Ministerio Público puede emitir concepto **desde que se admite el recurso y hasta antes de que el expediente pase al despacho para sentencia** (CPACA, art. 247, modificado por la Ley 2080 de 2021, art. 67).

**Interpretación.** El término de diez días es el de la parte para interponer y sustentar la apelación ante el juez que dictó la sentencia; no es el del concepto. La intervención del Ministerio Público en segunda instancia sí tiene límite: el paso al despacho.

**En este caso.** El tribunal admitió el recurso el 4 de octubre de 2027 y el expediente no ha pasado al despacho: el procurador está a tiempo para presentar su concepto.

**Las trampas.** Confundir el término de apelar con el de conceptuar; creer que en segunda instancia no interviene el Ministerio Público; o creer que puede intervenir sin límite hasta la notificación del fallo.''',
'M51q04': '''**La regla.** El juez aprecia las pruebas en conjunto, de acuerdo con la sana crítica, y debe exponer razonadamente el mérito que asigna a cada una (CGP, art. 176; aplicable en lo contencioso por el art. 211 del CPACA). El concepto del Ministerio Público, si quiere ser útil, sigue la misma disciplina.

**Interpretación.** Valorar es decir qué hecho está probado, con qué medio y por qué se le cree, y qué hacer con la prueba que dice lo contrario. «Plenamente demostrado», sin medio ni análisis, es una afirmación, no una valoración.

**En este caso.** Hay un acta de recibo a satisfacción y un informe de interventoría que señala faltantes en dos de diez frentes. El concepto debe nombrar las dos pruebas, explicar a cuál da más crédito y delimitar lo que quedó probado.

**Las trampas.** Agregar una muletilla («según las pruebas obrantes») no valora nada; callar la prueba contraria es parcialidad; transcribir no es valorar.''',
'M51q05': '''**La regla.** La jurisprudencia se usa en el concepto por su **subregla**: la regla de decisión que resolvió el caso, aplicada a hechos relevantes análogos. El Ministerio Público interviene en defensa del orden jurídico (CPACA, art. 303) y el criterio de desempeño exige análisis de normas y jurisprudencia.

**Interpretación.** Una sentencia de unificación obliga en los casos análogos. Cuando el régimen jurídico del demandante es distinto, hay que explicar si la diferencia es relevante (y entonces se distingue) o irrelevante (y entonces se aplica).

**En este caso.** La unificación trató a un docente oficial; el demandante actual es un empleado de la rama ejecutiva con régimen distinto. El borrador debe identificar la subregla y razonar sobre la analogía.

**Las trampas.** Más transcripción (salvamentos incluidos) no resuelve la analogía; decir que la unificación obliga «en todo proceso» ignora la diferencia de régimen; citar solo el radicado no argumenta.''',
'M51q06': '''**La regla.** En lo contencioso, el **medio de control caduca** (CPACA, art. 164); lo que **prescribe** es el derecho. La demanda se **inadmite** para que se corrijan defectos formales en diez días (art. 170) y se **rechaza**, entre otros casos, cuando operó la caducidad (art. 169). Ya admitida la demanda, la caducidad probada se declara mediante sentencia anticipada (art. 182A, adicionado por la Ley 2080).

**Interpretación.** La precisión terminológica no es un adorno: cada palabra tiene un efecto procesal distinto y un momento propio. El concepto que pide «inadmitir por prescripción» pide un efecto inexistente con un término equivocado.

**En este caso.** La demanda se presentó un mes después de vencido el término y el proceso ya está en la audiencia inicial. Lo que corresponde es pedir que se declare probada la caducidad del medio de control.

**Las trampas.** Tratar caducidad y prescripción como sinónimos; creer que la caducidad se corrige con una inadmisión; pedir rechazo de plano cuando ya pasó la admisión.''',
'M51q07': '''**La regla.** La claridad es criterio de calidad del concepto: frases cortas, voz activa, sin negaciones dobles y con los datos que deciden (fechas, normas). Reescribir con claridad no puede cambiar el sentido jurídico.

**Interpretación.** «No omitió no notificar» equivale a «notificó»: dos negaciones se anulan. Las fórmulas de relleno («no es menos cierto», «de cara a», «en el marco de») no agregan contenido.

**En este caso.** La versión clara es «La entidad notificó el acto el 14 de marzo de 2027, conforme al artículo 67 del CPACA»: conserva el hecho, la fecha y la norma.

**Las trampas.** Invertir el sentido («omitió notificar»); eliminar la fecha y la norma, que pueden decidir un término; convertir el análisis en una orden que el Ministerio Público no puede dar, porque quien decide es el juez.''',
'M51q08': '''**La regla.** El concepto del Ministerio Público sigue una estructura que permite al juez encontrar rápidamente el problema, la respuesta y la petición: antecedentes breves, problema jurídico, tesis anticipada, fundamentos, valoración probatoria y solicitud concreta.

**Interpretación.** El juez tiene el expediente: transcribir la demanda y la contestación no le aporta nada. Las normas se citan para aplicarlas, no para copiarlas. La conclusión va al principio, como tesis, y se demuestra después.

**En este caso.** El borrador de 35 páginas debe reducir los antecedentes, formular el problema y la tesis, aplicar las normas al caso de la inundación, valorar las pruebas y terminar con una solicitud concreta.

**Las trampas.** Agregar un índice a la transcripción no la vuelve análisis; dejar la tesis al final la esconde; reducir el concepto a la petición le quita las razones que lo hacen útil.''',
'M51q09': '''**La regla.** En las audiencias del CGP, las intervenciones no exceden de **veinte minutos**, salvo norma en contrario; el juez, de oficio o a petición, puede ampliar el tiempo garantizando la igualdad, y contra esa decisión no hay recurso. Las intervenciones orales **no pueden sustituirse por escritos** (art. 107). En la audiencia de instrucción y juzgamiento se oyen los alegatos hasta por veinte minutos (art. 373). El Ministerio Público interviene como sujeto procesal especial (art. 46).

**Interpretación.** La oralidad no se cumple leyendo un documento largo para radicarlo después. Si el caso necesita más tiempo, se pide la ampliación.

**En este caso.** El procurador debe hablar, no leer 30 minutos; si necesita más de veinte, lo pide al juez.

**Las trampas.** Creer que el Ministerio Público está exento del límite; reemplazar la intervención por el escrito; pedir alegatos escritos que el CGP no prevé en esa audiencia.''',
'M51q10': '''**La regla.** Las audiencias se realizan por medios tecnológicos, con presencia virtual o telefónica de los sujetos procesales, **sin necesidad de la autorización** prevista en el parágrafo del art. 107 del CGP (Ley 2213 de 2022, art. 7). La presencialidad de las audiencias de práctica de pruebas es excepcional.

**Interpretación.** La Ley 2213 es posterior y especial: hizo permanente el uso de las TIC y dispensó la autorización por «causa justificada» del art. 107. El juez no puede exigir prueba para permitir la conexión virtual.

**En este caso.** El procurador puede conectarse a la audiencia inicial de Garzón sin probar su otra audiencia; basta advertirlo con la norma.

**Las trampas.** Aceptar la exigencia por creer que el CGP prevalece; reemplazar la intervención por un escrito; pedir aplazamiento con la tesis de que sin el Ministerio Público no hay audiencia.''',
'M51q11': '''**La regla.** En la audiencia inicial, agotada cada etapa, el juez ejerce **control de legalidad** para sanear los vicios que puedan acarrear nulidades y asegurar una sentencia de fondo, lo que incluye verificar la integración del **litisconsorcio necesario** (CGP, art. 372, num. 8).

**Interpretación.** Cuando la relación jurídica es una sola para varios sujetos y la sentencia los afectará a todos, el proceso no puede decidirse sin ellos. El Ministerio Público, como garante del orden jurídico, advierte el vicio en el momento previsto para sanearlo.

**En este caso.** El inmueble se vendió a dos hermanos y solo uno fue demandado. La nulidad afectaría a ambos: hay que pedir que se integre al otro comprador antes de fijar el litigio.

**Las trampas.** Esperar la sentencia para apelar (el vicio se sanea antes); pedir la terminación del proceso (lo que procede es integrar el contradictorio); fijar el litigio sin el otro comprador.''',
'M51q12': '''**La regla.** En la audiencia de instrucción y juzgamiento la sentencia se dicta oralmente. Si no es posible, el juez **deja constancia expresa de las razones**, **anuncia el sentido del fallo** con una breve exposición de sus fundamentos y emite la decisión escrita **dentro de los diez días siguientes** (CGP, art. 373, num. 5).

**Interpretación.** La sentencia escrita es la excepción y tiene requisitos. El sentido del fallo permite a los sujetos procesales saber el resultado y preparar los recursos.

**En este caso.** El juez levantó la sesión sin constancia y sin anunciar el sentido. El procurador debe pedir que cumpla el numeral 5 antes de cerrar la audiencia.

**Las trampas.** Creer que el juez escoge libremente entre oral y escrita; apelar una sentencia que no existe; pedir la nulidad de toda la audiencia, cuando la ley prevé el remedio.''',
'M51q13': '''**La regla.** Si se apela una sentencia, el apelante, al interponer el recurso en la audiencia, si hubiere sido proferida en ella, o **dentro de los tres días siguientes a su finalización**, debe precisar los reparos concretos (CGP, art. 322, num. 3). En los términos de días no se cuentan los días en que el juzgado permanezca cerrado (art. 118).

**Interpretación.** El término corre desde el día siguiente a la finalización de la audiencia y se cuenta en días hábiles; no se cuenta desde la ejecutoria ni con el término de diez días del CPACA.

**Paso a paso.** La audiencia terminó el martes 10 de agosto de 2027. Día 1: miércoles 11. Día 2: jueves 12. Día 3: viernes 13 de agosto de 2027. El festivo del lunes 16 no interviene.

**En este caso.** El procurador apeló en la audiencia y anunció los reparos por escrito: su plazo vence el viernes 13 de agosto de 2027.

**Las trampas.** Contar el día de la audiencia como primero (da el jueves 12); contar desde la ejecutoria (da el martes 17); usar el término de diez días del CPACA (da el martes 24).''',
'M51q14': '''**La regla.** La reposición contra un auto dictado en audiencia debe interponerse **en forma verbal inmediatamente** se pronuncie el auto; la de autos dictados fuera de audiencia, por escrito dentro de los tres días siguientes (CGP, art. 318). El acta de la audiencia es un resumen mínimo (art. 107) y no reemplaza los recursos.

**Interpretación.** En la oralidad, la oportunidad de recurrir está en la audiencia misma: si no se usa, el auto queda en firme.

**En este caso.** El juez negó el testimonio de la psicóloga, que era la única que veía al niño a diario. El procurador debe reponer de viva voz y en el acto, explicando por qué la prueba no es superflua.

**Las trampas.** Presentar la reposición por escrito en tres días (es para autos fuera de audiencia); dejar una constancia en el acta; acudir a la tutela cuando existe recurso ordinario. La llegada tarde de la madre es un dato de relleno.''',
'M51q15': '''**La regla.** Se puede dictar **sentencia anticipada antes de la audiencia inicial** cuando se trate de asuntos de puro derecho, cuando no haya que practicar pruebas o cuando solo se pidan como pruebas las documentales aportadas, sin tacha (CPACA, art. 182A, adicionado por la Ley 2080 de 2021, art. 42). El juez corre traslado para alegar por escrito y la sentencia se expide por escrito.

**Interpretación.** La Ley 2080 quiso evitar audiencias inútiles. El Ministerio Público, como sujeto procesal especial, puede pedirla cuando se reúnen las causales.

**En este caso.** La nulidad simple del decreto discute la competencia del gobernador (punto de derecho) y solo hay documentos sin tacha: procede la sentencia anticipada.

**Las trampas.** Creer que la oralidad exige siempre las tres audiencias; pedir testimonios innecesarios para un punto de derecho; pedir el archivo por falta de pruebas.''',
'M51q16': '''**La regla.** Es apelable el auto que **niega pruebas** (CPACA, art. 243, modificado por la Ley 2080). Si el auto se dicta en audiencia, la apelación **se interpone y sustenta oralmente a continuación de su notificación en estrados**; si se notifica por estado, por escrito dentro de los tres días siguientes (art. 244). El Ministerio Público puede interponer los recursos en defensa del orden jurídico (art. 303).

**Interpretación.** La audiencia virtual no cambia la forma del recurso: se interpone y sustenta oralmente en la sesión.

**En este caso.** El juez negó en la audiencia inicial la inspección judicial pedida por el procurador. Si la considera indispensable, debe apelar y sustentar en el acto, aunque la familia no recurra.

**Las trampas.** Aplicar los tres días de los autos notificados por estado; creer que el Ministerio Público necesita que la parte recurra; esperar la sentencia, cuando el auto es apelable por sí mismo.''',
'M51q17': '''**La regla.** Cuando el juez considera innecesaria la audiencia de alegaciones y juzgamiento, ordena presentar alegatos por escrito dentro de los diez días siguientes, y **«en las mismas oportunidades señaladas para alegar podrá el Ministerio Público presentar el concepto»** (CPACA, art. 181).

**Interpretación.** El concepto es facultativo, pero tiene oportunidad fija. Presentarlo después, cuando ya corre el término para fallar, es extemporáneo.

**En este caso.** El juez de Florencia fijó diez días para alegar por escrito: ese es también el plazo del procurador para presentar su concepto.

**Las trampas.** Usar el plazo del juez para dictar sentencia; pedir una audiencia especial que la ley no prevé; creer que la oportunidad depende de que el juez la pida. Que el demandante sea guardabosques no cambia nada.''',
'M51q18': '''**La regla.** Los sujetos procesales deben enviar, a través de los canales digitales elegidos, un ejemplar de todos los memoriales o actuaciones que realicen **a los demás sujetos procesales, simultáneamente con copia incorporada al mensaje enviado a la autoridad judicial** (Ley 2213 de 2022, art. 3). Las actuaciones se adelantan por medios tecnológicos (art. 2).

**Interpretación.** El Ministerio Público es sujeto procesal especial; el deber de copia también lo vincula y permite la contradicción de lo que plantea.

**En este caso.** El procurador envió los alegatos solo al juzgado, aunque las partes habían informado sus canales digitales: debió enviarlos también a ellas, con copia simultánea al juzgado.

**Las trampas.** Creer que el Ministerio Público no tiene deberes de comunicación; exigir entrega física; supeditar la copia a una orden del despacho.''',
'M51q19': '''**La regla.** Las audiencias preliminares se realizan con la presencia del imputado o de su defensor; **la asistencia del Ministerio Público no es obligatoria**. Son de **carácter reservado** las audiencias de control de legalidad sobre allanamientos, registros, **interceptación de comunicaciones** y vigilancia y seguimiento de personas, entre otras (Ley 906 de 2004, art. 155).

**Interpretación.** La reserva protege la investigación y la intimidad; es una excepción expresa a la publicidad. Que el Ministerio Público no esté obligado a asistir no le impide intervenir cuando asiste.

**En este caso.** El procurador debe sostener que la audiencia es reservada y que ni los familiares ni los periodistas pueden presenciarla.

**Las trampas.** Afirmar que todas las audiencias son públicas; creer que el Ministerio Público es indispensable en las preliminares; mezclar el control de legalidad posterior con la imputación.''',
'M51q20': '''**La regla.** En el interrogatorio directo no se admiten preguntas sugestivas ni que insinúen la respuesta (Ley 906, arts. 391 y 392). **La parte que no está interrogando o el Ministerio Público** pueden oponerse a la pregunta que viole esas reglas; el juez decide de inmediato (art. 395).

**Interpretación.** La objeción eficaz es **inmediata**: se formula antes de la respuesta y nombra la causal («sugestiva»). Después de que el testigo contesta, el daño ya está hecho.

**En este caso.** La fiscal pregunta «¿Es cierto que usted vio...?», que sugiere la respuesta en el directo. La defensa calla; el procurador puede y debe oponerse en ese instante.

**Las trampas.** Esperar la respuesta y pedir la exclusión total; creer que solo la defensa puede objetar; dejar la objeción para el alegato. La pantalla de la sala es un dato de relleno.''',
'M51q21': '''**La regla.** El interrogatorio por el juez es excepcional. **Una vez terminados los interrogatorios de las partes**, el juez y el Ministerio Público pueden hacer **preguntas complementarias** para el cabal entendimiento del caso (Ley 906, art. 397). El orden del interrogatorio lo fija el art. 391: directo, contrainterrogatorio, redirecto y nuevas preguntas.

**Interpretación.** El Ministerio Público no tiene turno dentro del interrogatorio cruzado ni un contrainterrogatorio propio. Su intervención llega al final y se limita a complementar.

**En este caso.** El procurador interrumpió el directo de la fiscal. Debía esperar a que terminaran todos los interrogatorios de las partes y preguntar entonces sobre la distancia del disparo.

**Las trampas.** Creer que el Ministerio Público pregunta cuando quiera; creer que no puede preguntar en absoluto; atribuirle un turno de contrainterrogatorio.''',
'M51q22': '''**La regla.** Terminados los interrogatorios de las partes, el Ministerio Público puede hacer **preguntas complementarias** para el cabal entendimiento del caso (Ley 906, art. 397). En el juicio no se decretan pruebas de oficio (art. 361).

**Interpretación.** Es el caso contrastado del anterior: ahora el momento es el correcto. Las preguntas deben ser concretas y complementarias; no son un nuevo directo ni un instrumento para suplir a una parte, sino para entender lo que el testigo ya trató.

**En este caso.** Ya pasaron directo, contrainterrogatorio, redirecto y recontrainterrogatorio. La distancia del disparo sigue oscura y es determinante para la legítima defensa: el procurador puede preguntar sobre ese punto.

**Las trampas.** Abstenerse con la idea de que nunca puede preguntar; pedir un nuevo perito, que sería prueba de oficio; convertir el turno en un interrogatorio completo.''',
'M51q23': '''**La regla.** En los alegatos del juicio oral habla primero el fiscal; después el representante de las víctimas y el Ministerio Público, en ese orden; finalmente la defensa. **Los argumentos de la defensa podrán ser controvertidos exclusivamente por la Fiscalía**; si esto ocurre, la defensa tiene réplica y última palabra (Ley 906, art. 443).

**Interpretación.** El Ministerio Público no tiene réplica. Por eso su alegato debe anticipar los argumentos previsibles de la defensa; la legalidad de las interceptaciones, además, se discutió en su momento procesal.

**En este caso.** La defensa planteó un argumento nuevo sobre las interceptaciones. El procurador no puede replicar; solo la Fiscalía podía hacerlo.

**Las trampas.** Reclamar una réplica por tiempo igual; pedir que la defensa no tenga la última palabra; pretender reabrir el debate probatorio en los alegatos.''',
'M51q24': '''**La regla.** Para condenar se requiere el conocimiento más allá de toda duda; la duda se resuelve a favor del procesado (Ley 906, arts. 7 y 381). Solo es prueba la producida e incorporada en el juicio oral ante el juez (arts. 16 y 379). El Ministerio Público interviene en defensa del orden jurídico y de los derechos fundamentales (art. 111): no es un segundo acusador.

**Interpretación.** El alegato del Ministerio Público se construye con la prueba practicada en juicio. Una entrevista no incorporada ni usada para impugnar no es prueba.

**En este caso.** El único testigo dijo en juicio que no estaba seguro de reconocer al acusado. Con esa prueba no se alcanza el estándar: el procurador debe pedir la absolución.

**Las trampas.** Apoyarse en la entrevista no incorporada; creer que el Ministerio Público debe secundar a la Fiscalía; pedir una nulidad para suplir la omisión de la acusación.''',
'M51q25': '''**La regla.** La apelación de autos en el proceso penal se interpone, se sustenta y se corre traslado a los no impugnantes **en la respectiva audiencia** (Ley 906, art. 178). El auto que decide sobre la exclusión de una prueba del juicio oral se concede en **efecto suspensivo** (art. 177). El Ministerio Público puede recurrir en defensa de las garantías (art. 111).

**Interpretación.** La decisión sobre la exclusión de una prueba ilícita es apelable por sí misma; esperar la sentencia hace perder la oportunidad.

**En este caso.** El juez de Magangué negó la exclusión de los extractos bancarios obtenidos sin orden. Aunque la defensa no recurra, el procurador debe apelar y sustentar en esa misma audiencia.

**Las trampas.** Aplicar un término escrito de tres días; aplazar el debate a la sentencia; creer que el Ministerio Público necesita que la defensa recurra.''',
'M51q26': '''**La regla.** Las audiencias se realizan por medios tecnológicos. **Excepcionalmente**, las audiencias de **práctica de pruebas** serán presenciales cuando la **seguridad, la inmediación y la fidelidad** lo exijan, de oficio o **a solicitud motivada**; en ese caso solo están obligados a comparecer el sujeto de la prueba, quien pidió la presencialidad y el juez (Ley 2213 de 2022, art. 7).

**Interpretación.** Es el caso contrastado del de la audiencia inicial: allí la virtualidad era la regla sin autorización; aquí la prueba concreta justifica la excepción.

**En este caso.** El testigo decisivo tiene dificultades de audición y hay indicios de que le dictan las respuestas. El procurador debe pedir, motivadamente, que se practique de forma presencial.

**Las trampas.** Creer que la virtualidad es absoluta; pedir la exclusión de toda declaración virtual; sustituir el testimonio por respuestas escritas.''',
'M51q27': '''**La regla.** Las intervenciones no exceden de veinte minutos, salvo norma en contrario; el juez, **de oficio o a petición**, puede ampliar el tiempo garantizando la igualdad, y **contra esa decisión no procede recurso** (CGP, art. 107, num. 3). Los alegatos de la audiencia de instrucción se oyen hasta por veinte minutos, ampliables (art. 373, num. 4). Las intervenciones orales no se sustituyen por escritos.

**Interpretación.** Es el caso contrastado del de leer un escrito: aquí el procurador sí prepara una intervención oral, pero necesita más tiempo por la complejidad. La conducta correcta es pedirlo antes de empezar.

**En este caso.** Seis predios, tres dictámenes y la discusión sobre el baldío justifican pedir la ampliación a treinta minutos.

**Las trampas.** Hablar treinta minutos sin pedir nada; completar con un escrito; anunciar un recurso que la ley no concede.''',
'M51q28': '''**La regla.** El Ministerio Público actúa como **sujeto procesal especial** en defensa del orden jurídico, del patrimonio público y de los derechos y garantías fundamentales (CPACA, art. 303; CGP, art. 46). No es apoderado de ninguna parte.

**Interpretación.** La neutralidad del concepto se ve en la redacción: forma impersonal, sin adjetivos descalificadores, con solicitudes fundadas en pruebas y normas y con una petición concreta. La firmeza está en las razones.

**En este caso.** El borrador habla de «nuestro representado», llama «nefasta» a la administración y pide «todo lo que le corresponde». Hay que reescribirlo en forma impersonal, fundar la solicitud y precisar los perjuicios que se piden reconocer.

**Las trampas.** Quitar solo el adjetivo y dejar la voz de apoderado; «ordenar» en lugar de solicitar; mantener el tono por creer que el Ministerio Público representa a la víctima. La sede de la entidad es un dato de relleno.''',
}

ENSAYOS = [E('P51', 'g2', 'Del borrador a la audiencia: un concepto escrito y un alegato oral del Ministerio Público', ['M51'], 9, '''
Los criterios de desempeño del procurador judicial piden intervenciones **claras**, con el **problema jurídico** identificado con precisión, **valoración probatoria** y **argumentación oral**. Esta lectura lo muestra con un solo caso, primero por escrito y luego en audiencia. Los hechos son inventados; las normas son las del módulo.

## Los hechos

Un municipio del Huila contrató la construcción de un puente peatonal. En la nulidad y restablecimiento que presentó una vecina contra el acto que le impuso una contribución por valorización, el juzgado administrativo declaró la nulidad parcial del acto. El municipio apeló. En el expediente hay: el acto de liquidación, un estudio técnico del municipio que calcula el beneficio por cercanía al puente, un dictamen aportado por la demandante que afirma que su predio queda a 1,8 km y no recibe beneficio, y un plano del IGAC que ubica el predio a 600 metros. El tribunal admitió el recurso y el expediente todavía no ha pasado al despacho para sentencia, de modo que el procurador puede emitir concepto (CPACA, art. 247).

## El borrador que hay que corregir

El sustanciador entregó esto: «Es evidente que la nefasta administración municipal abusó de su poder contra nuestra representada, y no es menos cierto que no se puede desconocer que no hubo beneficio. Por lo anterior, solicitamos que se haga justicia». Tiene cuatro problemas:

- **Habla como apoderado.** El Ministerio Público no representa a la demandante: actúa como sujeto procesal especial en defensa del orden jurídico y del patrimonio público (CPACA, art. 303). Sobran «nuestra representada» y los adjetivos.
- **No tiene problema jurídico.** No dice qué se discute.
- **No valora la prueba.** «Es evidente» no dice con qué medio está probado el hecho ni qué hacer con la prueba contraria.
- **No pide nada concreto.** «Que se haga justicia» no se puede copiar en una parte resolutiva.

## El concepto, paso a paso

**1. Antecedentes (cinco líneas).** Quién demandó, qué acto, qué decidió el juzgado, quién apeló y por qué. Nada de transcribir la demanda.

**2. Problema jurídico.** «¿Recibe beneficio del puente un predio que el plano del IGAC ubica a 600 metros, cuando el estudio del municipio fija la zona de influencia en un kilómetro y el dictamen de la demandante lo sitúa a 1,8 km?». Contiene el hecho decisivo (la distancia) y la regla en disputa (la zona de influencia).

**3. Tesis anticipada.** «El predio está dentro de la zona de influencia; la sentencia debe revocarse en cuanto declaró la nulidad parcial».

**4. Fundamentos.** Las normas que rigen la contribución se aplican al hecho; si se cita una sentencia, se identifica su subregla y se muestra la analogía de hechos.

**5. Valoración probatoria.** Es el corazón del concepto (CGP, art. 176, aplicable por el art. 211 del CPACA): el plano del IGAC es un documento público con una medición verificable; el dictamen de la demandante parte de una dirección equivocada, y el perito no explicó el método con que midió la distancia. Por eso el plano merece más crédito. Lo que **no** está probado también se dice: que la valorización real del predio sea igual a la estimada en el estudio.

**6. Solicitud concreta.** «Revocar el numeral segundo de la sentencia y, en su lugar, negar las pretensiones». Si hubiera duda sobre el monto, se pediría modificar el numeral correspondiente, no «lo que en derecho corresponda».

Una redacción clara cuida además los detalles: una idea por párrafo, sin dobles negaciones («no se puede desconocer que no hubo» se reemplaza por «no hubo»), con fechas y artículos completos, y con los términos exactos: el medio de control **caduca**, el derecho **prescribe**; la demanda se **inadmite** para corregirla y se **rechaza** por caducidad.

## El mismo caso en audiencia

Supongamos que el proceso es civil y que el procurador debe alegar en la audiencia de instrucción y juzgamiento. Las reglas cambian la forma, no el método:

- **Se habla, no se lee.** Las intervenciones no exceden de veinte minutos y no pueden sustituirse por escritos; si el caso lo requiere, se pide al juez que amplíe el tiempo antes de empezar, y contra lo que decida no hay recurso (CGP, arts. 107 y 373).
- **La estructura se dice en voz alta.** «Señor juez, el problema es uno: la distancia del predio. Mi respuesta es que está dentro de la zona de influencia. Lo sustento en tres razones y termino con una petición». El oyente necesita el mapa antes del recorrido.
- **Los recursos son inmediatos.** Si el juez niega en la audiencia una prueba pedida por el procurador, la reposición es verbal y en el acto (art. 318); si apela la sentencia dictada en audiencia, precisa los reparos allí o dentro de los tres días siguientes (art. 322). En lo contencioso, el auto dictado en audiencia se apela y sustenta oralmente a continuación de su notificación en estrados (CPACA, art. 244).
- **La virtualidad es la regla.** El procurador puede conectarse sin pedir autorización (Ley 2213, art. 7), y puede pedir motivadamente que una prueba se practique presencialmente si la inmediación o la fidelidad lo exigen. Sus memoriales van a todos los sujetos procesales con copia al juzgado (art. 3).

## Si el caso fuera penal

En el juicio oral, el procurador **puede objetar** preguntas sugestivas en el directo, de inmediato y nombrando la causal (Ley 906, art. 395); **pregunta al final**, con preguntas complementarias, cuando terminan los interrogatorios de las partes (art. 397); alega después de la víctima y antes de la defensa, y **no tiene réplica**, porque solo la Fiscalía controvierte a la defensa (art. 443). Por eso su alegato debe anticipar los argumentos previsibles. Y pide condena o absolución según lo probado en el juicio, nunca con entrevistas no incorporadas (arts. 379 y 381).

## Lista de chequeo antes de firmar o de hablar

1. ¿El problema jurídico cabe en una pregunta con el hecho decisivo y la norma?
2. ¿La tesis está al principio?
3. ¿Cada «está probado» dice con qué medio y por qué se le cree, y qué pasa con la prueba contraria?
4. ¿La jurisprudencia se aplica por su subregla?
5. ¿La petición se puede copiar, numeral por numeral, en la parte resolutiva?
6. ¿El texto es neutral, sin voz de apoderado ni adjetivos?
7. En audiencia: ¿cabe en veinte minutos, o pedí más tiempo antes de empezar?
8. ¿Sé en qué momento exacto se recurre o se objeta en esta audiencia?
''')]
