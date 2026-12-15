# -*- coding: utf-8 -*-
"""Módulo M35 · Lo contencioso administrativo desde el Ministerio Público: concepto, cautelares, recursos y repetición.
Fuentes leídas el 15 dic. 2026:
- CPACA, Normograma de la Cancillería (partes pr001 a pr007): https://cancilleria.gov.co/normograma/compilacion/docs/ley_1437_2011.htm ;
  https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr002.htm (arts. 86-123: 93-97, 102) ;
  https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr003.htm (arts. 124-161: 139, 141, 142) ;
  https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr004.htm (art. 164) ;
  https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr005.htm (arts. 207-249: 229-241, 248, 249) ;
  https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr006.htm (arts. 250-279) ;
  https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr007.htm (arts. 295-309: 300, 303).
  Estas páginas tienen corte de julio de 2019; las reformas se confrontaron con el texto de la Ley 2080 de 2021.
- Ley 2080 de 2021, Función Pública: https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=156590 (arts. 17, 59 a 77) y
  Cancillería: https://cancilleria.gov.co/normograma/compilacion/docs/ley_2080_2021.htm
- Ley 678 de 2001 (con la Ley 2195 de 2022), Cancillería: https://cancilleria.gov.co/normograma/compilacion/docs/ley_0678_2001.htm
- Constitución, art. 90: https://cancilleria.gov.co/sites/default/files/Normograma/docs/constitucion_politica_1991_pr002.htm
- Decreto 1069 de 2015 (comités de conciliación): https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/decreto_1069_2015_pr019.pdf
- Corte Constitucional: C-835 de 2003 https://www.corteconstitucional.gov.co/relatoria/2003/C-835-03.htm ;
  SU-917 de 2010 https://www.corteconstitucional.gov.co/relatoria/2010/SU917-10.htm ;
  C-634 de 2011 (decisión, en la ficha de la ANLA) https://www.anla.gov.co/wanla/eureka/jurisprudencia/sentencias/sentencia-c-634-de-2011-de-la-corte-constitucional-jurisprudencia-fuerza-vinculante-de-la-jurisprudencia-para-las-autoridades-administrativas-en-el-ejercicio-de-sus-competencias ;
  comunicado 45 de 2011 (C-816 de 2011) https://www.corteconstitucional.gov.co/comunicados/No.%2045%20comunicado%2001%20y%2002%20de%20noviembre%20de%202011.php
- Texto del art. 271 del CPACA según la Ley 2080 (fuente secundaria, solo para confirmar que se mantuvo la solicitud del Ministerio Público): https://leyonline.co/laws/ley-2080-de-2021/articulo-79
Casos y textos propios. Fechas calculadas con tools/festivos.py."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

LIB = [
 LB("CP", "Constitución Política de 1991", "Responsabilidad patrimonial del Estado", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/constitucion_politica_1991_pr002.htm",
    [("Art. 90", "El Estado responde patrimonialmente por los daños antijurídicos que le sean imputables, causados por la acción o la omisión de las autoridades públicas. Si es condenado a reparar un daño que fue consecuencia de la conducta dolosa o gravemente culposa de un agente suyo, deberá repetir contra este.")]),
 LB("L1437", "Ley 1437 de 2011 (CPACA)", "Aplicación uniforme, revocación directa y extensión de jurisprudencia", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr002.htm",
    [("Art. 10", "Las autoridades aplican las normas de manera uniforme a situaciones con los mismos supuestos fácticos y jurídicos, y tienen en cuenta las sentencias de unificación del Consejo de Estado. La C-634 de 2011 lo declaró exequible en el entendido de que también tendrán en cuenta, de preferencia, las decisiones de la Corte Constitucional que interpreten las normas constitucionales aplicables."),
     ("Art. 93", "Los actos se revocan, de oficio o a solicitud de parte, por la autoridad que los expidió o sus superiores: 1) cuando sea manifiesta su oposición a la Constitución o a la ley; 2) cuando no estén conformes con el interés público o social, o atenten contra él; 3) cuando con ellos se cause agravio injustificado a una persona."),
     ("Art. 95 y parágrafo", "La revocación procede aun demandado el acto, mientras no se haya notificado el auto admisorio. En el proceso, la autoridad demandada puede ofrecer la revocatoria, con aprobación del comité de conciliación, antes de la sentencia de segunda instancia; si el juez la halla ajustada y el demandante la acepta, el proceso termina."),
     ("Art. 97", "El acto que creó o modificó una situación particular y concreta no se revoca sin el consentimiento previo, expreso y escrito de su titular; si no lo da y la autoridad considera el acto contrario a la Constitución o a la ley, debe demandarlo. Si se obtuvo por medios ilegales o fraudulentos, lo demanda sin conciliación previa y puede pedir su suspensión provisional."),
     ("Art. 102 (mod. Ley 2080, art. 17)", "Las autoridades deben extender los efectos de una sentencia de unificación del Consejo de Estado que reconoció un derecho a quien lo pida y acredite los mismos supuestos de hecho y de derecho; la petición se presenta antes de que caduque el medio de control y la autoridad decide en 30 días. Si la niega o guarda silencio, el interesado puede acudir al Consejo de Estado dentro de los 30 días siguientes (art. 269). La petición suspende los términos para demandar.")], v=True),
 LB("L1437P2", "Ley 1437 de 2011 (CPACA), parte segunda, reformada por la Ley 2080 de 2021", "Medidas cautelares, recursos extraordinarios y nulidad electoral", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr005.htm",
    [("Art. 141, inc. 3", "El Ministerio Público o un tercero que acredite interés directo pueden pedir la nulidad absoluta del contrato. El juez puede declararla de oficio cuando esté plenamente demostrada en el proceso, siempre que hayan intervenido las partes contratantes o sus causahabientes."),
     ("Art. 142, inc. 2 y 3", "La repetición también puede intentarse mediante el llamamiento en garantía dentro del proceso de responsabilidad contra la entidad; el certificado del pagador sobre el pago es prueba suficiente para iniciar el proceso autónomo."),
     ("Art. 164, num. 2, lits. a) y l)", "Electoral: 30 días; si la elección se declara en audiencia, desde el día siguiente. Repetición: 2 años desde el día siguiente al pago o desde el vencimiento del plazo de la administración para pagar condenas."),
     ("Art. 229", "En todos los procesos declarativos, a petición de parte debidamente sustentada, antes de notificar el auto admisorio o en cualquier estado del proceso, el juez o magistrado ponente puede decretar por auto motivado las medidas necesarias para proteger provisionalmente el objeto del proceso y la efectividad de la sentencia; la decisión no implica prejuzgamiento."),
     ("Art. 230", "Las medidas pueden ser preventivas, conservativas, anticipativas o de suspensión: mantener o restablecer la situación; suspender un procedimiento o actuación administrativa, incluso contractual (solo si no hay otra forma de evitar el perjuicio); suspender provisionalmente un acto; ordenar adoptar una decisión, realizar o demoler una obra; impartir órdenes de hacer o no hacer. Si se trata de una facultad discrecional, el juez no sustituye a la autoridad: ordena que decida en un plazo."),
     ("Art. 231", "Suspensión provisional de un acto en la nulidad: procede por violación de las normas invocadas que surja del análisis del acto frente a ellas o de las pruebas aportadas; si además se pide restablecimiento o indemnización, debe probarse al menos sumariamente el perjuicio. Las demás medidas exigen: demanda razonablemente fundada en derecho, prueba sumaria de la titularidad del derecho, ponderación de intereses que muestre que negarla es más gravoso para el interés público, y perjuicio irremediable o riesgo serio de que la sentencia resulte nugatoria."),
     ("Art. 232", "El solicitante presta caución; no se exige en la suspensión provisional de actos, en los procesos de derechos colectivos y de tutela, ni cuando la pide una entidad pública."),
     ("Art. 233", "La medida puede pedirse desde la demanda y en cualquier estado. Del escrito se corre traslado por cinco días (en auto separado, que no tiene recursos) y se decide en los diez días siguientes; en audiencia se resuelve allí. Negada, solo puede pedirse de nuevo por hechos sobrevinientes, y contra lo que se decida no procede recurso."),
     ("Art. 234", "Medida de urgencia: desde la solicitud y sin notificar a la otra parte, cuando no es posible agotar el trámite del art. 233; la decisión es recurrible y se cumple de inmediato, previa caución si se exige."),
     ("Art. 235", "El demandado o afectado puede pedir el levantamiento prestando caución; la medida puede modificarse o revocarse en cualquier estado, de oficio o a petición, si no se cumplieron o ya no se cumplen sus requisitos o es necesario variarla. El beneficiado informa en tres días los cambios sustanciales."),
     ("Arts. 237 a 239", "Ningún acto anulado o suspendido puede reproducirse si conserva en esencia las mismas disposiciones, salvo que desaparezcan sus fundamentos. Reproducido un acto suspendido, se pide en el mismo proceso la suspensión del nuevo, con su copia, y se decide de inmediato. Reproducido un acto anulado, se pide la suspensión y la nulidad del nuevo con escrito razonado al juez que anuló; si la acusación es fundada, suspende de inmediato, corre traslado, convoca audiencia, anula y compulsa copias penales y disciplinarias."),
     ("Art. 240", "Salvo la suspensión de actos generales, si la medida se revoca por improcedente o la sentencia es desestimatoria, el solicitante responde por los perjuicios, que se liquidan por incidente promovido dentro de los 30 días siguientes a la ejecutoria."),
     ("Art. 241 (inc. 2 mod. Ley 2080, art. 60)", "El incumplimiento de una medida cautelar da lugar a desacato con multas sucesivas por cada día de retardo de hasta dos salarios mínimos mensuales, sin exceder cincuenta; las impone el mismo juez por incidente al representante legal o director de la entidad o al particular responsable; contra la decisión procede reposición, que se resuelve en cinco días. Incumplir los términos para decidir una medida es falta grave."),
     ("Arts. 243 y 243A (Ley 2080, arts. 62 y 63)", "Es apelable el auto que decreta, deniega o modifica una medida cautelar (efecto devolutivo); no tienen recursos ordinarios los autos que levantan o revocan medidas, ni el que niega la nueva solicitud del art. 233, ni el que corre traslado de la solicitud de medida, ni el que decide la solicitud de asunción del art. 271."),
     ("Art. 248 y 249 (par. adic. Ley 2080, art. 68)", "La revisión procede contra sentencias ejecutoriadas del Consejo de Estado, los tribunales y los jueces administrativos; las de los jueces las revisan los tribunales; las de los tribunales, las secciones del Consejo de Estado. Las reglas de competencia se aplican también a la revisión del art. 20 de la Ley 797 de 2003."),
     ("Art. 250", "Causales de revisión, entre otras: documentos decisivos hallados después de la sentencia; sentencia fundada en documentos falsos o adulterados; dictamen de peritos condenados penalmente por ese dictamen; violencia o cohecho declarados en sentencia penal; nulidad originada en la sentencia sin recurso; aparición de quien tenga mejor derecho; pérdida de aptitud del beneficiario de una prestación periódica; contradicción con una sentencia anterior con cosa juzgada entre las mismas partes."),
     ("Art. 251", "La revisión se interpone dentro del año siguiente a la ejecutoria; en las causales 3 y 4, desde la ejecutoria de la sentencia penal; en la 7, desde que ocurra el motivo; en los casos del art. 20 de la Ley 797 de 2003, dentro de los cinco años siguientes a la ejecutoria."),
     ("Arts. 256 a 262 (257 y 261 mod. Ley 2080, arts. 71 y 72)", "Recurso extraordinario de unificación: procede contra sentencias de única y segunda instancia de los tribunales que contraríen una sentencia de unificación del Consejo de Estado; si la sentencia es patrimonial, exige cuantía mínima de 250 salarios mínimos en nulidad y restablecimiento y en lo tributario, y de 450 en contractual, reparación directa y repetición; en lo laboral no se exige cuantía. Lo interponen las partes o terceros agraviados (art. 260) dentro de los 10 días siguientes a la ejecutoria (art. 261)."),
     ("Arts. 269 a 271 (Ley 2080, arts. 77 a 79)", "Negada la extensión de jurisprudencia, se acude al Consejo de Estado (art. 269). Son sentencias de unificación las que dicta el Consejo de Estado por importancia jurídica, trascendencia económica o social o necesidad de unificar o sentar jurisprudencia, las que resuelven recursos extraordinarios y las de revisión eventual (art. 270). El Consejo de Estado puede asumir asuntos pendientes de oficio, por remisión, a solicitud de parte, de la Agencia Nacional de Defensa Jurídica del Estado o del Ministerio Público; la solicitud no suspende el proceso y el auto que decide no tiene recursos (art. 271)."),
     ("Arts. 275 y 277", "Es nulo el acto de elección, entre otras causales, cuando se elige a quien no cumple los requisitos o está inhabilitado (art. 275, num. 5). Si el demandante pide la suspensión provisional en la demanda, se resuelve en el auto admisorio (art. 277, texto leído en versión de 2019)."),
     ("Art. 300", "El Procurador General interviene directamente o por medio de los procuradores delegados ante el Consejo de Estado y de los procuradores judiciales para asuntos administrativos ante tribunales y juzgados.")], v=True),
 LB("L678", "Ley 678 de 2001, modificada por la Ley 2195 de 2022 (acción de repetición y llamamiento en garantía)", "Repetición", "Cancillería · Normograma",
    "https://cancilleria.gov.co/normograma/compilacion/docs/ley_0678_2001.htm",
    [("Art. 2", "La repetición es una acción de responsabilidad patrimonial contra el servidor o exservidor, o el particular con funciones públicas, cuya conducta dolosa o gravemente culposa dio lugar a una condena, conciliación u otra forma de terminación de un conflicto pagada por el Estado; con el mismo fin puede llamársele en garantía."),
     ("Art. 4", "Es deber de las entidades ejercer la repetición o el llamamiento en garantía cuando el daño fue consecuencia de dolo o culpa grave de sus agentes; incumplirlo es falta disciplinaria. El comité de conciliación decide y deja constancia de sus razones."),
     ("Art. 5 (mod. Ley 2195, art. 39)", "Hay dolo cuando el agente quiere la realización de un hecho ajeno a las finalidades del servicio. Se presume, entre otros casos, cuando el acto fue anulado por desviación de poder, indebida o falsa motivación o ausencia de motivación; cuando hubo condena penal o disciplinaria a título de dolo por los mismos daños; y cuando se actuó con desviación de poder."),
     ("Art. 6 (mod. Ley 2195, art. 40)", "Se presume la culpa grave cuando el daño es consecuencia de una infracción directa a la Constitución o a la ley, o de una inexcusable omisión o extralimitación en el ejercicio de las funciones."),
     ("Art. 8 (mod. Ley 2195, art. 41)", "La entidad directamente perjudicada debe ejercer la repetición dentro de los seis meses siguientes al pago total o al de la última cuota; si no lo hace, pueden ejercerla el Ministerio Público y el Ministerio de Justicia por medio de la Agencia Nacional de Defensa Jurídica del Estado. Cualquier persona puede pedir a los legitimados que la ejerzan. El representante legal que no la presente en ese plazo incurre en falta disciplinaria."),
     ("Art. 9", "Ninguna de las entidades legitimadas puede desistir de la repetición."),
     ("Art. 11 (mod. Ley 2195, art. 42)", "La repetición caduca a los cinco años contados desde el día siguiente al pago o, a más tardar, desde el vencimiento del plazo del art. 192 del CPACA; se aplica a las condenas y conciliaciones ejecutoriadas después de su vigencia."),
     ("Art. 12 (mod. Ley 2195, art. 48)", "En la repetición hay audiencia de conciliación judicial. La entidad puede conciliar el capital según ingresos y patrimonio del demandado: ingresos hasta 10 salarios mínimos y patrimonio hasta 150, pago mínimo del 50 %; hasta 15 y hasta 250, 60 %; hasta 20 y hasta 300, 70 %; más, 80 %. El demandado prueba sus ingresos y patrimonio y el juez aprueba si se cumplen los criterios."),
     ("Art. 13", "Sin proceso judicial, las entidades obligadas a repetir pueden conciliar en los mismos términos del art. 12 ante los agentes del Ministerio Público; el acuerdo se remite al juez competente para su aprobación."),
     ("Art. 19 (mod. Ley 2195, art. 44)", "En los procesos de responsabilidad contra el Estado (contractuales, reparación directa y nulidad y restablecimiento), la entidad perjudicada o el Ministerio Público pueden pedir el llamamiento en garantía del agente que desplegó la acción u omisión, para decidir en el mismo proceso la responsabilidad de la administración y la del funcionario; se tramita en cuaderno separado."),
     ("Arts. 23 a 25 (mod. Ley 2195, arts. 45 a 47)", "En la repetición proceden el embargo y secuestro de bienes según el CGP, incluido el salario dentro de los límites legales; el juez decreta las medidas pedidas antes de notificar el auto admisorio; el secuestro de bienes sujetos a registro se practica una vez inscrito el embargo.")],
    vig="Reformada por la Ley 2195 de 2022 (arts. 39 a 49). El art. 164 del CPACA mantiene dos años de caducidad para la repetición; la Ley 2195 fijó cinco en el art. 11 de la Ley 678: verifique la armonización en la jurisprudencia del Consejo de Estado.", v=True),
 LB("L797", "Ley 797 de 2003, art. 20 (revisión de reconocimientos de sumas periódicas)", "Revisión de pensiones reconocidas judicialmente", "Corte Constitucional (texto transcrito en la C-835 de 2003)",
    "https://www.corteconstitucional.gov.co/relatoria/2003/C-835-03.htm",
    [("Art. 20", "Las providencias que decreten reconocimientos de sumas periódicas o pensiones a cargo del tesoro público pueden ser revisadas por el Consejo de Estado o la Corte Suprema, según sus competencias, a solicitud del Gobierno (Ministerio del Trabajo o de Hacienda), del Contralor General o del Procurador General, cuando el reconocimiento se obtuvo con violación del debido proceso o cuando la cuantía excede lo debido según la ley, pacto o convención aplicables."),
     ("C-835 de 2003", "Declaró inexequible la expresión «en cualquier tiempo»; el término es el del recurso de revisión (hoy, cinco años según el art. 251 del CPACA).")]),
 LB("SU917", "Sentencia SU-917 de 2010 de la Corte Constitucional", "Motivación del retiro de provisionales", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2010/SU917-10.htm",
    [("Subregla", "El nominador debe motivar el acto de retiro de quien ocupa en provisionalidad un cargo de carrera; la discrecionalidad nunca es absoluta y la falta de motivación es, por sí sola, vicio de nulidad. El retiro procede por causales constitucionales o legales, como la provisión del cargo por concurso.")]),
 LB("C634", "Sentencia C-634 de 2011 de la Corte Constitucional", "Art. 10 del CPACA: precedente", "ANLA · Eureka (ficha de la sentencia)",
    "https://www.anla.gov.co/wanla/eureka/jurisprudencia/sentencias/sentencia-c-634-de-2011-de-la-corte-constitucional-jurisprudencia-fuerza-vinculante-de-la-jurisprudencia-para-las-autoridades-administrativas-en-el-ejercicio-de-sus-competencias",
    [("Decisión", "Exequible el art. 10 del CPACA en el entendido de que las autoridades tendrán en cuenta, junto con las sentencias de unificación del Consejo de Estado, de manera preferente, las decisiones de la Corte Constitucional que interpreten las normas constitucionales aplicables."),
     ("C-816 de 2011 (comunicado 45)", "Incisos 1 y 7 del art. 102 exequibles en el entendido de que, al extender los efectos de las sentencias de unificación, las autoridades deben observar con preferencia los precedentes de la Corte Constitucional que interpreten las normas constitucionales aplicables.")]),
 LB("D1069C", "Decreto 1069 de 2015 (comités de conciliación)", "Funciones del comité en repetición", "Cancillería · Normograma",
    "https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/decreto_1069_2015_pr019.pdf",
    [("Art. 2.2.4.3.1.2.5, nums. 5 a 7", "El comité determina en cada caso la procedencia de la conciliación y señala la posición institucional que fija los parámetros dentro de los cuales actúa el apoderado; estudia las condenas para decidir la repetición e informa al coordinador de los agentes del Ministerio Público ante lo contencioso, con la sentencia y la prueba del pago, y las razones si decide no repetir; decide el llamamiento en garantía con fines de repetición.")]),
]

LECC = [
 L('M35l1', 'El agente del Ministerio Público ante lo contencioso: sujeto procesal especial', '''
El Procurador General interviene ante la jurisdicción directamente o por medio de los **procuradores delegados** ante el Consejo de Estado y de los **procuradores judiciales para asuntos administrativos** ante tribunales y juzgados (CPACA, art. 300). El art. 303 le da dos papeles: **demandante** o **sujeto procesal especial**, en todos los procesos e incidentes, en defensa del **orden jurídico**, del **patrimonio público** y de los **derechos y garantías fundamentales**.

| Atribución especial (art. 303) | Para qué la usa el procurador |
|---|---|
| Pedir la **vinculación** de servidores o exservidores con dolo o culpa grave | Llamamiento en garantía con fines de repetición |
| Pedir la **nulidad** de actos y la **nulidad absoluta** de contratos | Demandar o pedir la declaratoria (art. 141) |
| **Recurrir** los autos que aprueben o imprueben conciliaciones | Proteger el patrimonio público |
| Interponer los **recursos extraordinarios** | Revisión y unificación |
| Pedir la **extensión de la jurisprudencia** y la revisión eventual | Arts. 102 y 269 |

**El concepto no es la defensa de la entidad.** El agente no es apoderado de nadie: si el acto demandado es ilegal, su concepto pide la nulidad aunque perjudique a la entidad pública. Ejemplo: el retiro de un provisional en cargo de carrera sin motivación es nulo por esa sola circunstancia (**SU-917 de 2010**).

**Precedente (art. 10).** Las autoridades aplican la ley de manera uniforme y tienen en cuenta las sentencias de unificación del Consejo de Estado; según la **C-634 de 2011**, también, y **de preferencia**, las decisiones de la Corte Constitucional que interpretan las normas constitucionales aplicables. La misma condición rige la **extensión de jurisprudencia** (C-816 de 2011, sobre el art. 102).

**Extensión y unificación.** Negada la extensión o guardado silencio por la autoridad, el interesado acude al **Consejo de Estado** dentro de los **30 días** siguientes (arts. 102 y 269, con la Ley 2080). El Ministerio Público puede pedir al Consejo de Estado que **asuma** un asunto para dictar sentencia de unificación; la solicitud **no suspende** el proceso (art. 271).

**Nulidad electoral y nulidad absoluta del contrato.** Cualquier persona, y por tanto el agente, puede demandar la elección (art. 139) en **30 días** desde el día siguiente a la declaratoria en audiencia (art. 164, num. 2, lit. a). La nulidad absoluta del contrato la pide el Ministerio Público, y el juez puede declararla **de oficio** si está plenamente probada y las partes intervinieron (art. 141).

> Para recordarlo: el procurador defiende la legalidad, no a la entidad; su cliente es el orden jurídico.
''', rec='Art. 303: demandante o sujeto procesal especial. Concepto independiente. Art. 10 con la C-634: Consejo de Estado y, de preferencia, Corte Constitucional en lo constitucional.', trampa='Creer que el Ministerio Público debe respaldar a la entidad pública demandada porque «defiende el patrimonio público».', fuentes=['L1437P2', 'L1437', 'C634', 'SU917']),
 L('M35l2', 'Medidas cautelares: qué pedir, con qué prueba y qué recurso', '''
**Procedencia (art. 229).** En **todos los procesos declarativos**, a petición sustentada, desde la demanda y en cualquier estado. No es prejuzgamiento. Clases (art. 230): preventivas, conservativas, anticipativas o de suspensión; incluso suspender un **procedimiento contractual**, si no hay otra forma de evitar el perjuicio. El juez **no sustituye** a la autoridad en lo discrecional.

**Requisitos (art. 231): dos regímenes.**

| Medida | Qué debe mostrarse |
|---|---|
| **Suspensión provisional** de un acto en la nulidad | Violación que surja de confrontar el acto con las normas invocadas o de las pruebas aportadas (si hay restablecimiento, prueba sumaria del perjuicio) |
| **Cualquier otra** | Demanda razonablemente fundada; titularidad sumaria del derecho; ponderación de intereses; perjuicio irremediable o riesgo de que la sentencia sea nugatoria |

**Caución (art. 232):** no se exige en la suspensión provisional de actos, en derechos colectivos, en tutela ni **cuando la pide una entidad pública**.

**Trámite (arts. 233 y 234).** Traslado de **cinco días** y decisión en los **diez** siguientes. En **urgencia**, sin traslado previo. Negada, solo se pide de nuevo por **hechos sobrevinientes**.

**Recursos (Ley 2080).** El auto que **decreta, niega o modifica** una medida es **apelable** en efecto **devolutivo** (art. 243); por estado, se sustenta por escrito en **tres días** (art. 244); el superior resuelve en **20 días** (art. 236). En única instancia, contra el auto del ponente procede **súplica** (art. 246). **No** tienen recursos los autos que **levantan o revocan** medidas (art. 243A).

**Después de la medida.** Si se incumple: **desacato** ante el mismo juez, multas de hasta **2 salarios mínimos por día**, máximo **50** (art. 241). Si se **reproduce** un acto **suspendido**, se pide en el mismo proceso la suspensión del nuevo (art. 238); si se reproduce un acto **anulado**, escrito razonado al juez que anuló (art. 239). El solicitante responde por los perjuicios si la medida era improcedente, salvo la suspensión de actos generales (art. 240).

> Para recordarlo: suspensión de actos = confrontación normativa y sin caución; las demás = cuatro requisitos.
''', rec='Suspensión: confrontación con normas superiores. Otras medidas: fumus, titularidad, ponderación y perjuicio. Apelación devolutiva en 3 días; súplica en única instancia; levantamiento sin recurso.', trampa='Exigir perjuicio irremediable o caución para la suspensión provisional de un acto general.', fuentes=['L1437P2']),
 L('M35l3', 'Recursos que interpone el agente: apelación, queja, revisión y unificación', '''
**Apelación de sentencias (art. 247, Ley 2080).** Se interpone y sustenta ante quien dictó la sentencia dentro de los **10 días** siguientes a su notificación. La notificación electrónica se entiende hecha **dos días hábiles** después del envío y el término corre al día siguiente (art. 205). El agente **puede apelar aunque la entidad condenada no lo haga**: su interés es el orden jurídico y el patrimonio público.

**Queja (art. 245).** Si el juez niega la apelación (por ejemplo, porque «el Ministerio Público no es parte»), procede la queja para que el superior decida.

**Revisión (arts. 248 a 251).** Contra **sentencias ejecutoriadas**. La de un juez la revisa el **tribunal**; la de un tribunal, el **Consejo de Estado**. Término: **un año** desde la ejecutoria (las causales de violencia o cohecho y de peritos condenados corren desde la sentencia penal).

**Revisión especial de pensiones (Ley 797 de 2003, art. 20).** Para reconocimientos de sumas periódicas obtenidos con violación del debido proceso o con **cuantía mayor a la debida**, la pide el **Procurador General**, el Contralor o el Gobierno; la C-835 de 2003 eliminó «en cualquier tiempo» y el CPACA fija **cinco años** desde la ejecutoria (art. 251). El procurador judicial no la interpone por sí mismo: documenta el caso y lo pone en conocimiento del Procurador General.

**Unificación (arts. 256 a 262, con la Ley 2080).**

| Punto | Regla |
|---|---|
| Contra qué | Sentencias de única o segunda instancia de **tribunales** que contraríen una sentencia de unificación del Consejo de Estado |
| Cuantía | 250 salarios mínimos en nulidad y restablecimiento; 450 en contractual, reparación directa y repetición; **sin cuantía en lo laboral** |
| Término | **10 días** desde la ejecutoria |
| Legitimación | Partes y terceros agraviados; el Ministerio Público, por el art. 303, num. 5 |

> Para recordarlo: ordinarios contra lo que no está en firme; extraordinarios contra lo ejecutoriado, con causal, término y competencia propios.
''', rec='Apelación: 10 días desde la notificación (2 días hábiles después del envío). Revisión: 1 año; Ley 797: 5 años, la pide el Procurador General. Unificación: 10 días desde la ejecutoria; en lo laboral sin cuantía.', trampa='Contar el término de apelación desde el envío del correo, o aplicar el umbral de 250 salarios mínimos a un asunto laboral.', fuentes=['L1437P2', 'L797']),
 L('M35l4', 'Repetición: de la condena al patrimonio del agente', '''
**Fundamento.** Si el Estado es condenado a reparar un daño causado por la **conducta dolosa o gravemente culposa** de un agente suyo, **deberá repetir** contra este (CP, art. 90, inc. 2; CPACA, art. 142). Cubre condenas, **conciliaciones** y otras formas de terminación (Ley 678, art. 2). Sin dolo ni culpa grave no hay repetición: una condena por un **régimen objetivo** no prueba la culpa del agente.

**Presunciones (Ley 678, arts. 5 y 6, mod. Ley 2195 de 2022).**
- **Dolo:** acto anulado por **desviación de poder**, falsa, indebida o ausente motivación; condena penal o disciplinaria dolosa por los mismos daños.
- **Culpa grave:** infracción **directa** de la Constitución o la ley; **inexcusable** omisión o extralimitación.
Las presunciones invierten la carga: el demandado debe desvirtuarlas.

**Quién y cuándo.**

| Regla | Contenido |
|---|---|
| Entidad perjudicada | Debe demandar en los **seis meses** siguientes al pago total (art. 8) |
| Ministerio Público y Agencia | Si la entidad no lo hace en ese plazo |
| Caducidad | **Cinco años** desde el día siguiente al pago (art. 11, mod. Ley 2195); el art. 164 del CPACA conserva dos años: si es posible, actúe dentro de ambos |
| Desistimiento | Prohibido (art. 9) |
| Conciliación previa | **Facultativa** (Ley 2220, art. 93) |

**Llamamiento en garantía (art. 19).** En contractuales, reparación directa y nulidad y restablecimiento, la entidad **o el Ministerio Público** pueden pedir que se llame al agente, para decidir en el mismo proceso su responsabilidad; va en cuaderno separado.

**Medidas cautelares (arts. 23 a 25).** Embargo y secuestro de bienes y del salario dentro de los límites legales; el juez decreta las pedidas **antes de notificar el auto admisorio**.

**Conciliación (arts. 12 y 13).** Judicial o extrajudicial ante el agente del Ministerio Público, con pagos mínimos según ingresos y patrimonio del demandado: **50 %, 60 %, 70 % u 80 %** del capital.

**El comité de conciliación** decide si repite e informa al coordinador de los agentes del Ministerio Público, con la sentencia, la prueba del pago y sus razones si no repite (Decreto 1069, art. 2.2.4.3.1.2.5).

> Para recordarlo: dolo o culpa grave probados, seis meses para la entidad y luego el Ministerio Público.
''', rec='CP 90 inc. 2. Presunciones de dolo y culpa grave. Seis meses para la entidad; luego el Ministerio Público. Embargo antes de notificar el admisorio. Conciliación con mínimos de 50 a 80 %.', trampa='Tratar los seis meses del art. 8 como término de caducidad, o repetir por toda condena aunque no haya dolo ni culpa grave.', fuentes=['CP', 'L678', 'D1069C', 'L1437P2']),
]

MAPA = T('Lo contencioso desde el Ministerio Público',
  T('!Papel del agente (art. 303)', 'Demandante o sujeto procesal especial', 'Concepto independiente', 'Precedente: art. 10 y C-634', 'Extensión (102, 269) y asunción (271)'),
  T('!Medidas cautelares', 'Suspensión: confrontación normativa', 'Otras: cuatro requisitos', 'Urgencia sin traslado', 'Desacato y reproducción del acto'),
  T('!Recursos', 'Apelación de sentencias en 10 días', 'Queja y súplica', 'Revisión: 1 año; Ley 797: 5 años', 'Unificación: 10 días, cuantías'),
  T('!Repetición', 'Dolo o culpa grave', 'Seis meses para la entidad', 'Llamamiento en garantía', 'Embargo y conciliación con mínimos'))

QS = [
 MQ('M35q01', 'En el Juzgado Administrativo de Montería cursa la nulidad y restablecimiento de Rocío Ditta, auxiliar de enfermería nombrada en provisionalidad en un cargo de carrera de la secretaría de salud departamental. La resolución de retiro dice solo «por necesidades del servicio y en uso de la facultad discrecional». Una semana después el cargo se proveyó con otra provisional. La demandante es afiliada a un sindicato. El apoderado de la gobernación pide al procurador «acompañar la defensa de la entidad pública».',
   'De acuerdo con el artículo 303 del CPACA y la jurisprudencia constitucional sobre el retiro de servidores provisionales, el concepto del procurador judicial debe',
   ('pedir que se acceda a la nulidad, porque el retiro de un provisional debe motivarse y la sola mención de la facultad discrecional no es una motivación', 'Correcto. SU-917 de 2010: la falta de motivación es, por sí sola, vicio de nulidad; el agente conceptúa con independencia (art. 303).'),
   [('respaldar a la gobernación, porque el Ministerio Público defiende en el proceso a las entidades públicas y protege su patrimonio frente a las condenas judiciales', 'Silla equivocada: el agente defiende el orden jurídico, no a la entidad demandada.'),
    ('pedir que se nieguen las pretensiones, porque el provisional no tiene derechos de carrera y puede ser retirado sin explicar las razones del retiro', 'Confunde estabilidad con motivación: sin estabilidad de carrera, el acto igual debe motivarse.'),
    ('abstenerse de rendir concepto, porque el Ministerio Público solo conceptúa cuando el asunto compromete derechos colectivos o patrimonio público', 'Falso: el art. 303 lo habilita en todos los procesos, también para defender derechos fundamentales.')],
   'CPACA, art. 303; Corte Constitucional, SU-917 de 2010', lib='SU917', d=3, b=5, f='mejor', r='Provisional en cargo de carrera: retiro motivado o nulidad.'),

 MQ('M35q02', 'El procurador judicial de Riohacha demandó la nulidad de un decreto de la alcaldía que autorizó instalar casetas comerciales permanentes en un parque, contra un acuerdo del concejo que prohíbe esa ocupación del espacio público. En la demanda pidió la suspensión provisional y anexó el acuerdo. La secretaría del juzgado le pide prestar caución y probar un perjuicio irremediable. Un vendedor del parque escribió al juzgado apoyando el decreto.',
   'Conforme a los artículos 229, 231 y 232 del CPACA, el procurador judicial debe sostener que la suspensión provisional del decreto',
   ('procede si la violación surge de confrontar el decreto con el acuerdo invocado, sin que deba prestar caución ni probar un perjuicio irremediable', 'Correcto. Art. 231, inc. 1: régimen propio de la suspensión; art. 232: no hay caución en la suspensión de actos ni cuando la pide una entidad pública.'),
   [('exige caución, porque el Ministerio Público no es la víctima del decreto y debe garantizar los perjuicios que la medida cause a los vendedores del parque', 'La suspensión provisional de actos está exenta de caución (art. 232).'),
    ('exige probar un perjuicio irremediable y una ponderación de intereses, porque esos requisitos se aplican a toda medida cautelar sin excepción', 'Regla general donde rige la especial: esos requisitos son para las demás medidas.'),
    ('solo puede pedirse después de notificado el auto admisorio, porque antes no hay proceso en el que el juez pueda adoptar medidas cautelares', 'Falso: puede pedirse desde la demanda y decretarse antes de notificar el admisorio (arts. 229 y 233).')],
   'CPACA, arts. 229, 231 y 232', lib='L1437P2', d=3, b=4, f='quepasa', r='Suspensión de un acto: confrontación normativa y sin caución.'),

 MQ('M35q03', 'En una reparación directa en el Juzgado Administrativo de Florencia, una familia pide como medida cautelar que se ordene al municipio construir un muro de contención detrás de su casa. Aporta fotos sin fecha y la declaración de un vecino. El municipio aportó un informe técnico de gestión del riesgo, firmado por un ingeniero, según el cual el talud es estable y las grietas son anteriores a la obra que se reprocha. El juez pide concepto al procurador.',
   'Según los artículos 229, 230 y 231 del CPACA, el concepto del procurador judicial sobre la medida pedida debe ser',
   ('desfavorable, porque esta medida exige buen derecho aparente, ponderación y perjuicio irremediable, y las pruebas no los muestran', 'Correcto. Art. 231, inc. 2: requisitos acumulativos; el informe técnico desvirtúa el riesgo y las fotos sin fecha no lo prueban.'),
   [('favorable, porque cuando se alega riesgo para la vida el juez debe decretar la medida sin examinar los requisitos legales', 'Falso: los requisitos del art. 231 se aplican siempre; el riesgo debe probarse.'),
    ('favorable, siempre que los demandantes presten caución suficiente, porque la caución suple la falta de prueba del perjuicio que alegan', 'La caución garantiza perjuicios; no reemplaza los requisitos de la medida.'),
    ('desfavorable, porque las medidas cautelares no proceden en la reparación directa sino solo en los procesos de nulidad de actos', 'Razón falsa: proceden en todos los procesos declarativos (art. 229).')],
   'CPACA, arts. 229 a 231', lib='L1437P2', d=3, b=5, f='mejor', r='Medida distinta de la suspensión: cuatro requisitos y prueba.'),

 MQ('M35q04', 'La ESE departamental de Putumayo abrió en Mocoa una licitación para comprar ambulancias con un requisito técnico que, según el estudio del procurador judicial, solo cumple un proveedor y no tiene justificación en el estudio previo. El procurador demandó la nulidad del acto que fijó ese requisito. La audiencia de adjudicación es en dos días hábiles. La ESE publicó en su página que «el proceso no se detendrá».',
   'Con base en los artículos 230 y 234 del CPACA, la solicitud más ajustada del procurador judicial en este proceso de nulidad es',
   ('pedir como medida de urgencia la suspensión del procedimiento de selección, sin traslado previo, porque no hay tiempo de agotar el trámite ordinario', 'Correcto. Art. 230, num. 2 (suspender un procedimiento, incluso contractual) y art. 234 (urgencia sin notificar antes a la otra parte).'),
   [('pedir después la suspensión del contrato que se firme, porque antes de la adjudicación no hay actuación contractual que pueda suspenderse', 'Falso: el art. 230 permite suspender el procedimiento contractual.'),
    ('pedir la medida con traslado de cinco días a la ESE, porque la contradicción previa es obligatoria aun cuando la situación sea de extrema urgencia', 'Ignora la excepción de urgencia del art. 234.'),
    ('pedir al juez que adjudique a otro oferente, porque el juez puede reemplazar a la entidad cuando su decisión es ilegal o arbitraria', 'El juez no sustituye a la autoridad en lo discrecional (art. 230, par.).')],
   'CPACA, arts. 230 y 234', lib='L1437P2', d=3, b=5, f='mejor', r='Urgencia: medida sin traslado; puede suspender el procedimiento contractual.'),

 MQ('M35q05', 'El Juzgado Administrativo de Pereira negó la suspensión provisional que pidió el procurador judicial contra una resolución de la alcaldía. El auto se dictó fuera de audiencia y se notificó por estado el jueves 3 de junio de 2027. El lunes 7 de junio de 2027 es festivo. El abogado del tercero interesado afirma que «contra la negativa de una medida no hay apelación». El procurador prepara el recurso.',
   'De acuerdo con los artículos 236, 243 y 244 del CPACA (modificados por la Ley 2080 de 2021), el procurador judicial puede',
   ('apelar y sustentar por escrito a más tardar el miércoles 9 de junio de 2027, recurso que se concede en el efecto devolutivo', 'Correcto. Art. 243, num. 5 (apelable, devolutivo); art. 244, num. 3 (tres días por estado). Días 4, 8 y 9 de junio.'),
   [('apelar hasta el martes 8 de junio de 2027, porque el lunes 7 se cuenta como hábil dentro del término de tres días', 'Cuenta el festivo como hábil.'),
    ('interponer solo reposición, porque el auto que niega una medida cautelar no es apelable y queda en firme si no se repone', 'Falso: el auto que niega una medida es apelable (art. 243, num. 5).'),
    ('apelar dentro de los diez días siguientes, en el efecto suspensivo, porque la negativa equivale a un auto que pone fin al proceso', 'Diez días es para sentencias; el efecto es devolutivo.')],
   'CPACA, arts. 236, 243 y 244 (Ley 2080, arts. 59, 62 y 64)', lib='L1437P2', d=3, b=3, f='calculo', r='Auto que niega medida: apelación en 3 días por estado, efecto devolutivo.'),

 MQ('M35q06', 'Ahora el mismo asunto se tramita en única instancia ante el Tribunal Administrativo del Quindío, en Armenia. El magistrado ponente negó, por auto notificado por estado, la suspensión provisional que pidió el procurador judicial contra un acuerdo departamental. La sala dual del tribunal sesiona los martes. El apoderado del departamento sostiene que el recurso procedente es la apelación ante el Consejo de Estado.',
   'Según los artículos 243 y 246 del CPACA (modificados por la Ley 2080 de 2021), contra el auto del ponente el procurador judicial debe interponer',
   ('súplica, porque el auto del ponente que niega una medida en un proceso de única instancia es de los que la ley somete a ese recurso', 'Correcto. Art. 246, num. 2: autos del art. 243, nums. 1 a 8, dictados en única instancia; la deciden los demás magistrados.'),
   [('apelación ante el Consejo de Estado, porque todo auto que niega una medida cautelar es apelable ante el superior funcional del tribunal', 'En única instancia no hay superior que conozca en apelación: procede súplica.'),
    ('queja ante el Consejo de Estado, porque la queja procede contra cualquier auto del ponente que deniega una solicitud del agente', 'La queja procede cuando se niega o rechaza la apelación, no aquí.'),
    ('revisión ante la Sala Plena, porque contra las decisiones de única instancia solo proceden los recursos extraordinarios', 'La revisión procede contra sentencias ejecutoriadas, no contra autos.')],
   'CPACA, arts. 243 y 246 (Ley 2080, arts. 62 y 66)', lib='L1437P2', d=3, b=4, f='contrastado', r='Única instancia: contra el auto del ponente, súplica.'),

 MQ('M35q07', 'En el Juzgado Administrativo de Cartagena estaba suspendida la ejecución de una obra de relleno en zona de manglar. El contratista prestó caución y el juez levantó la medida por auto notificado por estado. El procurador judicial considera que la caución no compensa el daño ambiental posible y quiere apelar. El sustanciador encontró que el contratista cambió de representante legal la semana pasada.',
   'Conforme a los artículos 235, 236 y 243A del CPACA (con la Ley 2080 de 2021), frente al auto que levantó la medida el procurador judicial',
   ('no puede interponer recurso alguno, porque las decisiones que levantan una medida cautelar no son susceptibles de recursos ordinarios', 'Correcto. Art. 236 y art. 243A, num. 2: el auto que levanta o revoca medidas no tiene recursos.'),
   [('puede apelar en el efecto devolutivo, porque todos los autos que deciden sobre medidas cautelares son apelables sin excepción', 'Regla general donde rige la excepción del art. 243A.'),
    ('puede apelar en el efecto suspensivo, porque el levantamiento de una medida ambiental pone en riesgo cierto el objeto del proceso', 'No hay recurso; y el efecto suspensivo no corresponde.'),
    ('puede interponer súplica ante los demás jueces del circuito, porque el levantamiento lo decidió un juez de primera instancia', 'La súplica es contra autos de ponentes en corporaciones, no de jueces.')],
   'CPACA, arts. 235, 236 y 243A (Ley 2080, art. 63)', lib='L1437P2', d=2, b=3, f='quepasa', r='Levantar o revocar una medida: sin recurso.'),

 MQ('M35q08', 'El Juzgado Administrativo de Turbo suspendió provisionalmente un decreto municipal que cobraba una contribución sin respaldo legal. Dos meses después, el procurador judicial recibe facturas expedidas por la tesorería con fecha posterior a la ejecutoria de la suspensión, y una circular del alcalde que ordena «seguir recaudando hasta la sentencia». El alcalde fue elegido por un partido distinto al del concejo.',
   'De acuerdo con el artículo 241 del CPACA (modificado por la Ley 2080 de 2021), la actuación más ajustada del procurador judicial es',
   ('pedir al mismo juez que abra incidente de desacato contra el alcalde, con multas de hasta dos salarios mínimos diarios sin superar cincuenta', 'Correcto. Art. 241: el incumplimiento de la medida se sanciona por incidente ante el juez que la dictó.'),
   [('presentar acción de tutela contra el municipio, porque el incumplimiento de una medida cautelar solo se corrige por esa vía constitucional residual', 'El CPACA trae su propio mecanismo: el desacato del art. 241.'),
    ('pedir al juez que ordene el arresto del alcalde, porque el desacato en lo contencioso se sanciona con arresto hasta de seis meses', 'Confunde con el desacato de la tutela; aquí hay multas sucesivas.'),
    ('esperar la sentencia, porque las sanciones por incumplir una medida cautelar solo pueden imponerse en el fallo que decide el fondo', 'Falso: se imponen por incidente, sin esperar la sentencia.')],
   'CPACA, art. 241 (Ley 2080, art. 60)', lib='L1437P2', d=3, b=5, f='mejor', r='Incumplida la medida: desacato con multas ante el mismo juez.'),

 MQ('M35q09', 'En un proceso de nulidad en el Juzgado Administrativo de Zipaquirá, a pedido del procurador judicial, el juez suspendió un acuerdo del concejo de Funza que creaba una tasa por el uso de andenes. Tres meses después, el concejo expidió un nuevo acuerdo con otro número y otra fecha, pero con las mismas tarifas y el mismo hecho generador. El proceso sigue en etapa probatoria.',
   'Según los artículos 237 y 238 del CPACA, que prohíben reproducir actos suspendidos, la actuación más eficaz del procurador judicial es',
   ('pedir en el mismo proceso la suspensión del nuevo acuerdo, aportando su copia, solicitud que el juez debe decidir de inmediato', 'Correcto. Art. 237: prohibición de reproducir el acto suspendido; art. 238: basta pedir en el proceso la suspensión del nuevo.'),
   [('presentar una nueva demanda contra el nuevo acuerdo y pedir allí la medida, porque cada acto exige un proceso independiente', 'Desconoce el trámite abreviado del art. 238 dentro del mismo proceso.'),
    ('pedir un incidente de desacato contra el concejo, porque expedir un acto igual al suspendido es incumplir la medida cautelar', 'La reproducción tiene trámite propio: suspensión inmediata del nuevo acto.'),
    ('pedir antes al concejo la revocatoria directa del nuevo acuerdo, porque es requisito para solicitar su suspensión en el proceso', 'No hay tal requisito previo.')],
   'CPACA, arts. 237 y 238', lib='L1437P2', d=3, b=4, f='mejor', r='Acto suspendido reproducido: se pide la suspensión del nuevo en el mismo proceso.'),

 MQ('M35q10', 'Cambia un hecho en el caso de Funza: el acuerdo de la tasa por uso de andenes no estaba suspendido sino que había sido anulado por sentencia ejecutoriada del Juzgado Administrativo de Zipaquirá. Seis meses después el concejo expide un acuerdo con las mismas tarifas y el mismo hecho generador. El expediente del primer proceso está archivado. Una veeduría pide al procurador actuar.',
   'Según los artículos 237 y 239 del CPACA, que regulan la reproducción de un acto anulado por sentencia, el procurador judicial debe',
   ('pedir con escrito razonado al juez que anuló el primer acuerdo la suspensión y la nulidad del nuevo, acompañando copia de este', 'Correcto. Art. 239: si la acusación es fundada, el juez suspende de inmediato, convoca audiencia, anula y compulsa copias.'),
   [('pedir la suspensión del nuevo acuerdo en el mismo proceso, aplicando el trámite previsto para la reproducción de un acto suspendido', 'Ese trámite (art. 238) es para actos suspendidos en un proceso en curso.'),
    ('presentar una nueva demanda de nulidad previa conciliación extrajudicial, porque el primer proceso terminó con la sentencia', 'Existe trámite especial; y la nulidad simple no exige conciliación.'),
    ('interponer el recurso de revisión contra la sentencia de nulidad, porque el nuevo acuerdo constituye un hecho nuevo posterior', 'La revisión no sirve para atacar un acto nuevo.')],
   'CPACA, arts. 237 y 239', lib='L1437P2', d=2, b=4, f='contrastado', r='Acto anulado reproducido: escrito al juez que anuló.'),

 MQ('M35q11', 'El municipio de Garzón pagó en 2026 una condena y no demandó en repetición. Vencidos los seis meses, el procurador judicial presentó la demanda contra el exalcalde, con prueba de culpa grave, y pidió el embargo de un apartamento y de una parte de su salario como docente universitario. El juez anunció que decidirá las medidas después de notificar el auto admisorio «para garantizar la contradicción». El exalcalde vive en Neiva.',
   'Según los artículos 23 a 25 de la Ley 678 de 2001 (modificados por la Ley 2195 de 2022), el procurador judicial debe sostener que',
   ('el juez debe decretar las medidas antes de notificar el auto admisorio, y el salario es embargable dentro de los límites legales', 'Correcto. Art. 24 (antes de notificar el admisorio) y art. 23 (embargo de salario dentro de los límites legales).'),
   [('las medidas solo proceden después de la sentencia condenatoria, en el proceso ejecutivo que se adelante para cobrarla', 'Falso: la Ley 678 prevé medidas desde la demanda.'),
    ('el salario del exalcalde no puede embargarse en ninguna proporción, porque la ley lo declara inembargable en su totalidad', 'Falso: el art. 23 permite embargarlo dentro de los límites legales.'),
    ('el embargo debe pedirse a la contraloría departamental, porque la repetición es una forma de juicio de responsabilidad fiscal', 'Competencia ajena: la repetición es judicial (art. 7).')],
   'Ley 678 de 2001, arts. 23 a 25 (Ley 2195, arts. 45 a 47)', lib='L678', d=3, b=4, f='quepasa', r='Repetición: medidas antes de notificar el admisorio.'),

 MQ('M35q12', 'El Juzgado Administrativo de Santa Marta condenó al distrito a pagar lucro cesante a un comerciante, calculado sobre ingresos que solo aparecen en una declaración del propio demandante, sin libros ni declaración de renta. El distrito no apelará. La sentencia se envió por correo electrónico al buzón del procurador judicial el martes 1 de junio de 2027. El lunes 7 de junio es festivo.',
   'Con los artículos 205 y 247 del CPACA (modificados por la Ley 2080 de 2021), el procurador judicial puede',
   ('apelar y sustentar hasta el viernes 18 de junio de 2027, aunque el distrito no recurra, en defensa del patrimonio público', 'Correcto. Notificación al cabo de dos días hábiles del envío (3 de junio); diez días desde el 4 de junio.'),
   [('apelar hasta el miércoles 16 de junio de 2027, porque los diez días corren desde el día siguiente al envío del correo electrónico', 'Omite los dos días hábiles que el art. 205 suma al envío.'),
    ('abstenerse de apelar, porque si la entidad condenada no recurre la sentencia queda en firme también para el Ministerio Público', 'El agente es sujeto procesal con facultad propia de recurrir.'),
    ('pedir al distrito que apele, porque el Ministerio Público solo puede coadyuvar los recursos que interponga la entidad condenada', 'Falso: el art. 303 lo faculta para actuar por sí mismo.')],
   'CPACA, arts. 205, 247 y 303 (Ley 2080, arts. 52 y 67)', lib='L1437P2', d=3, b=3, f='calculo', r='Sentencia por correo: 2 días hábiles y luego 10 para apelar.'),

 MQ('M35q13', 'El Juzgado Administrativo de Valledupar rechazó la apelación que el procurador judicial interpuso a tiempo, y bien sustentada, contra una sentencia que condenó al departamento por una suma muy superior a la probada. En el auto, el juez escribió que «el Ministerio Público no es parte y carece de interés para recurrir». El departamento, por su lado, aceptó la condena.',
   'Según los artículos 245 y 303 del CPACA (con la Ley 2080 de 2021), frente al auto que rechazó su apelación el procurador judicial debe',
   ('interponer el recurso de queja, para que el superior decida si la apelación debió concederse, pues el agente puede recurrir', 'Correcto. Art. 245: la queja procede cuando se niega o rechaza la apelación; art. 303: el agente actúa como sujeto procesal.'),
   [('presentar acción de tutela de inmediato, porque contra el auto que rechaza una apelación no existe ningún recurso en el CPACA', 'Hay recurso: la queja. La tutela es residual.'),
    ('interponer súplica ante los demás jueces administrativos del circuito, porque así se revisan los autos de los jueces', 'La súplica es para autos de ponentes en corporaciones.'),
    ('interponer el recurso de revisión contra la sentencia, porque el rechazo de la apelación la dejó ejecutoriada', 'Lo procedente es discutir el rechazo de la apelación con la queja.')],
   'CPACA, arts. 245 y 303 (Ley 2080, art. 65)', lib='L1437P2', d=2, b=3, f='quesigue', r='Apelación rechazada: queja ante el superior.'),

 MQ('M35q14', 'En varios procesos sobre la misma prima de los empleados de las contralorías territoriales, el Tribunal Administrativo de Córdoba y el de Sucre han dictado sentencias de segunda instancia contradictorias, y no hay sentencia de unificación del Consejo de Estado sobre el punto. En el tribunal de Córdoba está pendiente otro caso igual. El agente del Ministerio Público que interviene allí estudia qué hacer.',
   'Con base en los artículos 270 y 271 del CPACA (modificados por la Ley 2080 de 2021), la actuación más ajustada del Ministerio Público es',
   ('pedir al Consejo de Estado que asuma el asunto pendiente y dicte sentencia de unificación, ante la necesidad de unificar', 'Correcto. Art. 271: el Ministerio Público puede pedir la asunción; la solicitud no suspende el proceso.'),
   [('pedir al tribunal que suspenda el proceso hasta que el Consejo de Estado unifique, porque la solicitud de asunción lo suspende', 'Falso: la solicitud no suspende el proceso salvo que el Consejo de Estado lo decida.'),
    ('interponer ya el recurso extraordinario de unificación, porque procede contra providencias de procesos que aún están en curso', 'La unificación procede contra sentencias, dentro de los 10 días siguientes a su ejecutoria.'),
    ('pedir a la Corte Constitucional una sentencia de unificación sobre la interpretación de la norma legal que regula la prima', 'Competencia ajena: la unificación en lo contencioso es del Consejo de Estado.')],
   'CPACA, arts. 270 y 271 (Ley 2080, arts. 78 y 79)', lib='L1437P2', d=3, b=5, f='mejor', r='Divergencia entre tribunales: pedir la asunción al Consejo de Estado.'),
]

QS += [
 MQ('M35q15', 'Al revisar un expediente de seguimiento, el procurador judicial de Tunja encuentra que una sentencia de nulidad y restablecimiento del Juzgado Administrativo, ejecutoriada hace tres años, reconoció a un exempleado una pensión liquidada con una convención colectiva que no le era aplicable, de modo que la mesada excede en mucho lo debido. Nadie interpuso la revisión ordinaria. El pensionado tiene 71 años y vive en Duitama.',
   'Según el artículo 20 de la Ley 797 de 2003, el artículo 251 del CPACA y la sentencia C-835 de 2003, el procurador judicial debe',
   ('documentar el caso y ponerlo en conocimiento del Procurador General, a quien corresponde pedir la revisión dentro de los cinco años', 'Correcto. La revisión del art. 20 la piden el Gobierno, el Contralor o el Procurador General; el CPACA fija cinco años desde la ejecutoria.'),
   [('interponer él mismo la revisión ordinaria por la causal de documentos recobrados, porque el agente puede usar los recursos extraordinarios', 'El año de la revisión ordinaria venció y la causal no corresponde a los hechos.'),
    ('archivar el asunto, porque vencido el año de la revisión ordinaria la sentencia que reconoció la pensión ya es intangible', 'Ignora la revisión especial del art. 20 de la Ley 797.'),
    ('pedir la revisión en cualquier tiempo, porque las pensiones reconocidas con exceso pueden revisarse sin ningún límite temporal', 'La C-835 de 2003 declaró inexequible «en cualquier tiempo».')],
   'Ley 797 de 2003, art. 20; CPACA, arts. 249 y 251; Corte Constitucional, C-835 de 2003', lib='L797', d=3, b=5, f='quien', r='Pensión excesiva reconocida por sentencia: revisión del art. 20, la pide el Procurador General, cinco años.'),

 MQ('M35q16', 'Una sentencia del Juzgado Administrativo de Ibagué, ejecutoriada el miércoles 15 de abril de 2026, condenó al departamento a pagar el valor de un predio con base en un certificado de tradición que, según comprobó la oficina de registro en enero de 2027, fue adulterado. La Fiscalía apenas abrió la indagación. El procurador judicial conoce el caso el 10 de febrero de 2027.',
   'Según los artículos 248, 249, 250, 251 y 303 del CPACA, frente a esa sentencia ya ejecutoriada el procurador judicial',
   ('puede interponer la revisión por sentencia fundada en documentos adulterados ante el tribunal, a más tardar el jueves 15 de abril de 2027', 'Correcto. Causal 2 del art. 250; un año desde la ejecutoria (art. 251); la sentencia de un juez la revisa el tribunal (art. 249).'),
   [('debe esperar la condena penal por la falsedad, porque el año para la revisión corre desde la ejecutoria de la sentencia penal', 'Ese cómputo es para las causales 3 y 4; la causal 2 corre desde la ejecutoria de la sentencia revisada.'),
    ('puede interponer la revisión ante el mismo juez que dictó la sentencia, porque es quien conoce el expediente y las pruebas', 'Competencia equivocada: la revisa el tribunal.'),
    ('puede interponer una apelación extemporánea, porque la adulteración de una prueba documental revive los términos de los recursos ordinarios', 'Los términos ordinarios no reviven; para esto existe la revisión.')],
   'CPACA, arts. 248 a 251 y 303', lib='L1437P2', d=3, b=4, f='calculo', r='Revisión por documento falso: un año desde la ejecutoria, ante el tribunal.'),

 MQ('M35q17', 'El Tribunal Administrativo del Cesar, en segunda instancia, negó a una docente de Valledupar una prima reconocida por una sentencia de unificación de la Sección Segunda del Consejo de Estado, aplicable a sus hechos. La sentencia quedó ejecutoriada el miércoles 28 de abril de 2027. Lo pedido equivale a 40 salarios mínimos. El lunes 10 de mayo de 2027 es festivo.',
   'Según los artículos 257, 258, 261 y 303 del CPACA (modificados por la Ley 2080 de 2021), el Ministerio Público',
   ('puede interponer el recurso de unificación hasta el jueves 13 de mayo de 2027, porque en lo laboral no se exige cuantía mínima', 'Correcto. Diez días desde la ejecutoria (art. 261); en asuntos laborales el recurso procede sin consideración a la cuantía (art. 257).'),
   [('no puede interponerlo, porque la cuantía no alcanza los 250 salarios mínimos exigidos en la nulidad y restablecimiento del derecho', 'Regla general donde rige la excepción laboral.'),
    ('puede interponerlo ante el Consejo de Estado dentro del año siguiente a la ejecutoria, como ocurre con el recurso de revisión', 'Confunde términos: la unificación se interpone en 10 días.'),
    ('debe presentar tutela contra la sentencia, porque el recurso de unificación lo tienen solo las partes y no el Ministerio Público', 'El art. 303, num. 5, lo faculta para interponer los recursos extraordinarios.')],
   'CPACA, arts. 257, 258, 261 y 303 (Ley 2080, arts. 71 y 72)', lib='L1437P2', d=3, b=4, f='calculo', r='Unificación: 10 días desde la ejecutoria; en lo laboral, sin cuantía.'),

 MQ('M35q18', 'Ahora el caso es una reparación directa: el Tribunal Administrativo de Antioquia, en segunda instancia, condenó a un municipio de Caucasia por la muerte de un motociclista, con una tasación del lucro cesante contraria a una sentencia de unificación de la Sección Tercera. La condena equivale a 300 salarios mínimos y las pretensiones sumaban 380. El procurador judicial evalúa el recurso extraordinario.',
   'Según los artículos 257 y 258 del CPACA (modificados por la Ley 2080 de 2021), el recurso de unificación',
   ('no procede, porque en la reparación directa se exige una cuantía de al menos 450 salarios mínimos, que el asunto no alcanza', 'Correcto. Art. 257: 450 salarios en contractual, reparación directa y repetición; ni la condena ni las pretensiones llegan.'),
   [('procede sin cuantía, porque cuando lo interpone el Ministerio Público no se aplican los límites de cuantía del recurso', 'Falso: la cuantía es requisito objetivo del recurso.'),
    ('procede, porque basta superar el umbral de 250 salarios mínimos que la ley fija para todo asunto de contenido patrimonial', '250 es para nulidad y restablecimiento y tributario; aquí rige 450.'),
    ('procede, porque la cuantía se mide con la suma de las pretensiones de todos los procesos que el tribunal decidió sobre el tema', 'No se suman procesos distintos.')],
   'CPACA, arts. 257 y 258 (Ley 2080, art. 71)', lib='L1437P2', d=3, b=4, f='contrastado', r='Unificación en reparación directa: 450 salarios mínimos.'),

 MQ('M35q19', 'Un exagente de tránsito de Medellín pidió a la secretaría de movilidad extender a su caso una sentencia de unificación del Consejo de Estado que reconoció un recargo nocturno a servidores en su misma situación. La secretaría lo negó por oficio motivado. El exagente acude a la procuraduría judicial; trae la sentencia y sus desprendibles de pago. Su apoderado quiere demandar ya en nulidad y restablecimiento.',
   'Según los artículos 102 y 269 del CPACA (modificados por la Ley 2080 de 2021) y el artículo 303, la orientación correcta del procurador judicial es que',
   ('puede acudir al Consejo de Estado en los treinta días siguientes a la negativa, y que su petición suspendió los términos', 'Correcto. Arts. 102 y 269: negada la extensión, se acude al Consejo de Estado; la petición suspende la caducidad del medio de control.'),
   [('debe interponer reposición y apelación contra el oficio, porque la negativa de extensión es un acto definitivo con recursos', 'El procedimiento de extensión no se sigue con recursos administrativos sino ante el Consejo de Estado.'),
    ('debe pedir la extensión al juez administrativo de Medellín, porque es el juez competente según el domicilio del exservidor', 'Competencia ajena: conoce el Consejo de Estado.'),
    ('debe esperar a que el Consejo de Estado extienda de oficio su sentencia a todos los servidores que estén en igual situación', 'La extensión es a petición del interesado.')],
   'CPACA, arts. 102, 269 y 303 (Ley 2080, arts. 17 y 77); C-816 de 2011', lib='L1437', d=3, b=4, f='quesigue', r='Extensión negada: Consejo de Estado en 30 días.'),

 MQ('M35q20', 'Una entidad de Leticia negó a una servidora indígena un permiso con base en una sentencia de unificación del Consejo de Estado sobre jornada laboral. La Corte Constitucional, en una sentencia de unificación posterior, interpretó el derecho constitucional a la identidad cultural de una manera que lleva a la solución contraria en casos como este. En la nulidad y restablecimiento, el procurador judicial prepara su concepto.',
   'De acuerdo con el artículo 10 del CPACA y la sentencia C-634 de 2011, el concepto del procurador judicial debe advertir que la entidad',
   ('debía tener en cuenta, de preferencia, la interpretación de la Corte Constitucional sobre la norma constitucional aplicable', 'Correcto. C-634 de 2011: junto con las sentencias de unificación del Consejo de Estado, las autoridades consideran de preferencia las de la Corte en lo constitucional.'),
   [('obró bien, porque el artículo 10 solo obliga a seguir las sentencias de unificación del Consejo de Estado y no otras', 'Ignora el condicionamiento de la C-634 de 2011.'),
    ('no estaba vinculada por ninguna de las dos sentencias, porque el precedente solo obliga a los jueces y no a la administración', 'Falso: el art. 10 se dirige a las autoridades administrativas.'),
    ('debía aplicar la sentencia más reciente de cualquier corporación, porque la fecha de la decisión define la regla aplicable', 'El criterio no es la fecha sino la materia constitucional y la preferencia fijada por la Corte.')],
   'CPACA, art. 10; Corte Constitucional, C-634 de 2011', lib='C634', d=3, b=5, f='comprension', r='Art. 10: Consejo de Estado y, de preferencia, Corte Constitucional en lo constitucional.'),

 MQ('M35q21', 'El concejo de Sogamoso eligió en sesión pública, el jueves 12 de agosto de 2027, a un personero para terminar el periodo. Según documentos que llegan al procurador judicial, el elegido estuvo vinculado al municipio en un cargo que le generaba inhabilidad. El lunes 16 de agosto de 2027 es festivo. El presidente del concejo dice que el acto «ya está en firme».',
   'Según los artículos 139, 164 y 275 del CPACA, frente a la elección del personero el procurador judicial puede',
   ('demandar la nulidad electoral a más tardar el viernes 24 de septiembre de 2027 y pedir en la demanda la suspensión provisional', 'Correcto. Treinta días desde el día siguiente a la declaración en audiencia (art. 164, num. 2, lit. a); causal del art. 275, num. 5.'),
   [('demandar hasta el jueves 23 de septiembre de 2027, porque el término corre desde el mismo día de la declaración de la elección', 'Cuenta mal: el término corre desde el día siguiente.'),
    ('pedir antes la conciliación extrajudicial, porque la demanda contra un acto particular exige agotar ese requisito de procedibilidad', 'La nulidad electoral no requiere conciliación.'),
    ('demandar dentro de los cuatro meses siguientes, porque el acto de elección se rige por el término de la nulidad y restablecimiento', 'El término electoral es de 30 días.')],
   'CPACA, arts. 139, 164 (num. 2, lit. a) y 275 (num. 5)', lib='L1437P2', d=3, b=3, f='calculo', r='Elección: 30 días desde el día siguiente a la declaratoria.'),

 MQ('M35q22', 'En el Juzgado Administrativo de Quibdó, un contratista demanda al municipio el pago de un saldo de un contrato de suministro. Ambas partes intervienen. El sustanciador del procurador halla en el expediente, sin tacha, el registro mercantil y el certificado de cargos que muestran que el representante del contratista estaba incurso en una inhabilidad que la ley sanciona con nulidad absoluta. Ninguna parte la alegó.',
   'De acuerdo con los artículos 141 y 303 del CPACA, la intervención más ajustada del procurador judicial es',
   ('pedir la nulidad absoluta del contrato, que el juez puede declarar de oficio por estar probada y haber intervenido las partes', 'Correcto. Art. 141: el Ministerio Público puede pedirla y el juez declararla de oficio con esas dos condiciones.'),
   [('guardar silencio sobre la nulidad, porque el juez solo puede decidir lo que las partes pidieron en la demanda y en la contestación', 'Falso: el art. 141 autoriza la declaratoria de oficio.'),
    ('presentar otra demanda de nulidad absoluta, porque la nulidad no puede pedirse en un proceso promovido solo para cobrar el saldo', 'Innecesario: puede pedirse y declararse en el mismo proceso.'),
    ('pedir al juez que condene al municipio al pago del saldo, porque la nulidad absoluta solo puede alegarla quien celebró el contrato', 'Falso: la pide el Ministerio Público o un tercero con interés directo.')],
   'CPACA, arts. 141 y 303', lib='L1437P2', d=3, b=5, f='mejor', r='Nulidad absoluta probada y partes presentes: el juez puede declararla de oficio.', v=False),

 MQ('M35q23', 'El municipio de Ibagué pagó en su totalidad, el jueves 15 de octubre de 2026, una condena por la muerte de un peatón atropellado por un conductor oficial que, según la sentencia penal, manejaba a más del doble de la velocidad permitida. Al 30 de abril de 2027 el municipio no ha demandado en repetición. La familia del peatón se mudó a Melgar.',
   'Según el artículo 90 de la Constitución y los artículos 8 y 11 de la Ley 678 de 2001 (modificados por la Ley 2195 de 2022), el procurador judicial',
   ('puede demandar en repetición, porque la entidad no lo hizo en los seis meses siguientes al pago y la acción no ha caducado', 'Correcto. Art. 8: vencidos los seis meses, la ejerce el Ministerio Público; el pago fue hace menos de dos años y de cinco.'),
   [('debe abstenerse, porque la legitimación para la repetición es exclusiva de la entidad que pagó la condena con sus recursos', 'Falso: el art. 8 legitima al Ministerio Público.'),
    ('debe declarar que la acción caducó, porque los seis meses siguientes al pago son el término de caducidad de la repetición', 'Los seis meses son plazo de la entidad, no caducidad.'),
    ('debe agotar antes la conciliación extrajudicial con el exconductor, porque es requisito de procedibilidad de la repetición', 'En la repetición la conciliación es facultativa (Ley 2220, art. 93).')],
   'CP, art. 90; Ley 678 de 2001, arts. 8 y 11 (Ley 2195, arts. 41 y 42); Ley 2220 de 2022, art. 93', lib='L678', d=3, b=4, f='quien', r='Seis meses sin demanda de la entidad: demanda el Ministerio Público.'),

 MQ('M35q24', 'En una reparación directa contra una ESE de Barranquilla por la muerte de un paciente, la historia clínica muestra que el anestesiólogo llegó al quirófano con una prueba de alcoholemia positiva registrada por la propia clínica. La ESE contestó la demanda sin llamar al médico en garantía. El procurador judicial asiste a la audiencia inicial. El paciente tenía 58 años y era comerciante.',
   'Según el artículo 19 de la Ley 678 de 2001 (modificado por la Ley 2195 de 2022) y el artículo 303 del CPACA, el procurador judicial',
   ('puede pedir el llamamiento en garantía del anestesiólogo con fines de repetición, para decidirlo en el mismo proceso', 'Correcto. Art. 19: lo pueden pedir la entidad o el Ministerio Público; se tramita en cuaderno separado.'),
   [('debe esperar a que la ESE pague la condena, porque solo la entidad demandada puede pedir el llamamiento en garantía del agente', 'Falso: el Ministerio Público está legitimado para pedirlo.'),
    ('debe pedir que el anestesiólogo sea condenado a pagar a la familia en lugar de la ESE, porque su culpa excluye la del hospital', 'El llamamiento define la relación agente-entidad, no reemplaza la responsabilidad del Estado frente a la víctima.'),
    ('solo puede compulsar copias a la Fiscalía, porque la conducta del anestesiólogo es un asunto exclusivamente penal y no patrimonial', 'Puede compulsar copias, pero también tiene el llamamiento patrimonial.')],
   'Ley 678 de 2001, art. 19 (Ley 2195, art. 44); CPACA, arts. 142 y 303', lib='L678', d=3, b=5, f='mejor', r='Culpa grave evidente: el Ministerio Público pide el llamamiento en garantía.'),

 MQ('M35q25', 'El instituto de deportes de Yopal pagó una condena porque un juez anuló la declaratoria de insubsistencia de un entrenador por desviación de poder: se probó que el director lo retiró por haber declarado en su contra en un proceso disciplinario. En la repetición, el exdirector alega que «la entidad debe probar con testigos que quiso causar daño». El procurador rinde concepto.',
   'Según el artículo 5 de la Ley 678 de 2001 (modificado por la Ley 2195 de 2022), el concepto del procurador judicial debe sostener que',
   ('el dolo se presume, porque el acto fue anulado por desviación de poder, y es el exdirector quien debe desvirtuar esa presunción', 'Correcto. Presunción de dolo del art. 5: invierte la carga de la prueba.'),
   [('la entidad debe probar con testigos la intención del exdirector, porque el dolo nunca se presume en la responsabilidad patrimonial', 'Falso: la Ley 678 establece presunciones de dolo.'),
    ('la sentencia de nulidad hace cosa juzgada sobre la responsabilidad del exdirector, que debe ser condenado sin oír su defensa', 'Exagera: la presunción admite prueba en contrario y hay defensa.'),
    ('el dolo solo se presume si existe una condena penal previa contra el exdirector por los mismos hechos que causaron el daño', 'Esa es solo una de las presunciones; la anulación por desviación de poder es otra.')],
   'Ley 678 de 2001, art. 5 (Ley 2195, art. 39)', lib='L678', d=3, b=5, f='comprension', r='Acto anulado por desviación de poder: dolo presumido.'),

 MQ('M35q26', 'La Nación pagó a una familia de Arauca los daños de su casa, afectada por una operación militar legítima contra un grupo armado; la sentencia aplicó un régimen objetivo, sin falla del servicio, y no reprochó la conducta de ningún militar. El comité de conciliación decidió no repetir e informó al coordinador de los agentes del Ministerio Público. Un vecino pide al procurador demandar al comandante.',
   'Según el artículo 90 de la Constitución y los artículos 2, 5 y 6 de la Ley 678 de 2001, el procurador judicial',
   ('no debe demandar, porque una condena por régimen objetivo no prueba el dolo ni la culpa grave que exige la repetición', 'Correcto. Sin dolo ni culpa grave no hay repetición; la sentencia no reprochó ninguna conducta.'),
   [('debe demandar, porque toda condena contra el Estado obliga a repetir contra el servidor que dirigió la actuación que causó el daño', 'Falso: el art. 90 exige dolo o culpa grave.'),
    ('debe demandar, porque la culpa grave se presume en todos los casos en que la Nación es condenada a reparar un daño antijurídico', 'Las presunciones exigen supuestos concretos (arts. 5 y 6), no la sola condena.'),
    ('no debe demandar, porque la repetición solo procede contra exservidores y el comandante aún está en servicio activo en el Ejército', 'Razón falsa: procede contra servidores y exservidores.')],
   'CP, art. 90; Ley 678 de 2001, arts. 2, 5 y 6; Decreto 1069 de 2015, art. 2.2.4.3.1.2.5', lib='L678', d=3, b=5, f='contrastado', r='Régimen objetivo sin reproche al agente: no hay repetición.'),

 MQ('M35q27', 'Antes de demandar en repetición, el comité de conciliación de una gobernación y un exsecretario de obras de Montería piden conciliar ante el procurador judicial. El exsecretario prueba ingresos de 8 salarios mínimos mensuales y un patrimonio de 100 salarios mínimos. Ofrece pagar el 40 % del capital pagado por la condena, en 24 cuotas, y el comité aceptó. El exsecretario tiene dos hijos en la universidad.',
   'Según los artículos 12 y 13 de la Ley 678 de 2001 (modificados y adicionados por la Ley 2195 de 2022), el procurador judicial',
   ('no debe avalar el acuerdo, porque con esos ingresos y patrimonio el pago no puede ser inferior al 50 % del capital pretendido', 'Correcto. Art. 12, lit. a): ingresos hasta 10 salarios y patrimonio hasta 150: mínimo 50 %; el art. 13 aplica los mismos términos.'),
   [('debe avalarlo, porque el comité puede conciliar cualquier porcentaje cuando el exservidor demuestra bajos ingresos y cargas familiares', 'Falso: la ley fija porcentajes mínimos.'),
    ('no debe avalarlo, porque el mínimo aplicable es el 80 % del capital para cualquier exservidor, sin atender ingresos ni patrimonio', 'El 80 % es solo el tramo más alto.'),
    ('debe avalarlo, porque los porcentajes mínimos rigen solo en la conciliación judicial y no en la extrajudicial ante el procurador', 'El art. 13 remite a los mismos términos del art. 12.')],
   'Ley 678 de 2001, arts. 12 y 13 (Ley 2195, art. 48)', lib='L678', d=3, b=3, f='calculo', r='Conciliación en repetición: mínimos de 50, 60, 70 u 80 %.'),

 MQ('M35q28', 'El coordinador de los agentes del Ministerio Público remite al procurador judicial de Cúcuta el acta del comité de conciliación de un hospital: pagó una condena porque una auxiliar omitió por días, sin explicación, avisar del deterioro de un paciente, y el comité decidió «no repetir porque la auxiliar ya no trabaja en el hospital». Pasaron siete meses desde el pago. El hospital tiene nuevo gerente.',
   'Con base en el Decreto 1069 de 2015 (art. 2.2.4.3.1.2.5) y la Ley 678 de 2001, lo más ajustado para el procurador judicial es',
   ('valorar las pruebas de culpa grave y, si las hay, demandar en repetición, porque el retiro de la servidora no extingue la acción', 'Correcto. La repetición procede contra exservidores; vencidos los seis meses, el Ministerio Público está legitimado (art. 8).'),
   [('archivar el asunto, porque la decisión del comité de conciliación de no repetir obliga también al Ministerio Público', 'Falso: el comité informa al Ministerio Público justamente para que este evalúe.'),
    ('compulsar copias disciplinarias y archivar, porque la omisión del comité solo genera responsabilidad disciplinaria de sus miembros', 'La falta disciplinaria (art. 4) no excluye la repetición por el Ministerio Público.'),
    ('ordenar al hospital que demande, porque el procurador dirige la defensa jurídica de la entidad y puede imponerle esa decisión', 'Silla equivocada: el procurador no dirige la defensa de la entidad.')],
   'Decreto 1069 de 2015, art. 2.2.4.3.1.2.5, num. 6; Ley 678 de 2001, arts. 2, 4, 6 y 8', lib='L678', d=3, b=5, f='mejor', r='El comité no repite: el Ministerio Público evalúa y puede demandar.'),
]

CARDS = [
 C('¿En qué calidad interviene el Ministerio Público en lo contencioso administrativo?', 'Como demandante o como sujeto procesal especial, en todos los procesos e incidentes, en defensa del orden jurídico, el patrimonio público y los derechos fundamentales.', 'CPACA, art. 303'),
 C('¿Qué basta para la suspensión provisional de un acto?', 'Que la violación surja del análisis del acto y su confrontación con las normas invocadas o con las pruebas aportadas; si hay restablecimiento, probar al menos sumariamente los perjuicios.', 'CPACA, art. 231'),
 C('¿Presta caución el Ministerio Público cuando pide una medida?', 'No. No se exige caución para la suspensión provisional de actos, en los procesos de derechos colectivos ni cuando quien pide es una entidad pública.', 'CPACA, art. 232'),
 C('¿Qué recurso tiene la decisión que levanta o revoca una medida cautelar?', 'Ninguno: no son susceptibles de recursos.', 'CPACA, art. 243A, num. 2'),
 C('¿En qué efecto se concede la apelación del auto que decide una medida?', 'En el devolutivo (los nums. 1 a 4 del art. 243 se conceden en el suspensivo).', 'CPACA, art. 243 (Ley 2080, art. 62)'),
 C('¿Cómo se sanciona el incumplimiento de una medida cautelar?', 'Por incidente de desacato, con multas de hasta dos salarios mínimos por día de incumplimiento, sin pasar de cincuenta.', 'CPACA, art. 241'),
 C('¿Cuál es el término para apelar una sentencia?', 'Diez días siguientes a su notificación, con sustentación.', 'CPACA, art. 247'),
 C('¿Qué término tiene la revisión de las sentencias que reconocen prestaciones con exceso?', 'Cinco años desde la ejecutoria; la piden el Gobierno, el Contralor o el Procurador General.', 'Ley 797, art. 20; CPACA, art. 251; C-835 de 2003'),
 C('¿Qué cuantías exige el recurso de unificación?', '250 salarios mínimos en nulidad y restablecimiento y tributario; 450 en contractual, reparación directa y repetición; en lo laboral no hay cuantía.', 'CPACA, art. 257'),
 C('¿Suspende el proceso la solicitud de asunción del art. 271?', 'No. El Ministerio Público puede pedirla, y su solicitud no suspende el trámite.', 'CPACA, art. 271'),
 C('¿Cuándo demanda en repetición el Ministerio Público?', 'Si la entidad no lo hace dentro de los seis meses siguientes al pago total.', 'Ley 678, art. 8'),
 C('¿Cuándo se decretan las medidas cautelares en la repetición?', 'Antes de notificar el auto admisorio de la demanda.', 'Ley 678, arts. 23 a 25'),
 C('¿Puede el Ministerio Público pedir el llamamiento en garantía con fines de repetición?', 'Sí; lo piden la entidad o el Ministerio Público y se tramita en cuaderno separado.', 'Ley 678, art. 19'),
 C('¿Cuál es el mínimo para conciliar la repetición con un exservidor de ingresos de hasta 10 y patrimonio de hasta 150 salarios mínimos?', 'El 50 % del capital pretendido.', 'Ley 678, art. 12'),
]

PACK = MOD('M35', '35', 'Lo contencioso administrativo desde el Ministerio Público: concepto, cautelares, recursos y repetición',
  'Concepto del agente (art. 303), medidas cautelares (arts. 229 a 241), apelación, queja, súplica, revisión, unificación, extensión y asunción, precedente (arts. 10 y 102) y repetición (CP, art. 90; Ley 678 con la Ley 2195)',
  '#E8EAF6', 'inferido', [2, 3, 12],
  'Conocimiento esencial específico: intervención del Ministerio Público ante la jurisdicción de lo contencioso administrativo · Funciones 2, 3 y 12', 4,
  LECC, MAPA, QS, CARDS)

EX = {
'M35q01': '''**La regla.** El art. 303 del CPACA hace del Ministerio Público un sujeto procesal especial que actúa en defensa del orden jurídico, del patrimonio público y de los derechos fundamentales. No es apoderado de la entidad. La SU-917 de 2010 fijó que el retiro de un servidor nombrado en provisionalidad en un cargo de carrera debe motivarse, y que la falta de motivación es por sí sola causal de nulidad.
**Interpretación.** El concepto del agente es independiente: puede coincidir con la entidad o con el demandante, según lo que muestre el expediente. El interés que defiende es el orden jurídico, no el resultado favorable a la administración.
**En este caso.** La resolución solo invoca «necesidades del servicio» y la «facultad discrecional», y el cargo se proveyó de inmediato con otra provisional. No hay motivación real; el concepto debe pedir la nulidad.
**Las trampas.** Creer que el procurador acompaña a la entidad; afirmar que el provisional puede retirarse sin motivación (tesis superada por la SU-917); pensar que el agente solo conceptúa en asuntos colectivos. La afiliación sindical es dato de relleno.''',
'M35q02': '''**La regla.** El art. 231 del CPACA dice que, cuando se pide la nulidad de un acto, la suspensión provisional procede por violación de las normas invocadas si esta surge del análisis del acto y de su confrontación con esas normas o con las pruebas aportadas. Los requisitos de perjuicio irremediable y ponderación son de las otras medidas. El art. 232 excluye la caución en la suspensión provisional de actos y cuando pide una entidad pública.
**Interpretación.** La medida puede pedirse con la demanda o en cualquier estado del proceso (art. 229), de modo que no se espera a la notificación del admisorio.
**En este caso.** El procurador pidió la suspensión de un decreto y aportó el acuerdo que lo contradice: basta la confrontación. No debe caución ni probar perjuicio irremediable.
**Las trampas.** Exigir caución al agente; aplicar a la suspensión los requisitos de las demás medidas; condicionarla a la notificación del auto admisorio. La carta del vendedor es relleno.''',
'M35q03': '''**La regla.** Fuera de la suspensión de actos, el art. 231 del CPACA exige para las demás medidas: demanda razonablemente fundada, titularidad del derecho al menos sumariamente probada, ponderación de intereses de la que resulte más gravoso negar la medida, y perjuicio irremediable o riesgo de que la sentencia sea inútil.
**Interpretación.** Las medidas proceden en todos los procesos declarativos (art. 229), también en la reparación directa; pero el juez debe tener prueba de los requisitos. La caución garantiza perjuicios, no suple la prueba.
**En este caso.** Hay fotos sin fecha y un testimonio, frente a un informe técnico firmado que dice que el talud es estable y que las grietas son anteriores a la obra. Los requisitos no están demostrados; el concepto debe ser desfavorable.
**Las trampas.** Decir que el riesgo alegado releva de examinar los requisitos; creer que la caución reemplaza la prueba; negar la medida con la razón falsa de que no procede en reparación directa (misma conclusión, razón equivocada).''',
'M35q04': '''**La regla.** El art. 230 del CPACA permite, como medida cautelar, suspender un procedimiento o actuación administrativa, incluida la contractual. El art. 234 autoriza la medida de urgencia: desde la demanda y sin traslado previo, cuando por la urgencia no es posible agotar ese trámite.
**Interpretación.** La medida de urgencia es la herramienta para el riesgo inminente. Después se notifica a la contraparte y la decisión es apelable o suplicable según el caso.
**En este caso.** La adjudicación es en dos días hábiles y la ESE anuncia que no detendrá el proceso. Esperar el traslado de cinco días haría inútil la medida; lo ajustado es pedir la urgencia y la suspensión del procedimiento.
**Las trampas.** Pensar que antes de la adjudicación no hay nada que suspender (el art. 230 incluye la actuación contractual); exigir traslado previo en la urgencia; pedir al juez que adjudique a otro, lo cual reemplaza a la administración.''',
'M35q05': '''**La regla.** El art. 243, num. 5, del CPACA (Ley 2080, art. 62) hace apelable el auto que decreta, deniega o modifica una medida cautelar, y el parágrafo dispone que solo los nums. 1 a 4 se conceden en el efecto suspensivo. El art. 244: si el auto se notifica por estado, la apelación se interpone y sustenta dentro de los tres días siguientes.
**Interpretación.** El art. 243A no incluye la negativa de la medida entre los autos sin recurso (sí el levantamiento y la revocatoria).
**Paso a paso.** Notificación por estado: jueves 3 jun. 2027. Día 1: viernes 4 jun. El lunes 7 es festivo. Día 2: martes 8 jun. Día 3: miércoles 9 jun. 2027.
**En este caso.** El procurador puede apelar y sustentar hasta el miércoles 9 de junio, en el efecto devolutivo.
**Las trampas.** Contar el festivo como hábil (martes 8); creer que la negativa no es apelable; aplicar diez días y efecto suspensivo como si fuera auto que termina el proceso.''',
'M35q06': '''**La regla.** El art. 246 del CPACA (Ley 2080, art. 66) prevé la súplica contra los autos que por su naturaleza serían apelables, dictados por el magistrado ponente en el curso de la segunda o única instancia. La resuelven los demás integrantes de la sala.
**Interpretación.** En única instancia no hay superior que resuelva una apelación del auto del ponente: el control lo hace la propia sala del tribunal por súplica. La queja solo sirve cuando se niega un recurso de apelación o de unificación.
**En este caso.** El proceso es de única instancia ante el Tribunal del Quindío y el auto del ponente niega la medida (auto que en primera instancia sería apelable). El recurso es la súplica.
**Las trampas.** Apelar ante el Consejo de Estado como si fuera primera instancia; usar la queja, que no es un recurso general; confundir con la revisión, que procede contra sentencias ejecutoriadas. El día de sesiones es relleno.''',
'M35q07': '''**La regla.** El art. 243A, num. 2, del CPACA (Ley 2080, art. 63) dice que no son susceptibles de recursos ordinarios las providencias que deciden el levantamiento o la revocatoria de una medida cautelar. El art. 235 permite levantar la suspensión si el demandado presta caución para garantizar la reparación de los daños.
**Interpretación.** El legislador separó dos decisiones: la que decreta, niega o modifica (apelable, art. 243, num. 5) y la que levanta o revoca (sin recurso). Al agente le queda volver a pedir la medida si cambian las circunstancias, o actuar en la sentencia.
**En este caso.** El juez levantó la suspensión por caución. El procurador no tiene apelación ni súplica.
**Las trampas.** Creer que todo auto sobre medidas es apelable; pensar en efecto suspensivo por la materia ambiental; inventar una súplica ante jueces del circuito. El cambio de representante legal es relleno.''',
'M35q08': '''**La regla.** El art. 241 del CPACA (Ley 2080, art. 60) dispone que el incumplimiento de una medida cautelar da lugar, previo incidente de desacato, a multas de hasta dos salarios mínimos mensuales por cada día de incumplimiento, hasta cincuenta, sin perjuicio de otras sanciones; contra la decisión procede reposición.
**Interpretación.** El mismo juez que decretó la medida tramita el incidente. Es el remedio propio del proceso; la tutela es residual y la sanción no espera a la sentencia.
**En este caso.** Hay facturas posteriores a la ejecutoria de la suspensión y una circular que ordena seguir cobrando: prueba directa del incumplimiento. Lo ajustado es pedir el incidente de desacato contra el alcalde.
**Las trampas.** Acudir a tutela; atribuir al desacato contencioso un arresto de seis meses (eso no lo prevé el art. 241); esperar la sentencia. La filiación política del alcalde es relleno.''',
'M35q09': '''**La regla.** El art. 237 del CPACA prohíbe reproducir un acto suspendido o anulado si no han desaparecido los fundamentos que lo sustentaron. El art. 238 dice que, si se reproduce un acto suspendido, basta pedir la suspensión del nuevo acto en el mismo proceso, con copia de este; la solicitud se decide de inmediato.
**Interpretación.** El cambio de número y fecha no altera la identidad material: lo que cuenta son las tarifas y el hecho generador.
**En este caso.** El concejo expidió otro acuerdo con las mismas tarifas y el mismo hecho generador, mientras el primero está suspendido y el proceso sigue. El procurador pide la suspensión del nuevo acuerdo en el mismo proceso.
**Las trampas.** Abrir otro proceso; confundir la reproducción con el desacato, que es incumplir la orden y no expedir otro acto; exigir revocatoria previa, requisito que no existe.''',
'M35q10': '''**La regla.** El art. 239 del CPACA regula la reproducción de un acto anulado: se pide con escrito razonado, dirigido al juez que decretó la nulidad, con copia del nuevo acto; el juez decide la suspensión y, previo trámite, la nulidad.
**Interpretación.** Este caso contrasta con el anterior: si el primer acto está solo suspendido, se actúa en el mismo proceso (art. 238); si fue anulado por sentencia, se acude al juez que anuló, aunque el expediente esté archivado.
**En este caso.** El acuerdo sobre andenes fue anulado por sentencia ejecutoriada y el concejo lo reprodujo. El procurador pide al Juzgado de Zipaquirá la suspensión y la nulidad del nuevo acuerdo.
**Las trampas.** Aplicar el trámite del acto suspendido; exigir conciliación (la nulidad simple no la exige); usar la revisión, que no procede porque el acto nuevo no es causal de revisión. La petición de la veeduría es contexto.''',
'M35q11': '''**La regla.** Los arts. 23 a 25 de la Ley 678 de 2001 (con la Ley 2195 de 2022) ordenan decretar las medidas cautelares en la repetición, como el embargo y el secuestro, antes de la notificación del auto admisorio de la demanda. El embargo de salarios se sujeta a los límites legales generales.
**Interpretación.** La finalidad es evitar que el demandado oculte o enajene sus bienes al enterarse de la demanda. La regla es especial y prevalece sobre la idea general de contradicción previa.
**En este caso.** El juez anuncia que decidirá después del admisorio. El procurador debe sostener que la ley ordena decidir antes, y que la parte embargable del salario puede afectarse.
**Las trampas.** Llevar las medidas al ejecutivo posterior; afirmar que el salario es totalmente inembargable; trasladar la repetición a la contraloría, que tramita la responsabilidad fiscal, distinta de la repetición judicial.''',
'M35q12': '''**La regla.** El art. 247 del CPACA (Ley 2080, art. 67): la apelación de la sentencia se interpone y sustenta dentro de los diez días siguientes a su notificación. El art. 205 (Ley 2080, art. 52): la notificación electrónica se entiende realizada una vez transcurridos dos días hábiles siguientes al envío del mensaje, y los términos empiezan a correr al día siguiente. El art. 303 legitima al agente para interponer recursos.
**Interpretación.** El Ministerio Público recurre por su propio interés, no como coadyuvante de la entidad; y el término se cuenta desde la notificación, no desde el envío.
**Paso a paso.** Envío: martes 1 jun. 2027. Dos días hábiles: miércoles 2 y jueves 3 → notificado el jueves 3 jun. Los diez días: 4, 8 (el 7 es festivo), 9, 10, 11, 14, 15, 16, 17 y 18 de junio. Vence el viernes 18 de junio de 2027.
**En este caso.** La condena se apoya solo en la afirmación del demandante sobre sus ingresos; hay interés del patrimonio público y el agente puede apelar aunque el distrito no lo haga.
**Las trampas.** Contar desde el envío (miércoles 16); creer que el silencio de la entidad ata al Ministerio Público; reducirlo a coadyuvante.''',
'M35q13': '''**La regla.** El art. 245 del CPACA (Ley 2080, art. 65) prevé la queja ante el superior cuando se niega la apelación o se concede en un efecto distinto, para que este decida si debe concederse. El art. 303 legitima al Ministerio Público para interponer recursos.
**Interpretación.** La queja es el camino ordinario para corregir el rechazo de una apelación; la tutela no procede mientras exista ese medio. El argumento del juez desconoce que el agente interviene como sujeto procesal especial con facultad de recurrir.
**En este caso.** La apelación fue oportuna y sustentada. El procurador interpone la queja para que el tribunal ordene concederla.
**Las trampas.** Saltar a la tutela; usar la súplica, que procede contra autos de ponente en tribunales; pensar que el rechazo deja paso a la revisión. La aceptación del departamento no quita interés al agente.''',
'M35q14': '''**La regla.** El art. 271 del CPACA (Ley 2080, art. 79) permite al Consejo de Estado asumir, por importancia jurídica, trascendencia económica o social o necesidad de unificar o sentar jurisprudencia, los asuntos pendientes de fallo en los tribunales. El Ministerio Público está entre quienes pueden pedirla, y la solicitud no suspende el proceso. El art. 270 define las sentencias de unificación.
**Interpretación.** Cuando hay fallos contradictorios y ninguna unificación, el agente puede provocarla en un proceso en curso, sin esperar a que termine.
**En este caso.** Hay sentencias contradictorias de dos tribunales y un proceso igual pendiente en Córdoba: lo ajustado es pedir la asunción.
**Las trampas.** Creer que la solicitud suspende el proceso; interponer la unificación, que procede contra sentencias de segunda instancia ya dictadas; acudir a la Corte Constitucional por la interpretación de una norma legal.''',
'M35q15': '''**La regla.** El art. 20 de la Ley 797 de 2003 permite revisar las providencias judiciales que reconozcan sumas periódicas o pensiones cuando su cuantía excede lo debido o se violó el debido proceso. La revisión la piden el Gobierno, el Contralor General o el Procurador General. La C-835 de 2003 declaró inexequible «en cualquier tiempo», y el art. 251 del CPACA fija cinco años desde la ejecutoria.
**Interpretación.** No es la revisión ordinaria del art. 250 (un año, causales propias), y la legitimación no la tiene el procurador judicial a título propio.
**En este caso.** La sentencia lleva tres años ejecutoriada y la mesada excede lo debido. El agente documenta y pone el caso en conocimiento del Procurador General, dentro de los cinco años.
**Las trampas.** Usar una causal ordinaria vencida; archivar por vencimiento del año; hablar de revisión «en cualquier tiempo». La edad del pensionado no cambia la regla.''',
'M35q16': '''**La regla.** El art. 250, num. 2, del CPACA es causal de revisión haberse dictado la sentencia con fundamento en documentos falsos o adulterados. El art. 251 da un año desde la ejecutoria; solo en las causales 3 y 4 (violencia o cohecho y sentencia penal) el año corre desde la ejecutoria de la sentencia penal. El art. 249 asigna a los tribunales la revisión de las sentencias de los jueces.
**Interpretación.** El año es de calendario y corre desde la ejecutoria de la sentencia revisada; la causal se prueba con el documento de la autoridad registral, sin esperar el proceso penal.
**Paso a paso.** Ejecutoria: miércoles 15 abr. 2026. Un año: jueves 15 abr. 2027, día hábil.
**En este caso.** El certificado adulterado está acreditado por la oficina de registro. El agente puede interponer la revisión (art. 303) ante el Tribunal del Tolima antes del jueves 15 de abril de 2027.
**Las trampas.** Esperar la condena penal (regla de otras causales, y la indagación apenas empieza); presentarla ante el mismo juez; creer que la falsedad revive la apelación.''',
'M35q17': '''**La regla.** El art. 257 del CPACA (Ley 2080, art. 71) permite el recurso de unificación contra sentencias de segunda instancia de los tribunales, y fija cuantías mínimas en lo patrimonial; en los asuntos laborales no hay cuantía. El art. 258: causal, sentencia contraria a una de unificación del Consejo de Estado. El art. 261: se interpone dentro de los diez días siguientes a la ejecutoria.
**Interpretación.** Los diez días son hábiles y corren desde el día siguiente a la ejecutoria; la exención de cuantía en lo laboral es una excepción expresa a la regla patrimonial.
**Paso a paso.** Ejecutoria: miércoles 28 abr. 2027. Días: 29 y 30 abr.; 3, 4, 5, 6, 7 may.; el 10 es festivo; 11, 12 y 13 may. Vence el jueves 13 de mayo de 2027.
**En este caso.** Sentencia de segunda instancia, contraria a una unificación de la Sección Segunda, en un asunto laboral de 40 salarios: procede.
**Las trampas.** Aplicar la cuantía de 250; confundirlo con el año de la revisión; negar la legitimación del Ministerio Público, que el art. 303 reconoce para recursos extraordinarios.''',
'M35q18': '''**La regla.** El art. 257 del CPACA (Ley 2080, art. 71) exige, para el recurso de unificación, una cuantía mínima de 450 salarios mínimos en los procesos contractuales, de reparación directa y de repetición, y de 250 en nulidad y restablecimiento y en lo tributario. Solo los asuntos laborales están exentos.
**Interpretación.** La cuantía es requisito objetivo, no depende de quién recurra. Es la contracara del caso anterior: el hecho que cambia es la materia.
**En este caso.** Reparación directa con condena de 300 y pretensiones de 380 salarios: no alcanza los 450. El recurso no procede, aunque la tasación sea contraria a la unificación. Queda el control por otras vías, si fueran procedentes.
**Las trampas.** Creer que el Ministerio Público está exento; aplicar el umbral de 250; sumar procesos distintos para completar la cuantía.''',
'M35q19': '''**La regla.** El art. 102 del CPACA (Ley 2080, art. 17) regula la extensión de la jurisprudencia: la autoridad decide en treinta días; si la niega o guarda silencio, el interesado puede acudir al Consejo de Estado dentro de los treinta días siguientes, por el trámite del art. 269. La solicitud de extensión suspende los términos para demandar. La C-816 de 2011 exige considerar también, de preferencia, las decisiones de la Corte Constitucional.
**Interpretación.** No hay recursos administrativos contra la negativa: el mecanismo propio es el del art. 269.
**En este caso.** La secretaría negó la extensión. El procurador orienta al exagente: acudir al Consejo de Estado en treinta días, sin afán de demandar, porque la caducidad estuvo suspendida.
**Las trampas.** Interponer reposición y apelación; pedirla al juez del domicilio; esperar una extensión de oficio.''',
'M35q20': '''**La regla.** El art. 10 del CPACA obliga a las autoridades a aplicar las normas de manera uniforme y a tener en cuenta las sentencias de unificación del Consejo de Estado. La C-634 de 2011 condicionó la norma: deben tener en cuenta, junto con ellas y de manera preferente, las decisiones de la Corte Constitucional que interpreten las normas constitucionales aplicables.
**Interpretación.** La preferencia se predica de la interpretación constitucional; en lo puramente legal rige la unificación del Consejo de Estado. El criterio no es la fecha.
**En este caso.** La solución depende del derecho constitucional a la identidad cultural, interpretado por una sentencia de unificación de la Corte. El concepto debe decir que la entidad debió preferirla.
**Las trampas.** Leer el art. 10 sin el condicionamiento; decir que el precedente solo ata a jueces; usar la fecha como criterio.''',
'M35q21': '''**La regla.** El art. 139 del CPACA regula la nulidad electoral; el art. 275, num. 5, la causal de inhabilidad del elegido; el art. 164, num. 2, lit. a), un término de treinta días que, si la elección se declara en audiencia pública, corre desde el día siguiente. No se exige conciliación y la suspensión puede pedirse en la demanda (art. 277).
**Interpretación.** El término electoral es breve y de días hábiles; la firmeza del acto de elección no lo excluye del control judicial.
**Paso a paso.** Declaración: jueves 12 ago. 2027. El día 1 es el viernes 13 ago.; el lunes 16 es festivo; contando treinta días hábiles se llega al viernes 24 de septiembre de 2027.
**En este caso.** El procurador puede demandar hasta esa fecha y pedir la suspensión provisional. La firmeza del acto no impide el control judicial.
**Las trampas.** Contar desde el mismo día (jueves 23); exigir conciliación; aplicar los cuatro meses de la nulidad y restablecimiento.''',
'M35q22': '''**La regla.** El art. 141, inc. 3, del CPACA permite al Ministerio Público o a un tercero con interés directo pedir la nulidad absoluta del contrato, y autoriza al juez a declararla de oficio cuando esté plenamente demostrada en el proceso, siempre que en él hayan intervenido las partes contratantes o sus causahabientes.
**Interpretación.** Las causales de nulidad absoluta (entre ellas, celebrar el contrato con quien está inhabilitado) están en el estatuto de contratación; esa remisión no se leyó aquí en la fuente oficial y por eso el caso queda para verificar.
**En este caso.** Hay prueba documental sin tacha de la inhabilidad y ambas partes intervienen: el procurador pide en el mismo proceso la nulidad absoluta, y el juez puede declararla de oficio.
**Las trampas.** Creer que el juez solo resuelve lo pedido; exigir otra demanda; limitar la legitimación a los contratantes.''',
'M35q23': '''**La regla.** El art. 90 de la Constitución ordena repetir contra el agente cuya conducta dolosa o gravemente culposa causó la condena. El art. 8 de la Ley 678 (Ley 2195) da a la entidad seis meses desde el pago total; vencidos, puede demandar el Ministerio Público. La caducidad es de dos años desde el pago según el art. 164, num. 2, lit. l), del CPACA, y de cinco según el art. 11 de la Ley 678 reformado (el choque se señala en la biblioteca).
**Interpretación.** Los seis meses son una legitimación preferente de la entidad, no un término de caducidad. La conciliación en repetición es facultativa.
**En este caso.** Pago el jueves 15 oct. 2026; al 30 abr. 2027 pasaron más de seis meses sin demanda y ninguno de los dos términos de caducidad venció. El procurador puede demandar; la sentencia penal sobre la velocidad apoya la culpa grave.
**Las trampas.** Legitimación exclusiva de la entidad; confundir seis meses con caducidad; exigir conciliación previa.''',
'M35q24': '''**La regla.** El art. 19 de la Ley 678 (Ley 2195) permite a la entidad demandada o al Ministerio Público pedir, dentro del proceso de responsabilidad, el llamamiento en garantía con fines de repetición del agente que desplegó la acción u omisión, para decidir en el mismo proceso la responsabilidad de la administración y la del funcionario. Se tramita en cuaderno separado. El art. 303 del CPACA faculta al agente para intervenir en defensa del patrimonio público.
**Interpretación.** El llamamiento define la relación entre la entidad y su agente; la responsabilidad del Estado frente a la víctima se mantiene.
**En este caso.** La historia clínica registra una alcoholemia positiva del anestesiólogo: prueba seria de culpa grave. La ESE no lo llamó; el procurador puede pedirlo en la audiencia inicial.
**Las trampas.** Esperar al pago; sustituir al Estado por el médico frente a la víctima; limitarse a compulsar copias, que es posible pero no excluye el llamamiento.''',
'M35q25': '''**La regla.** El art. 5 de la Ley 678 (Ley 2195) presume el dolo, entre otros supuestos, cuando el acto fue anulado por desviación de poder, indebida o falsa motivación o ausencia de motivación. La presunción admite prueba en contrario.
**Interpretación.** La presunción invierte la carga: la entidad o el Ministerio Público prueban el hecho base (la anulación y su causa); el demandado debe desvirtuar el dolo. No es cosa juzgada sobre su responsabilidad.
**En este caso.** La sentencia anuló la insubsistencia por desviación de poder: el retiro fue represalia por un testimonio. El concepto debe sostener la presunción de dolo y exigir al exdirector desvirtuarla.
**Las trampas.** Exigir prueba directa de la intención; condenar sin defensa; creer que solo la condena penal genera presunción.''',
'M35q26': '''**La regla.** El art. 90 de la Constitución condiciona la repetición a que el daño sea consecuencia de la conducta dolosa o gravemente culposa del agente. Los arts. 5 y 6 de la Ley 678 presumen dolo o culpa grave solo en supuestos concretos. El comité de conciliación decide si repite e informa al Ministerio Público (Decreto 1069, art. 2.2.4.3.1.2.5).
**Interpretación.** Una condena por régimen objetivo (daño especial, riesgo) no supone reproche a nadie; sin prueba de dolo o culpa grave, la demanda fracasaría.
**En este caso.** Operación militar legítima, sentencia sin reproche a ningún militar: el procurador no debe demandar al comandante.
**Las trampas.** Repetir por toda condena; presumir culpa grave por la sola condena; acertar en no demandar por una razón falsa (la repetición procede contra servidores y exservidores).''',
'M35q27': '''**La regla.** El art. 12 de la Ley 678 (Ley 2195) fija los mínimos para conciliar en la repetición según ingresos y patrimonio del demandado: 50, 60, 70 u 80 % del capital pretendido, de menor a mayor capacidad; el art. 13 aplica los mismos términos a la conciliación extrajudicial.
**Interpretación.** Los porcentajes son mínimos imperativos: el comité puede conciliar por encima, nunca por debajo, y el agente vela por que se respeten.
**Paso a paso.** Ingresos de 8 salarios (hasta 10) y patrimonio de 100 salarios (hasta 150): tramo más bajo, mínimo 50 %. La oferta es del 40 %: por debajo del mínimo legal.
**En este caso.** El acuerdo viola una norma imperativa y afecta el patrimonio público. El procurador no debe avalarlo; puede proponer que la oferta suba al menos al 50 %.
**Las trampas.** Creer que el comité concilia libremente; aplicar el 80 % a todos; pensar que los mínimos no rigen en la conciliación extrajudicial. Los hijos universitarios no cambian el tramo.''',
'M35q28': '''**La regla.** El Decreto 1069 de 2015, art. 2.2.4.3.1.2.5, num. 6, ordena al comité de conciliación decidir sobre la repetición e informar al coordinador de los agentes del Ministerio Público, con copia de la sentencia, la prueba del pago y sus razones. El art. 8 de la Ley 678 legitima al Ministerio Público cuando la entidad no demanda en seis meses. La repetición procede contra servidores y exservidores (art. 2).
**Interpretación.** La comunicación existe precisamente para que el agente evalúe y, si hay mérito, demande. La decisión del comité no lo ata.
**En este caso.** Una omisión inexplicada de días en avisar del deterioro de un paciente apunta a culpa grave. Pasaron siete meses. El procurador valora las pruebas y, si hay mérito, demanda.
**Las trampas.** Creer que el comité decide por el agente; quedarse en lo disciplinario; pretender que el procurador dirige la defensa del hospital.''',
}

ENSAYOS = [E('P35', 'g2', 'Del concepto a la repetición: un caso contencioso visto por el procurador judicial', ['M35'], 9, '''
## Los hechos

En el Juzgado Administrativo de Neiva cursa la reparación directa de la familia de un motociclista que murió al chocar contra una volqueta del municipio. El informe de tránsito y la sentencia penal, ya ejecutoriada, dicen que el conductor oficial manejaba de noche, sin luces y en contravía, después de terminar su turno. El municipio contestó la demanda alegando culpa exclusiva de la víctima, sin aportar pruebas sobre ella, y no llamó en garantía al conductor. La familia pidió como medida cautelar el embargo de una cuenta del municipio. El procurador judicial para asuntos administrativos recibe el expediente antes de la audiencia inicial.

## Primer problema: qué papel juega el agente

El art. 303 del CPACA hace del Ministerio Público un **sujeto procesal especial** que actúa en defensa del orden jurídico, del patrimonio público y de los derechos fundamentales. Eso tiene dos consecuencias prácticas. La primera: el procurador no es abogado del municipio; si la responsabilidad está probada, su concepto lo dice. La segunda: tampoco es abogado de la familia; si la tasación de perjuicios no tiene respaldo, también lo dice. El interés que lo guía es doble y a veces tensiona: que la víctima sea reparada conforme a derecho y que el erario no pague más de lo debido.

## Segundo problema: la medida cautelar

Las medidas distintas de la suspensión provisional de actos exigen los requisitos del art. 231: demanda razonablemente fundada, titularidad del derecho al menos sumariamente probada, una ponderación de intereses de la que resulte más gravoso negar la medida que concederla, y un perjuicio irremediable o el riesgo de que la sentencia resulte inútil. Embargar recursos de un municipio para garantizar una condena futura exige probar que, sin la medida, la sentencia resultaría inútil; la sola afirmación de que el municipio podría no pagar no lo acredita. El concepto del procurador, salvo prueba de una situación excepcional, debe ser desfavorable a la medida. Si el juez la niega, el auto es apelable en el efecto devolutivo (art. 243, num. 5); si la decreta y luego la levanta, la decisión de levantamiento no tiene recursos (art. 243A, num. 2).

## Tercer problema: el llamamiento en garantía

Aquí está el centro del caso para el patrimonio público. La sentencia penal y el informe de tránsito son prueba seria de culpa grave del conductor. El art. 19 de la Ley 678 de 2001, reformada por la Ley 2195 de 2022, permite que **la entidad o el Ministerio Público** pidan el llamamiento en garantía del agente con fines de repetición, para decidir en el mismo proceso la responsabilidad del Estado y la del funcionario, en cuaderno separado. Como el municipio no lo hizo, el procurador lo pide en la audiencia. No busca sustituir al municipio frente a la víctima: la familia sigue teniendo derecho a que el Estado responda (CP, art. 90); lo que se define es la relación interna entre la entidad y su agente.

## Cuarto problema: la sentencia y la apelación

Supongamos que el juzgado condena al municipio y tasa el lucro cesante con base en una sola declaración del hijo sobre los ingresos del padre, sin otra prueba. El municipio no apela. El procurador sí puede: el art. 247 le da diez días desde la notificación, que, si se hizo por correo electrónico, se entiende surtida dos días hábiles después del envío (art. 205). Si el juez rechaza la apelación diciendo que el Ministerio Público «no es parte», el camino es la queja ante el tribunal (art. 245), no la tutela.

Si la sentencia de segunda instancia contraría una sentencia de unificación sobre la prueba del lucro cesante, el procurador revisa la cuantía antes de pensar en el recurso de unificación: en reparación directa se exigen 450 salarios mínimos (art. 257). Si la cuantía no alcanza, ese recurso no procede, aunque el error sea evidente.

## Quinto problema: la repetición

Pagada la condena, el comité de conciliación del municipio debe decidir si repite e informar al coordinador de los agentes del Ministerio Público, con la sentencia, la prueba del pago y sus razones (Decreto 1069 de 2015, art. 2.2.4.3.1.2.5, num. 6). Si el municipio no demanda dentro de los seis meses siguientes al pago total, el Ministerio Público queda legitimado (Ley 678, art. 8). Esos seis meses no son caducidad: la caducidad es de dos años según el art. 164 del CPACA y de cinco según el art. 11 de la Ley 678 reformada; mientras la jurisprudencia no armonice ambas normas, lo prudente es demandar dentro del término más corto.

En la demanda, el procurador pide medidas cautelares, que el juez debe decretar antes de notificar el auto admisorio (arts. 23 a 25). Si el exconductor propone conciliar, el agente revisa que la oferta respete los mínimos del art. 12 según sus ingresos y patrimonio: un acuerdo por debajo de ellos no se avala.

## La decisión

El método del procurador en este caso se resume así: concepto independiente sobre la responsabilidad; oposición a una medida sin requisitos; llamamiento en garantía porque hay prueba de culpa grave; apelación de la tasación sin respaldo aunque la entidad calle; y seguimiento hasta la repetición. En cada paso se pregunta lo mismo: qué exige el orden jurídico, qué protege el patrimonio público y qué derechos están en juego.

> Para recordarlo: el procurador no defiende a la entidad ni a la víctima; defiende la legalidad de lo que el juez decide y que el Estado recupere lo que pagó por culpa grave de sus agentes.
''')]
