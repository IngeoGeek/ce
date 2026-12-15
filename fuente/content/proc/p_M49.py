# -*- coding: utf-8 -*-
"""Módulo M49 · Función preventiva, control de gestión y seguimiento de sentencias.
Fuentes leídas el 15 dic. 2026:
- Constitución, arts. 277 y 278: https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/constitucion_politica_1991_pr009.pdf
- Decreto Ley 262 de 2000, arts. 7, 24, 35, 37, 38, 39 y 40: https://cancilleria.gov.co/normograma/compilacion/docs/decreto_0262_2000.htm
- Resolución PGN 132 de 2014 (función preventiva y Sistema Integral de Prevención): https://apps.procuraduria.gov.co/normograma/compilacion/docs/resolucion_procuraduria_0132_2014.htm
- Resolución PGN 377 de 2022 (distribución de competencias de las delegadas; no toca la Res. 132): https://apps.procuraduria.gov.co/normograma/compilacion/docs/resolucion_procuraduria_0377_2022.htm
- Resolución PGN 161 de 2023 (cita la Res. 132 de 2014 como la que fortaleció el SIP), copia en normograma.com/keralty (no es sitio oficial; solo se usó como indicio de vigencia).
- Decreto 2591 de 1991, arts. 23, 27 y 52: https://cancilleria.gov.co/normograma/compilacion/docs/decreto_2591_1991.htm
- Ley 472 de 1998, arts. 17, 25, 27, 34, 41 y 42: https://cancilleria.gov.co/normograma/compilacion/docs/ley_0472_1998.htm
- CPACA, art. 192: https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr004.htm
- Corte Constitucional, SU-034 de 2018: https://www.corteconstitucional.gov.co/relatoria/2018/SU034-18.htm
- Corte Constitucional, C-103 de 2015: https://www.corteconstitucional.gov.co/relatoria/2015/c-103-15.htm
- Corte Constitucional, T-025 de 2004 (parte leída): https://www.corteconstitucional.gov.co/relatoria/2004/T-025-04.htm
Casos y textos propios. Fechas calculadas con tools/festivos.py."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

LIB = [
 LB("R132", "Resolución PGN 132 de 2014 (función preventiva y Sistema Integral de Prevención)", "Modelo de gestión de la función preventiva de la Procuraduría", "Procuraduría · Normograma",
    "https://apps.procuraduria.gov.co/normograma/compilacion/docs/resolucion_procuraduria_0132_2014.htm",
    [("Art. 3", "Función preventiva integral: todas las funciones misionales de la PGN tienen elementos preventivos, y los procesos misionales, estratégicos y de apoyo deben contribuir a la prevención."),
     ("Art. 4", "El Sistema Integral de Prevención (SIP) es el conjunto de titulares, operadores, normas, principios, mecanismos y herramientas con que se planea y ejerce la función preventiva."),
     ("Art. 5", "La función preventiva es la función misional con la que la entidad busca anticiparse y evitar hechos que afecten los derechos de las personas; comprende actuaciones con fines preventivos y de control de gestión."),
     ("Arts. 6 y 18", "El titular es el Procurador General, que la ejerce directamente o por medio de sus delegados y agentes; la orienta con políticas, el Plan Estratégico y otros mecanismos."),
     ("Art. 9", "Principios: flexibilidad (el operador escoge medios e instrumentos dentro de los procedimientos adoptados), racionalidad (medidas proporcionadas, ni insuficientes ni que excedan la competencia del operador), autonomía (la actuación preventiva es independiente de las demás funciones misionales), oportunidad, priorización (políticas del Procurador, plan estratégico, plan preventivo y magnitud de los riesgos), coordinación e integralidad."),
     ("Art. 10", "Lineamientos: focalización en la garantía de derechos, capacidad anticipatoria, énfasis en la vigilancia y el control de las políticas públicas, generación de valor público, impulso a las entidades y gestión de la información."),
     ("Art. 11", "Escenarios: anticipación (identificar riesgos y actuar para evitarlos), mitigación o restitución (cuando ya hubo vulneración, evitar que se propague o repita y restituir el derecho) y orientación (atender al público sobre el ejercicio de sus derechos)."),
     ("Arts. 12 a 16", "Reparto: primero el criterio territorial (lugar de los hechos) y luego el temático; residualmente conoce la Delegada para la Vigilancia Preventiva de la Función Pública; si varias dependencias pueden conocer, sigue la que lo asumió primero y las demás le remiten lo actuado; los conflictos entre procuradores provinciales los resuelve el regional, entre regionales o distritales el delegado preventivo y entre delegados la Viceprocuraduría. La radicación y el reparto se hacen en el sistema de información adoptado (art. 12, par. 2)."),
     ("Art. 17", "Actuación conjunta: cuando se necesita la colaboración de otras dependencias, la competente promueve el trabajo coordinado (mesas de trabajo, planeación conjunta) y las llamadas a colaborar no pueden eludirlo."),
     ("Arts. 22, 24 y 26", "Planeación en el Plan Estratégico, el Plan Preventivo y el Plan Operativo Anual de cada dependencia; medición con indicadores estandarizados; uso obligatorio de los sistemas de información adoptados por la entidad en todas las etapas.")],
    vig="Modificó la Resolución 490 de 2008, cuyo art. 1 creó el SIP. La página oficial no muestra notas de modificación; la Resolución 161 de 2023 la cita como la norma que fortaleció el SIP.", v=True),
 LB("D262P", "Decreto Ley 262 de 2000, funciones preventivas de las procuradurías delegadas (arts. 24 y 35)", "Vigilancia superior con fines preventivos y control de gestión", "Cancillería · Normograma",
    "https://cancilleria.gov.co/normograma/compilacion/docs/decreto_0262_2000.htm",
    [("Art. 24, num. 1", "Velar por el cumplimiento de las disposiciones constitucionales y legales y de las decisiones judiciales y administrativas."),
     ("Art. 24, num. 2", "Velar por el ejercicio diligente y eficiente de las funciones públicas y ejercer control de gestión; para ello exigen a servidores públicos y a particulares que cumplen funciones públicas la información que consideren necesaria."),
     ("Art. 24, num. 6", "Realizar visitas a entidades estatales o a particulares que cumplen funciones públicas, a solicitud de cualquier persona o de oficio, para proteger los recursos públicos y los principios de la función pública."),
     ("Art. 35", "Los procuradores delegados preparan, para aprobación del Procurador General, los conceptos que este debe emitir en los casos del art. 278 de la Constitución.")], v=True),
 LB("D262J", "Decreto Ley 262 de 2000, título de los procuradores judiciales", "Funciones de los procuradores judiciales", "Cancillería · Normograma",
    "https://cancilleria.gov.co/normograma/compilacion/docs/decreto_0262_2000.htm",
    [("Art. 38", "Funciones preventivas y de control de gestión de los procuradores judiciales: interponer acciones populares, de tutela, de cumplimiento, de nulidad de actos administrativos y de nulidad absoluta de contratos estatales, y las demás pertinentes, en defensa del orden jurídico, los derechos y el patrimonio público; intervenir en la tutela; las demás que asigne o delegue el Procurador General."),
     ("Art. 39", "Si el Procurador General les delega funciones disciplinarias por necesidades del servicio, los procuradores judiciales I tienen las competencias de los procuradores provinciales y los II, las de los regionales y distritales, en forma temporal o permanente."),
     ("Art. 40", "Además de intervenir, cumplen las funciones de protección y defensa de los derechos humanos que les asigne o delegue el Procurador General.")], v=True),
 LB("CPDER", "Constitución Política de 1991 (principios, derechos, mecanismos de protección, deberes y Ministerio Público)", "Funciones del Procurador", "Cancillería · Normograma",
    "https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/constitucion_politica_1991_pr009.pdf",
    [("Art. 277, nums. 1, 3, 5, 7 y 9", "Vigilar el cumplimiento de la Constitución, las leyes, las decisiones judiciales y los actos administrativos; defender los intereses de la sociedad; velar por el ejercicio diligente y eficiente de las funciones administrativas; intervenir en los procesos cuando sea necesario en defensa del orden jurídico, el patrimonio público o los derechos fundamentales; exigir a los funcionarios públicos y a los particulares la información que considere necesaria. Inciso final: la Procuraduría tiene atribuciones de policía judicial y puede interponer las acciones que considere necesarias."),
     ("Art. 278, nums. 3, 4 y 5", "Funciones que el Procurador General ejerce directamente: presentar proyectos de ley sobre materias de su competencia; exhortar al Congreso para que expida las leyes que aseguren la promoción, el ejercicio y la protección de los derechos humanos y exigir su cumplimiento; rendir concepto en los procesos de control de constitucionalidad.")], v=True),
 LB("D2591C", "Decreto 2591 de 1991 (reglamento de la acción de tutela)", "Cumplimiento del fallo de tutela", "Cancillería · Normograma",
    "https://cancilleria.gov.co/normograma/compilacion/docs/decreto_2591_1991.htm",
    [("Art. 23", "Si lo impugnado fue una omisión, el fallo ordena realizar el acto dentro de un plazo prudencial perentorio; si la autoridad no expide el acto en 48 horas, el juez puede disponer lo necesario para que el derecho se ejerza sin más requisitos.")], v=True),
 LB("L472", "Ley 472 de 1998", "Acciones populares: medidas, pacto, sentencia y desacato", "Cancillería · Normograma",
    "https://cancilleria.gov.co/normograma/compilacion/docs/ley_0472_1998.htm",
    [("Art. 25", "Medidas cautelares, de oficio o a petición de parte, antes de notificar la demanda o en cualquier estado del proceso, para prevenir un daño inminente o hacer cesar el causado."),
     ("Art. 27 (pacto)", "El juez revisa el pacto de cumplimiento en cinco días y puede corregir vicios de ilegalidad con el consentimiento de las partes; conserva la competencia para su ejecución y puede designar un auditor que vigile su cumplimiento; lo aprueba por sentencia."),
     ("Art. 34", "La sentencia fija un plazo prudencial para iniciar el cumplimiento y para culminar su ejecución; el juez conserva la competencia y puede conformar un comité de verificación integrado por el juez, las partes, la entidad pública encargada de velar por el derecho colectivo, el Ministerio Público y una organización no gubernamental afín."),
     ("Art. 41", "Desacato: multa hasta de cincuenta salarios mínimos mensuales, conmutable en arresto hasta de seis meses, impuesta por la misma autoridad mediante trámite incidental y consultada al superior, que decide en tres días si la revoca.")], v=True),
 LB("L1437P2", "Ley 1437 de 2011 (CPACA), parte segunda, reformada por la Ley 2080 de 2021", "Cumplimiento de sentencias por las entidades públicas", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr004.htm",
    [("Art. 192", "Si la sentencia impone una obligación distinta de pagar dinero, la autoridad adopta las medidas para cumplirla dentro de los 30 días siguientes a su comunicación; las condenas dinerarias se cumplen en un plazo máximo de 10 meses desde la ejecutoria, previa solicitud del beneficiario; las sumas líquidas causan intereses moratorios desde la ejecutoria, pero si en tres meses el beneficiario no presenta la solicitud, cesan hasta que la presente; el incumplimiento acarrea sanciones penales, disciplinarias, fiscales y patrimoniales.")],
    vig="La copia consultada no mostró reforma del art. 192 por la Ley 2080 de 2021.", v=True),
 LB("SU034", "Sentencia SU-034 de 2018 de la Corte Constitucional", "Incidente de desacato y cumplimiento del fallo de tutela", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2018/SU034-18.htm",
    [("Finalidad", "El desacato no busca castigar: su propósito es lograr el cumplimiento efectivo de la orden de tutela."),
     ("Responsabilidad subjetiva", "Antes de sancionar se valoran factores objetivos (imposibilidad, complejidad de la orden, capacidad institucional, plazo, estado de cosas inconstitucional) y subjetivos (dolo o culpa, acciones positivas de cumplimiento); no cabe sanción si la orden es imprecisa o si el obligado obró de buena fe sin oportunidad de cumplir."),
     ("Órdenes complejas", "El juez puede modular aspectos accesorios de tiempo, modo y lugar para hacer posible el cumplimiento; el superior, en la consulta, verifica el incumplimiento y la corrección de la sanción."),
     ("Juez del cumplimiento", "El juez de primera instancia debe procurar que se acate la orden, adoptar medidas para propiciar el cumplimiento y tramitar el desacato contra el renuente.")], v=True),
 LB("C103", "Sentencia C-103 de 2015 de la Corte Constitucional", "Función de advertencia de la Contraloría y prohibición de coadministración", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2015/c-103-15.htm",
    [("Subregla", "La Corte encontró contraria al art. 267 de la Constitución la función de advertencia del Contralor (Decreto Ley 267 de 2000, art. 5, num. 7): una advertencia formulada antes de terminar la actuación administrativa se vuelve control previo y una forma de coadministración o injerencia indebida en la gestión.")],
    nota="La sentencia trata del control fiscal; se usa aquí por analogía para explicar el límite de no coadministrar, no como regla de la Procuraduría.", v=True),
 LB("T025", "Sentencia T-025 de 2004 de la Corte Constitucional", "Estado de cosas inconstitucional de la población desplazada", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2004/T-025-04.htm",
    [("Decisión", "Declaró formalmente un estado de cosas inconstitucional respecto de toda la población desplazada, por causas estructurales (insuficiencia de recursos y precaria capacidad institucional), lo que dio lugar a órdenes complejas y a un seguimiento prolongado.")],
    nota="No se pudo leer la parte resolutiva completa; no se afirma aquí qué papel concreto se asignó a la Procuraduría.", v=True),
]

LECCIONES = [
 L('M49l1', 'La función preventiva: de dónde sale y quién la ejerce', '''
La Procuraduría no solo interviene en procesos y disciplina: también **previene**. La base está en el art. 277 de la Constitución: el Procurador, por sí o por medio de sus delegados y agentes, **vigila el cumplimiento** de la Constitución, las leyes, las **decisiones judiciales** y los actos administrativos (num. 1), **defiende los intereses de la sociedad** (num. 3), **vela por el ejercicio diligente y eficiente de las funciones administrativas** (num. 5) y **exige información** a funcionarios y particulares (num. 9). El inciso final le permite **interponer las acciones** que considere necesarias.

| Fuente | Qué aporta |
|---|---|
| CP, art. 277 | Vigilancia del cumplimiento, control de gestión, información |
| D. L. 262 de 2000, art. 24 | Delegadas: velar por decisiones judiciales, exigir información, **visitas** a entidades y a particulares que cumplen funciones públicas |
| D. L. 262, arts. 37 y 38 | Procuradores judiciales: funciones preventivas y de control de gestión; **acciones** populares, de tutela, de cumplimiento y de nulidad |
| Res. PGN 132 de 2014 | Modelo de gestión de la función preventiva y **Sistema Integral de Prevención (SIP)** |

**El SIP.** La Resolución 490 de 2008 lo creó (su art. 1 sigue en pie) y la **Resolución 132 de 2014** lo reorganizó. El SIP es el conjunto de titulares, operadores, normas, principios, mecanismos y herramientas con que se planea y ejerce la prevención (art. 4). La función preventiva busca **anticiparse y evitar** hechos que afecten derechos (art. 5). Su **titular** es el Procurador General, que la ejerce directamente o por sus delegados y agentes (arts. 6 y 18); el procurador judicial actúa como **operador preventivo** cuando se le asigna.

**Tres escenarios (art. 11):**
- **Anticipación:** identificar el riesgo y actuar antes del daño.
- **Mitigación o restitución:** el derecho ya se vulneró; se evita que se propague o se repita y se busca restituirlo.
- **Orientación:** atender a la persona que pregunta cómo ejercer sus derechos.

**Autonomía (art. 9):** la actuación preventiva es **independiente** de las demás funciones misionales. Si en una visita aparece una posible falta, la prevención no se suspende: se informa a quien tiene la competencia disciplinaria y se sigue vigilando.

> Para recordarlo: **la prevención vigila, pide información, visita y advierte; si no basta, se pasa a la acción judicial o a la disciplinaria, sin abandonar el seguimiento.**
''', rec='CP 277 nums. 1, 3, 5 y 9; D. L. 262 arts. 24, 37 y 38; Res. 132 de 2014 (SIP). Escenarios: anticipación, mitigación o restitución, orientación.', trampa='Creer que la función preventiva se suspende cuando aparece una posible falta disciplinaria: la Res. 132 la declara autónoma.', fuentes=['CPDER', 'D262P', 'D262J', 'R132']),
 L('M49l2', 'Instrumentos preventivos y el límite de no coadministrar', '''
**Instrumentos.** La Res. 132 no trae una lista cerrada: el operador escoge medios e instrumentos dentro de los procedimientos adoptados (**flexibilidad**, art. 9). Los que más usa el procurador judicial son:

| Instrumento | Base | Para qué |
|---|---|---|
| **Requerimiento de información** | CP 277-9; D. L. 262, art. 24-2 | Conocer la gestión antes de opinar |
| **Visita preventiva** | D. L. 262, art. 24-6 (entidades y particulares con funciones públicas) | Verificar en sitio, de oficio o a solicitud |
| **Mesa de trabajo** | Res. 132, art. 17 | Coordinar dependencias y entidades |
| **Recomendación o advertencia** | CP 277-5 | Señalar riesgos y pedir correctivos |
| **Seguimiento a políticas públicas** | Res. 132, art. 10 | Vigilar el ciclo de la política con indicadores |

**Principios que deciden casos (art. 9):** **racionalidad** (medidas proporcionadas: ni insuficientes ni que **excedan la competencia** del operador), **oportunidad** (iniciar con celeridad), **priorización** (políticas del Procurador, Plan Estratégico, Plan Preventivo y **magnitud de los riesgos**), **coordinación**.

**El límite: no coadministrar.** En lo leído no hay una norma de la PGN que use esa palabra. El límite se deduce de que ninguna autoridad ejerce funciones distintas de las que le atribuye la ley (CP, art. 121) y del principio de **racionalidad**, que excluye la medida que excede la competencia. El procurador **no aprueba pliegos, no escoge contratistas ni da visto bueno previo**: señala el riesgo, pide información y hace seguimiento; la decisión y la responsabilidad siguen en la entidad. La Corte usó la idea de coadministración en la **C-103 de 2015** para el control fiscal: la advertencia del Contralor, hecha antes de terminar la actuación administrativa, se volvía control previo e injerencia indebida. Sirve como analogía, no como regla de la Procuraduría.

**Registro (función 18).** La radicación y el reparto de los asuntos preventivos se hacen en el **sistema de información adoptado** (art. 12, par. 2) y ese sistema se usa en todas las etapas (art. 26). Sin registro no funcionan la primacía ni la coordinación entre dependencias.

**Reparto (arts. 12 a 16):** primero el lugar de los hechos, luego el tema; si varias dependencias pueden conocer, sigue **la que lo asumió primero** y las demás le remiten lo actuado.

> Para recordarlo: **el procurador advierte, no firma por la entidad; lo que no se registra no existe para el SIP.**
''', rec='Instrumentos: información, visita, mesa, recomendación, seguimiento. Racionalidad: ni insuficiente ni excesiva. No coadministrar: no aprobar ni escoger por la entidad.', trampa='Dar «visto bueno» previo a un pliego o a un contrato para «blindar» a la entidad: es coadministrar y excede la competencia.', fuentes=['R132', 'D262P', 'CPDER', 'C103']),
 L('M49l3', 'De la prevención a la acción: disciplinaria, judicial o seguimiento', '''
La pregunta típica del examen es **qué hacer con lo que se encontró**. Ordene así:

1. **¿Hay riesgo sin daño?** Escenario de anticipación: requerimiento, visita, mesa, recomendación.
2. **¿Hay daño o amenaza inminente a un derecho colectivo?** Acción popular (D. L. 262, art. 38; Ley 472). Antes de demandar se pide a la autoridad que adopte las medidas y se esperan **15 días** (CPACA, art. 144); se puede prescindir de ese paso ante el **inminente peligro de un perjuicio irremediable**, sustentándolo en la demanda. Se pueden pedir **medidas cautelares** (Ley 472, art. 25).
3. **¿Una autoridad no aplica una ley o un acto administrativo?** Acción de cumplimiento, previa **constitución en renuencia**: solicitud y **10 días** (Ley 393, art. 8). No procede si el derecho se protege por tutela ni para normas que **establecen gastos** (art. 9).
4. **¿Un derecho fundamental en riesgo?** Tutela (D. L. 262, art. 38).
5. **¿Una posible falta?** El procurador judicial I **no tiene competencia disciplinaria propia**: solo si el Procurador General se la **delega**, y entonces tiene las de los **procuradores provinciales** (art. 39). Sin delegación, informa a la dependencia competente.

| Situación | Error típico | Actuación ajustada |
|---|---|---|
| Puente a punto de caer | Programar visita para el otro trimestre | Acción popular con medida cautelar, sustentando el perjuicio irremediable |
| Alcaldía no responde requerimientos | Abrir indagación sin delegación | Reiterar e informar a la provincial competente |
| Ley que obliga a adoptar un plan, incumplida | Demandar sin renuencia | Pedir el cumplimiento y esperar 10 días |
| Norma que ordena construir y financiar una obra | Acción de cumplimiento | No procede (gasto); evaluar acción popular o seguimiento |

**Silla correcta.** El procurador no actúa como apoderado del ciudadano, ni como juez que ordena, ni como administrador que decide. Elige entre actuaciones válidas la **más ajustada** a su función y a la **proporcionalidad** (racionalidad).

> Para recordarlo: **riesgo → prevención; daño colectivo → popular; norma incumplida → cumplimiento con renuencia; falta → a quien tenga la competencia disciplinaria.**
''', rec='Popular: reclamación previa de 15 días salvo perjuicio irremediable. Cumplimiento: renuencia de 10 días; no para gastos. PJ I: disciplinario solo por delegación (art. 39).', trampa='Abrir una actuación disciplinaria sin delegación, o demandar en acción popular sin reclamación previa cuando no hay perjuicio irremediable.', fuentes=['D262J', 'L472', 'L1437P2', 'L393']),
 L('M49l4', 'Seguimiento al cumplimiento de sentencias y participación normativa', '''
**Función 8: que las sentencias se cumplan.** El art. 277-1 de la Constitución manda vigilar el cumplimiento de las **decisiones judiciales**, y el D. L. 262 (art. 24-1) lo repite para las delegadas.

**Tutela.** El fallo se cumple **sin demora**; si en 48 horas no se cumple, el juez se dirige al superior y luego abre proceso contra este (D. 2591, art. 27). El juez **conserva la competencia hasta que el derecho esté completamente restablecido**. El desacato se tramita como **incidente** y se consulta al superior (art. 52). La **SU-034 de 2018** fijó subreglas: el desacato **busca el cumplimiento**, no el castigo; la responsabilidad es **subjetiva** (se valoran imposibilidad, complejidad de la orden, capacidad institucional, buena fe y acciones de cumplimiento); en órdenes complejas el juez puede **modular** tiempo, modo y lugar. Las órdenes estructurales, como las que siguieron a la **T-025 de 2004** (estado de cosas inconstitucional de la población desplazada), exigen seguimiento prolongado con datos verificables.

**Acción popular (Ley 472).** El juez conserva la competencia para la ejecución, fija un **plazo prudencial** y puede conformar un **comité de verificación** del que hace parte el **Ministerio Público** (art. 34). En el pacto de cumplimiento puede designar un **auditor** (art. 27). Desacato: multa hasta **50 SMMLV**, conmutable en arresto hasta seis meses, consultada al superior, que decide en **tres días** (art. 41).

**Condenas contra entidades (CPACA, art. 192).**

| Obligación | Plazo | Detalle |
|---|---|---|
| Distinta de pagar dinero | 30 días desde la comunicación | Adoptar las medidas |
| Pagar dinero | Máximo **10 meses** desde la ejecutoria | Previa solicitud del beneficiario |
| Intereses | Desde la ejecutoria | Cesan si en **3 meses** no se pide el pago, hasta que se pida |

El incumplimiento acarrea sanciones penales, disciplinarias, fiscales y patrimoniales.

**Función 16: proyectos de ley y mesas.** **Presentar proyectos de ley**, **exhortar al Congreso** y **rendir concepto** en el control de constitucionalidad son funciones que el Procurador General ejerce **directamente** (CP, art. 278, nums. 3 a 5); los delegados preparan esos conceptos para su aprobación (D. L. 262, art. 35). El procurador judicial aporta insumos técnicos por el conducto institucional y participa en mesas cuando se le asigna, sin hablar a nombre de la entidad.

> Para recordarlo: **el juez decide si se cumplió; el procurador vigila, documenta y pide medidas. El proyecto de ley y el concepto de constitucionalidad son del Procurador General.**
''', rec='Tutela: juez competente hasta restablecer el derecho; desacato busca cumplimiento (SU-034/18). Popular: comité de verificación con MP; desacato hasta 50 SMMLV. CPACA 192: 30 días y 10 meses.', trampa='Pedir sanción por desacato a quien obró de buena fe ante una orden compleja imposible de cumplir en el plazo, o presentar un proyecto de ley a nombre propio.', fuentes=['D2591C', 'SU034', 'L472', 'L1437P2', 'CPDER', 'D262P', 'T025']),
]

MAPA = T('Función preventiva y seguimiento de sentencias',
  T('!Fundamentos', 'CP 277 nums. 1, 3, 5 y 9', 'D. L. 262 arts. 24, 37 y 38', 'Res. 132 de 2014: SIP'),
  T('!Instrumentos', 'Requerimiento de información', 'Visita preventiva', 'Mesa de trabajo', 'Seguimiento a políticas'),
  T('!Límites', 'Racionalidad: ni insuficiente ni excesiva', 'No coadministrar', 'Disciplinario solo por delegación (art. 39)'),
  T('!Escalar', 'Acción popular (CPACA 144)', 'Cumplimiento (renuencia)', 'Tutela'),
  T('!Sentencias', 'Tutela: art. 27 y SU-034', 'Popular: comité de verificación', 'CPACA 192: 30 días y 10 meses'))

QS1 = [
 MQ('M49q01', 'La Procuradora 21 Judicial I Ambiental y Agraria de Yopal recibe en febrero de 2027 una nota de prensa según la cual la planta de tratamiento de aguas residuales de un municipio de Casanare funciona a medias desde hace un año. No hay quejas de la comunidad ni reportes de daño a la fuente receptora. El alcalde es nuevo y el periódico que publicó la nota tiene una disputa con él. La procuradora quiere incluir el asunto en su programa preventivo.',
   'De acuerdo con el artículo 277 de la Constitución, el Decreto Ley 262 de 2000 y la Resolución PGN 132 de 2014, el primer paso más ajustado de la procuradora es',
  ('requerir información técnica al municipio y a la autoridad ambiental y programar una visita con objetivos verificables, porque se trata de un riesgo por establecer', 'Correcto. Escenario de anticipación: CP 277-9 y D. L. 262, art. 24 (información y visitas); racionalidad de la Res. 132.'),
  [('presentar de inmediato una acción popular con medida cautelar, porque la nota de prensa basta para demostrar la amenaza al derecho colectivo al ambiente sano', 'Desproporcionada: no hay prueba del daño ni de un perjuicio irremediable y falta la reclamación previa del art. 144 del CPACA.'),
   ('ordenar al alcalde contratar la rehabilitación de la planta con un operador especializado, porque la función preventiva permite impartir órdenes de gestión', 'Coadministración: el procurador no decide ni contrata por la entidad; excede su competencia.'),
   ('archivar la información sin actuar, porque la disputa entre el medio y el alcalde le resta toda credibilidad a la noticia publicada en el periódico', 'Inacción: la fuente puede ser parcial, pero el riesgo se verifica pidiendo información; el dato del conflicto es de relleno.')],
  'Constitución, art. 277, nums. 1, 5 y 9; Decreto Ley 262 de 2000, art. 24, nums. 2 y 6; Resolución PGN 132 de 2014, arts. 9 y 11', lib='R132', d=3, b=5, f='mejor', r='Riesgo por establecer: primero información y visita planeada, no demanda ni órdenes.'),

 MQ('M49q02', 'El Procurador 4 Judicial I para Asuntos Administrativos de Tunja visita el 8 de febrero de 2027 un puente peatonal que usan cada día cerca de 600 estudiantes. Un informe del cuerpo de bomberos, que el municipio tiene desde noviembre, dice que dos vigas están fisuradas y recomienda cerrarlo «de inmediato». El municipio respondió que lo incluirá en el plan de obras de 2028. Las clases empiezan el lunes siguiente. El puente fue construido en 1998.',
   'Frente al artículo 144 del CPACA y la Ley 472 de 1998, la actuación más ajustada del procurador judicial es',
  ('presentar la acción popular sin esperar los 15 días de la reclamación previa, sustentando el perjuicio irremediable y pidiendo medidas cautelares', 'Correcto. El art. 144 permite prescindir de la reclamación ante el inminente peligro de un perjuicio irremediable, que debe sustentarse; Ley 472, art. 25 (cautelares).'),
  [('enviar la reclamación previa al alcalde y esperar los 15 días antes de demandar, porque ese requisito no admite excepciones en las acciones populares', 'Aplica la regla general donde rige la excepción del perjuicio irremediable.'),
   ('incluir el puente en el programa preventivo de visitas del siguiente trimestre, porque la función preventiva siempre antecede a la acción judicial', 'Inacción frente a un riesgo inminente: la oportunidad y la racionalidad exigen una medida suficiente.'),
   ('ordenar directamente al alcalde el cierre del puente mediante una advertencia vinculante, porque la Procuraduría tiene atribuciones de policía judicial', 'El procurador no ordena el cierre: la policía judicial no lo convierte en administrador; el juez decreta la cautela.')],
  'CPACA, art. 144; Ley 472 de 1998, arts. 2 y 25; Decreto Ley 262 de 2000, art. 38', lib='L472', d=3, b=5, f='contrastado', r='Peligro inminente y probado: acción popular directa con cautela, sustentando el perjuicio irremediable.'),

 MQ('M49q03', 'En una mesa de trabajo convocada por la Procuraduría 37 Judicial I de Ibagué sobre el transporte escolar rural, la procuradora recomendó al departamento contratar rutas por lotes veredales. El departamento, con estudios técnicos, prefirió un convenio con los municipios, figura permitida por la ley, y en marzo de 2027 las rutas ya operan con cobertura del 92 %. Un concejal pide a la procuradora «sancionar al secretario por desobedecer a la Procuraduría».',
   'Según la Resolución PGN 132 de 2014 y el artículo 277, numeral 5, de la Constitución, frente a la petición del concejal la procuradora debe',
  ('continuar el seguimiento con indicadores de cobertura y calidad, porque la recomendación preventiva no sustituye la decisión legal y motivada de la entidad', 'Correcto. La entidad decide dentro de su competencia; el procurador vigila resultados (Res. 132, arts. 9, 10 y 24).'),
  [('informar a la dependencia disciplinaria para que investigue al secretario, porque apartarse de una recomendación preventiva es una falta', 'Razón legal falsa: la recomendación no es una orden; elegir otra alternativa legal no es una falta.'),
   ('exigir que se rescinda el convenio y se contrate por lotes, porque la recomendación de la mesa de trabajo obliga a la entidad una vez fue comunicada', 'Coadministración: la recomendación no obliga a escoger la alternativa del procurador.'),
   ('presentar una acción de cumplimiento contra el departamento, porque la recomendación de la Procuraduría equivale a un acto administrativo incumplido', 'La recomendación no es norma ni acto administrativo de la entidad; no hay objeto para la acción de cumplimiento.')],
  'Constitución, art. 277, num. 5; Resolución PGN 132 de 2014, arts. 9, 10 y 24', lib='R132', d=3, b=5, f='quepasa', r='Recomendar no es ordenar: si la entidad elige otra vía legal, se vigilan resultados.'),

 MQ('M49q04', 'El Procurador 9 Judicial I para Asuntos Administrativos de Florencia requirió el 2 de febrero de 2027 a una alcaldía información sobre el manejo de los recursos del programa de alimentación escolar. Reiteró el 3 de marzo. A mayo no hay respuesta. El procurador no tiene funciones disciplinarias delegadas. El alcalde publicó en redes que «la Procuraduría no es superior suya». El programa atiende a 4.000 niños.',
   'De acuerdo con el artículo 277, numeral 9, de la Constitución y el artículo 39 del Decreto Ley 262 de 2000, lo más ajustado es que el procurador',
  ('ponga la renuencia en conocimiento de la procuraduría provincial competente y siga con el seguimiento preventivo por otros medios, como la visita', 'Correcto. La PGN puede exigir información, pero el PJ I sin delegación no tiene competencia disciplinaria; informa a quien la tiene y no abandona la prevención.'),
  [('abra él mismo una indagación disciplinaria contra el alcalde, porque la omisión de responder a la Procuraduría le da competencia disciplinaria inmediata', 'Competencia ajena: solo con delegación del art. 39 tendría las competencias de un provincial.'),
   ('archive el requerimiento, porque el alcalde es de elección popular y la Procuraduría solo puede pedirle información por medio del concejo', 'Falso: el art. 277 permite exigir información a funcionarios, incluidos los de elección popular.'),
   ('presente una acción de cumplimiento para que el juez ordene responder, porque el requerimiento de información es un acto con fuerza material de ley', 'El requerimiento no es una norma con fuerza material de ley; la vía es la disciplinaria por quien sea competente.')],
  'Constitución, art. 277, nums. 6 y 9; Decreto Ley 262 de 2000, arts. 24, num. 2, y 39', lib='D262J', d=3, b=4, f='quien', r='Sin delegación, el PJ I informa a la provincial; no disciplina por su cuenta.'),

 MQ('M49q05', 'El mismo Procurador 9 Judicial I de Florencia del caso anterior tiene ahora, por resolución del Procurador General motivada en necesidades del servicio, funciones disciplinarias delegadas de manera permanente. La alcaldía sigue sin responder los requerimientos de información sobre el programa de alimentación escolar, reiterados en febrero y marzo de 2027. Un funcionario de la alcaldía le dice que «solo responden a la procuraduría provincial».',
   'Con la delegación de funciones disciplinarias prevista en el artículo 39 del Decreto Ley 262 de 2000, el procurador judicial I',
  ('puede adelantar la actuación disciplinaria con las competencias de un procurador provincial, porque la delegación se las asigna en forma permanente', 'Correcto. Art. 39: los PJ I con delegación tienen las competencias de los provinciales, temporal o permanentemente.'),
  [('debe remitir el asunto a la procuraduría provincial, porque la delegación solo le permite intervenir en procesos judiciales y no tramitar asuntos disciplinarios', 'Desconoce el contenido de la delegación del art. 39.'),
   ('tiene las competencias de un procurador regional, porque la delegación de funciones disciplinarias siempre se hace al nivel superior del territorio', 'Las de regional son para los procuradores judiciales II, no para los I.'),
   ('debe pedir autorización previa al alcalde para iniciar la actuación, porque los mandatarios de elección popular solo responden ante el concejo municipal', 'Razón falsa: la PGN vigila la conducta de los servidores de elección popular (CP 277-6).')],
  'Decreto Ley 262 de 2000, art. 39; Constitución, art. 277, num. 6', lib='D262J', d=3, b=4, f='contrastado', r='Con delegación, el PJ I actúa con las competencias de un provincial; el PJ II, de regional.'),

 MQ('M49q06', 'En Montería, el secretario de infraestructura invita a la Procuradora 124 Judicial I para Asuntos Administrativos a una mesa de trabajo y le pide «aprobar» el pliego de condiciones de una licitación para un hospital antes de publicarlo, «para que después nadie nos investigue». El borrador exige experiencia en tres obras hospitalarias en los últimos dos años. El presupuesto oficial es de 38.000 millones de pesos y el diseño lo hizo una universidad pública.',
   'Según el artículo 121 de la Constitución y el principio de racionalidad de la Resolución PGN 132 de 2014, la procuradora debe',
  ('abstenerse de aprobar el pliego y advertir por escrito los riesgos que observe, porque la decisión y la responsabilidad siguen en la entidad', 'Correcto. Advertir riesgos es preventivo; aprobar es coadministrar y excede la competencia del operador.'),
  [('aprobar el pliego si lo encuentra ajustado, porque el visto bueno de la Procuraduría excluye la responsabilidad disciplinaria de los firmantes', 'Coadministración y razón falsa: ningún visto bueno exonera a los responsables.'),
   ('negarse a hacer cualquier observación sobre el pliego, porque la función preventiva solo se ejerce después de adjudicado y ejecutado el contrato', 'Inacción y razón falsa: la prevención es anticipación (Res. 132, art. 11).'),
   ('redactar ella misma un nuevo pliego con requisitos menos restrictivos, porque la Procuraduría ejerce el control previo de la contratación estatal', 'La PGN no tiene control previo ni redacta pliegos: sustituiría a la administración.')],
  'Constitución, art. 121; Resolución PGN 132 de 2014, arts. 9 y 11; Corte Constitucional, C-103 de 2015 (por analogía)', lib='R132', d=3, b=5, f='mejor', r='Advertir sí; aprobar o redactar por la entidad, no.'),

 MQ('M49q07', 'El Procurador 15 Judicial I Penal de Riohacha, con funciones preventivas asignadas, arma en enero de 2027 su plan operativo de visitas. Tiene cupo para dos visitas en el trimestre y seis propuestas: dos sobre cárceles con hacinamiento grave y riesgo sanitario, una sobre la cafetería de un juzgado, una pedida por un concejal opositor, otra por un medio nacional y otra sobre un archivo con humedad. El plan preventivo nacional prioriza a las personas privadas de la libertad.',
   'Conforme al principio de priorización del artículo 9 de la Resolución PGN 132 de 2014, para las dos visitas el procurador debe escoger',
  ('las dos cárceles con hacinamiento y riesgo sanitario, porque se priorizan las políticas institucionales y la magnitud de los riesgos', 'Correcto. Art. 9: priorización según políticas del Procurador, plan estratégico, plan preventivo y magnitud de los riesgos.'),
  [('las dos solicitudes más antiguas, porque la Resolución 132 ordena atender los asuntos preventivos estrictamente por orden de llegada', 'Criterio que la resolución no prevé.'),
   ('la del concejal y la del medio nacional, porque las peticiones de autoridades y de la prensa tienen prelación en el programa preventivo', 'La visibilidad o el origen político no son criterio de priorización.'),
   ('la cafetería y el archivo, porque las visitas deben empezar por las dependencias de la Rama Judicial más cercanas al despacho del procurador', 'La cercanía no es criterio; se ignoran los riesgos mayores.')],
  'Resolución PGN 132 de 2014, arts. 9 y 22', lib='R132', d=2, b=4, f='mejor', r='Priorizar: políticas del Procurador, planes y magnitud del riesgo.'),

 MQ('M49q08', 'En marzo de 2027 la Procuraduría Provincial de Sogamoso abre una actuación preventiva sobre el cierre de un centro de salud rural. Tres semanas después, la Procuraduría 33 Judicial I Administrativa de Tunja recibe una queja por los mismos hechos y, sin consultar el sistema, cita a una mesa de trabajo. La gerente de la ESE pregunta a cuál de las dos debe entregar la información, porque ya recibió dos requerimientos distintos.',
   'De acuerdo con los artículos 12, 15 y 26 de la Resolución PGN 132 de 2014, la solución correcta es que',
  ('siga la provincial, que asumió primero, y la judicial le remita lo actuado, coordinando su apoyo si hace falta, porque rige la primacía', 'Correcto. Art. 15: conoce la que asumió primero y las demás le remiten sus actuaciones; art. 17 permite la actuación conjunta.'),
  [('siga la procuraduría judicial, porque los procuradores judiciales prevalecen siempre sobre las procuradurías provinciales en materia preventiva', 'No existe esa prevalencia en la resolución.'),
   ('el asunto pase a la Delegada para la Vigilancia Preventiva de la Función Pública, porque hay dos dependencias que se disputan el mismo caso', 'La competencia residual (art. 14) opera cuando no se puede asignar por los criterios, no cuando una ya asumió.'),
   ('ambas sigan con actuaciones separadas, porque la autonomía de la función preventiva permite que cada dependencia trabaje sin coordinación', 'Confunde la autonomía frente a otras funciones con la duplicidad; rige la primacía.')],
  'Resolución PGN 132 de 2014, arts. 12 a 17 y 26', lib='R132', d=3, b=4, f='quien', r='Dos dependencias, un asunto: sigue la que asumió primero; las demás remiten.'),

 MQ('M49q09', 'La Procuradora 52 Judicial I Ambiental de Santa Marta hizo en abril de 2027 una visita preventiva a un relleno sanitario, levantó un acta y envió recomendaciones al operador por correo electrónico. No registró la actuación en el sistema de información de la entidad «porque era algo informal». En junio, otra dependencia abre una actuación por los mismos hechos sin saber de la visita. La procuradora tiene 14 asuntos activos.',
   'A la luz de los artículos 12, parágrafo 2, y 26 de la Resolución PGN 132 de 2014, la falla y su corrección consisten en que',
  ('debió radicar y registrar la actuación en el sistema adoptado, porque la radicación, el reparto y el seguimiento preventivo se gestionan allí', 'Correcto. Art. 12, par. 2 y art. 26: el sistema de información se usa en todas las etapas.'),
  [('debió pedir autorización al operador del relleno para registrar la visita, porque el sistema de información exige el consentimiento del vigilado', 'Requisito inexistente.'),
   ('no había falla alguna, porque las visitas preventivas son informales y solo se registran cuando terminan en una acción judicial o disciplinaria', 'Razón falsa: todas las etapas se registran.'),
   ('la otra dependencia debió archivar su actuación sin más, porque la primera visita, aunque no registrada, otorga competencia exclusiva', 'Sin registro no se puede aplicar la primacía; además, se remite lo actuado, no se archiva sin más.')],
  'Resolución PGN 132 de 2014, arts. 12, 15 y 26', lib='R132', d=2, b=3, f='quepasa', r='Lo que no se registra no existe para el SIP.'),

 MQ('M49q10', 'Un juez de Pereira tuteló en enero de 2027 el derecho a la salud de una mujer con cáncer y ordenó a la EPS entregar tres medicamentos en 48 horas. La EPS entregó dos. El juez abrió desacato, lo archivó en marzo «porque hubo cumplimiento parcial» y no dijo nada del tercer medicamento. La paciente acude al Procurador 18 Judicial II, delegado para intervenir en tutela. La EPS dice que el expediente «ya está cerrado».',
   'De acuerdo con el artículo 27 del Decreto 2591 de 1991 y la sentencia SU-034 de 2018, el procurador judicial debe',
  ('pedir al juez de primera instancia que adopte las medidas necesarias para el cumplimiento total, porque conserva la competencia hasta restablecer el derecho', 'Correcto. Art. 27: el juez mantiene la competencia hasta el restablecimiento completo; la SU-034 le asigna procurar el cumplimiento.'),
  [('presentar una nueva tutela por el tercer medicamento, porque el archivo del desacato hizo tránsito a cosa juzgada sobre el cumplimiento de la orden', 'El archivo del desacato no extingue la orden ni la competencia del juez; una nueva tutela sería innecesaria.'),
   ('aceptar el archivo, porque el cumplimiento parcial de una orden de tutela libera al obligado cuando el juez ya cerró el incidente de desacato', 'Razón falsa: la orden se cumple completa.'),
   ('ordenar él mismo a la EPS la entrega en 48 horas, porque el Ministerio Público asume la ejecución de los fallos de tutela una vez archivado el desacato', 'Silla equivocada: el MP pide; el juez ordena.')],
  'Decreto 2591 de 1991, art. 27; Corte Constitucional, SU-034 de 2018', lib='SU034', d=3, b=5, f='quesigue', r='Desacato archivado no es orden cumplida: el juez sigue siendo competente.'),

 MQ('M49q11', 'En Cúcuta, un juez sancionó por desacato al director de una entidad nacional que debía, en 30 días, reubicar a 120 familias en un plan de vivienda. Está probado que el director pidió recursos, abrió el proceso de selección y ya entregó 45 soluciones, y que la obra tiene un retraso por un derrumbe certificado. El expediente sube en consulta. La Procuradora 98 Judicial II interviene. El director lleva cuatro meses en el cargo.',
   'Con base en el artículo 52 del Decreto 2591 de 1991 y las subreglas de la sentencia SU-034 de 2018, la intervención más ajustada en la consulta es pedir',
  ('que se revoque la sanción y se module el plazo para cumplir lo restante, porque hubo buena fe y acciones de cumplimiento ante una orden compleja', 'Correcto. Responsabilidad subjetiva y posibilidad de modular tiempo, modo y lugar en órdenes complejas (SU-034).'),
  [('que se confirme la sanción, porque el desacato es objetivo y basta constatar que no se cumplió la orden dentro de los 30 días fijados en el fallo', 'Desconoce la responsabilidad subjetiva que exige la SU-034.'),
   ('que se aumente la sanción al máximo legal, porque el retraso por un derrumbe no exime a la entidad de las obligaciones fijadas en sentencia', 'Ignora las pruebas de buena fe e imposibilidad.'),
   ('que se declare la nulidad del fallo de tutela, porque una orden de reubicación de 120 familias excede lo que puede decidirse en un desacato', 'En el desacato no se reabre el fallo; la consulta revisa la sanción.')],
  'Decreto 2591 de 1991, arts. 27 y 52; Corte Constitucional, SU-034 de 2018', lib='SU034', d=3, b=5, f='mejor', r='Desacato: se mira la conducta; ante orden compleja y buena fe, modular y no castigar.'),

 MQ('M49q12', 'El mismo caso de Cúcuta, con un hecho distinto: el director nunca pidió recursos, no respondió los tres requerimientos del juez, no abrió ningún proceso de selección y no entregó ninguna solución de vivienda en los seis meses siguientes al fallo. No hubo derrumbes ni otra causa de imposibilidad. El expediente sube en consulta y la Procuradora 98 Judicial II interviene. Las 120 familias siguen en zona de riesgo.',
   'Con base en el artículo 52 del Decreto 2591 de 1991 y la sentencia SU-034 de 2018, la intervención más ajustada en la consulta es pedir',
  ('que se confirme la sanción y que el juez siga adoptando medidas para el cumplimiento, porque hay renuencia culposa sin causa que la justifique', 'Correcto. Concurren incumplimiento y culpa; la sanción es medio para lograr el cumplimiento, que sigue siendo el fin.'),
  [('que se revoque la sanción, porque la complejidad de toda orden de vivienda impide en cualquier caso imputar responsabilidad subjetiva al director', 'Generaliza la excepción: aquí no hay prueba de imposibilidad ni de gestiones.'),
   ('que se confirme la sanción y se archive el asunto, porque con la imposición del arresto y la multa queda satisfecho el fallo de tutela', 'La sanción no sustituye el cumplimiento; el juez conserva la competencia (art. 27).'),
   ('que se sustituya la sanción por una recomendación preventiva, porque el Ministerio Público prefiere los instrumentos preventivos a los judiciales', 'Silla equivocada: en la consulta se decide sobre el desacato; la prevención no reemplaza al juez.')],
  'Decreto 2591 de 1991, arts. 27 y 52; Corte Constitucional, SU-034 de 2018', lib='SU034', d=3, b=5, f='contrastado', r='Sin gestiones ni imposibilidad: confirmar la sanción y seguir exigiendo el cumplimiento.'),

 MQ('M49q13', 'Una sentencia de acción popular de 2026 ordenó a un municipio de Magangué construir un sistema de acueducto veredal en 18 meses y conformó un comité de verificación. A los 12 meses no se ha contratado el diseño y el comité no se reúne desde la sentencia. El Procurador 7 Judicial I para Asuntos Administrativos es miembro del comité. Un líder comunal le pide «demandar otra vez».',
   'De acuerdo con los artículos 34 y 41 de la Ley 472 de 1998, la actuación más ajustada del procurador es',
  ('pedir al juez que convoque el comité, informarle el atraso con pruebas y, si persiste, solicitar el incidente de desacato contra el obligado renuente', 'Correcto. El juez conserva la competencia, el MP integra el comité y el desacato procede ante el incumplimiento.'),
  [('presentar una nueva acción popular por los mismos hechos, porque la sentencia anterior perdió eficacia al no reunirse el comité de verificación', 'La sentencia sigue vigente; la vía es su cumplimiento, no un nuevo proceso.'),
   ('esperar a que venzan los 18 meses, porque antes del plazo fijado en la sentencia no cabe ninguna actuación del Ministerio Público ni del juez', 'Inacción: el seguimiento se hace durante el plazo y el atraso ya es evidente.'),
   ('imponer él mismo una multa al alcalde, porque el Ministerio Público integra el comité de verificación con facultades sancionatorias', 'El desacato lo impone el juez por trámite incidental; el comité no sanciona.')],
  'Ley 472 de 1998, arts. 34 y 41; Constitución, art. 277, num. 1', lib='L472', d=3, b=5, f='quesigue', r='Popular incumplida: comité, informe al juez y desacato; no otra demanda.'),

 MQ('M49q14', 'En la audiencia de pacto de cumplimiento de una acción popular por vertimientos a una quebrada en Caucasia, la empresa demandada propone «hacer lo posible por mejorar la planta en el corto plazo». No hay cronograma, metas ni responsable, y nadie vigilará el acuerdo. La Procuradora 30 Judicial I Ambiental asiste. El apoderado del actor está de acuerdo «para terminar rápido». La empresa tiene 300 empleados en el municipio.',
   'Según el artículo 27 de la Ley 472 de 1998, que hace obligatoria su intervención en la audiencia, lo que corresponde a la procuradora es',
  ('pedir obligaciones concretas con metas, plazos y responsables y la designación de un auditor, porque el juez revisa el pacto y puede vigilarlo así', 'Correcto. Art. 27: intervención obligatoria del MP; el juez revisa el pacto en cinco días y puede designar un auditor.'),
  [('aceptar el pacto como fue propuesto, porque basta el acuerdo entre el actor y la demandada para que el juez lo apruebe sin revisarlo', 'Falso: el juez revisa la legalidad y el MP vela por el derecho colectivo.'),
   ('retirarse de la audiencia, porque la intervención del Ministerio Público en el pacto de cumplimiento es facultativa y solo procede si la pide el actor', 'Falso: su intervención es obligatoria.'),
   ('pedir el cierre inmediato de la empresa como condición del pacto, porque el Ministerio Público fija el contenido de los pactos de cumplimiento', 'Desproporcionado y silla equivocada: el MP propone y vigila; no impone el contenido.')],
  'Ley 472 de 1998, art. 27', lib='L472', d=3, b=5, f='mejor', r='Pacto sin metas no protege: obligaciones verificables y auditor.'),
]

QS2 = [
 MQ('M49q15', 'Un municipio de Valledupar fue condenado a pagar 380 millones de pesos por reparación directa. La sentencia quedó ejecutoriada el 20 de enero de 2027 y el beneficiario presentó la solicitud de pago con todos los documentos el 15 de febrero. El 1 de diciembre de 2027 el Procurador 46 Judicial I para Asuntos Administrativos, que hace seguimiento a la condena, constata que no se ha pagado. El tesorero alega que «el plazo se cuenta desde la solicitud».',
   'De acuerdo con el artículo 192 del CPACA y el artículo 62 de la Ley 4 de 1913, el procurador debe concluir que',
  ('el plazo de diez meses venció el 22 de noviembre de 2027 y los intereses moratorios se causan desde el 20 de enero de 2027', 'Correcto. Diez meses desde la ejecutoria (20 nov., sábado, se corre al lunes 22); la solicitud llegó en los tres meses, así que los intereses corren sin pausa desde la ejecutoria.'),
  [('el plazo de diez meses vence el 15 de diciembre de 2027, porque se cuenta desde la fecha en que el beneficiario radicó la solicitud de pago', 'El plazo corre desde la ejecutoria, no desde la solicitud.'),
   ('el plazo vence el 20 de julio de 2028, porque las condenas dinerarias contra entidades territoriales se pagan dentro de los dieciocho meses', 'Plazo inexistente en el art. 192 del CPACA.'),
   ('el plazo venció el 20 de noviembre de 2027 y los intereses solo se causan desde ese día, porque antes no había mora de la entidad', 'Los intereses corren desde la ejecutoria, y el vencimiento en sábado se corre al primer día hábil.')],
  'CPACA, art. 192; Ley 4 de 1913, art. 62', lib='L1437P2', d=3, b=3, f='calculo', r='Condena dineraria: 10 meses desde la ejecutoria; intereses desde la ejecutoria si se pide en 3 meses.'),

 MQ('M49q16', 'El mismo caso de Valledupar, con un hecho distinto: la sentencia quedó ejecutoriada el 20 de enero de 2027, pero el beneficiario solo presentó la solicitud de pago el 15 de julio de 2027, porque estuvo fuera del país. El Procurador 46 Judicial I hace seguimiento y la alcaldía le pide un concepto sobre los intereses que debe liquidar. El monto de la condena no cambia.',
   'Según el artículo 192 del CPACA, en la liquidación de los intereses moratorios de esta condena que vigila el procurador',
  ('se causan del 20 de enero al 20 de abril de 2027, cesan hasta el 15 de julio y se reanudan desde esa fecha, porque la solicitud llegó tarde', 'Correcto. Si en tres meses no se presenta la solicitud, cesa la causación de intereses hasta que se presente.'),
  [('no se causa ningún interés, porque el beneficiario que no pide el pago en tres meses pierde para siempre el derecho a los intereses moratorios', 'No se pierden: solo cesan mientras no se presente la solicitud.'),
   ('se causan sin interrupción desde el 20 de enero de 2027, porque los intereses moratorios corren desde la ejecutoria sin importar la solicitud', 'Desconoce la cesación por no pedir el pago en tres meses.'),
   ('se causan solo desde el 15 de julio de 2027, porque la mora de la entidad empieza el día en que el beneficiario radica la solicitud de pago', 'Los tres primeros meses sí causan intereses.')],
  'CPACA, art. 192', lib='L1437P2', d=3, b=4, f='contrastado', r='Tres meses sin pedir el pago: los intereses se detienen hasta la solicitud.'),

 MQ('M49q17', 'El Tribunal Administrativo del Huila ordenó a una entidad departamental, en sentencia ejecutoriada, expedir el acto que reconoce una prima a 60 docentes. La sentencia se comunicó a la entidad el lunes 5 de abril de 2027. La Procuradora 89 Judicial I de Garzón hace seguimiento. La entidad afirma que tiene «diez meses, como en toda condena». La prima se pagará después con el presupuesto de 2028.',
   'Conforme al artículo 192 del CPACA y al cómputo en días hábiles de la Ley 4 de 1913, la entidad debía adoptar las medidas para cumplir a más tardar el',
  ('18 de mayo de 2027, porque las obligaciones distintas de pagar se cumplen en 30 días hábiles contados desde la comunicación', 'Correcto. Treinta días hábiles desde el día siguiente al 5 de abril, descontando el festivo del 1 de mayo (sábado no cuenta) y el lunes 10 de mayo.'),
  [('5 de mayo de 2027, porque los 30 días del artículo 192 son calendario y se cuentan desde el día siguiente a la comunicación del fallo', 'Los plazos de días se cuentan hábiles (Ley 4 de 1913, art. 62).'),
   ('5 de febrero de 2028, porque toda condena contra entidades públicas, dineraria o no, se cumple en diez meses contados desde la comunicación', 'Los diez meses son para pagar sumas de dinero y se cuentan desde la ejecutoria.'),
   ('7 de abril de 2027, porque el fallo debe cumplirse en 48 horas, como en la acción de tutela, cuando la orden consiste en expedir un acto', 'Las 48 horas son del Decreto 2591, no del CPACA.')],
  'CPACA, art. 192; Ley 4 de 1913, art. 62', lib='L1437P2', d=3, b=3, f='calculo', r='Orden distinta de pagar: 30 días hábiles desde la comunicación.'),

 MQ('M49q18', 'Una sentencia de tutela de un tribunal de Medellín dio órdenes complejas a tres entidades para atender a 400 familias desplazadas en un asentamiento, con informes bimestrales. En octubre de 2027 una de ellas pide al Procurador 113 Judicial II que «certifique el cumplimiento total» para presentarlo al juez y cerrar el caso. Sus informes muestran actividades, pero no cuántas familias recibieron efectivamente la atención ordenada.',
   'Teniendo en cuenta el artículo 27 del Decreto 2591 de 1991 y el seguimiento de órdenes estructurales, lo que corresponde al procurador es',
  ('informar al juez lo que verificó, señalando que faltan datos de resultados, porque es el juez quien decide si el derecho quedó restablecido', 'Correcto. El juez conserva la competencia hasta el restablecimiento; el MP aporta información verificada, no certifica el cierre.'),
  [('expedir la certificación de cumplimiento total, porque los informes bimestrales de actividades bastan para demostrar el restablecimiento del derecho', 'Actividades no son resultados; además, el MP no declara el cumplimiento.'),
   ('negarse a dar cualquier información al juez, porque el seguimiento de las órdenes estructurales corresponde solo a la Corte Constitucional', 'Inacción y razón falsa: el MP vigila el cumplimiento de decisiones judiciales (CP 277-1).'),
   ('declarar el incumplimiento y sancionar a la entidad, porque el Ministerio Público decide sobre el cumplimiento cuando hay varias entidades obligadas', 'Silla equivocada: decidir y sancionar es del juez.')],
  'Decreto 2591 de 1991, art. 27; Constitución, art. 277, num. 1; Corte Constitucional, T-025 de 2004 y SU-034 de 2018', lib='D2591C', d=3, b=5, f='mejor', r='El procurador informa con datos de resultado; el juez decide si se cumplió.'),

 MQ('M49q19', 'Una ley vigente obliga a los municipios a adoptar por decreto un plan de manejo de residuos hospitalarios. Un municipio de Funza no lo ha adoptado. El Procurador 197 Judicial I Ambiental le pidió por escrito el cumplimiento el jueves 22 de julio de 2027 y radicó la demanda de cumplimiento el lunes 2 de agosto, sin respuesta del municipio. La norma no exige apropiar recursos nuevos. La secretaria municipal dice que el plan «está en borrador».',
   'Según los artículos 8 y 12 de la Ley 393 de 1997 y el cómputo en días hábiles, sobre la demanda radicada el 2 de agosto el juez',
  ('debe rechazarla por falta de renuencia, porque los diez días hábiles para responder la solicitud vencían el 5 de agosto de 2027', 'Correcto. La renuencia se constituye con la solicitud y el silencio dentro de los diez días; antes de su vencimiento no hay prueba de renuencia.'),
  [('debe admitirla, porque el procurador no necesita constituir en renuencia a la autoridad cuando actúa en defensa del orden jurídico', 'Razón falsa: el requisito rige para todos los titulares.'),
   ('debe darle trámite de tutela, porque la ausencia de un plan de residuos hospitalarios afecta en forma directa el derecho a la salud', 'No hay un derecho fundamental individual concreto; el defecto es la renuencia.'),
   ('debe admitirla, porque los diez días de la renuencia son calendario y ya habían corrido cuando se radicó la demanda el 2 de agosto', 'Los días se cuentan hábiles y, aun en calendario, el 2 de agosto no habían corrido diez días.')],
  'Ley 393 de 1997, arts. 4, 8 y 12; Decreto Ley 262 de 2000, art. 38', lib='L393', d=3, b=4, f='calculo', r='Cumplimiento: pedir, esperar diez días hábiles y luego demandar.'),

 MQ('M49q20', 'El mismo municipio de Funza, con un hecho distinto: la ley incumplida no ordena adoptar un plan, sino construir y financiar con recursos municipales una celda de seguridad para residuos hospitalarios. El Procurador 197 Judicial I Ambiental constituyó en renuencia al municipio, que no respondió. Inspecciones de la autoridad ambiental muestran residuos peligrosos a cielo abierto junto a un barrio.',
   'De acuerdo con los artículos 9 de la Ley 393 de 1997 y 144 del CPACA, la vía judicial más ajustada para el procurador es',
  ('la acción popular, previa reclamación salvo perjuicio irremediable, porque la acción de cumplimiento no procede para normas que establecen gastos', 'Correcto. Art. 9, par.: improcedencia para normas que establecen gastos; la amenaza a derechos colectivos va por acción popular.'),
  [('la acción de cumplimiento, porque la renuencia ya está constituida y eso basta para exigir cualquier deber contenido en una ley', 'Ignora la improcedencia para normas que establecen gastos.'),
   ('la tutela, porque la renuencia del municipio frente a una ley convierte la omisión en una violación de derechos fundamentales de todos los vecinos', 'Los derechos afectados son colectivos; la vía idónea es la popular.'),
   ('ninguna, porque las obligaciones que implican gasto público solo pueden exigirse por medio de la función preventiva y nunca ante un juez', 'Razón falsa: el derecho colectivo se protege por acción popular.')],
  'Ley 393 de 1997, art. 9; CPACA, art. 144; Ley 472 de 1998, art. 2', lib='L393', d=3, b=5, f='contrastado', r='Norma que ordena gasto: no hay cumplimiento; si hay amenaza colectiva, popular.'),

 MQ('M49q21', 'El Procurador 21 Judicial II Ambiental y Agrario de Garzón advierte, en varios procesos, un vacío legal sobre la recuperación de baldíos ocupados en rondas de ríos. Un representante a la Cámara le ofrece radicar un proyecto de ley «de autoría de la Procuraduría» si el procurador lo firma esa semana. El procurador ya tiene un borrador de 30 artículos.',
   'Conforme al artículo 278 de la Constitución y al artículo 35 del Decreto Ley 262 de 2000, lo más ajustado es que el procurador',
  ('remita el borrador sustentado al Procurador General por el conducto institucional, porque presentar proyectos de ley es función directa suya', 'Correcto. CP 278-3: el Procurador General presenta directamente los proyectos de ley de su competencia.'),
  [('firme y radique el proyecto como autor, porque todo agente del Ministerio Público tiene iniciativa legislativa en las materias de su especialidad', 'La iniciativa es función directa e indelegable del Procurador General.'),
   ('entregue el borrador al congresista para que lo radique como proyecto de la Procuraduría, porque basta con que la entidad lo haya redactado', 'Atribuiría a la PGN una iniciativa que el Procurador General no ha decidido.'),
   ('archive el borrador, porque la Procuraduría carece de iniciativa legislativa y solo puede rendir conceptos en los procesos ya iniciados', 'Falso: el Procurador General sí presenta proyectos de ley (CP 278-3).')],
  'Constitución, art. 278, num. 3; Decreto Ley 262 de 2000, art. 35', lib='CPDER', d=3, b=4, f='quien', r='Proyecto de ley de la PGN: lo presenta el Procurador General, directamente.'),

 MQ('M49q22', 'Un ciudadano de Cartagena demanda ante la Corte Constitucional una norma de la Ley 472 de 1998. Como conoce a la Procuradora 5 Judicial II para Asuntos Administrativos, le escribe para que ella «rinda el concepto del Ministerio Público» y apoye la demanda. La procuradora ha estudiado el tema y tiene una opinión definida. El proceso está en fijación en lista.',
   'De acuerdo con el artículo 278 de la Constitución y el artículo 35 del Decreto Ley 262 de 2000, la procuradora debe saber que',
  ('el concepto lo rinde directamente el Procurador General y ella solo puede enviar insumos técnicos por el conducto institucional', 'Correcto. CP 278-5: el concepto en los procesos de constitucionalidad es función directa del Procurador General; los delegados lo preparan (art. 35).'),
  [('puede rendir el concepto si el ciudadano se lo pide, porque cualquier agente del Ministerio Público interviene en los procesos de constitucionalidad', 'Es función directa del Procurador General.'),
   ('debe intervenir como ciudadana apoyando la demanda, porque su cargo no le impide coadyuvar la acción pública de inconstitucionalidad', 'La pregunta es por el concepto del Ministerio Público, que no le corresponde.'),
   ('puede rendirlo siempre que lo firme con el procurador delegado, porque el concepto de constitucionalidad es un acto conjunto de los agentes', 'No existe ese acto conjunto: lo rinde el Procurador General.')],
  'Constitución, art. 278, num. 5; Decreto Ley 262 de 2000, art. 35', lib='D262P', d=3, b=4, f='quien', r='Concepto de constitucionalidad: Procurador General, directamente; los demás aportan insumos.'),

 MQ('M49q23', 'En una visita preventiva al hospital departamental de Mocoa, la Procuradora 61 Judicial I para Asuntos Administrativos encuentra 140 facturas de un contratista por terapias que, según las historias clínicas revisadas, no se prestaron. El gerente le pide suspender la actuación preventiva «mientras la Fiscalía y la parte disciplinaria investigan, para no duplicar». La procuradora no tiene funciones disciplinarias delegadas.',
   'Según el principio de autonomía de la Resolución PGN 132 de 2014 y el artículo 39 del Decreto Ley 262 de 2000, lo más ajustado es',
  ('continuar el seguimiento preventivo y dar traslado de lo hallado a la dependencia disciplinaria competente y a la Fiscalía', 'Correcto. La actuación preventiva es independiente de las demás funciones; lo disciplinario y lo penal van a quien tiene la competencia.'),
  [('suspender la actuación preventiva, porque cuando hay indicios de falta o de delito la Procuraduría pierde la competencia preventiva sobre los hechos', 'Contradice la autonomía (Res. 132, art. 9).'),
   ('abrir ella misma la investigación disciplinaria contra el gerente, porque los hallazgos de una visita preventiva le dan competencia sobre lo encontrado', 'Sin delegación del art. 39 no tiene competencia disciplinaria.'),
   ('limitarse a recomendar al gerente que revise las facturas, porque la función preventiva no permite informar hechos a otras autoridades', 'Insuficiente y razón falsa: informar a las autoridades competentes es parte de la actuación.')],
  'Resolución PGN 132 de 2014, art. 9; Decreto Ley 262 de 2000, art. 39; Constitución, art. 277', lib='R132', d=3, b=5, f='mejor', r='Hallazgo grave en visita: seguir previniendo e informar a lo disciplinario y a lo penal.'),

 MQ('M49q24', 'El Procurador 102 Judicial I para Asuntos Administrativos de Barranquilla investiga preventivamente quejas por demoras en el registro de proponentes que lleva la cámara de comercio de la ciudad. Pide estadísticas de trámites y tiempos. La cámara contesta que es «una entidad privada sin ánimo de lucro» y que solo entregará datos si se le presenta un derecho de petición con 30 días de plazo. El registro es una función pública que la ley le asigna.',
   'De acuerdo con el artículo 277, numeral 9, de la Constitución y el artículo 24 del Decreto Ley 262 de 2000, la respuesta correcta es que',
  ('la cámara debe entregar la información, porque la Procuraduría puede exigirla a los particulares que cumplen funciones públicas', 'Correcto. CP 277-9 y D. L. 262, art. 24-2: la PGN exige información a servidores y a particulares que cumplen funciones públicas.'),
  [('la cámara puede negarse, porque su naturaleza privada la excluye por completo de la vigilancia de la Procuraduría General de la Nación', 'Cumple funciones públicas en el registro; por eso está sujeta a la vigilancia en esa función.'),
   ('el procurador debe presentar un derecho de petición y esperar 30 días, porque es la única vía para pedir información a un particular', 'El requerimiento de un órgano de control no es una petición ciudadana; además, la Ley 1755 no fija 30 días para entregar documentos.'),
   ('el procurador debe pedir al juez que ordene la entrega, porque la Procuraduría no tiene facultades directas para exigir información', 'Falso: la facultad es directa (CP 277-9).')],
  'Constitución, art. 277, num. 9; Decreto Ley 262 de 2000, art. 24, nums. 2 y 6', lib='D262P', d=3, b=4, f='quepasa', r='Particular con funciones públicas: la PGN le exige información sobre esa función.'),

 MQ('M49q25', 'La Procuradora 37 Judicial I para Asuntos Administrativos de Quibdó vigila el programa de alimentación escolar del departamento. En abril de 2027 los informes muestran 61 % de cobertura frente a 95 % de la meta, retrasos en pagos al operador y reclamos de rectores. Intervienen la secretaría de educación, el operador, la contraloría y dos personerías. Un rector le pide «suspender el contrato ya».',
   'Conforme a los artículos 10 y 17 de la Resolución PGN 132 de 2014, lo más ajustado es que la procuradora',
  ('convoque una mesa de trabajo con compromisos medibles, haga seguimiento con indicadores e informe a las autoridades lo que no sea preventivo', 'Correcto. Énfasis en vigilancia de políticas públicas (art. 10) y actuación conjunta mediante mesas (art. 17).'),
  [('suspenda el contrato con el operador mientras se normaliza la cobertura, porque la vigilancia de políticas públicas incluye medidas sobre los contratos', 'Coadministración: la suspensión del contrato es decisión de la entidad o del juez.'),
   ('espere el informe final de la contraloría, porque la vigilancia de los recursos del programa corresponde en forma exclusiva al control fiscal', 'Inacción y razón falsa: la PGN vigila la gestión y los derechos de los niños.'),
   ('pida a las personerías asumir el caso, porque los programas departamentales solo pueden vigilarlos los personeros de cada municipio', 'Competencia mal atribuida: la PGN vigila la gestión departamental y coordina con el Ministerio Público.')],
  'Resolución PGN 132 de 2014, arts. 9, 10 y 17; Constitución, art. 277, num. 5', lib='R132', d=3, b=5, f='mejor', r='Política pública con fallas: mesa con compromisos medibles e indicadores; no decidir por la entidad.'),

 MQ('M49q26', 'Una señora llega a la Procuraduría 8 Judicial I de Leticia porque su casa resultó dañada por una obra del municipio. Quiere que la procuradora «sea su abogada» y demande al municipio, pues no tiene dinero para pagar un abogado. Trae fotos y un recibo de compra de materiales. La procuradora atiende público dos veces por semana.',
   'En el escenario de orientación del artículo 11 de la Resolución PGN 132 de 2014, lo que corresponde a la procuradora es',
  ('orientarla sobre sus derechos y las vías disponibles e indicarle dónde obtener representación gratuita, sin asumir su defensa', 'Correcto. Orientación: informar sobre el ejercicio de derechos; el agente del MP no es apoderado de las partes.'),
  [('aceptar su representación judicial, porque el Ministerio Público debe actuar como apoderado de las personas sin recursos económicos', 'Silla equivocada: el MP no es abogado de parte.'),
   ('negarse a atenderla, porque la Procuraduría solo orienta a los ciudadanos sobre trámites de quejas disciplinarias contra servidores', 'Restringe sin base el escenario de orientación.'),
   ('radicar una acción popular por los daños a su casa, porque el perjuicio individual de un particular se protege por esa vía', 'El daño individual no es un derecho colectivo.')],
  'Resolución PGN 132 de 2014, art. 11', lib='R132', d=2, b=3, f='comprension', r='Orientar sí; ser apoderado del ciudadano, no.'),

 MQ('M49q27', 'Vecinos de un barrio de Armenia se quejan ante el Procurador 53 Judicial I para Asuntos Administrativos del ruido de una discoteca privada que funciona hasta las 4 a. m. Llevan dos años quejándose ante la alcaldía, que no ha hecho visitas de control. El procurador quiere hacer una visita preventiva a la discoteca. El dueño es un empresario conocido en la ciudad.',
   'De acuerdo con el artículo 24, numeral 6, del Decreto Ley 262 de 2000 y el artículo 277 de la Constitución, lo más ajustado es que el procurador',
  ('dirija la actuación preventiva a la alcaldía, que debe ejercer el control, porque la discoteca es un particular sin funciones públicas', 'Correcto. Las visitas preventivas recaen en entidades o particulares que cumplen funciones públicas; aquí se vigila la omisión de la autoridad.'),
  [('visite la discoteca y ordene su cierre temporal, porque la Procuraduría puede imponer medidas de policía a cualquier establecimiento comercial', 'Ni visita a particulares sin funciones públicas ni impone medidas de policía.'),
   ('visite la discoteca para levantar un acta de ruido, porque la función preventiva comprende a todos los particulares que afecten derechos', 'La visita preventiva se dirige a entidades y a particulares con funciones públicas.'),
   ('archive la queja, porque el ruido entre vecinos es un asunto privado ajeno a toda forma de vigilancia de la Procuraduría', 'Inacción: hay una omisión de la autoridad que sí se vigila.')],
  'Decreto Ley 262 de 2000, art. 24, num. 6; Constitución, art. 277, nums. 1 y 5', lib='D262P', d=3, b=4, f='quien', r='Particular sin funciones públicas: se vigila a la autoridad que debe controlarlo.'),

 MQ('M49q28', 'En una acción popular en Santander de Quilichao, el juez impuso al gerente de una empresa departamental una multa de 70 salarios mínimos mensuales por desacato de la orden de cerrar un botadero. La providencia sube en consulta al tribunal. El Procurador 40 Judicial II para Asuntos Administrativos revisa el expediente y encuentra probado el incumplimiento culposo. El gerente pide que «se anule todo».',
   'De acuerdo con el artículo 41 de la Ley 472 de 1998, la intervención más ajustada del procurador en la consulta es pedir',
  ('que se confirme el desacato pero se ajuste la multa a un máximo de 50 salarios mínimos, porque la ley no permite una suma mayor', 'Correcto. Art. 41: multa hasta de 50 SMMLV, conmutable en arresto hasta de seis meses; el superior decide en tres días.'),
  [('que se revoque toda la sanción, porque una multa que supera el máximo legal vicia el incidente y obliga a absolver al gerente de cualquier desacato', 'El exceso en la cuantía se corrige; el incumplimiento culposo está probado.'),
   ('que se confirme la multa de 70 salarios mínimos, porque en las acciones populares el juez gradúa la sanción sin un límite máximo legal', 'Falso: el límite es 50 SMMLV.'),
   ('que se convierta la multa en arresto de un año, porque el desacato en acciones populares se sanciona con privación de la libertad', 'El arresto conmutable es hasta de seis meses.')],
  'Ley 472 de 1998, art. 41', lib='L472', d=3, b=4, f='calculo', r='Desacato en popular: hasta 50 SMMLV o arresto hasta 6 meses; consulta en 3 días.'),
]

FICHAS = [
 C('¿En qué normas se funda la función preventiva de la PGN?', 'CP, art. 277 (nums. 1, 3, 5 y 9); D. L. 262 de 2000, arts. 24, 37 y 38; Res. PGN 132 de 2014.', 'CP 277; D. L. 262; Res. 132'),
 C('¿Qué es el Sistema Integral de Prevención (SIP)?', 'El conjunto de titulares, operadores, normas, principios, mecanismos y herramientas con que se planea y ejerce la función preventiva; lo creó la Res. 490 de 2008 y lo reorganizó la Res. 132 de 2014.', 'Res. 132 de 2014, art. 4'),
 C('¿Cuáles son los tres escenarios preventivos?', 'Anticipación, mitigación o restitución, y orientación.', 'Res. 132 de 2014, art. 11'),
 C('¿Qué dice el principio de racionalidad?', 'Las medidas deben ser proporcionadas: ni insuficientes ni que excedan la competencia del operador.', 'Res. 132 de 2014, art. 9'),
 C('¿Qué significa la autonomía de la función preventiva?', 'Que es independiente de las demás funciones misionales: no se suspende porque haya una actuación disciplinaria o penal.', 'Res. 132 de 2014, art. 9'),
 C('¿A quién se pueden hacer visitas preventivas?', 'A entidades estatales y a particulares que cumplen funciones públicas, de oficio o a solicitud.', 'D. L. 262, art. 24, num. 6'),
 C('Dos dependencias conocen el mismo asunto preventivo, ¿quién sigue?', 'La que lo asumió primero; las demás le remiten lo actuado.', 'Res. 132 de 2014, art. 15'),
 C('¿Tiene el procurador judicial I competencia disciplinaria propia?', 'No. Solo si el Procurador General se la delega; entonces tiene las de un procurador provincial (el II, las de regional).', 'D. L. 262, art. 39'),
 C('¿Hasta cuándo conserva competencia el juez de tutela?', 'Hasta que el derecho esté completamente restablecido o eliminadas las causas de la amenaza.', 'D. 2591, art. 27'),
 C('¿Qué busca el desacato según la SU-034 de 2018?', 'El cumplimiento de la orden, no el castigo; la responsabilidad es subjetiva y en órdenes complejas se puede modular tiempo, modo y lugar.', 'SU-034 de 2018'),
 C('¿Quién integra el comité de verificación de una sentencia popular?', 'El juez, las partes, la entidad encargada de velar por el derecho colectivo, el Ministerio Público y una ONG afín.', 'Ley 472, art. 34'),
 C('¿Plazos del art. 192 del CPACA?', 'Obligación distinta de pagar: 30 días desde la comunicación. Dinero: máximo 10 meses desde la ejecutoria. Intereses: desde la ejecutoria, pero cesan si en 3 meses no se pide el pago.', 'CPACA, art. 192'),
 C('¿Quién presenta proyectos de ley y rinde concepto de constitucionalidad?', 'El Procurador General, directamente.', 'CP, art. 278, nums. 3 y 5'),
]

PACK = MOD('M49', '49', 'Función preventiva, control de gestión y seguimiento de sentencias',
  'Prevención (CP 277, D. L. 262 y Res. PGN 132 de 2014), instrumentos y límites, paso a la acción judicial o disciplinaria, cumplimiento de fallos y participación normativa',
  '#E8F0DD', 'oficial', [1, 8, 15, 16, 17],
  'Funciones 1, 8, 15, 16 y 17 de la OPEC: preventivas y de control de gestión, seguimiento al cumplimiento de sentencias, programa preventivo de visitas, proyectos de ley y mesas, políticas y proyectos', 4,
  LECCIONES, MAPA, QS1 + QS2, FICHAS)

EX = {
'M49q01': '''**La regla.** El Procurador vigila el cumplimiento de la ley, vela por el ejercicio diligente de las funciones administrativas y puede exigir información a funcionarios y particulares (CP, art. 277, nums. 1, 5 y 9). Las delegadas, y los procuradores judiciales cuando ejercen funciones preventivas, pueden practicar visitas (D. L. 262, art. 24, num. 6). La Res. 132 de 2014 exige medidas proporcionadas (racionalidad) y distingue el escenario de anticipación del de mitigación.

**Interpretación.** Una noticia sin prueba de daño plantea un riesgo por establecer. La medida proporcionada es conocer los hechos: pedir información técnica al municipio y a la autoridad ambiental y visitar con objetivos claros (qué se verifica, con qué indicador, qué se pedirá después).

**En este caso.** No hay quejas ni reportes de daño. Lo ajustado es el requerimiento y la visita planeada dentro del programa preventivo.

**Las trampas.** La acción popular inmediata es desproporcionada sin prueba y sin la reclamación previa del art. 144 del CPACA. «Ordenar contratar» es coadministrar. Archivar porque el medio tiene un pleito con el alcalde confunde la credibilidad de la fuente con la existencia del riesgo, que se verifica.''',
'M49q02': '''**La regla.** Antes de presentar una acción popular se pide a la autoridad que adopte las medidas, y solo si no responde en 15 días o se niega se acude al juez; puede prescindirse de ese requisito cuando exista inminente peligro de un perjuicio irremediable, que debe sustentarse en la demanda (CPACA, art. 144). El juez puede decretar medidas cautelares antes de notificar la demanda (Ley 472, art. 25). El procurador judicial puede presentar acciones populares (D. L. 262, art. 38).

**Interpretación.** La excepción del art. 144 existe para casos como este: esperar 15 días expone a centenares de personas a un daño que ya no podría repararse.

**En este caso.** Hay un informe técnico que recomienda el cierre inmediato, la respuesta del municipio aplaza la obra a 2028 y las clases empiezan en días. El perjuicio irremediable está probado; corresponde demandar y pedir la cautela.

**Las trampas.** Exigir la reclamación aplica la regla general donde rige la excepción. Programar la visita para el otro trimestre es inacción. «Ordenar el cierre» confunde la policía judicial con un poder de administración. El año de construcción del puente es relleno.''',
'M49q03': '''**La regla.** La función preventiva busca anticiparse a los riesgos y vigilar el ciclo de las políticas públicas (Res. 132, arts. 5 y 10); su seguimiento se mide con indicadores (art. 24). El Procurador vela por el ejercicio eficiente de las funciones administrativas (CP, art. 277, num. 5), pero no decide por la entidad.

**Interpretación.** La recomendación preventiva es un llamado a corregir riesgos, no una orden. Si la entidad, con estudios y dentro de la ley, escoge otra alternativa, el control se traslada a los resultados: cobertura, calidad, oportunidad.

**En este caso.** El convenio es una figura legal, hay estudios técnicos y la cobertura es del 92 %. Lo que corresponde es seguir midiendo; si aparecen fallas, se retoma con nuevos instrumentos.

**Las trampas.** Tratar la recomendación como mandato lleva a dos errores: creer que apartarse de ella es falta disciplinaria y exigir que se rescinda el convenio (coadministración). La acción de cumplimiento exige una norma o un acto administrativo incumplido, y la recomendación del procurador no lo es.''',
'M49q04': '''**La regla.** El Procurador puede exigir a los funcionarios públicos y a los particulares la información que considere necesaria (CP, art. 277, num. 9; D. L. 262, art. 24, num. 2). La potestad disciplinaria se ejerce por quien tiene la competencia; los procuradores judiciales I solo la tienen cuando el Procurador General se la delega, y entonces con las competencias de un procurador provincial (D. L. 262, art. 39).

**Interpretación.** La renuencia a responder a la Procuraduría puede ser relevante en lo disciplinario, pero la valoración de esa conducta no le corresponde al procurador judicial sin delegación. Su papel es documentar la renuencia, informarla a quien es competente y seguir con la prevención por otros medios.

**En este caso.** Hay dos requerimientos sin respuesta y una declaración pública del alcalde. El procurador remite a la provincial y programa una visita al programa de alimentación escolar.

**Las trampas.** Abrir la indagación sin delegación es competencia ajena. La Procuraduría sí puede exigir información a mandatarios de elección popular (su conducta también se vigila, CP 277-6). El requerimiento no es una norma con fuerza material de ley que se exija por acción de cumplimiento.''',
'M49q05': '''**La regla.** Cuando el Procurador General, por necesidades del servicio, delega funciones disciplinarias en los procuradores judiciales, los I tienen las competencias de los procuradores provinciales y los II, las de los regionales y distritales; la delegación puede ser temporal o permanente (D. L. 262, art. 39).

**Interpretación.** El hecho que cambia el caso frente al anterior es la delegación. Con ella, el procurador judicial I puede adelantar la actuación disciplinaria dentro de las competencias que tendría un procurador provincial.

**En este caso.** La delegación es permanente y motivada en necesidades del servicio. Que la alcaldía prefiera «responder a la provincial» no le resta competencia al procurador delegado.

**Las trampas.** Decir que la delegación solo cubre la intervención judicial desconoce su objeto. Atribuirle las competencias de regional confunde al procurador judicial I con el II. La autorización del alcalde o del concejo es un requisito inventado: la Procuraduría vigila la conducta de los servidores de elección popular sin permiso del vigilado.''',
'M49q06': '''**La regla.** Ninguna autoridad ejerce funciones distintas de las que le atribuyen la Constitución y la ley (CP, art. 121). En la función preventiva rige la racionalidad: se evitan las medidas insuficientes y las que exceden la competencia del operador (Res. 132, art. 9). La anticipación permite actuar antes de que el riesgo se concrete (art. 11).

**Interpretación.** Advertir un riesgo jurídico en un pliego (por ejemplo, un requisito de experiencia que puede restringir la competencia) es prevención. Aprobar el pliego, redactarlo o darle visto bueno es coadministrar: la PGN asumiría una decisión ajena y comprometería su independencia para vigilar después. La C-103 de 2015, sobre el control fiscal, muestra por qué el órgano de control no puede intervenir antes en la decisión de gestión.

**En este caso.** La procuradora debe abstenerse de aprobar y dejar por escrito los riesgos que observe; la entidad decide y responde.

**Las trampas.** Ningún visto bueno exonera de responsabilidad. Negarse a cualquier observación es inacción. La PGN no ejerce control previo de la contratación ni redacta pliegos. El presupuesto y la universidad que diseñó son datos de relleno.''',
'M49q07': '''**La regla.** El principio de priorización ordena tener en cuenta las políticas del Procurador, el Plan Estratégico Institucional, el Plan Preventivo y la magnitud de los riesgos (Res. 132, art. 9). La planeación se concreta en el Plan Operativo Anual de cada dependencia (art. 22).

**Interpretación.** Con recursos escasos, la elección se justifica por el riesgo para los derechos y por las prioridades institucionales, no por el orden de llegada, la cercanía ni la presión pública.

**En este caso.** Las cárceles con hacinamiento grave y riesgo sanitario combinan alta magnitud de riesgo y prioridad del plan preventivo. Son las dos visitas del trimestre; las demás pueden atenderse con requerimientos o más adelante.

**Las trampas.** El «orden de llegada» no es un criterio de la resolución. La solicitud de un concejal o de la prensa no da prelación por sí misma. La cercanía física del despacho no justifica dejar de lado los riesgos mayores.''',
'M49q08': '''**La regla.** Los asuntos preventivos se reparten primero por el lugar de los hechos y luego por el tema (Res. 132, arts. 12 y 13). Si varias dependencias pueden conocer, conoce la que lo asumió primero y las demás le remiten sus actuaciones (art. 15). La competencia residual es de la Delegada para la Vigilancia Preventiva de la Función Pública (art. 14). Cabe la actuación conjunta mediante mesas o planeación compartida (art. 17).

**Interpretación.** La primacía evita requerimientos duplicados a la misma entidad y decisiones contradictorias. Por eso la radicación en el sistema de información es esencial (arts. 12, par. 2, y 26).

**En este caso.** La provincial abrió tres semanas antes. Sigue ella; la procuraduría judicial le remite lo actuado y puede apoyar si la provincial lo pide.

**Las trampas.** No hay prevalencia general de los procuradores judiciales sobre los provinciales. La residual opera cuando no se puede asignar, no cuando ya hay quien conozca. La autonomía de la función preventiva frente a otras funciones no autoriza duplicar actuaciones preventivas.''',
'M49q09': '''**La regla.** La radicación y el reparto de los asuntos preventivos se hacen en el sistema de información adoptado por la entidad (Res. 132, art. 12, par. 2) y esos sistemas se usan en todas las etapas de la función preventiva (art. 26). La primacía exige saber quién asumió primero (art. 15).

**Interpretación.** El registro no es un trámite accesorio: permite coordinar dependencias, medir con indicadores y demostrar la gestión. Una visita «informal» no registrada es invisible para el resto de la entidad.

**En este caso.** La procuradora debió radicar y registrar la visita, el acta y las recomendaciones. Ahora debe registrarlas y coordinar con la otra dependencia, que también tiene que conocer lo actuado.

**Las trampas.** El vigilado no autoriza el registro. No es cierto que solo se registre lo que termina en acción judicial o disciplinaria. Sin registro, la primera visita no puede invocarse como base de la primacía. El número de asuntos activos es relleno.''',
'M49q10': '''**La regla.** El fallo de tutela se cumple sin demora; si no se cumple, el juez acude al superior y puede sancionar por desacato. El juez mantiene la competencia hasta que esté completamente restablecido el derecho (D. 2591, art. 27). La SU-034 de 2018 precisó que el juez de primera instancia debe procurar el cumplimiento y adoptar medidas para propiciarlo, y que el desacato es un instrumento para lograrlo.

**Interpretación.** El archivo de un incidente de desacato no equivale a declarar cumplida la orden. Si falta un medicamento, la orden sigue incumplida y el juez sigue siendo competente.

**En este caso.** El procurador judicial, que interviene en tutela (D. L. 262, art. 38), pide al juez que adopte medidas para la entrega del tercer medicamento y, si persiste el incumplimiento, que abra un nuevo incidente.

**Las trampas.** Una nueva tutela por la misma orden es innecesaria. El cumplimiento parcial no libera al obligado. El Ministerio Público pide; ordenar a la EPS es función del juez.''',
'M49q11': '''**La regla.** La sanción por desacato se impone por trámite incidental y se consulta al superior (D. 2591, art. 52). Según la SU-034 de 2018, el desacato busca el cumplimiento; la responsabilidad es subjetiva y el juez valora factores objetivos (complejidad de la orden, capacidad institucional, plazo, imposibilidad) y subjetivos (culpa, acciones positivas de cumplimiento). No procede sancionar a quien obró de buena fe sin oportunidad de cumplir; en órdenes complejas se pueden modular tiempo, modo y lugar.

**Interpretación.** El Ministerio Público en la consulta debe mirar las pruebas de la conducta, no solo el vencimiento del plazo.

**En este caso.** Están probadas las gestiones (recursos, proceso de selección, 45 soluciones entregadas) y una causa de retraso ajena (derrumbe certificado). Lo ajustado es pedir la revocatoria y la modulación del plazo para lo que falta, sin dejar de exigir el cumplimiento.

**Las trampas.** El desacato no es objetivo. Aumentar la sanción ignora la prueba. La consulta no permite anular el fallo de tutela.''',
'M49q12': '''**La regla.** Las mismas del caso anterior: desacato por trámite incidental y consulta (D. 2591, art. 52); responsabilidad subjetiva y finalidad de cumplimiento (SU-034 de 2018); el juez conserva la competencia hasta restablecer el derecho (art. 27).

**Interpretación.** El hecho cambiado es la conducta: no hubo gestiones ni causas de imposibilidad. La culpa está probada y la sanción cumple su función de inducir el cumplimiento, que sigue siendo exigible.

**En este caso.** El director no pidió recursos, no respondió al juez y no entregó ninguna solución en seis meses. Corresponde pedir que se confirme la sanción y que el juez continúe adoptando medidas para que las familias sean reubicadas.

**Las trampas.** Generalizar la excepción de complejidad a cualquier orden de vivienda vacía la regla. Archivar tras la sanción olvida que el fin es el cumplimiento. Cambiar la sanción por una recomendación preventiva pone al procurador en la silla equivocada: en la consulta no se hace prevención.''',
'M49q13': '''**La regla.** La sentencia de acción popular fija un plazo prudencial para iniciar y culminar su ejecución; el juez conserva la competencia y puede conformar un comité para la verificación del cumplimiento, integrado por el juez, las partes, la entidad encargada de velar por el derecho colectivo, el Ministerio Público y una ONG afín (Ley 472, art. 34). Quien incumple una orden judicial incurre en desacato, sancionado por la misma autoridad en trámite incidental (art. 41).

**Interpretación.** El Ministerio Público, como integrante del comité, no espera pasivamente: alerta al juez con pruebas y pide las medidas que aseguren el cumplimiento, incluido el desacato.

**En este caso.** A los 12 de 18 meses no se ha contratado ni el diseño, y el comité no ha sesionado. Lo ajustado es pedir al juez que lo convoque, informar el atraso y, si persiste, solicitar el incidente.

**Las trampas.** Una nueva acción popular duplicaría lo ya decidido. Esperar a que venza el plazo es inacción cuando el retraso ya es evidente. El comité verifica; no sanciona.''',
'M49q14': '''**La regla.** En la audiencia de pacto de cumplimiento la intervención del Ministerio Público y de la entidad responsable de velar por el derecho colectivo es obligatoria. El juez revisa el pacto en cinco días, puede corregir vicios de ilegalidad con el consentimiento de las partes, conserva la competencia para su ejecución y puede designar un auditor que vigile su cumplimiento (Ley 472, art. 27).

**Interpretación.** Un pacto sin obligaciones concretas no protege el derecho colectivo ni se puede ejecutar. El MP debe exigir contenido verificable: qué obra, en qué plazo, quién responde, cómo se mide, y pedir el auditor.

**En este caso.** La fórmula «hacer lo posible en el corto plazo» es inejecutable. La procuradora pide metas, cronograma, responsables y auditor.

**Las trampas.** El acuerdo entre actor y demandado no obliga al juez a aprobarlo sin revisión. La intervención del MP no es facultativa. Exigir el cierre de la empresa como condición desborda su papel y la proporcionalidad. El número de empleados es relleno.''',
'M49q15': '''**La regla.** Las condenas al pago de sumas de dinero se cumplen en un plazo máximo de diez meses contados desde la ejecutoria, previa solicitud del beneficiario; las sumas causan intereses moratorios desde la ejecutoria, salvo que en tres meses no se presente la solicitud (CPACA, art. 192). Los plazos de meses se cuentan por el calendario y si el último día es feriado o de vacante se extienden al primer día hábil (Ley 4 de 1913, art. 62).

**Interpretación.** El plazo no se cuenta desde la solicitud; la solicitud es un requisito para pagar y, si llega dentro de los tres meses, mantiene la causación de intereses desde la ejecutoria.

**Paso a paso.** Ejecutoria: miércoles 20 de enero de 2027. Diez meses: 20 de noviembre de 2027, que es sábado, de modo que el plazo se extiende al lunes 22 de noviembre. La solicitud (15 de febrero) llegó antes del 20 de abril, así que los intereses corren desde el 20 de enero sin pausa.

**En este caso.** El 1 de diciembre el plazo está vencido; el procurador requiere el pago y advierte las consecuencias del incumplimiento.

**Las trampas.** Contar desde la solicitud, inventar un plazo de dieciocho meses o hacer correr los intereses solo desde el vencimiento son errores de lectura del art. 192.''',
'M49q16': '''**La regla.** Las sumas reconocidas en sentencias causan intereses moratorios desde la ejecutoria. Si pasan tres meses desde la ejecutoria sin que el beneficiario presente la solicitud de pago, cesa la causación de intereses desde entonces y hasta que la presente (CPACA, art. 192).

**Interpretación.** No hay pérdida definitiva de intereses: hay una pausa que dura mientras el beneficiario no pide el pago.

**Paso a paso.** Ejecutoria: 20 de enero de 2027. Tres meses: 20 de abril de 2027. Del 20 de enero al 20 de abril se causan intereses. Del 20 de abril al 15 de julio (solicitud) cesan. Desde el 15 de julio se reanudan.

**En este caso.** El procurador, en su seguimiento, conceptúa que la liquidación debe reflejar los dos tramos con intereses y el tramo intermedio sin ellos.

**Las trampas.** «Pierde para siempre los intereses» exagera la consecuencia. «Corren sin interrupción» ignora la cesación. «Solo desde la solicitud» borra los tres primeros meses, que sí causaron intereses.''',
'M49q17': '''**La regla.** Cuando la sentencia impone una obligación distinta del pago de dinero, la autoridad adopta las medidas necesarias para su cumplimiento dentro de los treinta días siguientes a su comunicación (CPACA, art. 192). En los plazos de días de las leyes se suprimen los feriados (Ley 4 de 1913, art. 62).

**Interpretación.** La orden es expedir un acto: es una obligación de hacer, aunque después genere un pago. El plazo de diez meses es para pagar sumas de dinero y se cuenta desde la ejecutoria.

**Paso a paso.** Comunicación: lunes 5 de abril de 2027. Se cuentan treinta días hábiles desde el martes 6 de abril, sin sábados, domingos ni festivos (el lunes 10 de mayo es festivo; el 1 de mayo cae en sábado). El día treinta es el martes 18 de mayo de 2027.

**En este caso.** La procuradora puede advertir a la entidad que el plazo vence el 18 de mayo y, si no cumple, informarlo al tribunal y a las autoridades disciplinarias.

**Las trampas.** Contar en días calendario da el 5 de mayo. Aplicar los diez meses confunde el tipo de obligación. Las 48 horas son de la tutela (D. 2591, art. 27).''',
'M49q18': '''**La regla.** El juez de tutela conserva la competencia hasta que el derecho esté completamente restablecido (D. 2591, art. 27). La Procuraduría vigila el cumplimiento de las decisiones judiciales (CP, art. 277, num. 1). En órdenes complejas, como las que siguieron a la declaración del estado de cosas inconstitucional de la población desplazada (T-025 de 2004), el seguimiento se hace con información de resultados, y la SU-034 de 2018 recuerda que es el juez quien procura y verifica el cumplimiento.

**Interpretación.** El procurador no «certifica» el cierre de un caso: aporta información verificada, distingue actividades de resultados y señala vacíos.

**En este caso.** Los informes describen actividades, pero no dicen cuántas familias recibieron la atención. El procurador informa al juez lo verificado y lo que falta; el juez decide.

**Las trampas.** Certificar con informes de actividades es dar por probado lo que no lo está. Negarse a informar es inacción. Declarar el incumplimiento y sancionar es función del juez.''',
'M49q19': '''**La regla.** Pueden ejercer la acción de cumplimiento cualquier persona y los servidores públicos, en especial el Procurador General (Ley 393, art. 4), y el procurador judicial puede presentarla (D. L. 262, art. 38). Requisito de procedibilidad: la renuencia, que se demuestra con la solicitud previa y la ratificación del incumplimiento o el silencio de la autoridad dentro de los diez días siguientes (art. 8). Sin prueba de la renuencia la demanda se rechaza (art. 12).

**Interpretación.** Los diez días se cuentan hábiles (Ley 4 de 1913, art. 62). Antes de que venzan, el silencio todavía no constituye renuencia.

**Paso a paso.** Solicitud: jueves 22 de julio de 2027. Diez días hábiles desde el 23 de julio, sin fines de semana ni festivos: el día diez es el jueves 5 de agosto de 2027. La demanda se radicó el lunes 2 de agosto, antes del vencimiento.

**En este caso.** El juez rechaza. El procurador debe volver a presentarla después del 5 de agosto si el municipio sigue sin cumplir.

**Las trampas.** El requisito rige también para el Ministerio Público. La tutela no es la vía para un deber general sin derecho fundamental concreto. Aun en días calendario, el 2 de agosto no habían corrido diez días.''',
'M49q20': '''**La regla.** La acción de cumplimiento no procede para el cumplimiento de normas que establezcan gastos (Ley 393, art. 9, par.). Los derechos colectivos, como el ambiente sano y la salubridad pública, se protegen por acción popular, previa reclamación a la autoridad salvo inminente peligro de perjuicio irremediable (CPACA, art. 144; Ley 472, art. 2).

**Interpretación.** El hecho que cambia frente al caso anterior es el contenido de la norma: ya no es adoptar un plan, sino construir y financiar una obra. Esa obligación implica gasto, de modo que la acción de cumplimiento es improcedente aunque haya renuencia.

**En este caso.** Hay residuos peligrosos a cielo abierto junto a un barrio. La vía es la acción popular; según la inminencia del riesgo, con reclamación previa o sustentando el perjuicio irremediable y pidiendo cautelas.

**Las trampas.** La renuencia no salva la improcedencia por gasto. La tutela no es la vía para un derecho colectivo. Decir que lo que implica gasto solo se vigila preventivamente olvida la acción popular.''',
'M49q21': '''**La regla.** El Procurador General ejerce directamente, entre otras, la función de presentar proyectos de ley sobre materias relativas a su competencia y la de exhortar al Congreso para que expida leyes que aseguren los derechos humanos (CP, art. 278, nums. 3 y 4). Los procuradores delegados le preparan los conceptos de esos casos para su aprobación (D. L. 262, art. 35).

**Interpretación.** Una iniciativa legislativa de la Procuraduría compromete a la entidad y su titular la ejerce directamente. El procurador judicial aporta lo que observa en los procesos: diagnóstico, borrador, sustento.

**En este caso.** El procurador remite el borrador por el conducto institucional para que el Procurador General decida si lo presenta.

**Las trampas.** Ningún agente distinto del Procurador General tiene esa iniciativa. Entregarle el borrador a un congresista como «proyecto de la Procuraduría» atribuye a la entidad una decisión que no ha tomado. La Procuraduría sí tiene iniciativa: el error opuesto es negarla.''',
'M49q22': '''**La regla.** Rendir concepto en los procesos de control de constitucionalidad es función que el Procurador General ejerce directamente (CP, art. 278, num. 5). Los procuradores delegados preparan, para su aprobación, los conceptos que debe emitir en los casos del art. 278 (D. L. 262, art. 35).

**Interpretación.** El concepto del Ministerio Público en la Corte Constitucional es uno solo y lo firma el Procurador General. Los demás agentes pueden aportar análisis por el conducto institucional, pero no emiten un concepto propio a nombre del Ministerio Público.

**En este caso.** La procuradora puede enviar sus notas técnicas a la delegada correspondiente; no rinde el concepto ni lo «firma con el delegado».

**Las trampas.** No cualquier agente interviene como Ministerio Público ante la Corte. Opinar como ciudadana no responde a lo que se le pide (el concepto del Ministerio Público) y puede comprometer su imparcialidad. No existe un concepto conjunto de agentes.''',
'M49q23': '''**La regla.** La actuación preventiva es independiente de las demás funciones misionales de la Procuraduría (Res. 132, art. 9, principio de autonomía). La competencia disciplinaria del procurador judicial I depende de delegación (D. L. 262, art. 39). La PGN puede interponer las acciones necesarias y tiene atribuciones de policía judicial (CP, art. 277, inc. final).

**Interpretación.** La aparición de indicios de falta o de delito no apaga la prevención: hay que evitar que el daño continúe (escenario de mitigación) y, a la vez, informar a quienes deben investigar.

**En este caso.** La procuradora mantiene el seguimiento (por ejemplo, controles a la facturación y al contrato), da traslado a la dependencia disciplinaria competente y pone los hechos en conocimiento de la Fiscalía.

**Las trampas.** Suspender la actuación contradice la autonomía. Abrir la investigación disciplinaria sin delegación es competencia ajena. Limitarse a recomendar es insuficiente frente a 140 facturas sin soporte.''',
'M49q24': '''**La regla.** El Procurador puede exigir a los funcionarios públicos y a los particulares la información que considere necesaria (CP, art. 277, num. 9). Las delegadas exigen información a servidores y a particulares que cumplen funciones públicas y pueden visitarlos (D. L. 262, art. 24, nums. 2 y 6).

**Interpretación.** El requerimiento de un órgano de control no es un derecho de petición ciudadano: es el ejercicio de una competencia constitucional. Lo decisivo es que la información pedida se refiere a la función pública que el particular cumple.

**En este caso.** La cámara de comercio lleva el registro de proponentes por asignación legal. Sobre esa función debe entregar las estadísticas pedidas.

**Las trampas.** La naturaleza privada de la cámara no la excluye respecto de sus funciones públicas. El procurador no necesita acudir al derecho de petición ni a un juez para obtener información. El plazo de 30 días que exige la cámara no es el de la Ley 1755 para documentos.''',
'M49q25': '''**La regla.** La Res. 132 de 2014 pone el énfasis en la vigilancia y el control de las políticas públicas, la capacidad anticipatoria y la gestión de la información (art. 10), y prevé la actuación conjunta mediante mesas de trabajo y planeación compartida (art. 17). El seguimiento se mide con indicadores (art. 24).

**Interpretación.** Cuando hay varias entidades responsables, la mesa con compromisos medibles es el instrumento preventivo natural: fija quién hace qué y cuándo, y permite medir. Lo que no se corrige allí, o lo que constituye falta o delito, se informa a quien tiene competencia.

**En este caso.** Con 61 % de cobertura frente a 95 %, retrasos de pago y reclamos, la procuradora convoca la mesa con la secretaría, el operador, la contraloría y las personerías, y hace seguimiento.

**Las trampas.** Suspender el contrato es decisión de la entidad o del juez. Esperar el informe fiscal es inacción y confunde competencias. Remitir todo a las personerías olvida que la gestión es departamental.''',
'M49q26': '''**La regla.** El escenario de orientación es aquel en que el público acude a la Procuraduría para orientarse sobre el ejercicio de sus derechos (Res. 132, art. 11). El agente del Ministerio Público interviene en defensa del orden jurídico, el patrimonio público y los derechos fundamentales (CP, art. 277, num. 7), no como apoderado de una parte.

**Interpretación.** Orientar es explicar qué derecho tiene la persona, qué vías existen (por ejemplo, conciliación ante el Ministerio Público con apoderado y luego reparación directa) y dónde puede obtener representación gratuita.

**En este caso.** La procuradora la orienta y le indica opciones de representación gratuita; si luego hay conciliación o proceso, intervendrá como Ministerio Público, no como su abogada.

**Las trampas.** Asumir su defensa pone al procurador en la silla equivocada. Negar la atención restringe sin base el escenario de orientación. El daño a una casa es un perjuicio individual, no un derecho colectivo.''',
'M49q27': '''**La regla.** Las visitas preventivas se practican a entidades estatales o a particulares que cumplen funciones públicas (D. L. 262, art. 24, num. 6). La Procuraduría vigila el cumplimiento de la ley y el ejercicio diligente de las funciones administrativas (CP, art. 277, nums. 1 y 5).

**Interpretación.** La discoteca es un particular sin funciones públicas: no es sujeto de la vigilancia preventiva. Lo vigilable es la omisión de la autoridad municipal que debe controlar el ruido y el funcionamiento de establecimientos.

**En este caso.** El procurador requiere a la alcaldía, pregunta por las visitas de control, las quejas y las medidas adoptadas, y hace seguimiento. Si la omisión persiste, considera las acciones procedentes.

**Las trampas.** La Procuraduría no impone medidas de policía ni cierra establecimientos. La visita preventiva no se extiende a cualquier particular que afecte derechos. Archivar como asunto privado ignora la omisión de la autoridad. La fama del dueño es relleno.''',
'M49q28': '''**La regla.** Quien incumpla una orden judicial en acciones populares incurre en multa hasta de cincuenta salarios mínimos mensuales, conmutable en arresto hasta de seis meses, que impone la misma autoridad mediante trámite incidental; la sanción se consulta al superior, que decide en tres días si la revoca (Ley 472, art. 41).

**Interpretación.** El exceso en la cuantía no borra el desacato probado: se corrige ajustando la sanción al límite legal. El Ministerio Público en la consulta defiende la legalidad de la sanción en ambos sentidos.

**En este caso.** El incumplimiento culposo está probado, pero la multa de 70 SMMLV supera el máximo. El procurador pide confirmar el desacato y reducir la multa a no más de 50 SMMLV.

**Las trampas.** Revocar todo premia el incumplimiento por un error de cuantía. Afirmar que no hay límite es falso. El arresto conmutable no puede superar seis meses, de modo que «un año» es ilegal. La petición de anular todo es de la parte, no del Ministerio Público.''',
}

ENSAYOS = [E('P49', 'g2', 'De la visita preventiva a la sentencia cumplida: un caso de punta a punta', ['M49'], 8, '''
Este caso recorre las tres preguntas que el examen hace sobre la función preventiva: **qué instrumento usar**, **cuándo pasar a la acción judicial o disciplinaria** y **cómo vigilar que la sentencia se cumpla**. Los hechos y los nombres son inventados.

## Los hechos

En febrero de 2027 la Procuraduría Judicial I Ambiental y Agraria de Barrancabermeja incluye en su programa preventivo el relleno sanitario regional, operado por una empresa privada que presta el servicio mediante contrato con el municipio. La procuradora envía un requerimiento de información al municipio y a la autoridad ambiental (licencia, informes de seguimiento, quejas) y programa una visita.

En la visita, el 10 de marzo, encuentra lixiviados que escurren hacia una quebrada que abastece un acueducto veredal, una celda colmatada y un informe técnico de la autoridad ambiental de enero que advierte «riesgo alto de contaminación en época de lluvias». El secretario de ambiente pide a la procuradora que «apruebe» un plan de contingencia que preparó la empresa, para tener respaldo. Además, el gerente de la empresa operadora le dice que la Procuraduría «no tiene nada que ver con un privado».

## El problema jurídico

Hay tres preguntas: (1) ¿qué puede hacer la procuradora frente a la empresa y frente al municipio?, (2) ¿basta con la prevención o hay que acudir al juez?, y (3) si hay sentencia, ¿cómo se vigila su cumplimiento?

## Las normas

- **Constitución, art. 277:** vigilar el cumplimiento de la ley y de las decisiones judiciales (num. 1), defender los intereses colectivos y el ambiente (num. 4), velar por el ejercicio eficiente de las funciones administrativas (num. 5), exigir información a funcionarios y particulares (num. 9) e interponer las acciones necesarias (inciso final).
- **Decreto Ley 262 de 2000:** visitas a entidades y a particulares que cumplen funciones públicas (art. 24, num. 6); los procuradores judiciales pueden interponer acciones populares, de cumplimiento y de tutela (art. 38); sin delegación no tienen competencia disciplinaria (art. 39).
- **Resolución PGN 132 de 2014:** escenarios de anticipación y mitigación (art. 11); principios de racionalidad, autonomía y oportunidad (art. 9); mesas de trabajo (art. 17); registro en el sistema de información (arts. 12 y 26).
- **CPACA, art. 144:** reclamación previa de 15 días antes de la acción popular, salvo inminente peligro de perjuicio irremediable.
- **Ley 472 de 1998:** medidas cautelares (art. 25), pacto de cumplimiento con auditor (art. 27), comité de verificación con el Ministerio Público (art. 34) y desacato (art. 41).

## La valoración de lo encontrado

**Frente a la empresa.** La prestación del servicio de aseo por contrato con el municipio no convierte automáticamente a la empresa en un particular que cumple funciones públicas para todo efecto; lo seguro es dirigir la vigilancia a la **entidad contratante y a la autoridad ambiental**, que tienen el deber de controlar al operador, y pedir a través de ellas la información de la operación. Si en la operación hay información sobre el servicio que la ley le exige reportar, se pide por el conducto de quienes la vigilan.

**Frente al plan de contingencia.** La procuradora **no lo aprueba**: hacerlo sería coadministrar y excedería su competencia (racionalidad, Res. 132, art. 9; CP, art. 121). Sí puede advertir por escrito lo que observa: el plan no tiene cronograma, no trata la celda colmatada y no prevé monitoreo de la quebrada.

**Frente al riesgo.** Las pruebas son fuertes: el informe técnico oficial de enero, el registro fotográfico y el acta de la visita, y la cercanía de la temporada de lluvias de abril. Hay un acueducto veredal aguas abajo. El daño todavía no se ha consumado del todo, pero ya hay escurrimiento: es un caso de **mitigación** con amenaza inminente.

## La decisión

1. **Registro.** La procuradora radica la actuación en el sistema de información y anexa el acta y las pruebas (Res. 132, arts. 12 y 26).
2. **Mesa urgente.** Convoca una mesa con el municipio, la autoridad ambiental y el acueducto veredal para fijar compromisos medibles en días, no en meses (art. 17).
3. **Acción popular.** Si los compromisos no se concretan antes de las lluvias, presenta acción popular. Como hay un informe oficial que califica el riesgo de alto y la temporada de lluvias está próxima, puede **sustentar el perjuicio irremediable** y prescindir de los 15 días del art. 144, pidiendo **medidas cautelares** (Ley 472, art. 25). Si el riesgo no fuera inminente, primero enviaría la reclamación previa y esperaría el término.
4. **Lo disciplinario.** Si encuentra omisiones de los servidores que debían controlar al operador, da traslado a la procuraduría provincial; ella no abre la actuación porque no tiene delegación (D. L. 262, art. 39). La prevención sigue en paralelo (autonomía).

## El seguimiento de la sentencia

Supongamos que en septiembre de 2027 el juez aprueba un pacto de cumplimiento. La procuradora pidió en la audiencia **metas, plazos, responsables y un auditor** (Ley 472, art. 27). En la sentencia el juez conforma el **comité de verificación**, del que ella hace parte (art. 34).

Seis meses después, el informe del auditor muestra que la celda nueva no se ha construido. La procuradora no presenta otra acción popular: informa al juez con las pruebas, pide que convoque el comité y, si el incumplimiento persiste sin causa justificada, solicita el **incidente de desacato** (art. 41), cuya multa no puede superar 50 SMMLV y se consulta al superior, que decide en tres días.

## Lo que este caso enseña

- La prevención empieza por la **información** y la **visita**; el orden de las medidas lo da la **proporcionalidad**.
- El procurador **advierte**; no aprueba ni decide por la entidad.
- El riesgo inminente y probado justifica saltar la reclamación previa, pero hay que **sustentarlo**.
- Lo disciplinario va a quien tiene la competencia; la prevención no se detiene.
- Después de la sentencia, el Ministerio Público **vigila, documenta y pide**; el juez decide.

> Para recordarlo: **informar, visitar, advertir; si el riesgo es inminente, demandar con cautela; después, comité, informe y desacato.**
''')]
