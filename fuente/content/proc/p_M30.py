# -*- coding: utf-8 -*-
"""Módulo M30 · El procurador judicial como agente del Ministerio Público. Fuentes leídas el 15 dic. 2026:
https://cancilleria.gov.co/sites/default/files/Normograma/docs/constitucion_politica_1991_pr009.htm (arts. 275, 277, 278, 280);
https://cancilleria.gov.co/normograma/compilacion/docs/decreto_0262_2000.htm (arts. 37 a 48, con el art. 42 mod. por el D. L. 1851 de 2021);
https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012.htm (CGP, arts. 7, 12 y 46);
https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012_pr001.htm (CGP, art. 45);
https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012_pr003.htm (CGP, arts. 140 a 142);
https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr003.htm (CPACA, arts. 130, 133 y 134);
https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_0906_2004_pr001.htm (Ley 906, arts. 56, 60, 61 y 63);
https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_0906_2004_pr002.htm (Ley 906, arts. 109 a 112);
https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_0906_2004_pr004.htm (Ley 906, arts. 176 a 183);
https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_0906_2004_pr008.htm (Ley 906, arts. 331 a 334, 339, 349 y 357).
Los arts. 142, 171, 172, 181, 198, 199, 205, 243, 243A, 244, 247 y 303 del CPACA se toman de la biblioteca ya verificada (L1437P2, CPAJ).
Casos y textos propios. Fechas calculadas con tools/festivos.py."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

LIB = [
 LB("D262J", "Decreto Ley 262 de 2000, título de los procuradores judiciales", "Funciones de intervención por especialidad", "Cancillería · Normograma",
    "https://cancilleria.gov.co/normograma/compilacion/docs/decreto_0262_2000.htm",
    [("Art. 38", "Funciones preventivas y de control de gestión: pueden interponer acciones populares, de tutela, de cumplimiento y de nulidad, entre otras, para defender el orden jurídico y el patrimonio público, e intervienen en el trámite de la tutela."),
     ("Art. 42 (alcance, mod. D. L. 1851 de 2021, art. 15)", "Los procuradores judiciales penales intervienen ante tribunales superiores, juzgados penales, jueces de ejecución de penas, comisiones seccionales de disciplina judicial, unidades de fiscalía y de policía judicial y demás autoridades que fije la ley; pueden promover la extinción del dominio cuando lo consideren procedente."),
     ("Art. 44 (alcance y parágrafo)", "Los procuradores judiciales administrativos actúan ante tribunales y juzgados administrativos, tribunales de arbitramento y demás autoridades legales. El parágrafo (nums. 4 a 8 adicionados por la Ley 1367 de 2009) les asigna, entre otras, velar por la responsabilidad patrimonial de servidores y particulares, promover conciliaciones, propender por la reconsideración de los comités de conciliación y compulsar copias."),
     ("Art. 45 (detalle)", "En lo civil intervienen ante salas civiles, juzgados civiles del circuito y municipales y tribunales de arbitramento, cuando sea necesario para defender el orden jurídico, el patrimonio público y los derechos fundamentales, individuales, colectivos o del ambiente; también en el trámite de exhortos."),
     ("Art. 46 (detalle)", "En lo agrario intervienen ante las salas y juzgados que tramiten procesos agrarios, con la misma finalidad de defensa del orden jurídico, del patrimonio público y de los derechos."),
     ("Art. 47 (detalle)", "En lo de familia actúan ante salas de familia, juzgados de familia, promiscuos de familia y de menores, cuando sea necesario para defender el orden jurídico, con énfasis en los procesos que afecten la institución familiar o los derechos de los menores e incapaces."),
     ("Art. 48 (detalle)", "En lo laboral intervienen ante salas laborales, juzgados laborales y tribunales de arbitramento, cuando sea necesario para defender el orden jurídico y los derechos de los trabajadores, pensionados o minorías étnicas, y en los procesos en que sean parte incapaces sin representante.")],
    vig="Art. 42 modificado por el art. 15 del Decreto Ley 1851 de 2021; parágrafo del art. 44 adicionado por la Ley 1367 de 2009.", v=True),
 LB("L1564", "Ley 1564 de 2012 (Código General del Proceso)", "Ministerio Público, impedimentos y recusaciones", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1564_2012_pr003.htm",
    [("Art. 45, inciso de impedimentos", "Los agentes del Ministerio Público deben declararse impedidos, expresando los hechos, cuando ellos, su cónyuge o compañero permanente o sus parientes dentro del cuarto grado de consanguinidad o civil o segundo de afinidad tengan interés en el proceso. Los impedimentos y las recusaciones los resuelve el superior del funcionario que actúa como agente, quien, si los encuentra fundados, designa su reemplazo."),
     ("Art. 46, nums. 1 a 3", "Sin perjuicio de leyes especiales, el Ministerio Público interviene en toda clase de procesos en defensa del ordenamiento jurídico y de los derechos fundamentales, sociales, económicos, culturales o colectivos (num. 1); interpone acciones populares, de cumplimiento y de tutela y acciones para recuperar y proteger bienes de la Nación y de otras entidades públicas (num. 2); actúa como defensor de incapaces en los casos de ley (num. 3)."),
     ("Art. 46, num. 4 (funciones obligatorias)", "En la jurisdicción ordinaria, de manera obligatoria: a) intervenir en los procesos en que sea parte la Nación o una entidad territorial; b) rendir concepto, que no será obligatorio, en los casos de allanamiento a la demanda, desistimiento o transacción por parte de la Nación o de una entidad territorial; c) rendir concepto en el trámite de los exhortos consulares."),
     ("Art. 46, parágrafo", "El Ministerio Público actúa como sujeto procesal especial con amplias facultades: interponer recursos, emitir conceptos, solicitar nulidades, pedir, aportar y controvertir pruebas; y puede solicitar medidas cautelares cuando se trate de una función específica suya."),
     ("Art. 140", "Los magistrados, jueces y conjueces en quienes concurra causal de recusación deben declararse impedidos en cuanto la adviertan, expresando los hechos; las decisiones sobre impedimentos no admiten recurso."),
     ("Art. 141 (causales)", "Entre otras: interés directo o indirecto en el proceso (1); parentesco con una parte, su representante o apoderado (3); pleito pendiente (6); enemistad grave o amistad íntima con una parte (9); haber dado consejo o concepto fuera de actuación judicial sobre las cuestiones materia del proceso, o haber intervenido en él como apoderado, agente del Ministerio Público, perito o testigo (12)."),
     ("Art. 142", "La recusación puede proponerse en cualquier momento del proceso, pero no puede recusar quien, conociendo la causal, actuó en el proceso después de que el funcionario asumió el conocimiento; si se invoca una causal no prevista, se rechaza de plano.")], v=True),
 LB("L1437P2", "Ley 1437 de 2011 (CPACA), parte segunda, reformada por la Ley 2080 de 2021", "Impedimentos y recusaciones del agente del Ministerio Público", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr003.htm",
    [("Art. 130", "Los magistrados y jueces deben declararse impedidos o pueden ser recusados en los casos del Código de Procedimiento Civil (hoy CGP, art. 141) y en otros eventos propios de esta jurisdicción, como haber participado en la expedición del acto o en la celebración del contrato controvertido."),
     ("Art. 133", "Las causales de recusación e impedimento previstas para los magistrados y jueces de la jurisdicción también se aplican a los agentes del Ministerio Público cuando actúan ante ella."),
     ("Art. 134", "El agente en quien concurra un motivo de impedimento debe declararse impedido mediante escrito dirigido al juez, sala, sección o subsección que conoce del asunto, que decide si lo acepta; aceptado, lo reemplaza quien le siga en orden numérico según su especialidad, y si es agente único se pide a la Procuraduría la designación del reemplazo. La recusación se propone ante el mismo despacho, que resuelve de plano, previa manifestación del recusado sobre la causal y los hechos.")], v=True),
 LB("L906", "Ley 906 de 2004 (Código de Procedimiento Penal)", "Ministerio Público en el proceso penal", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_0906_2004_pr002.htm",
    [("Art. 56, nums. 4 y 6", "Es causal de impedimento que el funcionario haya sido apoderado o defensor de una de las partes, o haya dado consejo o manifestado su opinión sobre el asunto materia del proceso (num. 4), o que haya dictado la providencia que se revisa o participado dentro del proceso (num. 6)."),
     ("Arts. 60 y 61", "Si el funcionario no declara la causal, cualquiera de las partes puede recusarlo. No procede la recusación por el cambio de defensor, salvo que la formule la parte contraria o el Ministerio Público."),
     ("Art. 63", "Las causales de impedimento se aplican a fiscales, agentes del Ministerio Público, miembros de policía judicial y empleados judiciales, que deben ponerlas en conocimiento de su superior inmediato en cuanto las adviertan, sin perjuicio de que los interesados los recusen. El superior decide de plano y, si la halla fundada, los reemplaza; en la Procuraduría el superior es quien indique su jefe. La actuación no se suspende."),
     ("Art. 109 (completo)", "El Ministerio Público interviene cuando sea necesario, en defensa del orden jurídico, del patrimonio público o de los derechos y garantías fundamentales. El Procurador General, directamente o por medio de sus delegados, constituye agencias especiales en los procesos de significativa importancia. Parágrafo: fiscales, jueces y policía judicial deben informar oportunamente al Ministerio Público de las diligencias de su competencia."),
     ("Art. 110", "La constitución de agente especial se hace de oficio o a petición de cualquiera de los intervinientes en el proceso penal o del Gobierno Nacional."),
     ("Art. 111 (detalle)", "Como garante de los derechos humanos y fundamentales: vigilar las actuaciones de policía judicial que puedan afectar garantías, participar en diligencias que impliquen afectación de derechos fundamentales, vigilar que la privación de la libertad se ajuste a la Constitución, los tratados y la ley, procurar el debido proceso y participar en las audiencias cuando lo considere necesario. Como representante de la sociedad: solicitar condena o absolución, intervenir en la audiencia de control de la preclusión, procurar la indemnización de perjuicios, velar por los derechos de víctimas, testigos y jurados, participar en las diligencias de disponibilidad de la acción penal y denunciar fraudes y colusiones procesales."),
     ("Art. 112", "El Ministerio Público puede solicitar pruebas anticipadas en los asuntos en que ejerza o haya ejercido funciones de policía judicial, con los requisitos del art. 284, y pruebas en el evento del último inciso del art. 357."),
     ("Arts. 176 y 177", "La apelación procede contra los autos dictados en audiencia y contra la sentencia condenatoria o absolutoria. Se concede en efecto suspensivo contra las sentencias, los autos que deciden preclusión o nulidad y los que niegan o excluyen pruebas; en efecto devolutivo contra los autos sobre medidas de aseguramiento, legalización de captura y otros."),
     ("Arts. 331 y 332", "El fiscal pide la preclusión cuando no existe mérito para acusar. Causales: imposibilidad de iniciar o continuar la acción (1), causal excluyente de responsabilidad (2), inexistencia del hecho (3), atipicidad (4), ausencia de intervención del imputado (5), imposibilidad de desvirtuar la presunción de inocencia (6) y vencimiento del término del art. 294 (7). Parágrafo: durante el juzgamiento, si sobrevienen las causales 1 y 3, pueden pedirla el fiscal, el Ministerio Público o la defensa."),
     ("Arts. 333 y 334", "En la audiencia de preclusión intervienen, después del fiscal, la víctima, el Ministerio Público y la defensa; en ningún caso hay solicitud ni práctica de pruebas. En firme la sentencia que la decreta, cesa la persecución penal con efectos de cosa juzgada."),
     ("Art. 339", "En la audiencia de acusación el Ministerio Público puede hacer observaciones al escrito de acusación si no reúne los requisitos del art. 337, para que el fiscal lo aclare, adicione o corrija de inmediato."),
     ("Art. 349", "Si el autor obtuvo incremento patrimonial con el delito, no puede celebrar preacuerdo hasta que reintegre por lo menos el cincuenta por ciento de su valor y se asegure el recaudo del remanente."),
     ("Art. 357, último inciso", "Excepcionalmente, agotadas las solicitudes probatorias de las partes, si el Ministerio Público conoce una prueba no pedida que pudiere tener esencial influencia en los resultados del juicio, puede solicitar su práctica.")], v=True),
 LB("CP", "Constitución Política de 1991", "Agentes del Ministerio Público", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/constitucion_politica_1991_pr009.htm",
    [("Art. 277, num. 7", "El Procurador General, por sí o por medio de sus delegados y agentes, interviene en los procesos y ante las autoridades judiciales o administrativas cuando sea necesario en defensa del orden jurídico, del patrimonio público o de los derechos y garantías fundamentales."),
     ("Art. 280", "Los agentes del Ministerio Público tienen las mismas calidades, categoría, remuneración, derechos y prestaciones de los magistrados y jueces de mayor jerarquía ante quienes ejercen el cargo.")], v=True),
]

LECC = [
 L('M30l1', 'Quién es el agente del Ministerio Público y para qué interviene', '''
El Ministerio Público lo ejercen el Procurador General, el Defensor del Pueblo, los procuradores delegados y **agentes** y los personeros (CP, art. 118). El Procurador es su **supremo director** (art. 275) y cumple sus funciones **por sí o por medio de sus delegados y agentes** (art. 277). El procurador judicial I es uno de esos agentes.

**La fórmula que todo lo explica (CP, art. 277, num. 7):** intervenir en los procesos y ante las autoridades judiciales o administrativas, **cuando sea necesario**, en defensa de:

| Fin | Pregunta que se hace el agente |
|---|---|
| **Orden jurídico** | ¿Se está aplicando bien la Constitución y la ley? |
| **Patrimonio público** | ¿Se compromete dinero o bienes del Estado sin respaldo? |
| **Derechos y garantías fundamentales** | ¿Hay un sujeto cuyos derechos quedan desprotegidos? |

**Calidades.** Los agentes tienen las mismas calidades, categoría, remuneración, derechos y prestaciones de los magistrados y jueces de mayor jerarquía ante quienes actúan (CP, art. 280). Por eso el procurador judicial no es un subalterno del juez: es un par funcional que actúa ante él.

**El Decreto Ley 262 de 2000** desarrolla la figura: los procuradores judiciales son agentes del Ministerio Público que intervienen ante las autoridades judiciales y participan en la conciliación (art. 41); ejercen además funciones preventivas, de control de gestión, disciplinarias delegadas y de derechos humanos (arts. 37 a 40). Los arts. 42 a 48 los reparten por especialidad: penal, penal militar, contencioso administrativo, civil, agrario, familia y laboral.

**Sujeto procesal especial, no parte.** El CGP lo llama **sujeto procesal especial** con amplias facultades (art. 46, par.), y el CPACA le permite actuar como **demandante o como sujeto procesal especial** en todos los procesos e incidentes (art. 303). No es apoderado de nadie: ni de la entidad, ni del ciudadano que lo buscó, ni de la víctima. Su «cliente» es el orden jurídico. De ahí dos consecuencias prácticas:
- puede pedir lo contrario de lo que pretende quien le pidió intervenir;
- su concepto se funda en la prueba y la norma, no en la conveniencia de una parte.

**Independencia y relevancia (función 12).** El agente decide cuándo es «necesario» intervenir, salvo donde la ley lo vuelve obligatorio. Con carga alta, prioriza los asuntos donde están en juego los tres fines y los sujetos de especial protección; en lo penal, el Procurador General puede constituir **agencias especiales** en procesos de significativa importancia (Ley 906, arts. 109 y 110).

> Para recordarlo: **el agente no tiene cliente; tiene tres fines: orden jurídico, patrimonio público y derechos fundamentales.**
''', rec='CP 277-7: intervenir cuando sea necesario por orden jurídico, patrimonio público o derechos. CP 280: mismas calidades que el juez ante quien actúa. Sujeto procesal especial, no parte ni apoderado.', trampa='Responder como apoderado de la parte débil o de la entidad: el agente defiende el orden jurídico y puede pedir contra quien lo buscó.', fuentes=['CP', 'CPDER', 'D262J', 'L1564', 'L1437P2']),
 L('M30l2', 'Civil, agrario, familia y laboral: cuándo es obligatorio y qué puede hacer', '''
**Regla general (facultativa):** en lo civil, agrario, familia y laboral el procurador judicial interviene **cuando sea necesario** para defender el orden jurídico, el patrimonio público y los derechos (D. L. 262, arts. 45 a 48; CGP, art. 46, num. 1).

**Excepción (obligatoria), CGP art. 46, num. 4.** En la jurisdicción ordinaria le corresponde de manera obligatoria:

| Literal | Función obligatoria | Ojo |
|---|---|---|
| a) | Intervenir en los procesos en que sea parte **la Nación o una entidad territorial** | No depende de que «sea necesario» |
| b) | Rendir concepto en **allanamiento, desistimiento o transacción** de la Nación o de una entidad territorial | El concepto **no es obligatorio para el juez**: no lo vincula |
| c) | Rendir concepto en los **exhortos consulares** | Trámite de cooperación |

**Focos por especialidad (D. L. 262):**
- **Familia (art. 47):** procesos que puedan afectar la institución familiar o los derechos de menores e incapaces.
- **Laboral (art. 48):** derechos de trabajadores, pensionados o minorías étnicas, y procesos en que sean parte **incapaces sin representante**.
- **Agrario (art. 46) y civil (art. 45):** orden jurídico, patrimonio público y derechos individuales, colectivos o del ambiente.

**Qué puede hacer (CGP, art. 46, par.):** interponer **recursos**, emitir **conceptos**, solicitar **nulidades**, pedir, aportar y controvertir **pruebas**; y pedir **medidas cautelares** solo cuando actúa en una **función específica suya** (por ejemplo, la acción para recuperar bienes de la Nación, num. 2).

**Impedimentos en lo civil (CGP, art. 45).** El agente debe declararse impedido, expresando los hechos, cuando él, su cónyuge o compañero permanente o sus parientes hasta el **cuarto grado de consanguinidad o civil o segundo de afinidad** tengan interés en el proceso. **Resuelve el superior del agente**, no el juez, y si lo encuentra fundado designa el reemplazo. Esta regla es distinta de la del CPACA (ver lección 3): es la trampa favorita.

> Para recordarlo: **Nación o entidad territorial parte = intervención obligatoria; allanamiento o transacción = concepto que el juez no está obligado a seguir; impedimento civil = lo decide el superior del agente.**
''', rec='Ordinaria: facultativa salvo CGP 46-4 (Nación o entidad territorial parte; concepto en allanamiento, desistimiento, transacción; exhortos consulares). Medidas cautelares solo en función específica. Impedimento civil: superior del agente.', trampa='Creer que el concepto «no obligatorio» del literal b) significa que el agente puede omitirlo, o mandar el impedimento civil al juez.', fuentes=['L1564', 'D262J']),
 L('M30l3', 'Contencioso administrativo: notificación, concepto, recursos e impedimentos', '''
**Fundamento:** el Procurador interviene ante la jurisdicción por medio de los procuradores delegados ante el Consejo de Estado y los **procuradores judiciales para asuntos administrativos** ante tribunales y juzgados (CPACA, art. 300). Puede actuar como **demandante o sujeto procesal especial** en **todos** los procesos e incidentes (art. 303).

**Ruta del agente en el proceso ordinario:**

| Momento | Qué tiene el agente | Norma |
|---|---|---|
| Admisión | Notificación personal del auto admisorio por el buzón, con copia de la demanda | arts. 171, 198, 199 |
| Traslado | 30 días, como los demás sujetos | art. 172 |
| Audiencia inicial | Puede asistir | art. 180 |
| Alegatos | Puede presentar **concepto** en la misma oportunidad para alegar | arts. 181, 182 |
| Apelación de sentencia | Se interpone y sustenta dentro de los **10 días** siguientes a la notificación; puede emitir concepto en segunda instancia desde que se admite el recurso hasta antes de que el expediente pase al despacho para sentencia | art. 247 |
| Conciliación judicial | El auto que **aprueba** la conciliación **solo lo puede apelar el Ministerio Público** | art. 243 |

**Atribuciones especiales (art. 303):** pedir la **vinculación** de servidores o exservidores cuya conducta dolosa o gravemente culposa originó la demanda de reparación; pedir la **nulidad de actos** y la **nulidad absoluta de contratos estatales**; recurrir los autos que aprueben o imprueben conciliaciones; interponer **recursos extraordinarios**; pedir la **extensión de la jurisprudencia** y la **revisión eventual**. En los ejecutivos se le notifica personalmente el mandamiento de pago, la sentencia y el primer auto de segunda instancia.

**Parágrafo del art. 44 del D. L. 262 (Ley 1367 de 2009):** velar por la responsabilidad patrimonial de servidores y particulares, promover conciliaciones, propender por la reconsideración de los comités de conciliación y compulsar copias. La repetición (art. 142) supone que el Estado **ya pagó**.

**Impedimentos y recusaciones (arts. 133 y 134):** al agente se le aplican las **mismas causales** de los jueces (art. 130 y CGP, art. 141, por ejemplo haber dado concepto fuera de actuación judicial sobre la materia). El trámite es distinto del civil:
1. El agente se declara impedido mediante **escrito dirigido al juez, sala, sección o subsección** que conoce del asunto, que decide.
2. Si se acepta, lo reemplaza **quien le sigue en orden numérico** en su especialidad; si es **agente único**, se pide a la Procuraduría que designe reemplazo.
3. La **recusación** se propone ante el mismo despacho, que resuelve **de plano**, previa manifestación del recusado.

> Para recordarlo: **en lo administrativo el impedimento del agente lo decide el juez; en lo civil, su superior; en lo penal, también su superior y sin suspender la actuación.**
''', rec='CPACA 303: demandante o sujeto procesal especial. Concepto en alegatos y en segunda instancia (247). Solo el MP apela el auto que aprueba la conciliación (243). Impedimento: escrito al juez, reemplazo por orden numérico (134).', trampa='Trasladar al CPACA la regla civil del superior, o pedir repetición antes de que la entidad pague.', fuentes=['L1437P2', 'CPAJ', 'D262J']),
 L('M30l4', 'Lo penal: garante de derechos y representante de la sociedad', '''
**Regla (Ley 906, art. 109):** el Ministerio Público interviene en el proceso penal **cuando sea necesario**, en defensa del orden jurídico, del patrimonio público o de los derechos y garantías fundamentales. Fiscales, jueces y policía judicial deben **informarle oportunamente** de las diligencias (parágrafo). El Procurador General, directamente o por sus delegados, constituye **agencias especiales** en procesos de significativa importancia; la agencia se constituye de oficio o a petición de cualquier interviniente o del **Gobierno Nacional** (art. 110).

**Dos sombreros (art. 111):**

| Garante de derechos (num. 1) | Representante de la sociedad (num. 2) |
|---|---|
| Vigilar a la policía judicial cuando pueda afectar garantías | Solicitar **condena o absolución** |
| Participar en diligencias que afecten derechos fundamentales | Intervenir en el control de la **preclusión** |
| Vigilar que la privación de la libertad se ajuste a la ley | Procurar la **indemnización** de perjuicios |
| Procurar el debido proceso y la defensa | Velar por víctimas, testigos y jurados |
| Participar en las audiencias que estime necesarias | Participar en la disponibilidad de la acción (oportunidad); denunciar fraudes y colusiones |

**Herramientas concretas que el examen pregunta:**
- **Acusación (art. 339):** observaciones al escrito si no cumple el art. 337, para que el fiscal lo aclare, adicione o corrija de inmediato.
- **Pruebas (arts. 112 y 357):** pruebas anticipadas donde ejerció policía judicial; y, **excepcionalmente**, agotadas las solicitudes de las partes, la práctica de una prueba no pedida que pueda tener **esencial influencia** en el juicio.
- **Preclusión en el juicio (art. 332, par.):** el Ministerio Público puede pedirla **solo por las causales 1 (imposibilidad de continuar la acción) y 3 (inexistencia del hecho)**. Si lo que aparece es atipicidad o duda, la herramienta es **pedir absolución** en los alegatos.
- **Preacuerdos (art. 349):** si hubo incremento patrimonial, no hay preacuerdo sin reintegro de **al menos el 50 %** y aseguramiento del remanente.
- **Recursos (arts. 176 y 177):** apelación de autos en audiencia y de sentencias.

**Impedimentos (arts. 56 y 63):** las causales del juez se aplican al agente (por ejemplo haber sido defensor o haber dado consejo sobre el asunto). El agente lo pone en conocimiento de **su superior inmediato**, que decide **de plano**; **la actuación no se suspende**.

> Para recordarlo: **en el juicio el agente solo pide preclusión por «muerte de la acción» o «no hubo hecho»; para lo demás, pide absolución.**
''', rec='Ley 906: 109 cuando sea necesario; 110 agencia especial (también a petición del Gobierno); 111 garante y representante de la sociedad; 332 par. preclusión en juicio solo causales 1 y 3; 349 reintegro del 50 %; 63 impedimento ante el superior.', trampa='Pedir preclusión en el juicio por atipicidad, o creer que el impedimento del agente suspende la audiencia.', fuentes=['L906', 'D262J']),
]

MAPA = T('El procurador judicial como agente del Ministerio Público',
  T('!Fundamento', 'CP 118, 275, 277-7 y 280', 'D. L. 262, arts. 37 a 48', 'Sujeto procesal especial, no apoderado'),
  T('!Ordinaria (CGP 46)', 'Facultativa: cuando sea necesario', 'Obligatoria: Nación o entidad territorial parte', 'Concepto no vinculante en allanamiento o transacción', 'Impedimento: decide el superior'),
  T('!Contencioso (CPACA 303)', 'Concepto en alegatos y segunda instancia', 'Solo el MP apela el auto que aprueba conciliación', 'Vinculación, nulidad de actos y contratos', 'Impedimento: decide el juez (134)'),
  T('!Penal (Ley 906)', 'Garante y representante de la sociedad (111)', 'Preclusión en juicio: causales 1 y 3', 'Prueba excepcional (357)', 'Preacuerdo: reintegro del 50 % (349)'),
  T('!Decidir', '¿Intervengo?', '¿Qué pido?', '¿Qué recurso?', '¿Estoy impedido?'))

QS = [
 MQ('M30q01', 'En el Juzgado Primero Civil del Circuito de Montería cursa un proceso verbal de responsabilidad civil contractual que una cooperativa de transporte promovió contra el Departamento de Córdoba por el incumplimiento de un contrato de arrendamiento de un parqueadero. El juzgado notificó a la Procuraduría Judicial I en lo civil. El sustanciador sugiere archivar la notificación porque el asunto es «patrimonial entre particulares y el departamento», ambas partes tienen abogado y en la oficina hay doce audiencias programadas esa semana.',
   'De acuerdo con el artículo 46 del Código General del Proceso y el artículo 45 del Decreto Ley 262 de 2000, la decisión correcta del procurador judicial sobre su intervención es',
   ('intervenir en el proceso, porque si es parte una entidad territorial la intervención en lo ordinario es una función obligatoria', 'Correcto. CGP, art. 46, num. 4, lit. a): obligatoria si es parte la Nación o una entidad territorial.'),
   [('abstenerse, porque en lo civil el agente solo interviene cuando lo estima necesario y aquí ambas partes cuentan con apoderado judicial', 'Aplica la regla general (art. 45 D. L. 262) donde rige la función obligatoria del CGP.'),
    ('intervenir solo si el departamento lo pide por escrito, porque el agente actúa en apoyo de la defensa jurídica de la entidad territorial', 'Silla equivocada: el agente no es apoyo ni apoderado de la entidad.'),
    ('esperar a la segunda instancia, porque la intervención obligatoria del Ministerio Público comienza cuando se apela la sentencia', 'Regla inventada: la intervención obligatoria cubre todo el proceso.')],
   'CGP, art. 46, num. 4, lit. a); D. L. 262 de 2000, art. 45', lib='L1564', d=3, b=4, f='quien', r='Nación o entidad territorial parte en lo ordinario: intervención obligatoria.'),

 MQ('M30q02', 'En un proceso civil ante el Juzgado Civil del Circuito de Garzón, el Municipio de Garzón presenta con la sociedad demandante un contrato de transacción: pagará el 100 % de lo pedido por unas obras adicionales, aunque en el expediente solo obra un acta sin firma del interventor y el dictamen pericial aportado tasa las obras en la mitad. El juez corre traslado al procurador judicial. El abogado del municipio le dice que «el concepto no es obligatorio» y que puede omitirlo.',
   'Conforme al artículo 46 del Código General del Proceso, la actuación más ajustada del procurador judicial es',
   ('rendir concepto sobre la falta de prueba y la lesión al patrimonio, y recurrir si se aprueba, porque el concepto solo no ata al juez', 'Correcto. Num. 4, lit. b): rendir concepto es función obligatoria del agente; lo «no obligatorio» es para el juez. El parágrafo le permite recurrir.'),
   [('abstenerse de conceptuar, porque el literal b) dice que el concepto no es obligatorio y el agente no puede retrasar un acuerdo entre las partes', 'Lee al revés el literal: lo que no obliga es el concepto al juez, no la función al agente.'),
    ('declarar ineficaz la transacción por lesiva, porque el agente tiene la facultad de anular los acuerdos que afecten el patrimonio público', 'Silla de juez: el agente pide, no declara ineficacias.'),
    ('exigir al juez que suspenda el proceso hasta que la Procuraduría apruebe la transacción, porque el acuerdo de una entidad necesita su visto bueno', 'Atribuye al agente un poder de veto que la ley no le da.')],
   'CGP, art. 46, num. 4, lit. b) y parágrafo', lib='L1564', d=3, b=5, f='contrastado', r='Concepto en transacción: el agente debe darlo; el juez no está obligado a seguirlo.'),

 MQ('M30q03', 'Ante el Juzgado Promiscuo de Familia de Riohacha, un padre pide reducir de un salario mínimo a un cuarto la cuota alimentaria de su hijo de 9 años, que tiene parálisis cerebral y asiste a terapias tres veces por semana. Alega que perdió su empleo, pero no aporta prueba de ello y en el expediente aparece que matriculó un vehículo a su nombre el mes anterior. La madre actúa con apoderado de consultorio jurídico. El procurador judicial de familia recibe la comunicación.',
   'Con base en el artículo 47 del Decreto Ley 262 de 2000 y el parágrafo del artículo 46 del Código General del Proceso, la intervención más ajustada del agente del Ministerio Público es',
   ('intervenir pidiendo pruebas sobre la capacidad del padre y las necesidades del niño, porque hay derechos de un menor en juego', 'Correcto. Art. 47 D. L. 262: foco en derechos de menores; el parágrafo del art. 46 lo faculta para pedir y controvertir pruebas.'),
   [('asumir la representación judicial de la madre y contestar la demanda, porque el agente debe defender a la parte más débil del proceso', 'Silla equivocada: el agente no es apoderado de ninguna parte.'),
    ('no intervenir, porque en la jurisdicción ordinaria solo es obligatorio hacerlo cuando es parte la Nación o una entidad territorial', 'Que no sea obligatorio no significa que no sea necesario: el art. 47 marca este caso.'),
    ('fijar de inmediato una cuota provisional, porque el agente de familia tiene competencia para adoptar medidas urgentes de protección', 'Silla de juez o de autoridad administrativa: el agente solicita, no fija cuotas.')],
   'D. L. 262 de 2000, art. 47; CGP, art. 46, num. 1 y parágrafo', lib='D262J', d=3, b=5, f='mejor', r='Familia: interviene cuando hay derechos de menores en juego, y pide pruebas.'),

 MQ('M30q04', 'En el Juzgado Laboral del Circuito de Quibdó, un niño de 12 años reclama la pensión de sobrevivientes causada por su padre, trabajador de una empresa maderera. La madre murió hace dos meses y el niño vive con una vecina que no ha sido designada como guardadora; la demanda la presentó un abogado contratado por esa vecina, con un poder que ella firmó. La empresa propuso la excepción de falta de capacidad para comparecer. El procurador judicial laboral recibe la notificación.',
   'De acuerdo con el artículo 48 del Decreto Ley 262 de 2000, la actuación más ajustada del procurador judicial es',
   ('intervenir para que se regularice la representación del niño, porque la ley prevé su actuación si es parte un incapaz sin representante', 'Correcto. Art. 48 D. L. 262: interviene en procesos laborales en que sean parte incapaces sin representante.'),
   [('abstenerse, porque la intervención laboral del agente procede solo cuando el demandante es un trabajador activo y no un beneficiario de pensión', 'Restringe la norma: también cubre pensionados e incapaces sin representante.'),
    ('ratificar el poder otorgado por la vecina, porque el agente del Ministerio Público puede convalidar la representación de los menores de edad', 'Atribuye al agente una facultad de representación que no tiene.'),
    ('apoyar la excepción de la empresa y pedir que se rechace la demanda, porque el agente debe asegurar la legalidad formal sobre cualquier otro fin', 'Elige el formalismo sobre la protección del niño, que es el fin de su intervención.')],
   'D. L. 262 de 2000, art. 48; CGP, art. 46, num. 1', lib='D262J', d=3, b=5, f='mejor', r='Laboral: incapaz sin representante, el agente interviene.'),

 MQ('M30q05', 'En audiencia inicial ante el Juzgado Segundo Administrativo de Pereira, en una reparación directa por la caída de un peatón en un andén, el Municipio de Pereira y el demandante concilian el pago del 100 % de los perjuicios, 180 millones de pesos. El acta del comité dice que se concilia «para evitar costas», no hay prueba de que el andén estuviera a cargo del municipio y el dictamen de pérdida de capacidad está sin firma. El juez aprueba la conciliación en la misma audiencia y pregunta si hay recursos.',
   'De acuerdo con el artículo 243 del CPACA, modificado por la Ley 2080 de 2021, la actuación más ajustada del procurador judicial es',
   ('apelar en la audiencia el auto aprobatorio por falta de respaldo probatorio, porque ese auto solo lo puede apelar el Ministerio Público', 'Correcto. Art. 243: el auto que aprueba la conciliación solo lo apela el MP; dictado en audiencia, se interpone y sustenta allí (art. 244).'),
   [('presentar una tutela contra el auto aprobatorio, porque las partes conciliaron y ninguna de ellas tiene interés en impugnar la decisión', 'Hay recurso propio y eficaz: la tutela es subsidiaria.'),
    ('pedir al comité de conciliación que revoque su decisión, porque el acuerdo aprobado puede deshacerse por voluntad de la entidad', 'El acuerdo aprobado no se deshace por el comité; el control es el recurso.'),
    ('guardar silencio, porque el agente no es parte del acuerdo y aprobarlo o no es una decisión que corresponde exclusivamente al juez', 'Inacción frente a una lesión al patrimonio que la ley le encarga combatir.')],
   'CPACA, arts. 243 y 244 (mod. Ley 2080 de 2021, arts. 62 y 64)', lib='L1437P2', d=3, b=5, f='mejor', r='Auto que aprueba conciliación: solo lo apela el Ministerio Público.'),

 MQ('M30q06', 'El Juzgado Administrativo de Ibagué dictó sentencia de primera instancia que anuló un acto de retiro y ordenó reintegrar a un funcionario con pago de salarios, aunque en el expediente consta que el funcionario cobró pensión de vejez en el mismo período. La secretaría envió la sentencia al buzón de la Procuraduría el martes 16 de febrero de 2027. El procurador judicial decide apelar para que se descuente lo percibido. No hay festivos ni cierres del despacho en ese período.',
   'Conforme a los artículos 205 y 247 del CPACA, modificados por la Ley 2080 de 2021, el último día para interponer y sustentar la apelación es',
   ('el jueves 4 de marzo de 2027, porque la notificación se surte dos días hábiles después del envío y los diez días corren desde el día siguiente', 'Correcto. Notificada el 18 de febrero; los 10 días hábiles corren del 19 de febrero al 4 de marzo.'),
   [('el martes 2 de marzo de 2027, porque los diez días hábiles de la apelación se cuentan desde el día siguiente al envío del mensaje', 'Omite los dos días hábiles que tarda en surtirse la notificación electrónica.'),
    ('el martes 23 de febrero de 2027, porque las apelaciones del Ministerio Público se presentan dentro de los tres días siguientes', 'Confunde con el término de los autos notificados por estado (art. 244).'),
    ('el jueves 11 de marzo de 2027, porque al término de diez días se suman cinco días adicionales para que el agente rinda concepto', 'Suma días que la ley no da: el concepto en segunda instancia es otra oportunidad.')],
   'CPACA, arts. 205 y 247 (mod. Ley 2080 de 2021, arts. 52 y 67)', lib='CPAJ', d=3, b=3, f='calculo', r='Sentencia por buzón: dos días hábiles para notificarse, luego diez para apelar.'),

 MQ('M30q07', 'Ante el Tribunal Administrativo de Bolívar, en Cartagena, la familia de una paciente que murió en un hospital departamental demanda en reparación directa. La historia clínica muestra que el médico de turno, servidor de planta, ignoró dos alertas de laboratorio y se ausentó del servicio cuatro horas sin reemplazo. El hospital contestó la demanda sin llamarlo en garantía. El procurador judicial administrativo revisa el expediente tras el traslado.',
   'Conforme al artículo 303 del CPACA, la actuación más ajustada del agente del Ministerio Público frente a la conducta del médico es',
   ('pedir la vinculación del médico al proceso, porque la ley lo permite si su conducta gravemente culposa originó la demanda de reparación', 'Correcto. Art. 303: atribución especial de pedir la vinculación del servidor o exservidor.'),
   [('formular en nombre del hospital el llamamiento en garantía con fines de repetición, porque la entidad omitió hacerlo en la contestación', 'Silla equivocada: el agente no actúa como apoderado de la entidad.'),
    ('presentar de inmediato la demanda de repetición contra el médico, porque las pruebas de su culpa grave ya constan en la historia clínica', 'La repetición supone que el Estado ya pagó (art. 142); aquí no hay condena ni pago.'),
    ('limitarse a compulsar copias disciplinarias, porque el agente no puede modificar quiénes integran el contradictorio en reparación directa', 'Razón falsa: el art. 303 le permite pedir esa vinculación; las copias no bastan.')],
   'CPACA, arts. 142 y 303', lib='L1437P2', d=3, b=5, f='mejor', r='Culpa grave del servidor en reparación directa: el agente pide vincularlo.'),

 MQ('M30q08', 'En el Tribunal Administrativo de Córdoba cursa una controversia contractual en la que un consorcio reclama al Municipio de Montelíbano el pago de mayores cantidades de obra. Al revisar las pruebas, el procurador judicial advierte que el contrato se adjudicó directamente a un consorcio integrado por la cónyuge del alcalde, sin proceso de selección, y que ninguna de las partes ha cuestionado su validez. El municipio solo discute el valor de las obras.',
   'Según el artículo 303 del CPACA, que enumera las atribuciones especiales del agente en la jurisdicción contencioso administrativa, la actuación más ajustada del procurador judicial es',
   ('pedir en el proceso la nulidad absoluta del contrato, porque es una atribución especial del Ministerio Público aunque nadie la alegue', 'Correcto. Art. 303: puede solicitar la nulidad absoluta de los contratos estatales.'),
   [('limitar su concepto al valor de las obras, porque el juez solo puede pronunciarse sobre lo que las partes plantearon en la demanda y la contestación', 'Renuncia a una atribución expresa del agente frente a un vicio grave.'),
    ('declarar en su concepto que el contrato es inexistente, porque el agente puede calificar la validez de los contratos que vigila', 'Silla de juez: el agente pide la nulidad; no la declara.'),
    ('sugerir al consorcio que transe con el municipio, porque la conciliación es la vía preferente para cerrar las controversias contractuales', 'Propone sanear por acuerdo un contrato con un vicio que lesiona el orden jurídico.')],
   'CPACA, arts. 141 y 303', lib='L1437P2', d=3, b=5, f='mejor', r='Contrato viciado que nadie discute: el agente pide la nulidad absoluta.'),

 MQ('M30q09', 'Un ciudadano de Tunja llama a la Procuraduría Judicial I administrativa. Perdió en primera instancia una nulidad y restablecimiento contra la Gobernación de Boyacá y su abogado dejó vencer el término de apelación. Pide al procurador que «sea su abogado» y apele, pues «la Procuraduría está para defender al ciudadano frente al Estado». El procurador había rendido concepto en el proceso, que coincidía con lo que decidió el juez.',
   'De acuerdo con el artículo 303 del CPACA y el artículo 277 de la Constitución, la respuesta más ajustada del procurador judicial es',
   ('explicar que no es apoderado de nadie y que solo recurre si el fallo afecta el orden jurídico o los derechos, lo que aquí no advierte', 'Correcto. Sujeto procesal especial: su criterio es el orden jurídico, y su concepto coincidió con el fallo.'),
   [('apelar la sentencia en nombre del ciudadano, porque el Ministerio Público debe suplir la falta de diligencia del apoderado de la parte débil', 'Silla equivocada: no reemplaza al abogado de una parte.'),
    ('negarse, porque el agente del Ministerio Público no puede apelar sentencias en los procesos contencioso administrativos de primera instancia', 'Falso: puede interponer recursos como sujeto procesal especial.'),
    ('pedir al juez que reabra el término de apelación, porque la negligencia del abogado justifica devolver los términos a la parte afectada', 'Los términos son perentorios; no se reabren por esa causa.')],
   'CP, art. 277, num. 7; CPACA, arts. 247 y 303', lib='L1437P2', d=2, b=4, f='mejor', r='El agente no es abogado del ciudadano: recurre por el orden jurídico, no por la parte.'),

 MQ('M30q10', 'A la procuradora judicial I administrativa de Valledupar le reparten una nulidad y restablecimiento contra un decreto de supresión de cargos del Municipio de Agustín Codazzi. Hace un año, antes de posesionarse, como contratista del municipio, emitió un concepto escrito recomendando expedir ese decreto. En la sede hay tres procuradores judiciales administrativos. El demandante no la ha recusado.',
   'De acuerdo con los artículos 133 y 134 del CPACA y el artículo 141 del Código General del Proceso, la procuradora debe',
   ('declararse impedida mediante escrito dirigido al juez del proceso, que decide y, si acepta, la reemplaza el siguiente en orden numérico', 'Correcto. Causal de haber dado concepto fuera de actuación judicial (CGP 141-12, por remisión del art. 130); trámite del art. 134.'),
   [('declararse impedida ante su superior en la Procuraduría, para que este decida de plano y designe a quien deba reemplazarla en el proceso', 'Es el trámite civil (CGP, art. 45), no el del CPACA.'),
    ('seguir actuando, porque el concepto lo dio como contratista y no como servidora, y las causales solo cubren lo hecho en ejercicio del cargo', 'La causal cubre el concepto dado fuera de actuación judicial, sin importar la calidad.'),
    ('esperar a que el demandante la recuse, porque el impedimento del agente solo se tramita cuando una parte lo pide expresamente', 'El impedimento se declara de oficio en cuanto se advierte.')],
   'CPACA, arts. 130, 133 y 134; CGP, art. 141, num. 12', lib='L1437P2', d=3, b=4, f='quien', r='Impedimento del agente en lo administrativo: escrito al juez, que decide.'),

 MQ('M30q11', 'Al procurador judicial I en lo civil de Ibagué le notifican un proceso divisorio sobre una finca en Rovira, ordenado por el juzgado civil del circuito. Uno de los comuneros demandantes es su primo hermano, hijo de una tía materna, que reclama la venta de la finca para recibir su cuota. El procurador no ha tenido contacto con el expediente y el juez le pregunta si actuará.',
   'Conforme al artículo 45 del Código General del Proceso, que regula los impedimentos de los agentes del Ministerio Público en la jurisdicción ordinaria, el procurador debe',
   ('declararse impedido expresando los hechos, porque su primo tiene interés, y el impedimento lo resuelve su superior y no el juez', 'Correcto. Primo hermano: cuarto grado de consanguinidad. CGP 45: decide el superior del agente.'),
   [('declararse impedido mediante escrito dirigido al juez civil, para que este acepte el impedimento y lo reemplace por el siguiente en orden numérico', 'Ese es el trámite del CPACA (art. 134), no el del CGP.'),
    ('seguir actuando, porque los primos hermanos están fuera de los grados de parentesco que la ley señala para el impedimento del agente', 'El primo hermano está en cuarto grado, dentro del límite legal.'),
    ('seguir actuando sin declararlo, porque en lo civil los agentes del Ministerio Público no tienen régimen de impedimentos ni de recusaciones', 'Falso: el art. 45 del CGP lo regula expresamente.')],
   'CGP, art. 45', lib='L1564', d=3, b=4, f='contrastado', r='Impedimento del agente en lo civil: lo decide su superior.'),

 MQ('M30q12', 'Al procurador judicial penal de Cúcuta le asignan la vigilancia de un proceso por concierto para delinquir en el Juzgado Penal del Circuito Especializado. Revisando el escrito de acusación advierte que uno de los acusados es un comerciante al que, cuando era abogado litigante, asesoró sobre la misma investigación y le recomendó no aceptar cargos. La audiencia de acusación es en dos días.',
   'De acuerdo con los artículos 56 y 63 de la Ley 906 de 2004, que extienden las causales de impedimento a los agentes del Ministerio Público, el procurador debe',
   ('informar el impedimento a su superior inmediato, que decide de plano y lo reemplaza si es fundado, sin suspender la actuación', 'Correcto. Art. 56-4 (dio consejo sobre el asunto) y art. 63: decide el superior; no se suspende.'),
   [('declararse impedido ante el juez especializado, que suspenderá la audiencia de acusación mientras resuelve si el agente debe apartarse', 'El art. 63 asigna la decisión al superior y prohíbe suspender.'),
    ('continuar en el proceso, porque las causales de impedimento de la Ley 906 se aplican solo a los jueces y no a los demás intervinientes', 'Falso: el art. 63 las extiende a fiscales y agentes del Ministerio Público.'),
    ('continuar hasta que la defensa lo recuse, porque solo la parte afectada puede invocar la causal de haber aconsejado al procesado', 'La causal se declara en cuanto se advierte, sin esperar recusación.')],
   'Ley 906 de 2004, arts. 56, num. 4, y 63', lib='L906', d=3, b=4, f='quien', r='Impedimento del agente penal: superior inmediato, de plano y sin suspender.'),

 MQ('M30q13', 'En el juicio oral por hurto agravado ante el Juzgado Penal del Circuito de Sogamoso, el perito de la Fiscalía reconoce que la motobomba «hurtada» estaba en el lote del acusado por un contrato de comodato firmado con el dueño, documento que la defensa incorporó y nadie tachó. El procurador judicial concluye que la conducta es atípica. El fiscal insiste en la condena por la versión del denunciante.',
   'Conforme a los artículos 111 y 332 de la Ley 906 de 2004, la actuación más ajustada del procurador judicial es',
   ('pedir la absolución en los alegatos, porque en el juicio el agente solo puede pedir preclusión por las causales 1 y 3 del código', 'Correcto. Art. 332, parágrafo: en el juzgamiento la preclusión por el MP es solo por causales 1 y 3; la vía es pedir absolución (art. 111).'),
   [('solicitar de inmediato la preclusión por atipicidad, porque el Ministerio Público puede pedirla en cualquier etapa por cualquiera de las causales legales', 'En el juicio la preclusión a su instancia solo procede por causales 1 y 3.'),
    ('pedir la nulidad de lo actuado desde la acusación, porque la atipicidad del hecho constituye un vicio que invalida todo el proceso', 'La atipicidad se resuelve en el fallo, no por nulidad.'),
    ('apoyar la condena, porque el agente debe acompañar la teoría del caso de la Fiscalía cuando la víctima es un particular afectado', 'Silla equivocada: el agente valora la prueba con independencia.')],
   'Ley 906 de 2004, arts. 111, num. 2, lit. a), y 332, parágrafo', lib='L906', d=3, b=5, f='mejor', r='Atipicidad en el juicio: el agente pide absolución, no preclusión.'),

 MQ('M30q14', 'En el mismo juicio por hurto agravado en Sogamoso, antes de los alegatos la defensa aporta el registro civil de defunción del acusado, que murió en un accidente de tránsito el fin de semana; la Registraduría confirma la autenticidad del documento. El fiscal pide aplazar la audiencia para «estudiar el caso» y el juez pregunta a los intervinientes qué solicitan.',
   'De acuerdo con el parágrafo del artículo 332 de la Ley 906 de 2004, la actuación más ajustada del procurador judicial es',
   ('pedir al juez la preclusión, porque la muerte impide continuar la acción y en el juicio el agente puede pedirla por esa causal', 'Correcto. Causal 1 (imposibilidad de continuar la acción), habilitada al MP en el juicio.'),
   [('pedir la absolución en alegatos, porque durante el juicio el agente del Ministerio Público nunca puede solicitar la preclusión del proceso', 'Falso: el parágrafo le permite pedirla por las causales 1 y 3.'),
    ('esperar a que el fiscal decida, porque solo la Fiscalía, como titular de la acción penal, puede pedir la preclusión en el juicio oral', 'El parágrafo habilita también al Ministerio Público y a la defensa.'),
    ('pedir la nulidad por falta de defensa material, porque el acusado ya no puede ejercer su derecho a ser oído en el juicio', 'La muerte extingue la acción; no genera una nulidad.')],
   'Ley 906 de 2004, art. 332, num. 1 y parágrafo', lib='L906', d=3, b=4, f='contrastado', r='En el juicio, muerte o inexistencia del hecho: el agente pide preclusión.'),

 MQ('M30q15', 'En la audiencia preparatoria de un proceso por contaminación ambiental contra el gerente de una planta de lubricantes de Barrancabermeja, la Fiscalía pidió los testimonios de dos vecinos y la defensa, un peritaje propio. Ninguno pidió el informe de laboratorio de la autoridad ambiental, que el procurador conoce porque llegó a su despacho en una queja: muestra hidrocarburos en el caño en la fecha de los hechos. El juez anuncia que va a decretar pruebas.',
   'De acuerdo con los artículos 112 y 357 de la Ley 906 de 2004, la actuación más ajustada del procurador judicial es',
   ('pedir la práctica del informe una vez agotadas las solicitudes de las partes, porque puede tener esencial influencia en el resultado del juicio', 'Correcto. Art. 357, último inciso: facultad excepcional del MP, después de las partes.'),
   [('pedirlo antes de que la Fiscalía haga sus solicitudes, porque el Ministerio Público tiene prelación para proponer pruebas en la audiencia preparatoria', 'Invierte el orden: la facultad es excepcional y posterior a las partes.'),
    ('entregar el informe a la defensa para que lo pida, porque el agente no puede solicitar pruebas en el proceso penal acusatorio', 'Falso: la ley le da esta facultad excepcional; y entregarlo a una parte es actuar como aliado.'),
    ('aportarlo directamente en el juicio oral, porque los documentos de autoridades públicas se incorporan sin decreto previo del juez', 'Las pruebas del juicio deben pedirse y decretarse en la preparatoria.')],
   'Ley 906 de 2004, arts. 112 y 357, último inciso', lib='L906', d=3, b=5, f='quesigue', r='Prueba no pedida y decisiva: el agente la solicita, después de las partes.'),

 MQ('M30q16', 'En Yopal, el fiscal y la defensa de un exsecretario de Hacienda acusado de peculado por apropiación presentan un preacuerdo: aceptación de cargos a cambio de una rebaja. Según el informe contable, el acusado se apropió de 400 millones de pesos y ha consignado 150 millones a la gobernación; para el resto ofrece «pagar cuando pueda», sin garantía. El juez de conocimiento da la palabra al procurador judicial.',
   'Conforme a los artículos 111 y 349 de la Ley 906 de 2004, la intervención más ajustada del procurador judicial es',
   ('oponerse a la aprobación, porque reintegró el 37,5 % del incremento y la ley exige al menos el 50 % y asegurar el remanente', 'Correcto. 150 de 400 = 37,5 %; faltan al menos 50 millones y la garantía del resto.'),
   [('apoyar la aprobación, porque cualquier reintegro parcial demuestra voluntad de reparar y la ley solo exige que el acusado haya iniciado el pago', 'La ley fija un mínimo del 50 % y el aseguramiento del remanente.'),
    ('oponerse, porque en los delitos contra el patrimonio público la ley exige el reintegro del 100 % antes de cualquier preacuerdo', 'Exige más de lo que dice la norma: el mínimo es el 50 %.'),
    ('abstenerse de opinar, porque los preacuerdos son un asunto exclusivo entre la Fiscalía y la defensa en el que el agente no interviene', 'El agente interviene como representante de la sociedad y guardián del patrimonio.')],
   'Ley 906 de 2004, arts. 111, num. 2, y 349', lib='L906', d=3, b=4, f='calculo', r='Preacuerdo con incremento patrimonial: reintegro de al menos el 50 % y remanente asegurado.'),

 MQ('M30q17', 'En la audiencia de acusación ante el Juzgado Penal del Circuito de Florencia, por lesiones personales, el escrito de acusación narra «hechos ocurridos en el barrio La Estrella» sin indicar fecha, hora ni la conducta concreta atribuida a cada uno de los dos acusados. La defensa guarda silencio. El juez da traslado del escrito y pregunta si hay observaciones.',
   'De acuerdo con el artículo 339 de la Ley 906 de 2004, la actuación más ajustada del procurador judicial es',
   ('formular observaciones al escrito para que el fiscal lo aclare, adicione o corrija, porque no precisa los hechos atribuidos', 'Correcto. Art. 339: el MP puede hacer observaciones si el escrito no cumple el art. 337.'),
   [('solicitar la nulidad de toda la actuación, porque un escrito de acusación incompleto vicia irremediablemente el proceso desde la imputación', 'Desproporcionado: la ley prevé la corrección inmediata en la misma audiencia.'),
    ('pedir al juez que archive el proceso, porque el fiscal no puede corregir el escrito de acusación una vez radicado ante el juez de conocimiento', 'Falso: el art. 339 permite aclarar, adicionar o corregir de inmediato.'),
    ('reservar la objeción para los alegatos del juicio, porque en la audiencia de acusación solo intervienen la Fiscalía y la defensa', 'Falso: el art. 339 da voz al MP en ese momento, que es el oportuno.')],
   'Ley 906 de 2004, arts. 337 y 339', lib='L906', d=2, b=3, f='quesigue', r='Acusación confusa: el agente hace observaciones para que el fiscal la corrija.'),

 MQ('M30q18', 'En Turbo se investiga la desaparición de seis líderes de restitución de tierras; el caso tiene cobertura nacional y la Fiscalía imputó a un exconcejal y a dos miembros de un grupo armado. El Ministerio del Interior, en nombre del Gobierno Nacional, radica en la Procuraduría Judicial I penal de Turbo una petición para que se constituya un agente especial. El procurador judicial que viene actuando recibe la petición.',
   'De acuerdo con los artículos 109 y 110 de la Ley 906 de 2004, la actuación más ajustada del procurador judicial es',
   ('pasar la petición a su coordinación para que el Procurador General decida sobre la agencia especial, y seguir actuando entre tanto', 'Correcto. La agencia especial la constituye el Procurador General o sus delegados; el agente sigue actuando.'),
   [('declararse él mismo agente especial del caso, porque el agente que conoce del proceso es quien constituye la agencia por petición del Gobierno', 'Competencia ajena: la constituye el Procurador General, directamente o por delegados.'),
    ('rechazar la petición, porque el Gobierno Nacional no está legitimado para pedir agencias especiales en los procesos penales', 'Falso: el art. 110 lo legitima expresamente.'),
    ('suspender su intervención hasta que se designe el agente especial, porque dos agentes no pueden actuar a la vez en el mismo proceso', 'Inacción que deja sin vigilancia un caso de máxima relevancia.')],
   'Ley 906 de 2004, arts. 109 y 110; CP, art. 277', lib='L906', d=3, b=5, f='quien', r='Agencia especial: la decide el Procurador General; puede pedirla el Gobierno.'),

 MQ('M30q19', 'En Santander de Quilichao, la policía judicial capturó en flagrancia a un joven por porte de estupefacientes y lo presentó a las 34 horas ante el juez de control de garantías. En la audiencia, el capturado dice que fue golpeado en la estación y muestra hematomas en el rostro; el informe policial no los menciona y nadie avisó al Ministerio Público de la captura. El juez pregunta al procurador judicial si tiene observaciones.',
   'Con base en el artículo 111 de la Ley 906 de 2004, la intervención más ajustada del procurador judicial es',
   ('pedir que se verifique la legalidad de la captura y del trato al capturado, y que se compulsen copias por las lesiones sufridas', 'Correcto. Art. 111, num. 1: vigilar a la policía judicial y que la privación de la libertad se ajuste a la ley.'),
   [('ordenar a la policía que repita la captura con presencia del Ministerio Público, porque la primera se hizo sin informarle', 'El agente no imparte órdenes de captura ni puede sanear así una aprehensión.'),
    ('abstenerse, porque las lesiones son un asunto disciplinario ajeno a la audiencia de legalización de captura que preside el juez', 'Inacción: vigilar el trato al capturado es su función de garante en esa audiencia.'),
    ('decretar la libertad inmediata del capturado, porque la policía omitió informar al Ministerio Público de la captura en flagrancia', 'Silla de juez: el agente solicita; la libertad la decide el juez.')],
   'Ley 906 de 2004, arts. 109, parágrafo, y 111, num. 1', lib='L906', d=3, b=5, f='mejor', r='Capturado golpeado: el agente actúa como garante y pide controles y copias.'),

 MQ('M30q20', 'En el Tribunal Administrativo de Antioquia, en Medellín, se admitió la apelación que interpuso un demandante contra una sentencia que negó la reparación directa por una inundación. El procurador judicial de primera instancia no presentó concepto en los alegatos. El auto que admitió el recurso se notificó al delegado del Ministerio Público hace ocho días y el expediente aún no ha pasado al despacho para sentencia.',
   'Conforme al artículo 247 del CPACA, modificado por la Ley 2080 de 2021, sobre el concepto del Ministerio Público en segunda instancia es correcto afirmar que',
   ('puede emitirlo desde la admisión del recurso y hasta antes del paso al despacho para sentencia, aunque no lo hiciera antes', 'Correcto. Art. 247: oportunidad propia del MP en segunda instancia.'),
   [('ya no puede emitirlo, porque perdió la oportunidad al no presentar concepto en los alegatos de la primera instancia del mismo proceso', 'Cada instancia tiene su oportunidad; no hay preclusión por no conceptuar antes.'),
    ('solo puede emitirlo si fue el Ministerio Público quien apeló, porque el concepto de segunda instancia acompaña al recurso del agente', 'La norma no condiciona el concepto a que el MP haya apelado.'),
    ('debió emitirlo dentro de los tres días siguientes a la notificación del auto admisorio, porque así lo dispone el trámite de la apelación', 'Término inventado: la ley fija como límite el paso al despacho para sentencia.')],
   'CPACA, art. 247 (mod. Ley 2080 de 2021, art. 67)', lib='L1437P2', d=2, b=3, f='cuando', r='Segunda instancia: concepto desde la admisión hasta antes del paso a despacho.'),

 MQ('M30q21', 'Ejecutoriada la sentencia del Tribunal Administrativo del Cauca que condenó al Departamento del Cauca a pagar 900 millones de pesos por la muerte de un conductor en una vía que el secretario de Infraestructura ordenó reabrir pese al informe técnico de riesgo de derrumbe, el procurador judicial de Popayán revisa qué le corresponde. La gobernación aún no ha pagado y tramita el certificado de disponibilidad.',
   'De acuerdo con el parágrafo del artículo 44 del Decreto Ley 262 de 2000 y el artículo 142 del CPACA, la actuación más ajustada del procurador judicial es',
   ('velar porque, una vez pagada la condena, la entidad estudie y ejerza la repetición contra el secretario, y compulsar las copias pertinentes', 'Correcto. Parágrafo del art. 44: velar por la responsabilidad patrimonial y compulsar copias; la repetición supone el pago.'),
   [('presentar de inmediato la demanda de repetición, porque la sentencia ejecutoriada basta para cobrar al servidor aunque la entidad no haya pagado', 'La repetición exige que el Estado haya pagado (art. 142).'),
    ('archivar el asunto, porque con la ejecutoria de la sentencia termina toda función del agente del Ministerio Público en el proceso', 'Desconoce las funciones de seguimiento del parágrafo del art. 44.'),
    ('pedir la revisión de la sentencia para reducir la condena, porque al agente le corresponde proteger el patrimonio frente a condenas cuantiosas', 'El monto de una condena no es causal para revisar la sentencia.')],
   'D. L. 262 de 2000, art. 44, parágrafo; CPACA, art. 142; CP, art. 90', lib='D262J', d=3, b=5, f='quesigue', r='Condena por culpa grave: seguimiento a la repetición después del pago.'),

 MQ('M30q22', 'El procurador judicial I en lo laboral de Barranquilla recibe el mismo día tres notificaciones y solo puede asistir a una audiencia el jueves: una demanda de una empresa portuaria contra su exgerente por 600 millones de pesos, con apoderados de firma en ambos lados; una reclamación de horas extras de un vigilante, con abogado; y la demanda de pensión de vejez de una mujer wayuu de 71 años que no habla bien castellano, cuyo abogado de oficio no ha pedido intérprete.',
   'Con base en el artículo 48 del Decreto Ley 262 de 2000 y la función de atender los casos de mayor relevancia, el procurador judicial debe priorizar',
   ('la demanda pensional de la mujer wayuu, porque hay una pensionada de una minoría étnica cuya defensa corre riesgo sin intérprete', 'Correcto. Art. 48: trabajadores, pensionados y minorías étnicas; aquí hay una garantía concreta en riesgo.'),
   [('la demanda de la empresa portuaria, porque la cuantía más alta es el criterio legal que define la relevancia de la intervención laboral', 'La cuantía no es el criterio del art. 48; las partes están bien representadas.'),
    ('las tres por igual, porque en la jurisdicción laboral la intervención del agente es obligatoria en todo proceso que se le notifique', 'Falso: en lo laboral interviene cuando sea necesario.'),
    ('la reclamación del vigilante, porque el agente laboral solo actúa en favor de trabajadores activos y nunca en asuntos de pensiones', 'El art. 48 incluye expresamente a los pensionados.')],
   'D. L. 262 de 2000, art. 48; CP, arts. 7 y 277, num. 7', lib='D262J', d=3, b=5, f='mejor', r='Priorizar: sujeto de especial protección con una garantía concreta en riesgo.'),

 MQ('M30q23', 'El Gobernador de Cundinamarca expidió un decreto que permite a las alcaldías de la Sabana otorgar licencias de construcción en suelo de protección por «necesidad de vivienda», contra lo que disponen los planes de ordenamiento. El procurador judicial administrativo de Zipaquirá lo conoce por una queja ciudadana; ninguna persona lo ha demandado y ya se radicaron 40 solicitudes de licencia.',
   'Conforme a los artículos 137, 229 y 303 del CPACA, la actuación más ajustada del procurador judicial es',
   ('demandar la nulidad del decreto y pedir su suspensión provisional, porque el Ministerio Público puede actuar como demandante', 'Correcto. Art. 303: puede ser demandante; nulidad (art. 137) con medida cautelar (arts. 229 y ss.).'),
   [('revocar el decreto mediante concepto, porque el agente del Ministerio Público puede dejar sin efecto los actos administrativos ilegales', 'Silla equivocada: el agente no revoca actos; los demanda.'),
    ('presentar nulidad y restablecimiento del derecho, porque es la vía para atacar actos que causan perjuicio a la comunidad de la Sabana', 'Esa vía exige un derecho subjetivo lesionado; el acto es general.'),
    ('interponer tutela contra el decreto, porque es el mecanismo más rápido para frenar los efectos de un acto general que amenaza el ambiente', 'La tutela no procede contra actos generales, impersonales y abstractos (D. 2591, art. 6).')],
   'CPACA, arts. 137, 229 y 303; D. 2591 de 1991, art. 6', lib='L1437P2', d=3, b=5, f='mejor', r='Acto general ilegal: el agente demanda la nulidad y pide suspensión provisional.'),

 MQ('M30q24', 'El Tribunal Administrativo del Putumayo, en Mocoa, en segunda instancia de una acción popular por vertimientos de una estación de servicio sobre el río Mulato, negó las pretensiones con un criterio que el procurador considera contrario a la jurisprudencia del Consejo de Estado sobre la carga de la prueba en derechos colectivos. El procurador judicial actuó en el proceso y quiere que el asunto llegue a la alta corte.',
   'De acuerdo con los artículos 243A y 303 del CPACA, la actuación más ajustada del agente del Ministerio Público es',
   ('solicitar la revisión eventual ante el Consejo de Estado, porque el Ministerio Público puede pedir ese mecanismo en este caso', 'Correcto. Art. 303: pedir la revisión eventual; la sentencia de segunda instancia no tiene recursos ordinarios (art. 243A).'),
   [('apelar la sentencia ante el Consejo de Estado, porque el agente del Ministerio Público puede impugnar cualquier fallo de la jurisdicción contenciosa', 'Las sentencias de segunda instancia no admiten recursos ordinarios (art. 243A).'),
    ('interponer el recurso de súplica ante el mismo tribunal, porque procede contra las sentencias que se apartan de la jurisprudencia unificada', 'La súplica procede contra ciertos autos del ponente, no contra sentencias.'),
    ('archivar el asunto, porque en las acciones populares la intervención del agente termina con la audiencia de pacto de cumplimiento', 'Inacción con razón falsa: su intervención sigue en todo el proceso.')],
   'CPACA, arts. 243A, 246 y 303', lib='L1437P2', d=3, b=4, f='mejor', r='Fallo popular de segunda instancia contrario a la jurisprudencia: revisión eventual.', v=False),

 MQ('M30q25', 'En Santa Marta, una sociedad hotelera levantó un cerramiento y empezó a construir una terraza sobre una franja de playa marítima. El procurador judicial en lo civil presentó, en ejercicio del numeral 2 del artículo 46 del Código General del Proceso, la acción para recuperar ese bien de uso público. Mientras se admite la demanda, la obra avanza: una inspección fotográfica muestra columnas nuevas cada semana.',
   'Conforme al parágrafo del artículo 46 del Código General del Proceso, la actuación más ajustada del procurador judicial es',
   ('pedir medidas cautelares que detengan la obra, porque el agente puede pedirlas cuando actúa en una función específica suya', 'Correcto. Parágrafo: medidas cautelares cuando se trate de una función específica del MP.'),
   [('esperar a la sentencia, porque el Ministerio Público no es parte y por eso carece de legitimación para pedir medidas cautelares en lo civil', 'Falso: el parágrafo le permite pedirlas en sus funciones específicas.'),
    ('pedir a la alcaldía que solicite las medidas, porque solo la entidad propietaria del bien puede pedir cautelas sobre la playa', 'Traslada a otro una facultad que la ley le da al propio agente.'),
    ('ordenar él mismo la suspensión de la obra, porque el agente que demanda tiene facultades de policía sobre los bienes de uso público', 'Silla equivocada: pide la medida; no la ordena.')],
   'CGP, art. 46, num. 2 y parágrafo', lib='L1564', d=3, b=4, f='mejor', r='En su propia acción de recuperación, el agente puede pedir medidas cautelares.'),

 MQ('M30q26', 'Ante el Juzgado Civil del Circuito de Caucasia cursa un proceso de pertenencia sobre un predio rural de 80 hectáreas a orillas del río Cauca. El certificado de tradición indica que el predio no tiene antecedentes de propiedad privada inscritos y el demandante solo aporta declaraciones de vecinos sobre su posesión. Nadie se ha opuesto. El procurador judicial agrario recibe la comunicación del proceso.',
   'De acuerdo con el artículo 46 del Decreto Ley 262 de 2000 y el parágrafo del artículo 46 del Código General del Proceso, la actuación más ajustada del procurador judicial es',
   ('intervenir y pedir pruebas sobre la naturaleza jurídica del predio, porque si es de la Nación se compromete el patrimonio público', 'Correcto. Art. 46 D. L. 262: intervención cuando sea necesario por el patrimonio público; el parágrafo del CGP le permite pedir pruebas.'),
   [('abstenerse, porque en la pertenencia solo actúa el agente si la Nación figura como demandada en el auto admisorio de la demanda', 'Ignora que la falta de antecedentes privados pone en duda que el bien sea particular.'),
    ('declarar en su concepto que el predio es baldío, porque el agente agrario tiene competencia para calificar la naturaleza de los inmuebles rurales', 'Silla equivocada: el agente pide pruebas; no declara la naturaleza del bien.'),
    ('oponerse como apoderado de la entidad de tierras, porque la defensa de los bienes rurales de la Nación se ejerce en su nombre', 'El agente no es apoderado de la entidad; actúa como sujeto procesal especial.')],
   'D. L. 262 de 2000, art. 46; CGP, art. 46, nums. 1 y 2 y parágrafo', lib='D262J', d=3, b=5, f='mejor', r='Predio sin antecedente privado en pertenencia: el agente interviene por el patrimonio público.'),

 MQ('M30q27', 'En una nulidad y restablecimiento ante el Juzgado Administrativo de Armenia, el apoderado de la entidad demandada recusa a la procuradora judicial porque, según él, tiene amistad íntima con la demandante; aporta fotos de las dos en un evento académico. La procuradora dice que solo coincidieron como ponentes en ese evento y que no tiene trato personal con ella.',
   'Conforme al artículo 134 del CPACA, que regula la oportunidad y el trámite de los impedimentos y recusaciones del agente del Ministerio Público, lo correcto es que',
   ('la procuradora se pronuncie sobre la causal y los hechos y el juez que conoce del asunto resuelva de plano si acepta o no la recusación', 'Correcto. Art. 134: la recusación se propone ante el despacho, que resuelve de plano previa manifestación del recusado.'),
   [('la procuradora remita la recusación a su superior en la Procuraduría, para que este decida de plano y designe un reemplazo si la halla fundada', 'Ese es el trámite del CGP (art. 45) y de la Ley 906 (art. 63), no del CPACA.'),
    ('la procuradora se aparte de inmediato, porque basta que una parte formule la recusación para que el agente deje de actuar en el proceso', 'La recusación no opera automáticamente; se decide.'),
    ('el juez abra un incidente con práctica de pruebas, porque la causal de amistad íntima exige demostrar hechos con testimonios y documentos', 'La ley ordena resolver de plano, previa manifestación del recusado.')],
   'CPACA, arts. 133 y 134; CGP, art. 141, num. 9', lib='L1437P2', d=2, b=3, f='contrastado', r='Recusación del agente en lo administrativo: la resuelve de plano el juez.'),

 MQ('M30q28', 'En el juicio por peculado culposo contra un almacenista de la Gobernación de Arauca, la única prueba de que él tenía a su cargo los computadores perdidos es un acta de inventario sin su firma; dos testigos dijeron que varias personas tenían llave del almacén y el perito no pudo establecer cuándo salieron los equipos. La gobernación, como víctima, pide condena y le recuerda al procurador que «debe proteger el patrimonio público».',
   'Conforme al artículo 111 de la Ley 906 de 2004 y al artículo 29 de la Constitución, la solicitud más ajustada del procurador judicial en sus alegatos es',
   ('pedir la absolución, porque la prueba no demuestra que el acusado tuviera la custodia de los bienes y no desvirtúa su inocencia', 'Correcto. Art. 111, num. 2, lit. a): solicita condena o absolución según la prueba; CP, art. 29.'),
   [('pedir la condena, porque la pérdida de bienes públicos obliga al agente a respaldar a la entidad víctima en defensa del patrimonio público', 'Confunde defender el patrimonio con condenar sin prueba; el agente no es aliado de la víctima.'),
    ('abstenerse de alegar, porque en el juicio oral la discusión sobre la responsabilidad corresponde solo a la Fiscalía y a la defensa', 'Falso: el art. 111 le asigna pedir condena o absolución.'),
    ('pedir la condena por un delito doloso, porque la falta de control sobre las llaves demuestra que el acusado buscó la pérdida de los equipos', 'Infiere dolo sin prueba y altera la imputación.')],
   'Ley 906 de 2004, art. 111, num. 2, lit. a); CP, art. 29', lib='L906', d=3, b=5, f='mejor', r='El agente pide lo que la prueba sostiene, aunque la víctima sea el Estado.'),
]

FICHAS = [
 C('¿Con qué fórmula interviene el agente del Ministerio Público?', 'Cuando sea necesario, en defensa del orden jurídico, del patrimonio público o de los derechos y garantías fundamentales.', 'CP, art. 277, num. 7'),
 C('¿Qué calidades tienen los agentes del Ministerio Público?', 'Las mismas calidades, categoría, remuneración, derechos y prestaciones de los magistrados y jueces de mayor jerarquía ante quienes actúan.', 'CP, art. 280'),
 C('¿Cuándo es obligatoria la intervención en la jurisdicción ordinaria?', 'Cuando es parte la Nación o una entidad territorial; además, concepto en allanamiento, desistimiento o transacción de ellas y en exhortos consulares.', 'CGP, art. 46, num. 4'),
 C('¿Qué significa que el concepto del literal b) «no será obligatorio»?', 'Que no vincula al juez; rendirlo sigue siendo función obligatoria del agente.', 'CGP, art. 46, num. 4, lit. b)'),
 C('¿Qué facultades tiene el agente como sujeto procesal especial en lo civil?', 'Interponer recursos, emitir conceptos, solicitar nulidades, pedir, aportar y controvertir pruebas; medidas cautelares solo en una función específica suya.', 'CGP, art. 46, parágrafo'),
 C('¿Quién resuelve el impedimento del agente en lo civil?', 'El superior del funcionario que actúa como agente, que designa reemplazo si lo halla fundado.', 'CGP, art. 45'),
 C('¿Quién resuelve el impedimento del agente en lo contencioso administrativo?', 'El juez, sala, sección o subsección que conoce del asunto; lo reemplaza el siguiente en orden numérico o, si es agente único, quien designe la Procuraduría.', 'CPACA, arts. 133 y 134'),
 C('¿Quién resuelve el impedimento del agente en lo penal?', 'Su superior inmediato, de plano; la actuación no se suspende.', 'Ley 906 de 2004, art. 63'),
 C('¿Qué auto del CPACA solo puede apelar el Ministerio Público?', 'El que aprueba una conciliación.', 'CPACA, art. 243'),
 C('¿Hasta cuándo puede el MP emitir concepto en la segunda instancia contenciosa?', 'Desde que se admite el recurso hasta antes de que el expediente pase al despacho para sentencia.', 'CPACA, art. 247'),
 C('¿Por qué causales puede el MP pedir la preclusión durante el juicio penal?', 'Solo por la 1 (imposibilidad de continuar la acción) y la 3 (inexistencia del hecho).', 'Ley 906 de 2004, art. 332, parágrafo'),
 C('¿Cuándo puede el MP pedir una prueba en la audiencia preparatoria?', 'Excepcionalmente, agotadas las solicitudes de las partes, si la prueba no pedida puede tener esencial influencia en el juicio.', 'Ley 906 de 2004, art. 357'),
 C('¿Qué exige la ley para un preacuerdo cuando hubo incremento patrimonial?', 'Reintegro de al menos el 50 % del incremento y aseguramiento del recaudo del remanente.', 'Ley 906 de 2004, art. 349'),
 C('¿Quién puede pedir que se constituya un agente especial en lo penal?', 'Se constituye de oficio o a petición de cualquier interviniente o del Gobierno Nacional; lo decide el Procurador General o sus delegados.', 'Ley 906 de 2004, arts. 109 y 110'),
]

PACK = MOD('M30', '30', 'El procurador judicial como agente del Ministerio Público',
  'Fundamento constitucional, D. L. 262, intervención en lo civil, familia, laboral, contencioso y penal: cuándo intervenir, qué pedir, qué recurso y cuándo apartarse',
  '#E1ECF7', 'oficial', [1, 2, 12],
  'Propósito del empleo y funciones 1, 2 y 12: intervenir como agente del Ministerio Público ante autoridades judiciales y administrativas', 4,
  LECC, MAPA, QS, FICHAS)

EX = {
'M30q01': '''**La regla.** En la jurisdicción ordinaria la intervención del Ministerio Público es, por regla general, facultativa: el agente actúa «cuando sea necesario» (D. L. 262, art. 45; CGP, art. 46, num. 1). Pero el numeral 4 del art. 46 del CGP convierte en **obligatorias** tres funciones, la primera de ellas intervenir en los procesos en que sea parte **la Nación o una entidad territorial**.

**Interpretación.** La regla especial desplaza a la general: cuando la ley dice «de manera obligatoria», el agente no pondera si es necesario. El carácter patrimonial del pleito, que ambas partes tengan abogado o la carga de audiencias son datos de relleno.

**En este caso.** El Departamento de Córdoba es demandado en un proceso civil: el procurador debe intervenir desde la notificación.

**Las trampas.** Aplicar el «cuando sea necesario» del art. 45 del D. L. 262 es usar la regla general donde rige la excepción. Actuar solo si el departamento lo pide es sentarse en la silla del apoderado. Y la obligación no empieza en la segunda instancia.''',
'M30q02': '''**La regla.** Entre las funciones obligatorias del Ministerio Público en la jurisdicción ordinaria está **rendir concepto, que no será obligatorio, en los casos de allanamiento a la demanda, desistimiento o transacción** de la Nación o de una entidad territorial (CGP, art. 46, num. 4, lit. b). Como sujeto procesal especial, además, puede interponer recursos (parágrafo).

**Interpretación.** El encabezado del numeral 4 dice que esas funciones se ejercen «de manera obligatoria»: el agente debe conceptuar. La expresión «que no será obligatorio» se refiere al efecto del concepto: el juez no queda atado a él. Es la lectura que armoniza las dos frases del mismo numeral.

**En este caso.** El municipio transige por el doble de lo que tasó el perito y con un acta sin firma del interventor. El agente debe advertir esa falta de respaldo y la lesión al patrimonio y, si el juez acepta la transacción, recurrir.

**Las trampas.** Omitir el concepto confunde a quién se dirige el «no obligatorio». El agente no anula acuerdos (eso es del juez) ni tiene veto sobre la transacción.''',
'M30q03': '''**La regla.** En los procesos de familia el procurador judicial actúa cuando sea necesario para defender el orden jurídico, con énfasis en los que puedan afectar la institución familiar o los **derechos de los menores e incapaces** (D. L. 262, art. 47). Como sujeto procesal especial puede **pedir, aportar y controvertir pruebas** (CGP, art. 46, par.).

**Interpretación.** Que la intervención no sea obligatoria (no hay entidad territorial parte) no significa que no sea necesaria: el art. 47 identifica el foco. La intervención útil es probatoria: el agente no representa a la madre ni decide la cuota.

**En este caso.** Se pide reducir los alimentos de un niño con discapacidad; el padre alega desempleo sin prueba y aparece un vehículo matriculado a su nombre. Lo ajustado es pedir pruebas sobre su capacidad económica y sobre las necesidades del niño.

**Las trampas.** Contestar la demanda por la madre es la silla del apoderado. Decir que no interviene porque no hay entidad territorial confunde «obligatorio» con «necesario». Fijar una cuota provisional es la silla del juez.''',
'M30q04': '''**La regla.** En los procesos laborales el procurador judicial interviene cuando sea necesario para defender el orden jurídico y los derechos de los trabajadores, pensionados o minorías étnicas, **y en los procesos en que sean parte incapaces sin representante** (D. L. 262, art. 48).

**Interpretación.** La hipótesis del incapaz sin representante es la más clara del artículo: alguien que no puede actuar por sí mismo está en el proceso sin quien lo represente legalmente. El agente no asume la representación; interviene para que se regularice y para que no se pierdan los derechos del niño por un defecto formal.

**En este caso.** La madre murió, la vecina no es guardadora y la empresa ya alegó falta de capacidad para comparecer. El niño reclama una pensión de sobrevivientes. El agente debe intervenir para que se corrija la representación y se protejan sus derechos.

**Las trampas.** El art. 48 no se limita a trabajadores activos. El agente no convalida poderes, porque no representa a nadie. Y apoyar sin más la excepción sacrifica el fin de su intervención a la forma.''',
'M30q05': '''**La regla.** Son apelables los autos que aprueben o imprueben conciliaciones, y **el que aprueba solo lo puede apelar el Ministerio Público** (CPACA, art. 243, mod. Ley 2080, art. 62). Si el auto se dicta en audiencia, la apelación se interpone y sustenta oralmente a continuación de su notificación en estrados (art. 244). El art. 303 reitera la atribución de recurrir los autos que aprueben o imprueben conciliaciones.

**Interpretación.** Las partes que concilian no apelan su propio acuerdo: por eso la ley deja ese control al agente, guardián del patrimonio público. Su recurso debe atacar el respaldo probatorio del acuerdo.

**En este caso.** El municipio paga el 100 % sin prueba de que el andén estuviera a su cargo, con un dictamen sin firma y por una razón («evitar costas») que no justifica el pago. El juez aprueba en audiencia: el agente apela y sustenta allí mismo.

**Las trampas.** La tutela es subsidiaria y aquí existe el recurso. El comité no deshace un acuerdo ya aprobado. El silencio es inacción frente a una lesión que la ley le encarga combatir.''',
'M30q06': '''**La regla.** La apelación de la sentencia se interpone y sustenta dentro de los **10 días** siguientes a su notificación (CPACA, art. 247, mod. Ley 2080, art. 67). La notificación electrónica se entiende realizada **una vez transcurridos dos días hábiles siguientes al envío**, y los términos corren desde el día siguiente (art. 205, mod. Ley 2080, art. 52).

**Interpretación.** Hay dos cómputos encadenados: primero se surte la notificación y después corre el término del recurso. Los días son hábiles.

**Paso a paso.** Envío: martes 16 de febrero de 2027. Días hábiles siguientes: miércoles 17 y jueves 18: la notificación se surte el 18. Los 10 días corren desde el viernes 19: 19, 22, 23, 24, 25 y 26 de febrero y 1, 2, 3 y 4 de marzo. Vence el **jueves 4 de marzo de 2027** (sin festivos en el período).

**En este caso.** El procurador apela para que se descuente lo percibido como pensión y debe radicar a más tardar el 4 de marzo.

**Las trampas.** Contar desde el envío da el 2 de marzo. Los tres días son de autos notificados por estado. El concepto en segunda instancia no suma días al término de apelar.''',
'M30q07': '''**La regla.** Entre las atribuciones especiales del Ministerio Público en lo contencioso está **solicitar la vinculación al proceso de los servidores o exservidores públicos** que, con su conducta dolosa o gravemente culposa, hayan dado lugar a la demanda de reparación (CPACA, art. 303). La repetición, en cambio, procede cuando el Estado **ya pagó** la condena (art. 142).

**Interpretación.** La vinculación permite que la responsabilidad del servidor se discuta en el mismo proceso, con su defensa, y protege el patrimonio desde el comienzo. Es una facultad propia del agente, no de apoderado de la entidad.

**En este caso.** La historia clínica muestra alertas ignoradas y una ausencia de cuatro horas: hay indicios serios de culpa grave. El hospital no llamó en garantía. El agente pide la vinculación del médico.

**Las trampas.** Formular el llamamiento «en nombre del hospital» es la silla del apoderado. Demandar en repetición sin pago es prematuro. Compulsar copias es útil, pero la razón dada (que el agente no puede pedir vinculaciones) es falsa.''',
'M30q08': '''**La regla.** El art. 303 del CPACA faculta al Ministerio Público para **solicitar la declaración de nulidad absoluta de los contratos estatales**. Las controversias contractuales (art. 141) permiten discutir la existencia y la nulidad del contrato.

**Interpretación.** La nulidad absoluta protege el orden jurídico, no el interés de una parte; por eso la ley la pone en manos del agente aunque los contratantes callen. Que las partes solo discutan el precio no limita esa atribución.

**En este caso.** El contrato se adjudicó directamente, sin selección, a un consorcio integrado por la cónyuge del alcalde. El agente debe pedir en el proceso la nulidad absoluta y que el juez se pronuncie.

**Las trampas.** Limitar el concepto a las cantidades de obra es renunciar a una atribución expresa. El agente no «declara» la inexistencia: lo hace el juez. Y proponer una transacción sobre un contrato con ese vicio sanearía por acuerdo lo que el orden jurídico rechaza.''',
'M30q09': '''**La regla.** El agente del Ministerio Público interviene en defensa del orden jurídico, del patrimonio público y de los derechos fundamentales (CP, art. 277, num. 7) y actúa como **sujeto procesal especial** (CPACA, art. 303): no es apoderado de ninguna parte. Puede interponer recursos, como la apelación de la sentencia (art. 247).

**Interpretación.** Su recurso no sustituye la diligencia de los abogados: procede cuando el agente, con criterio propio, encuentra que la decisión afecta alguno de los tres fines.

**En este caso.** El procurador rindió un concepto que coincidió con lo que decidió el juez. No advierte lesión del orden jurídico, y apelar solo para rescatar el descuido del abogado sería actuar como apoderado. Lo correcto es explicarlo al ciudadano.

**Las trampas.** «Defender al ciudadano frente al Estado» no es la fórmula del art. 277. Es falso que el agente no pueda apelar sentencias. Y los términos perentorios no se reabren por la negligencia de un abogado.''',
'M30q10': '''**La regla.** Las causales de impedimento y recusación de los jueces se aplican a los agentes del Ministerio Público que actúan ante la jurisdicción (CPACA, art. 133). Por remisión del art. 130, es causal haber dado **consejo o concepto fuera de actuación judicial** sobre las cuestiones materia del proceso (CGP, art. 141, num. 12). El trámite (art. 134): **escrito dirigido al juez**, sala, sección o subsección que conoce; si lo acepta, reemplaza al agente **el siguiente en orden numérico** de su especialidad; si es agente único, la Procuraduría designa.

**Interpretación.** La causal mira el contenido (haber opinado sobre el asunto), no la calidad en que se opinó. El impedimento se declara en cuanto se advierte.

**En este caso.** La procuradora recomendó por escrito expedir el decreto demandado. Debe declararse impedida ante el juez; en la sede hay otros dos agentes, de modo que la reemplaza el siguiente en orden numérico.

**Las trampas.** Acudir al superior es el trámite civil (CGP, art. 45) y penal (Ley 906, art. 63). Ser contratista no excluye la causal. Esperar la recusación desconoce el deber de declararse impedido.''',
'M30q11': '''**La regla.** En la jurisdicción ordinaria, los agentes del Ministerio Público deben **declararse impedidos, expresando los hechos**, cuando ellos, su cónyuge o compañero permanente o sus parientes dentro del **cuarto grado de consanguinidad o civil o segundo de afinidad** tengan interés en el proceso. Los impedimentos y recusaciones los resuelve **el superior** del funcionario que actúa como agente, que designa el reemplazo (CGP, art. 45).

**Interpretación.** El primo hermano está en cuarto grado de consanguinidad (se sube del agente a los abuelos comunes y se baja al primo). Su interés en la venta de la finca es directo.

**En este caso.** El procurador declara el impedimento con los hechos y lo somete a su superior, que decide y designa reemplazo.

**Las trampas.** El escrito al juez y el reemplazo por orden numérico son del CPACA (art. 134): la misma conclusión (impedido) con el trámite de otra jurisdicción. Decir que el primo está fuera del grado o que en lo civil no hay régimen de impedimentos para el agente es falso.''',
'M30q12': '''**La regla.** Es causal de impedimento haber sido apoderado o defensor de una parte o haber **dado consejo o manifestado opinión** sobre el asunto materia del proceso (Ley 906, art. 56, num. 4). Las causales se aplican a los agentes del Ministerio Público, que deben ponerlas en conocimiento de su **superior inmediato** en cuanto las adviertan; el superior decide **de plano** y, si la halla fundada, los reemplaza; **la actuación no se suspende** (art. 63).

**Interpretación.** La regla penal es distinta de la contenciosa: no decide el juez, y la audiencia sigue su curso mientras se designa reemplazo.

**En este caso.** El procurador asesoró como litigante a uno de los acusados sobre la misma investigación. Antes de la audiencia de acusación debe informar a su superior inmediato.

**Las trampas.** Pedirle al juez que suspenda la audiencia contradice el art. 63. Es falso que las causales solo cubran a los jueces. Y esperar la recusación de la defensa desconoce el deber de declararlo en cuanto se advierte.''',
'M30q13': '''**La regla.** Durante el juzgamiento, si sobrevienen las causales 1 (imposibilidad de continuar la acción) y 3 (inexistencia del hecho), pueden pedir la preclusión el fiscal, el Ministerio Público o la defensa (Ley 906, art. 332, par.). Como representante de la sociedad, el agente puede **solicitar condena o absolución** (art. 111, num. 2, lit. a).

**Interpretación.** El parágrafo limita las causales que habilitan la preclusión en el juicio. La atipicidad (causal 4) no está entre ellas: si aparece en el juicio, se resuelve en la sentencia, y la herramienta del agente es pedir la absolución.

**En este caso.** Hubo comodato: la motobomba no fue sustraída, sino entregada en préstamo; la conducta es atípica. El fiscal insiste en condena, pero el agente valora la prueba con independencia y pide absolución en los alegatos.

**Las trampas.** Pedir preclusión por atipicidad en el juicio usa una causal no habilitada. La atipicidad no es una nulidad. Acompañar a la Fiscalía por ser la víctima un particular es la silla equivocada.''',
'M30q14': '''**La regla.** El parágrafo del art. 332 de la Ley 906 permite al fiscal, **al Ministerio Público** o a la defensa pedir la preclusión durante el juzgamiento si sobreviene la causal 1 (imposibilidad de iniciar o continuar el ejercicio de la acción penal) o la 3 (inexistencia del hecho). En firme la sentencia que la decreta, cesa la persecución con efectos de cosa juzgada (art. 334).

**Interpretación.** Es el caso contrastado del anterior: cambia el hecho decisivo. La muerte del acusado impide continuar la acción penal, causal 1, que sí habilita al agente en el juicio.

**En este caso.** El registro civil de defunción está confirmado. No tiene sentido aplazar «para estudiar»: el agente pide al juez de conocimiento la preclusión.

**Las trampas.** Decir que en el juicio el agente «nunca» pide preclusión ignora el parágrafo. Esperar al fiscal desconoce que la norma habilita también al Ministerio Público. La muerte extingue la acción; no produce una nulidad por falta de defensa.''',
}

EX.update({
'M30q15': '''**La regla.** En la audiencia preparatoria el juez da la palabra primero a la Fiscalía y luego a la defensa para sus solicitudes probatorias. **Excepcionalmente**, agotadas esas solicitudes, si el Ministerio Público conoce una prueba no pedida que **pudiere tener esencial influencia** en los resultados del juicio, puede solicitar su práctica (Ley 906, art. 357, último inciso; art. 112).

**Interpretación.** El sistema acusatorio reserva la iniciativa probatoria a las partes; la del agente es residual y exige dos condiciones: oportunidad (después de las partes) e influencia esencial.

**En este caso.** El informe de laboratorio de la autoridad ambiental muestra hidrocarburos en el caño en la fecha de los hechos: puede ser decisivo y nadie lo pidió. El agente lo solicita cuando las partes terminen.

**Las trampas.** Pedirlo antes de la Fiscalía invierte el orden. Entregarlo a la defensa lo convierte en aliado de una parte y parte de una premisa falsa. Aportar documentos en el juicio sin decreto en la preparatoria desconoce el trámite probatorio.''',
'M30q16': '''**La regla.** Si el sujeto activo obtuvo un incremento patrimonial con el delito, no puede celebrar preacuerdo con la Fiscalía **hasta que reintegre por lo menos el cincuenta por ciento** de su valor y **se asegure el recaudo del remanente** (Ley 906, art. 349). Como representante de la sociedad, el agente procura la indemnización y defiende el patrimonio (art. 111, num. 2).

**Interpretación.** Las dos condiciones son concurrentes: no basta el 50 % sin garantía del resto, ni la garantía con un pago menor.

**Paso a paso.** Incremento: 400 millones. 50 % = 200 millones. Reintegrado: 150 millones = 37,5 %. Faltan al menos 50 millones para el mínimo y no hay garantía de los 250 millones restantes.

**En este caso.** El agente debe oponerse a la aprobación del preacuerdo por incumplir el art. 349.

**Las trampas.** Un pago parcial cualquiera no basta. La ley no exige el 100 %. Y el agente sí interviene en la audiencia de aprobación del preacuerdo, en defensa del patrimonio público.''',
'M30q17': '''**La regla.** En la audiencia de acusación el juez da traslado del escrito y las partes y el **Ministerio Público** pueden formular observaciones si no reúne los requisitos del art. 337, **para que el fiscal lo aclare, adicione o corrija de inmediato** (Ley 906, art. 339).

**Interpretación.** El control del agente en esta etapa es de forma y claridad: que los hechos jurídicamente relevantes queden precisos para que la defensa sepa de qué se defiende. Es una corrección inmediata, no una nulidad.

**En este caso.** El escrito no dice fecha, hora ni qué hizo cada acusado. La defensa calla. El agente formula la observación y el fiscal corrige en la audiencia.

**Las trampas.** La nulidad de todo lo actuado es desproporcionada frente a un defecto corregible. Es falso que el fiscal no pueda corregir. Y reservar la objeción para el juicio la vuelve tardía: la oportunidad es la audiencia de acusación.''',
'M30q18': '''**La regla.** El Procurador General, directamente o por medio de sus delegados, constituye **agencias especiales** en los procesos de significativa importancia (Ley 906, art. 109). La constitución de agente especial se hace de oficio o **a petición de cualquiera de los intervinientes o del Gobierno Nacional** (art. 110).

**Interpretación.** El agente que viene actuando no se autodesigna agente especial ni rechaza la petición: su papel es canalizarla con un análisis de relevancia (función 12) y seguir vigilando el proceso mientras se decide.

**En este caso.** Seis líderes desaparecidos, imputación a un exconcejal y cobertura nacional: es un caso de significativa importancia. El Ministerio del Interior está legitimado para pedir la agencia. El procurador traslada la petición a su coordinación y continúa actuando.

**Las trampas.** Declararse agente especial es asumir una competencia del Procurador General. Negar la legitimación del Gobierno contradice el art. 110. Suspender la intervención deja sin vigilancia el caso.''',
'M30q19': '''**La regla.** Como garante de los derechos humanos y fundamentales, el agente debe **vigilar las actuaciones de la policía judicial** que puedan afectar garantías y **vigilar que la privación de la libertad** se ajuste a la Constitución, los tratados y la ley; participa en las audiencias cuando lo considere necesario (Ley 906, art. 111, num. 1). Policía, fiscales y jueces deben informarle oportunamente de las diligencias (art. 109, par.).

**Interpretación.** En la audiencia de control de la captura el agente no decide: pide. Lo que pide se orienta a dos frentes: la legalidad de la aprehensión y el trato al capturado.

**En este caso.** Hay hematomas no reportados y omisión de aviso al Ministerio Público. El agente pide verificar la legalidad y el trato, y la compulsa de copias por las lesiones.

**Las trampas.** El agente no ordena repetir capturas ni decreta libertades (silla del juez). Abstenerse porque las lesiones serían «disciplinarias» abandona su función de garante en el momento preciso.''',
'M30q20': '''**La regla.** En la apelación de sentencias, el Ministerio Público **puede emitir concepto desde que se admite el recurso y hasta antes de que el expediente pase al despacho para sentencia** (CPACA, art. 247, mod. Ley 2080, art. 67). En primera instancia, puede presentar concepto en la misma oportunidad para alegar (art. 181).

**Interpretación.** Son oportunidades distintas, una por instancia. No conceptuar en primera instancia no hace perder la de segunda, y la norma no condiciona el concepto a que el agente haya apelado.

**En este caso.** El recurso se admitió y el expediente no ha pasado a despacho: el agente ante el tribunal puede emitir su concepto.

**Las trampas.** No hay preclusión por no conceptuar antes. El concepto de segunda instancia no depende de quién apeló. El término de tres días es inventado: el límite es el paso al despacho.''',
'M30q21': '''**La regla.** El parágrafo del art. 44 del D. L. 262 (adicionado por la Ley 1367 de 2009) asigna a los procuradores judiciales administrativos, entre otras, **velar por la responsabilidad patrimonial** de servidores y particulares y **compulsar copias**. La repetición procede cuando el Estado **pagó** una condena por la conducta dolosa o gravemente culposa de un servidor (CPACA, art. 142; CP, art. 90).

**Interpretación.** La ejecutoria no agota la función del agente: su seguimiento continúa hasta que la entidad pague y decida la repetición. Lo que no puede hacer es adelantarse al pago.

**En este caso.** El secretario reabrió la vía contra un informe técnico de riesgo: hay indicios de culpa grave. La gobernación aún no paga. El agente vela porque, pagada la condena, se estudie y ejerza la repetición, y compulsa copias.

**Las trampas.** La repetición antes del pago es prematura. Archivar desconoce el parágrafo del art. 44. La cuantía de una condena no es causal de revisión.''',
'M30q22': '''**La regla.** En lo laboral el agente interviene **cuando sea necesario** para defender el orden jurídico y los derechos de **trabajadores, pensionados o minorías étnicas** (D. L. 262, art. 48). La función 12 de la OPEC le pide atender los casos de mayor relevancia.

**Interpretación.** Priorizar no es escoger el pleito más cuantioso, sino aquel en que la presencia del agente hace una diferencia para los fines del art. 277: un sujeto de especial protección con una garantía concreta en riesgo. La diversidad étnica es valor constitucional (CP, art. 7).

**En este caso.** La mujer wayuu de 71 años reclama su pensión de vejez y no habla bien castellano; su abogado no ha pedido intérprete. Allí se juntan pensionada, minoría étnica y riesgo para la defensa.

**Las trampas.** La cuantía no define la relevancia. La intervención laboral no es obligatoria en todos los procesos. Y el art. 48 incluye a los pensionados.''',
'M30q23': '''**La regla.** El Ministerio Público puede actuar **como demandante** en defensa del orden jurídico (CPACA, art. 303). Contra un acto de carácter general procede la nulidad (art. 137), y en ella pueden pedirse medidas cautelares, como la **suspensión provisional** (arts. 229 y ss.). La tutela no procede contra actos de carácter general, impersonal y abstracto (D. 2591, art. 6).

**Interpretación.** Elegir el medio de control correcto es parte de la decisión: el acto es general y el agente no defiende un derecho subjetivo propio.

**En este caso.** El decreto departamental permite licencias en suelo de protección contra los planes de ordenamiento y ya hay 40 solicitudes. El agente demanda la nulidad y pide la suspensión provisional para frenar sus efectos.

**Las trampas.** El agente no revoca actos. La nulidad y restablecimiento exige un derecho subjetivo lesionado. La tutela no procede contra actos generales.''',
'M30q24': '''**La regla.** Entre las atribuciones del Ministerio Público está **pedir la revisión eventual** (CPACA, art. 303). Las sentencias de segunda instancia no son susceptibles de recursos ordinarios (art. 243A), y la súplica procede contra ciertos autos del ponente (art. 246). Son sentencias de unificación, entre otras, las del mecanismo eventual de revisión (art. 270).

**Interpretación.** Si el fallo de segunda instancia de un tribunal se aparta de la jurisprudencia del Consejo de Estado, la vía para llevarlo a la alta corte no es un recurso ordinario sino el mecanismo de revisión eventual, que el agente puede pedir.

**En este caso.** El Tribunal Administrativo del Putumayo, en segunda instancia de una acción popular, negó las pretensiones con un criterio contrario a la jurisprudencia del Consejo de Estado. El agente solicita la revisión eventual. **Verificar:** los requisitos y el plazo de la revisión eventual en acciones populares (CPACA, arts. 272 a 274, y Ley 270, art. 36A) no se leyeron para este caso.

**Las trampas.** No hay apelación contra sentencias de segunda instancia. La súplica no procede contra sentencias. La intervención del agente no termina en el pacto de cumplimiento.''',
'M30q25': '''**La regla.** El Ministerio Público interpone acciones para **recuperar y proteger bienes de la Nación** y de otras entidades públicas (CGP, art. 46, num. 2) y, como sujeto procesal especial, **puede solicitar medidas cautelares cuando se trate de una función específica suya** (parágrafo).

**Interpretación.** La facultad cautelar del agente no es general: depende de que actúe en una función propia. Aquí la acción de recuperación la presentó él mismo en ejercicio del numeral 2, de modo que la condición se cumple.

**En este caso.** La obra avanza cada semana sobre la playa. Si el agente espera la sentencia, el daño se consolida. Lo ajustado es pedir medidas cautelares que detengan la construcción.

**Las trampas.** Decir que no puede pedir cautelas por no ser parte contradice el parágrafo. Trasladar la petición a la alcaldía renuncia a una facultad propia. Y el agente no ordena suspensiones de obra: las pide al juez.''',
'M30q26': '''**La regla.** En los procesos agrarios el procurador judicial interviene cuando sea necesario para defender el orden jurídico, **el patrimonio público** y los derechos (D. L. 262, art. 46). Como sujeto procesal especial puede **pedir, aportar y controvertir pruebas** (CGP, art. 46, par.); entre sus funciones está proteger los bienes de la Nación (num. 2).

**Interpretación.** El dato decisivo es la falta de antecedentes de propiedad privada en el certificado: abre la duda de si el predio es un bien de la Nación. La intervención útil es probatoria, para que el juez decida con certeza sobre la naturaleza del bien.

**En este caso.** 80 hectáreas a orillas del río, sin antecedente privado, y solo declaraciones de vecinos. El agente interviene y pide pruebas sobre la naturaleza jurídica del predio.

**Las trampas.** Esperar a que la Nación figure como demandada ignora el indicio del certificado. El agente no declara la naturaleza del bien (silla del juez) ni es apoderado de la entidad de tierras.''',
'M30q27': '''**La regla.** La recusación del agente del Ministerio Público en lo contencioso se propone **ante el juez**, sala, sección o subsección que conoce del asunto, que **resuelve de plano, previa manifestación del recusado** sobre si acepta la causal y los hechos; si la acepta, lo reemplaza el siguiente en orden numérico (CPACA, art. 134). Las causales son las de los jueces (art. 133), entre ellas la amistad íntima con una parte (CGP, art. 141, num. 9).

**Interpretación.** «De plano» significa sin incidente ni pruebas: el juez decide con la recusación, sus anexos y la respuesta del agente.

**En este caso.** La procuradora niega la amistad íntima; el juez de Armenia decide de plano si la causal se configura.

**Las trampas.** Remitir al superior es el trámite civil y penal. La recusación no aparta automáticamente al agente. Abrir un incidente probatorio contradice el «de plano».''',
'M30q28': '''**La regla.** Como representante de la sociedad, el agente **solicita condena o absolución** (Ley 906, art. 111, num. 2, lit. a). Toda persona se presume inocente mientras no se la declare judicialmente culpable (CP, art. 29).

**Interpretación.** Defender el patrimonio público no significa pedir condena cuando la víctima es una entidad: significa que la responsabilidad se declare con prueba. El agente no es aliado de la víctima ni de la Fiscalía; valora la prueba con independencia.

**En este caso.** El acta de inventario no tiene la firma del acusado, varias personas tenían llave y el perito no fijó cuándo salieron los equipos. No está probado que el acusado tuviera la custodia. El agente pide la absolución.

**Las trampas.** Pedir condena «por el patrimonio» confunde fines con prueba. Abstenerse desconoce el art. 111. Pedir condena por un delito doloso infiere un dolo que la prueba no muestra.''',
})

ENSAYOS = [E('P30', 'g2', 'Una semana en la silla del agente: intervenir, pedir, recurrir y apartarse', ['M30'], 8, '''
El examen pone al aspirante en la silla del procurador judicial y le pide decidir. Casi todas las preguntas de este módulo se reducen a cuatro: **¿intervengo?, ¿qué pido?, ¿qué recurso uso?, ¿estoy impedido?** Esta lectura resuelve tres asuntos de una misma semana con el orden **hechos → problema jurídico → norma → valoración de la prueba → decisión**.

## Los hechos

Usted es procurador judicial I y atiende asuntos ante jueces de Pereira. El lunes recibe tres notificaciones:

1. **La conciliación del colegio.** En una reparación directa por la caída de un estudiante desde la baranda de un colegio oficial, el Municipio de Pereira propone en la audiencia inicial pagar el 100 % de lo pedido (230 millones de pesos). El acta del comité de conciliación dice que «se concilia por la alta probabilidad de condena», pero el informe de la secretaría de educación indica que la baranda había sido reparada un mes antes y que el estudiante estaba sentado sobre ella. No hay dictamen de pérdida de capacidad, solo una incapacidad de 20 días.
2. **El divisorio de la finca.** Un juzgado civil del circuito le notifica un proceso divisorio en el que el demandado es el Departamento de Risaralda, copropietario de un lote donde funcionó un centro de salud.
3. **La asesoría olvidada.** En una nulidad y restablecimiento contra la Empresa de Aseo municipal, usted advierte que, hace dos años, como abogado independiente, redactó para el gerente de entonces el proyecto del acto que hoy se demanda.

## Primer asunto: la conciliación judicial

**Problema jurídico.** ¿Debe el agente oponerse al acuerdo y, si el juez lo aprueba, qué recurso tiene?

**Norma.** El agente interviene en defensa del orden jurídico, del patrimonio público y de los derechos fundamentales (CP, art. 277, num. 7; CPACA, art. 303). En la audiencia inicial puede asistir (art. 180). El auto que aprueba una conciliación es apelable y **solo lo puede apelar el Ministerio Público** (art. 243). Si el auto se dicta en audiencia, la apelación se interpone y sustenta oralmente a continuación de su notificación en estrados (art. 244).

**Valoración probatoria.** Un acuerdo con el Estado compromete recursos públicos y necesita respaldo. Aquí la prueba apunta en sentido contrario: la baranda se había reparado y la conducta del estudiante pudo incidir en el daño. Tampoco hay prueba del perjuicio que justifique el 100 %. La frase del comité («alta probabilidad de condena») es una conclusión sin análisis.

**Decisión.** Primero, en la audiencia, usted expone que el acuerdo carece de respaldo probatorio y lesiona el patrimonio público. Si el juez lo aprueba de todos modos, apela en el acto y sustenta. No pide al comité «revocar» un acuerdo ya aprobado ni acude a la tutela, porque tiene un recurso propio y eficaz.

## Segundo asunto: el divisorio con el departamento

**Problema jurídico.** ¿Es facultativa u obligatoria su intervención en un proceso civil en el que es parte un departamento?

**Norma.** En lo civil la regla general es intervenir **cuando sea necesario** (D. L. 262, art. 45; CGP, art. 46, num. 1). Pero el numeral 4 del art. 46 del CGP le asigna, **de manera obligatoria**, intervenir en los procesos en que sea parte **la Nación o una entidad territorial**. Como sujeto procesal especial puede interponer recursos, emitir conceptos, solicitar nulidades y pedir, aportar y controvertir pruebas (parágrafo).

**Valoración.** No hay nada que valorar para decidir si interviene: la ley ya lo decidió. Lo que sí valora es qué pedir: si el avalúo del lote es serio, si la venta en pública subasta protege el valor del bien público y si el departamento hace allanamientos o transacciones, caso en el cual debe rendir concepto (literal b), aunque ese concepto no vincule al juez.

**Decisión.** Interviene desde la notificación, revisa el avalúo y, si encuentra que subvalora el bien, lo controvierte y pide pruebas.

## Tercer asunto: el proyecto que usted redactó

**Problema jurídico.** ¿Está impedido y ante quién lo declara?

**Norma.** Ante la jurisdicción contenciosa, al agente se le aplican las causales de los jueces (CPACA, arts. 130 y 133), entre ellas haber dado consejo o concepto fuera de actuación judicial sobre las cuestiones materia del proceso (CGP, art. 141, num. 12). El trámite es el del art. 134: **escrito dirigido al juez** que conoce del asunto, que decide; si lo acepta, lo reemplaza quien le siga en orden numérico según su especialidad, y si es agente único se pide a la Procuraduría la designación.

**Valoración.** Redactar el proyecto del acto demandado es más que opinar: es haber participado en su formación. La causal se configura sin importar que usted lo hiciera como particular.

**Decisión.** Se declara impedido de inmediato, por escrito ante el juez administrativo, expresando la causal y los hechos. No espera a ser recusado y no acude a su superior: ese es el trámite civil (CGP, art. 45) y penal (Ley 906, art. 63), en el que además la actuación no se suspende.

## Lo que deja la semana

| Pregunta | Clave | Norma |
|---|---|---|
| ¿Intervengo? | Facultativa salvo que la ley la vuelva obligatoria | CGP, art. 46, nums. 1 y 4 |
| ¿Qué pido? | Lo que sostengan la prueba y la norma, no lo que quiera una parte | CP, art. 277, num. 7 |
| ¿Qué recurso? | El propio y eficaz: apelación del auto que aprueba la conciliación | CPACA, arts. 243 y 244 |
| ¿Estoy impedido? | Misma causal, distinto trámite según la jurisdicción | CPACA, art. 134; CGP, art. 45; Ley 906, art. 63 |

> Para recordarlo: **el agente no tiene cliente; tiene fines. Primero mira si la ley lo obliga, luego qué sostiene la prueba, después qué herramienta le da su jurisdicción y, siempre, si debe apartarse.**
''')]
