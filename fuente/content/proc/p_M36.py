# -*- coding: utf-8 -*-
"""M36 · Conciliación desde la silla del procurador: control de legalidad, patrimonio público y respaldo probatorio.
Fuentes leídas el 15 dic. 2026:
- Ley 2220 de 2022, Función Pública (arts. 1 a 99): https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=188766
  (arts. 7, 11, 12, 13, 64, 89, 95 y 98 releídos el 15 dic. 2026).
- Arts. 100 a 119 de la Ley 2220: se toman de la biblioteca ya verificada (lib_sus_A), con la C-071 de 2024.
- Código Civil, arts. 424 a 426, Cancillería: https://cancilleria.gov.co/sites/default/files/Normograma/docs/codigo_civil_pr013.htm
- CPACA, arts. 93, 95 y 97, Cancillería: https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1437_2011_pr002.htm
- Decreto 1069 de 2015 (comités de conciliación), Cancillería: https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/decreto_1069_2015_pr019.pdf
- Ley 678 de 2001 (con la Ley 2195 de 2022), Cancillería: https://cancilleria.gov.co/normograma/compilacion/docs/ley_0678_2001.htm
- Resolución PGN 035 de 2023, normograma PGN: https://apps.procuraduria.gov.co/normograma/compilacion/docs/resolucion_procuraduria_0035_2023.htm
Casos y textos propios. Fechas calculadas con tools/festivos.py."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

LIB = [
 LB("L2220", "Ley 2220 de 2022 (Estatuto de Conciliación)", "Lo que decide el agente del Ministerio Público", "Función Pública · Gestor Normativo",
    "https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=188766",
    [("Art. 7 (laboral y contencioso)", "En lo laboral y de seguridad social solo se concilia si no se afectan derechos ciertos e indiscutibles; en lo contencioso administrativo, solo en los casos que prevé la ley y sin afectar el interés general ni la defensa del patrimonio público. No se exige renunciar a derechos."),
     ("Arts. 11 a 13 (operadores)", "Civil: conciliadores de centros, delegados de la Defensoría del Pueblo, agentes del Ministerio Público en lo civil y notarios; los consultorios jurídicos no, si una parte es entidad pública. Familia: además defensores y comisarios de familia y agentes del Ministerio Público ante autoridades de familia. Laboral: jueces laborales, inspectores de trabajo, delegados de la Defensoría y agentes del Ministerio Público en lo laboral. Solo a falta de todos en el municipio actúan los personeros y los jueces civiles o promiscuos municipales."),
     ("Art. 64 (acta)", "El acta con acuerdo presta mérito ejecutivo y hace tránsito a cosa juzgada. Contiene, entre otros: el acuerdo con su cuantía y el modo, tiempo y lugar de cumplimiento (num. 6); si es parcial, los puntos acordados y los no acordados (num. 7); la aceptación expresa de las partes (num. 8) y la firma del conciliador (num. 9)."),
     ("Art. 95, inc. 2 y par. 1", "El agente vela porque el acuerdo no lesione el patrimonio público, el orden jurídico ni los derechos fundamentales y porque los hechos y el derecho tengan respaldo probatorio; cuida que no se menoscaben los derechos ciertos e indiscutibles ni los derechos mínimos irrenunciables e imprescriptibles."),
     ("Art. 98 (numerales)", "1 admitir, inadmitir, rechazar o declarar desistida; 2 pedir que se complemente; 3 citar; 4 dirigir la audiencia en forma personal e indelegable; 5 citar al ordenador del gasto; 6 pedir nuevas pruebas o su complemento; 7 apoyo técnico de la Dirección Nacional de Investigaciones Especiales; 8 pedir al comité que reconsidere su decisión de conciliar o no conciliar ante alta probabilidad de condena, unificación o jurisprudencia reiterada, o fórmula que comprometa la legalidad; 9 proponer fórmulas; 10 suspender la audiencia.")],
    vig="Vigente. Arts. 100 a 119: ver la biblioteca general (C-071 de 2024 sobre el art. 113).", v=True),
 LB("CCIV", "Código Civil (Ley 84 de 1873)", "Alimentos", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/codigo_civil_pr013.htm",
    [("Art. 424", "El derecho de pedir alimentos no se transmite por causa de muerte, ni se vende, cede o renuncia."),
     ("Art. 426", "Excepción a los arts. 424 y 425: las pensiones alimenticias atrasadas pueden renunciarse o compensarse, y el derecho a cobrarlas puede transmitirse, venderse o cederse.")], v=True),
 LB("CP", "Constitución Política de 1991", "Niñez y trabajo en la conciliación", "Función Pública · Gestor Normativo",
    "https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=4125",
    [("Art. 44 (alimentos y educación del niño)", "Son derechos fundamentales de los niños, entre otros, la salud, la alimentación equilibrada y la educación; sus derechos prevalecen sobre los de los demás."),
     ("Art. 53 (conciliación laboral)", "Principios mínimos del trabajo: irrenunciabilidad a los beneficios mínimos de las normas laborales y facultad para transigir y conciliar sobre derechos inciertos y discutibles.")], v=True),
 LB("D1069C", "Decreto 1069 de 2015, arts. 2.2.4.3.1.2.1 y ss. (comités de conciliación)", "Decisión del comité", "Cancillería · Normograma",
    "https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/decreto_1069_2015_pr019.pdf",
    [("Art. 2.2.4.3.1.2.2", "La decisión de conciliar tomada en los términos del decreto no da lugar a investigaciones disciplinarias ni fiscales y no constituye ordenación del gasto.")], v=True),
]

LECC = [
 L('M36l1', 'El filtro de legalidad: competencia, representación, caducidad y lo que no se concilia', '''
El agente del Ministerio Público no es un notario del acuerdo: es su **primer control de legalidad**. Antes de mirar las cifras revisa cuatro presupuestos.

| Presupuesto | Qué revisa | Norma |
|---|---|---|
| Competencia | Reparto del Procurador General, no necesariamente territorial | Ley 2220, art. 95 |
| Representación | Abogado con facultad expresa para conciliar; voluntad de la entidad expresada por quien tiene facultad | Ley 2220, art. 100; Res. PGN 035, art. 9 |
| Caducidad | Si el medio de control caducó, el asunto no es conciliable | Ley 2220, art. 90, num. 3 |
| Materia | Conciliable salvo prohibición; efectos económicos de un acto particular solo con causal del art. 93 del CPACA | Ley 2220, arts. 89 y 90 |

**Caducidad y cómputo.** La nulidad y restablecimiento caduca a los cuatro meses contados desde el día siguiente a la notificación (CPACA, art. 164). Los términos de meses vencen el mismo día del mes respectivo y, si ese día es inhábil, se extienden al primer día hábil siguiente (CGP, art. 118). La solicitud presentada a tiempo suspende la caducidad (Ley 2220, art. 96); la presentada tarde no la revive.

**La decisión del comité y sus parámetros.** La entidad concilia por apoderado, pero quien decide es el comité de conciliación, que fija la posición institucional y los parámetros dentro de los cuales actúa el apoderado (Decreto 1069 de 2015, art. 2.2.4.3.1.2.5, num. 5). El comité decide con quórum de tres miembros (Ley 2220, art. 119). Un apoderado que ofrece más de lo autorizado, o una decisión sin quórum, no expresa la voluntad de la entidad: el agente suspende la audiencia (art. 98, num. 10) para que el comité decida.

**Facultad de conciliar y responsabilidad.** La decisión de conciliar no da lugar por sí sola a investigaciones ni a repetición contra los miembros del comité (Ley 2220, art. 117) y no constituye ordenación del gasto (Decreto 1069, art. 2.2.4.3.1.2.2). Conciliar no impide repetir contra el agente cuya culpa grave causó el daño: la Ley 678 incluye la conciliación entre las fuentes de la repetición.

> Para recordarlo: antes de la cifra, la legalidad; antes de la firma, la voluntad real de la entidad.
''', rec='Competencia, representación, caducidad y materia: los cuatro filtros previos.', trampa='Confundir el poder del apoderado con la decisión del comité.', fuentes=['L2220', 'D1069C', 'L1564', 'L1437P2']),
 L('M36l2', 'Respaldo probatorio y acuerdo no lesivo: lo que el agente exige antes de avalar', '''
El art. 95 de la Ley 2220 manda al agente velar porque el acuerdo **no lesione el patrimonio público, el orden jurídico ni los derechos fundamentales**, y porque **los hechos y el derecho tengan respaldo probatorio**. El art. 91 hace de la salvaguarda del patrimonio público y de la legalidad principios especiales, que el juez también aplica al aprobar.

**Qué significa respaldo probatorio.** Que el expediente muestre, al menos, el daño, su imputación a la entidad, la legitimación de quien cobra y la cuantía. No basta que el comité quiera pagar: si el expediente contiene prueba de una causa extraña (culpa exclusiva de la víctima, hecho de un tercero), pagar el 100 % es lesivo.

**Herramientas del agente (art. 98).**
- Pedir nuevas pruebas o su complemento (num. 6).
- Pedir apoyo técnico a la Dirección Nacional de Investigaciones Especiales (num. 7).
- Pedir al comité que **reconsidere** su decisión de conciliar o de no conciliar cuando hay alta probabilidad de condena, sentencias de unificación o jurisprudencia reiterada, o una fórmula que comprometa la legalidad (num. 8). Si el comité insiste, expone sus razones.
- Proponer fórmulas (num. 9) y suspender la audiencia (num. 10).

**Lo que el agente no hace.** No impone la fórmula: la conciliación es autocompositiva. Tampoco firma lo que considera lesivo con la idea de que «el juez lo arreglará». Su aval es parte del control: el juez aprueba si hay prueba de la responsabilidad, legalidad y si el acuerdo no es lesivo (subreglas recogidas por la C-071 de 2024).

**El rubro sin prueba.** Si una parte del acuerdo está probada y otra no, el agente advierte el problema y propone excluir lo que no tiene respaldo. Si queda un acuerdo parcial, el acta debe separar lo acordado y lo no acordado (Ley 2220, art. 64, num. 7), y el juez no puede aprobar parcialmente salvo aceptación expresa de las partes (art. 113).

> Para recordarlo: la voluntad de pagar no es prueba de que se deba.
''', rec='Prueba del daño, de la imputación, de la legitimación y de la cuantía.', trampa='Avalar lo lesivo confiando en el control posterior del juez.', fuentes=['L2220', 'C071']),
 L('M36l3', 'Derechos ciertos, mínimos irrenunciables y revocatoria por acuerdo', '''
**Derechos ciertos e indiscutibles.** En lo laboral y de seguridad social solo se concilia si no se afectan derechos ciertos e indiscutibles (Ley 2220, arts. 7 y 89, inc. 5). El agente cuida además que no se menoscaben los **derechos mínimos irrenunciables e imprescriptibles** (art. 95, par. 1). La Constitución lo explica: hay irrenunciabilidad a los beneficios mínimos, y facultad para transigir y conciliar sobre derechos **inciertos y discutibles** (art. 53).

| Situación | ¿Se concilia? |
|---|---|
| Salarios causados y certificados por el empleador | No se negocian a la baja: son ciertos |
| Aportes a la seguridad social | No se renuncian: son mínimos irrenunciables |
| Indemnización por despido cuya justa causa se discute | Sí: es incierta y discutible |
| Prima cuyo fundamento legal está en disputa | Sí, si de verdad es discutible |

**Revocatoria por acuerdo.** Cuando hay un acto particular, se concilia sobre sus **efectos económicos** si se configura una causal del art. 93 del CPACA: manifiesta oposición a la Constitución o la ley, disconformidad con el interés público o social, o agravio injustificado a una persona. Aprobado el acuerdo, el acto se entiende revocado o modificado y sustituido por él (Ley 2220, art. 89, inc. 6). La conveniencia de ahorrarse un pleito no es causal.

**El tercero.** Un acto que creó una situación particular a favor de otra persona no se revoca sin su consentimiento previo, expreso y escrito (CPACA, art. 97). Por eso el acuerdo entre el convocante y la entidad no puede disponer del nombramiento de un tercero ausente: puede conciliar los efectos económicos para el convocante, no el derecho ajeno.

**La oferta de revocatoria en el proceso.** Ya demandado el acto, la entidad puede ofrecer su revocatoria hasta antes de la sentencia de segunda instancia, con aprobación del comité, de oficio o a petición del interesado o del Ministerio Público (CPACA, art. 95, par.).

> Para recordarlo: se concilia lo discutible; lo cierto y lo mínimo se respeta.
''', rec='Derechos ciertos y mínimos: no se negocian. Revocatoria: solo con causal del art. 93.', trampa='Aceptar la conveniencia económica como causal de revocatoria.', fuentes=['L2220', 'CP', 'L1437']),
 L('M36l4', 'Envío al juez, aprobación e improbación; conciliación civil, de familia y laboral ante el agente', '''
**En lo contencioso administrativo.** Con acuerdo total o parcial, el agente remite el acta y el expediente al juez competente, por medios electrónicos, dentro de los tres días hábiles siguientes (Ley 2220, art. 113; Res. PGN 035, art. 9). El juez decide en dos meses, prorrogables una vez por dos meses para pruebas. El auto que aprueba o imprueba lo pueden apelar las partes y el Ministerio Público. La C-071 de 2024 retiró el concepto previo de la Contraloría y su facultad de apelar: un juez que imprueba por falta de ese concepto se equivoca, y el agente debe apelar. Si el juez aprueba un acuerdo sobre un asunto caducado o con un apoderado sin facultad, el agente también apela.

**En civil, familia y laboral.** Los agentes del Ministerio Público en esas materias son operadores de conciliación (arts. 11, 12 y 13). Solo a falta de todos los operadores en el municipio actúan los personeros y los jueces civiles o promiscuos municipales. En estas materias el acta con acuerdo presta mérito ejecutivo y hace tránsito a cosa juzgada sin aprobación judicial (art. 64); la aprobación del juez es propia de lo contencioso administrativo.

**Familia.** El derecho de pedir alimentos no se renuncia (CC, art. 424), pero las cuotas **atrasadas** sí pueden renunciarse o compensarse (art. 426). Los derechos de los niños a la salud, la alimentación y la educación prevalecen (CP, art. 44): una cláusula que los sacrifique no se avala, aunque el resto del acuerdo sí.

**Laboral.** El agente separa lo cierto de lo discutible. Si concilia la parte discutible, el acta deja constancia de lo acordado y lo no acordado (art. 64, num. 7).

| Materia | ¿Requiere aprobación judicial? |
|---|---|
| Contencioso administrativo | Sí (art. 113) |
| Civil, familia y laboral | No (art. 64) |

> Para recordarlo: en lo contencioso el acuerdo vale con el juez; en lo demás, con el acta.
''', rec='Contencioso: acta al juez en tres días hábiles. Civil, familia y laboral: el acta basta.', trampa='Pedir aprobación judicial de un acta laboral o de familia.', fuentes=['L2220', 'R035', 'C071', 'CCIV', 'CP']),
]

MAPA = T('La conciliación desde la silla del procurador',
  T('!Filtros previos', 'Competencia y reparto', 'Facultad y parámetros del comité', 'Caducidad y cómputo', 'Materia conciliable'),
  T('!Respaldo y no lesividad', 'Prueba del daño, imputación, legitimación y cuantía', 'Reconsideración del comité', 'Rubro sin prueba y acuerdo parcial'),
  T('!Derechos y actos', 'Ciertos e indiscutibles', 'Mínimos irrenunciables', 'Revocatoria con causal del art. 93', 'Derecho del tercero'),
  T('!Después del acuerdo', 'Envío al juez y apelación', 'C-071: sin Contraloría', 'Civil, familia y laboral: el acta basta', 'Repetición'))

QS = [
 MQ('M36q01', 'En la Procuraduría Judicial I Administrativa de Neiva, el apoderado del departamento del Huila trae el acta del comité de conciliación que autoriza pagar «hasta el 70 % de los perjuicios materiales probados» a un transportador cuyo camión cayó por un puente. En la audiencia, ante la insistencia del convocante, el apoderado ofrece el 85 % y dice que «el gobernador lo respaldará». El convocante acepta de inmediato.',
   'De acuerdo con el Decreto 1069 de 2015 (art. 2.2.4.3.1.2.5) y los artículos 95 y 98 de la Ley 2220 de 2022, el procurador judicial debe',
   ('suspender la audiencia para que el comité decida sobre la nueva cifra, porque el apoderado ofreció más de lo que la entidad autorizó', 'Correcto. El comité fija los parámetros del apoderado; fuera de ellos no hay voluntad de la entidad. El agente puede suspender (art. 98, num. 10).'),
   [('aprobar el acuerdo del 85 %, porque el apoderado tiene facultad expresa para conciliar y el convocante ya aceptó la propuesta', 'La facultad del poder no autoriza a exceder la decisión del comité.'),
    ('declarar fallida la audiencia y expedir la constancia, porque el apoderado actuó sin la autorización previa del comité de conciliación', 'Desproporcionado: hay ánimo conciliatorio y puede obtenerse la decisión del comité.'),
    ('fijar él mismo el porcentaje en un punto intermedio, porque el agente dirige la audiencia y puede imponer la fórmula de arreglo', 'El agente propone fórmulas, no las impone.')],
   'Decreto 1069 de 2015, art. 2.2.4.3.1.2.5, num. 5; Ley 2220 de 2022, arts. 95 y 98', lib='D1069C', d=3, b=5, f='mejor', r='Oferta por encima de los parámetros del comité: suspender para que el comité decida.'),

 MQ('M36q02', 'A una docente de Pitalito le notificaron el martes 2 de marzo de 2027 la resolución que le negó una prima. No procedía ningún recurso. Su abogado radicó la solicitud de conciliación por nulidad y restablecimiento ante la procuraduría judicial el martes 6 de julio de 2027. El sábado 3 de julio no hubo atención al público y el lunes 5 de julio de 2027 fue festivo. La entidad alega caducidad.',
   'Con el artículo 164 del CPACA, el artículo 118 del Código General del Proceso y los artículos 90 y 96 de la Ley 2220 de 2022, el procurador judicial debe concluir que la solicitud',
   ('fue oportuna y suspendió la caducidad, porque los cuatro meses vencían el sábado 3 de julio y se extendieron al martes 6 de julio', 'Correcto. Desde el 3 de marzo, el plazo vence el 3 de julio; inhábil ese día y festivo el 5, se extiende al 6.'),
   [('fue extemporánea, porque los cuatro meses vencieron el viernes 2 de julio, que era el último día hábil antes del vencimiento del término', 'Adelanta el vencimiento: los términos inhábiles se extienden, no se anticipan.'),
    ('fue oportuna solo si se cuentan ciento veinte días hábiles, porque el término de caducidad se mide siempre en días hábiles', 'El término es de meses calendario.'),
    ('fue extemporánea, porque los términos de caducidad no se amplían cuando el último día del plazo es inhábil o festivo', 'Falso: el CGP extiende al primer día hábil siguiente.')],
   'CPACA, art. 164, num. 2; CGP, art. 118; Ley 2220 de 2022, arts. 90 y 96', lib='L1564', d=3, b=4, f='calculo', r='Cuatro meses desde el día siguiente; si vence en inhábil, al primer hábil.'),

 MQ('M36q03', 'Cambia un dato en el caso de la docente de Pitalito, notificada el martes 2 de marzo de 2027: su abogado radica la solicitud de conciliación el miércoles 7 de julio de 2027 y pide al procurador que, «por economía», cite de todas formas a la secretaría de educación, cuyo comité ya anunció que estudiaría pagar la prima. La docente tiene dos hijos y una deuda con una cooperativa.',
   'Según los artículos 90 y 98 de la Ley 2220 de 2022 y el artículo 164 del CPACA, el procurador judicial debe',
   ('abstenerse de tramitar la conciliación y expedir la constancia de asunto no conciliable, porque el medio de control ya caducó', 'Correcto. Venció el 6 de julio; caducado el medio de control, el asunto no es conciliable (art. 90, num. 3).'),
   [('citar a la audiencia, porque la voluntad de pago anunciada por el comité convierte el asunto en conciliable aunque haya caducado', 'La voluntad de las partes no sanea la caducidad.'),
    ('admitir la solicitud, porque la radicación suspende la caducidad desde su presentación y el término se reanuda con la constancia', 'La suspensión opera solo si el término no había vencido.'),
    ('citar a la audiencia, porque la caducidad la declara solo el juez y el agente no puede examinarla en el trámite conciliatorio', 'El agente sí la examina: es una causal legal de no conciliabilidad.')],
   'Ley 2220 de 2022, arts. 90 (num. 3), 98 y 104; CPACA, art. 164', lib='L2220', d=3, b=4, f='contrastado', r='Un día tarde: caducado y no conciliable.'),

 MQ('M36q04', 'Un hospital departamental de Mitú reconoce que debe reliquidar la prima de servicios de una enfermera, conforme a una sentencia de unificación. El comité ofrece pagar el 100 % de la diferencia, con la condición de que la enfermera «renuncie a que se calculen los aportes a pensión sobre ese valor». La enfermera, que necesita el dinero, acepta. Su apoderado llegó tarde a la audiencia virtual.',
   'Según los artículos 89 y 95 de la Ley 2220 de 2022 y el artículo 53 de la Constitución, el procurador judicial debe',
   ('advertir que no puede avalar la renuncia a los aportes y proponer un acuerdo que pague la diferencia sin esa condición', 'Correcto. Los aportes son derechos mínimos irrenunciables (art. 95, par. 1); el agente propone la fórmula legal.'),
   [('avalar el acuerdo, porque la enfermera renunció a los aportes de manera libre, informada y con la asesoría de su apoderado', 'La voluntad no hace renunciable un mínimo irrenunciable.'),
    ('declarar fallida la audiencia, porque las prestaciones laborales de los servidores públicos nunca son conciliables', 'Falso: lo discutible se concilia (art. 89, inc. 5).'),
    ('avalar el acuerdo y dejar que el juez decida si la renuncia es válida al estudiar la aprobación del acta', 'El agente es el primer control; no traslada al juez lo que sabe ilegal.')],
   'Ley 2220 de 2022, arts. 89 (inc. 5) y 95 (par. 1); CP, art. 53', lib='L2220', d=3, b=5, f='mejor', r='Aportes a seguridad social: no se renuncian en una conciliación.'),

 MQ('M36q05', 'En una conciliación por reparación directa contra el municipio de Mocoa por la inundación de un local, las partes acuerdan el daño emergente, probado con facturas y un avalúo, pero no se ponen de acuerdo sobre el lucro cesante, que el convocante estima con su sola declaración. El comité no autorizó pagar lucro cesante. El convocante pide «firmar lo que hay».',
   'De acuerdo con el artículo 64 de la Ley 2220 de 2022 y el artículo 9 de la Resolución PGN 035 de 2023, el procurador judicial debe',
   ('extender el acta con los puntos acordados y los no acordados y remitirla al juez, quedando el lucro cesante para el proceso', 'Correcto. El acta parcial debe separar lo acordado de lo no acordado (num. 7) y va al juez en tres días hábiles.'),
   [('declarar fallida toda la audiencia, porque la conciliación en lo contencioso administrativo solo puede ser total y nunca parcial', 'Falso: se concilia total o parcialmente (art. 89).'),
    ('dejar en el acta solo el daño emergente, sin mencionar el lucro cesante, porque lo no acordado no debe constar en el documento', 'El num. 7 exige indicar también lo no acordado.'),
    ('esperar a que el comité autorice el lucro cesante antes de firmar, porque no se puede remitir al juez un acuerdo incompleto', 'El acuerdo parcial es válido y se remite.')],
   'Ley 2220 de 2022, arts. 64 (num. 7), 89 y 113; Res. PGN 035 de 2023, art. 9', lib='L2220', d=3, b=4, f='quesigue', r='Acuerdo parcial: el acta dice qué se concilió y qué no.'),

 MQ('M36q06', 'Una corporación autónoma de Santa Marta negó una bonificación a un contratista de prestación de servicios que reclama ser servidor público. El comité reconoce que la resolución se ajusta a la ley y a la jurisprudencia, pero decide conciliar el 50 % «porque litigar cuesta más que pagar». La resolución está bien motivada. El convocante vive en Ciénaga y aceptó por teléfono.',
   'Según el artículo 89 de la Ley 2220 de 2022 y el artículo 93 del CPACA, frente al acuerdo sobre los efectos de esa resolución el procurador judicial debe',
   ('no avalarlo, porque conciliar los efectos económicos de un acto particular exige una causal de revocatoria y el ahorro no lo es', 'Correcto. Art. 89, inc. 6: debe configurarse una causal del art. 93; el comité admite que el acto es legal.'),
   [('avalarlo, porque el comité puede conciliar cualquier suma cuando estima que litigar resulta más costoso que pagar la pretensión', 'La conveniencia económica no es causal del art. 93.'),
    ('avalarlo, porque al pagar solo la mitad el acuerdo protege el patrimonio público frente a una condena eventual por el total', 'Si el acto es legal, no hay condena probable que evitar; pagar sería lesivo.'),
    ('no avalarlo, porque los actos administrativos particulares que están en firme nunca pueden ser objeto de conciliación extrajudicial', 'Misma conclusión, razón falsa: sí pueden, con causal del art. 93.')],
   'Ley 2220 de 2022, art. 89, inc. 6; CPACA, art. 93', lib='L2220', d=3, b=5, f='mejor', r='Sin causal del art. 93, no hay revocatoria por acuerdo.'),

 MQ('M36q07', 'Ahora es otro caso: la gobernación de Arauca retiró a una auxiliar nombrada en provisionalidad en un cargo de carrera con una resolución que solo invoca la facultad discrecional. El comité reconoce la falta de motivación, a la luz de la SU-917 de 2010, y concilia pagar los salarios dejados de percibir y reintegrarla. La auxiliar acepta. Su hermana trabaja en la oficina jurídica de otra entidad.',
   'Según el artículo 89 de la Ley 2220 de 2022 y el artículo 93 del CPACA, el procurador judicial debe tener en cuenta que el acuerdo',
   ('puede avalarse, porque hay causal de revocatoria y, aprobado por el juez, el acto se entiende revocado y sustituido por él', 'Correcto. La falta de motivación es oposición manifiesta a la ley (art. 93, num. 1); el acto queda sustituido.'),
   [('no puede avalarse, porque el reintegro es un efecto de la nulidad que solo el juez puede ordenar mediante una sentencia', 'Con la causal, el acuerdo sustituye el acto (art. 89, inc. 6).'),
    ('puede avalarse, pero el acto conserva sus efectos hasta que la gobernación expida una resolución que lo revoque expresamente', 'La ley dice que se entiende revocado o modificado con la aprobación.'),
    ('no puede avalarse, porque la provisional no tiene derecho a la estabilidad y el retiro podía hacerse sin dar las razones del caso', 'Tesis superada por la SU-917 de 2010.')],
   'Ley 2220 de 2022, art. 89, inc. 6; CPACA, art. 93; Corte Constitucional, SU-917 de 2010', lib='L2220', d=3, b=4, f='contrastado', r='Con causal del art. 93, el acuerdo sustituye el acto.'),

 MQ('M36q08', 'Un aspirante de Popayán reclama que el municipio nombró a otra persona, ya posesionada, en el cargo de carrera que a él le correspondía por la lista de elegibles. En la conciliación, el municipio ofrece «revocar el nombramiento del otro funcionario y nombrar al convocante», además de pagarle los salarios dejados de percibir. El funcionario nombrado no fue citado. El alcalde pide celeridad.',
   'Según el artículo 97 del CPACA y el artículo 89 de la Ley 2220 de 2022, frente a la oferta del municipio el procurador judicial debe',
   ('advertir que el acuerdo no revoca el nombramiento del tercero sin su consentimiento y que solo caben efectos económicos', 'Correcto. El acto que creó una situación particular no se revoca sin consentimiento del titular (art. 97).'),
   [('avalar el acuerdo completo, porque la entidad puede revocar en cualquier momento los nombramientos que expidió con error', 'Sin consentimiento, la entidad debe demandar su propio acto.'),
    ('citar al funcionario nombrado como convocado y avalar el acuerdo aunque se oponga, porque así se garantiza su derecho de defensa', 'Su oposición impide revocar sin juez.'),
    ('declarar no conciliable todo el asunto, porque ningún efecto económico de un acto de nombramiento puede ser objeto de acuerdo', 'Exceso: los efectos económicos sí pueden conciliarse con causal.')],
   'CPACA, art. 97; Ley 2220 de 2022, art. 89, inc. 6', lib='L1437', d=3, b=5, f='quepasa', r='El acuerdo no dispone del derecho de un tercero ausente.'),

 MQ('M36q09', 'Un motociclista accidentado en una vía del municipio de Yopal convoca a conciliar. En el expediente hay un informe de tránsito y un dictamen de Medicina Legal que muestran que conducía con alto grado de alcohol y a exceso de velocidad. El comité decide pagar el 100 % de lo pedido «para evitar un pleito». La esposa del convocante es concejala de otro municipio.',
   'Con base en los artículos 95 y 98 de la Ley 2220 de 2022, la actuación más ajustada del procurador judicial es',
   ('pedir al comité que reconsidere, porque esa fórmula compromete la legalidad al desconocer la prueba de culpa de la víctima', 'Correcto. Art. 98, num. 8: reconsideración de la decisión de conciliar cuando la fórmula compromete la legalidad.'),
   [('avalar el acuerdo, porque la decisión del comité de conciliar es autónoma y el agente solo verifica que se firme el acta', 'El agente controla el respaldo probatorio y la no lesividad.'),
    ('declarar no conciliable el asunto, porque la culpa probada de la víctima excluye toda posibilidad de acuerdo con la entidad pública', 'La culpa probada afecta la fórmula, no la conciliabilidad.'),
    ('compulsar copias contra los miembros del comité, porque la decisión de conciliar los hace responsables disciplinariamente', 'La decisión de conciliar no da lugar por sí sola a investigaciones (art. 117).')],
   'Ley 2220 de 2022, arts. 95, 98 (num. 8) y 117', lib='L2220', d=3, b=5, f='mejor', r='Pagar todo con prueba de culpa de la víctima: pedir reconsideración.'),

 MQ('M36q10', 'En una conciliación contra la empresa de acueducto de Sincelejo, el apoderado presenta la certificación de la secretaria técnica del comité que autoriza conciliar. El procurador lee que en la sesión solo estuvieron el gerente y el jefe jurídico, y que «los demás miembros se adhieren por correo posterior». El convocante, un hotel, está dispuesto a firmar. La audiencia empezó con veinte minutos de retraso.',
   'Según el artículo 119 de la Ley 2220 de 2022 y el artículo 98, la decisión más ajustada del procurador judicial es',
   ('suspender la audiencia, porque la decisión se tomó sin el quórum de tres miembros y no expresa válidamente la voluntad de la entidad', 'Correcto. El comité decide con quórum de tres y por mayoría; el agente suspende (num. 10) para obtener una decisión válida.'),
   [('avalar el acuerdo, porque la adhesión posterior por correo de los demás miembros completa el quórum exigido por la ley', 'El quórum es para deliberar y decidir en la sesión.'),
    ('avalar el acuerdo, porque el gerente es el representante legal y su voto basta para comprometer a la empresa en la conciliación', 'Quien decide es el comité.'),
    ('declarar fallida la conciliación y expedir constancia, porque la falta de quórum demuestra que la entidad no tiene ánimo conciliatorio', 'Hay ánimo; falta una decisión válida. Lo proporcionado es suspender.')],
   'Ley 2220 de 2022, arts. 98 (num. 10) y 119', lib='L2220', d=3, b=4, f='mejor', r='Decisión del comité sin quórum: suspender y pedir una válida.'),

 MQ('M36q11', 'Por la muerte de un recluso en la cárcel de Valledupar convocan su madre, dos hermanos y una mujer que dice ser su compañera permanente. Hay registros civiles de la madre y los hermanos, pero de la compañera solo una afirmación del apoderado. El INPEC ofrece pagar perjuicios morales a los cuatro según los topes jurisprudenciales. La madre habla wayuunaiki y asiste con intérprete.',
   'Según los artículos 95 y 98 de la Ley 2220 de 2022, antes de avalar el acuerdo el procurador judicial debe',
   ('pedir prueba de la convivencia de la compañera permanente, porque sin ella el pago a esa persona carece de respaldo probatorio', 'Correcto. La legitimación de quien cobra es parte del respaldo probatorio; el agente pide nuevas pruebas (num. 6).'),
   [('avalar el acuerdo, porque basta la afirmación del apoderado para presumir la condición de compañera permanente de la convocante', 'La afirmación del apoderado no es prueba.'),
    ('excluir del acuerdo también a los hermanos, porque solo la madre tiene legitimación para reclamar perjuicios por la muerte del hijo', 'Los hermanos acreditaron parentesco con registro civil.'),
    ('remitir el acuerdo al juez para que él decrete pruebas, porque el agente no tiene facultad para pedirlas en el trámite conciliatorio', 'El agente puede pedirlas (art. 98, num. 6).')],
   'Ley 2220 de 2022, arts. 95 y 98 (num. 6)', lib='L2220', d=3, b=5, f='mejor', r='Sin prueba de la legitimación de quien cobra, no hay aval.'),

 MQ('M36q12', 'En una conciliación por la muerte de un paciente en un hospital de Pasto, el expediente muestra una condena muy probable, porque el médico de turno se ausentó seis horas sin aviso. Un miembro del comité se niega a conciliar: «no vamos a pagar con plata pública la culpa de un médico; que lo condene el juez a él». La familia ofrece rebajar el 20 %. El hospital tiene un déficit de caja.',
   'Según el artículo 2 de la Ley 678 de 2001 y los artículos 98 y 117 de la Ley 2220 de 2022, el procurador judicial puede explicar al comité que',
   ('conciliar no impide repetir contra el médico, porque la repetición procede también por lo pagado en una conciliación', 'Correcto. La Ley 678 incluye la conciliación como fuente de repetición; y el agente puede pedir reconsideración por alta probabilidad de condena.'),
   [('la familia debe demandar directamente al médico, porque el hospital no responde por los daños causados con culpa grave del agente', 'El Estado responde frente a la víctima (CP, art. 90).'),
    ('si concilia, pierde la posibilidad de repetir, porque la repetición solo procede cuando el pago proviene de una sentencia judicial', 'Falso: también la conciliación.'),
    ('si concilia, sus miembros deberán responder en repetición, porque la decisión de conciliar los hace solidarios con el médico', 'La decisión de conciliar no da lugar a repetición contra el comité (art. 117).')],
   'Ley 678 de 2001, art. 2; Ley 2220 de 2022, arts. 98 (num. 8) y 117', lib='L2220', d=3, b=5, f='comprension', r='Conciliar no cierra la repetición contra el agente con culpa grave.'),

 MQ('M36q13', 'Un juez administrativo de Riohacha aprobó un acuerdo por reparación directa en el que el distrito pagará 300 millones por daños de una inundación ocurrida en 2022. La solicitud de conciliación se radicó en 2026, sin que el acta ni el expediente expliquen por qué no habría caducado el medio de control. El procurador que presidió la audiencia fue trasladado; su reemplazo revisa el auto.',
   'Según los artículos 90 y 113 de la Ley 2220 de 2022 (este último según la C-071 de 2024), el procurador judicial',
   ('puede apelar el auto aprobatorio, porque si el medio de control caducó el asunto no era conciliable ni podía aprobarse', 'Correcto. El Ministerio Público puede apelar el auto que aprueba; la caducidad excluye la conciliabilidad.'),
   [('no puede apelar, porque la ley solo legitima para recurrir el auto aprobatorio a las partes que firmaron el acuerdo conciliatorio', 'El art. 113 también legitima al Ministerio Público.'),
    ('no puede apelar, porque el procurador que presidió la audiencia avaló el acuerdo y su sucesor queda atado por ese aval', 'El Ministerio Público actúa como institución en defensa de la legalidad.'),
    ('debe pedir la revocatoria del auto al mismo juez, porque contra el auto que aprueba una conciliación solo procede ese recurso ordinario', 'Procede la apelación.')],
   'Ley 2220 de 2022, arts. 90 (num. 3) y 113; Corte Constitucional, C-071 de 2024', lib='C071', d=3, b=5, f='quesigue', r='Aprobado un acuerdo sobre asunto caducado: el Ministerio Público apela.'),

 MQ('M36q14', 'Un tribunal administrativo improbó un acuerdo de 9.000 salarios mínimos entre la Nación y un consorcio vial, con un único argumento: «no obra el concepto previo de la Contraloría General, obligatorio para acuerdos superiores a 5.000 salarios». El acuerdo tiene peritaje, actas de obra y la decisión del comité. El consorcio está en liquidación voluntaria.',
   'De acuerdo con el artículo 113 de la Ley 2220 de 2022 y la sentencia C-071 de 2024, el procurador judicial debe',
   ('apelar el auto de improbación, porque la Corte declaró inexequible el concepto previo de la Contraloría que el tribunal exigió', 'Correcto. La C-071 retiró ese concepto; quedó la apelación de las partes y del Ministerio Público.'),
   [('pedir a la Contraloría el concepto y volver a radicar el acuerdo, porque ese concepto es obligatorio en acuerdos de esa cuantía', 'Esa exigencia fue declarada inexequible.'),
    ('aceptar la improbación, porque hace tránsito a cosa juzgada y el acuerdo no puede volver a presentarse ante ninguna autoridad', 'La improbación no hace cosa juzgada, y además el auto es apelable.'),
    ('pedir a la Contraloría que apele el auto, porque la entidad de control fiscal es la legitimada para recurrir en estos acuerdos', 'La C-071 retiró también la facultad de apelar de la Contraloría.')],
   'Ley 2220 de 2022, art. 113; Corte Constitucional, C-071 de 2024', lib='C071', d=3, b=4, f='quesigue', r='Improbación por falta de concepto de la Contraloría: apelar.'),
]

QS += [
 MQ('M36q15', 'En el comité de conciliación de la alcaldía de Girardot, la secretaria de hacienda, miembro del comité, se abstiene de votar una fórmula razonable para pagar una condena casi segura: dice que «votar es ordenar un gasto que no tengo en mi presupuesto». El apoderado lo cuenta al procurador en la audiencia. La convocante es una cooperativa de transportadores.',
   'De acuerdo con el Decreto 1069 de 2015 (art. 2.2.4.3.1.2.2) y la Ley 2220 de 2022, el procurador judicial puede precisar en la audiencia que',
   ('la decisión de conciliar no es ordenación del gasto y por sí sola no da lugar a investigaciones disciplinarias ni fiscales', 'Correcto. Así lo dice el decreto; el art. 117 de la Ley 2220 agrega que tampoco da lugar a repetición contra el comité.'),
   [('la secretaria tiene razón, porque cada voto favorable del comité equivale a una orden de pago sobre el presupuesto de la entidad', 'Falso: la decisión del comité no es ordenación del gasto.'),
    ('la secretaria debe retirarse del comité, porque los ordenadores del gasto no pueden integrar los comités de conciliación', 'Ninguna norma prohíbe que el ordenador del gasto integre el comité; la causal es inventada.'),
    ('la fórmula solo puede votarla el alcalde, porque como representante legal es el único ordenador del gasto de la entidad territorial', 'Quien decide la procedencia de conciliar es el comité.')],
   'Decreto 1069 de 2015, art. 2.2.4.3.1.2.2; Ley 2220 de 2022, art. 117', lib='D1069C', d=2, b=3, f='comprension', r='Decidir conciliar no es ordenar el gasto.'),

 MQ('M36q16', 'Ante la procuradora judicial I para asuntos del trabajo de Barrancabermeja, un soldador y una empresa privada concilian su despido. La empresa certificó que le adeuda tres meses de salario. Además, el trabajador reclama la indemnización por despido sin justa causa, y la empresa sostiene que hubo justa causa por abandono del puesto. La empresa ofrece pagar la mitad de los salarios y la totalidad de la indemnización.',
   'Según los artículos 7 y 13 de la Ley 2220 de 2022 y el artículo 53 de la Constitución, la agente del Ministerio Público debe',
   ('advertir que los salarios certificados deben pagarse completos, y que la indemnización, por ser discutible, sí puede conciliarse', 'Correcto. Los salarios reconocidos son ciertos e indiscutibles; la justa causa en disputa hace incierta la indemnización.'),
   [('avalar la fórmula, porque el valor total que recibe el trabajador supera lo que obtendría si solo le pagaran los salarios adeudados', 'Compensar no sanea la renuncia a un derecho cierto.'),
    ('declararse incompetente, porque la conciliación laboral entre particulares la adelantan exclusivamente los inspectores de trabajo', 'El art. 13 incluye a los agentes del Ministerio Público en lo laboral.'),
    ('declarar no conciliable todo el conflicto, porque las prestaciones laborales nunca pueden ser objeto de un acuerdo entre las partes', 'Lo incierto y discutible sí se concilia (CP, art. 53).')],
   'Ley 2220 de 2022, arts. 7 y 13; CP, art. 53', lib='L2220', d=3, b=5, f='mejor', r='Salario cierto se paga; indemnización discutida se concilia.'),

 MQ('M36q17', 'Siguiendo con el soldador de Barrancabermeja: el acuerdo final paga los salarios completos y el 60 % de la indemnización discutida, y se firma el acta. El sustanciador proyecta un oficio que remite el acta al juez laboral del circuito «para su aprobación dentro de los dos meses siguientes», como se hace en las conciliaciones administrativas. La empresa quiere pagar en dos cuotas.',
   'Según los artículos 64 y 113 de la Ley 2220 de 2022, la agente del Ministerio Público debe indicar al sustanciador que',
   ('no se remite, porque en lo laboral el acta con acuerdo presta mérito ejecutivo y hace cosa juzgada sin aprobación judicial', 'Correcto. La aprobación judicial del art. 113 es propia de lo contencioso administrativo.'),
   [('se remite al juez laboral, porque toda conciliación ante un agente del Ministerio Público requiere aprobación judicial previa', 'Generaliza la regla especial de lo contencioso.'),
    ('se remite al juez administrativo, porque el agente del Ministerio Público actúa siempre como conciliador de lo contencioso administrativo', 'El agente en lo laboral actúa como operador laboral (art. 13).'),
    ('no se remite, porque el acta laboral solo es exigible cuando el inspector de trabajo la refrenda con su firma posterior', 'Ninguna norma exige esa refrendación.')],
   'Ley 2220 de 2022, arts. 13, 64 y 113', lib='L2220', d=3, b=4, f='contrastado', r='Laboral, civil o familia: el acta basta; contencioso: va al juez.'),

 MQ('M36q18', 'Ante el procurador judicial de familia de Tuluá, una madre y un padre concilian los alimentos de su hijo de 8 años. El padre adeuda once cuotas. Proponen: la madre condona las cuotas atrasadas a cambio de que el padre le entregue una motocicleta, y además ella «renuncia a pedir alimentos para el niño en el futuro» si él asume la matrícula escolar de este año.',
   'De acuerdo con los artículos 424 y 426 del Código Civil y el artículo 44 de la Constitución, el procurador judicial debe',
   ('aceptar el arreglo sobre las cuotas atrasadas y no avalar la renuncia a los alimentos futuros del niño, que es irrenunciable', 'Correcto. Las pensiones atrasadas pueden renunciarse o compensarse (art. 426); el derecho de pedir alimentos no (art. 424).'),
   [('no avalar ninguna de las dos cláusulas, porque ni las cuotas vencidas ni las futuras de un niño pueden ser objeto de renuncia', 'Desconoce la excepción del art. 426.'),
    ('avalar las dos cláusulas, porque la madre representa al niño y puede disponer de sus alimentos con el acuerdo del padre', 'El derecho de pedir alimentos no se renuncia.'),
    ('declararse incompetente, porque los alimentos de los niños solo pueden conciliarse ante el defensor o el comisario de familia', 'El art. 12 incluye a los agentes del Ministerio Público en familia.')],
   'Código Civil, arts. 424 y 426; CP, art. 44; Ley 2220 de 2022, art. 12', lib='CCIV', d=3, b=5, f='mejor', r='Cuotas atrasadas: se renuncian; alimentos futuros: no.'),

 MQ('M36q19', 'En una conciliación de custodia y visitas ante el agente del Ministerio Público en familia de Montelíbano, los padres de una niña de 10 años acuerdan la custodia de la madre y visitas quincenales del padre. Agregan una cláusula: la niña dejará el colegio durante el segundo semestre para acompañar al padre en un trabajo itinerante, «como parte de su formación». La niña tiene buen rendimiento académico.',
   'Según el artículo 44 de la Constitución y el artículo 64 de la Ley 2220 de 2022, la actuación más ajustada del agente es',
   ('conciliar custodia y visitas y dejar fuera la cláusula escolar, indicando en el acta lo acordado y lo no acordado', 'Correcto. La educación de la niña prevalece (CP, art. 44); el acuerdo puede ser parcial (art. 64, num. 7).'),
   [('avalar todo el acuerdo, porque los padres tienen la patria potestad y deciden libremente sobre la formación de su hija', 'Los derechos de la niña prevalecen sobre la decisión de los padres.'),
    ('declarar fallida toda la conciliación, porque una cláusula contraria a la ley contamina el resto del acuerdo de los padres', 'Excesivo: el resto del acuerdo es válido.'),
    ('avalar todo el acuerdo y remitirlo al juez de familia para que excluya la cláusula al estudiar su aprobación judicial', 'El acta de familia no requiere aprobación judicial; el filtro es del agente.')],
   'CP, art. 44; Ley 2220 de 2022, arts. 12 y 64', lib='CP', d=3, b=5, f='mejor', r='Cláusula contra la educación del niño: fuera del acta.'),

 MQ('M36q20', 'En Chiquinquirá, dos comerciantes discuten el pago de un contrato de suministro de quesos. En el municipio hay notaría, centro de conciliación de la cámara de comercio, personería y un procurador judicial con funciones en lo civil. Uno de los comerciantes acude al personero, que le dice que «es el único competente porque es el Ministerio Público municipal». El otro prefiere al procurador.',
   'Según el artículo 11 de la Ley 2220 de 2022, sobre la competencia para esta conciliación civil el procurador judicial puede explicar que',
   ('él es competente como agente del Ministerio Público en lo civil, y que el personero solo actúa si no hay ninguno de los demás operadores', 'Correcto. El personero es operador subsidiario en el art. 11.'),
   [('el personero es el único competente, porque la conciliación civil entre particulares corresponde al Ministerio Público municipal', 'Los operadores principales son otros; el personero es subsidiario.'),
    ('solo el centro de conciliación es competente, porque los comerciantes deben conciliar ante la cámara de comercio de su domicilio', 'El art. 11 enumera varios operadores.'),
    ('ninguno es competente, porque los conflictos entre comerciantes se resuelven solo ante árbitros o ante el juez civil del circuito', 'Falso: el art. 11 permite conciliar estos conflictos ante varios operadores.')],
   'Ley 2220 de 2022, art. 11', lib='L2220', d=2, b=3, f='quien', r='En lo civil, el personero concilia solo a falta de los demás.'),

 MQ('M36q21', 'Por la caída de un árbol sobre un taxi en un parque de Armenia, el municipio y el taxista acuerdan pagar la reparación, probada con factura y peritaje, y además 30 salarios mínimos por «perjuicios morales por el daño al vehículo», sin ninguna prueba de afectación distinta a la económica. El comité aprobó ambos rubros. El taxista lleva veinte años en el oficio.',
   'Con base en los artículos 95, 98 y 113 de la Ley 2220 de 2022, la actuación más ajustada del procurador judicial es',
   ('advertir que el rubro moral no tiene respaldo probatorio y proponer excluirlo, para que el acuerdo cubra la reparación probada', 'Correcto. El agente vela por el respaldo probatorio y propone fórmulas (num. 9).'),
   [('avalar el acuerdo completo, porque el juez puede aprobar solo la parte probada aunque las partes no lo hayan aceptado expresamente', 'Sin aceptación expresa de las partes no hay aprobación parcial (art. 113).'),
    ('excluir por sí mismo el rubro moral y firmar el acta, porque el agente dirige la audiencia y fija el contenido final del acuerdo', 'El agente no impone el contenido del acuerdo.'),
    ('declarar fallida la audiencia, porque un acuerdo con un rubro sin prueba impide conciliar también la parte que sí está probada', 'Puede excluirse el rubro y conciliar lo probado.')],
   'Ley 2220 de 2022, arts. 95, 98 (num. 9) y 113', lib='L2220', d=3, b=5, f='mejor', r='Rubro sin prueba: proponer su exclusión, no imponerla.'),

 MQ('M36q22', 'Una solicitud de conciliación contra el departamento de La Guajira llega por reparto a una procuraduría judicial administrativa con sede en Barranquilla, por decisión del Procurador General para equilibrar las cargas. El apoderado del departamento alega en la audiencia virtual que «solo es competente un procurador con sede en Riohacha». El convocante vive en Maicao.',
   'Según el artículo 95 de la Ley 2220 de 2022 y el artículo 3 de la Resolución PGN 035 de 2023, el procurador judicial debe responder que',
   ('es competente, porque las reglas de reparto las fija el Procurador General y no dependen necesariamente del factor territorial', 'Correcto. Art. 95, inc. 1: reparto equitativo, no necesariamente territorial.'),
   [('no es competente, porque la conciliación debe adelantarse siempre ante el agente con sede en el domicilio de la entidad convocada', 'La ley excluye que el factor territorial sea necesario.'),
    ('es competente solo si el convocante lo acepta, porque la competencia territorial del agente es renunciable por la parte interesada', 'La competencia deriva del reparto, no del consentimiento.'),
    ('no es competente, porque solo un procurador delegado puede conocer de conciliaciones en las que es parte un departamento', 'Los delegados actúan por asignación especial (par. 2), no por regla general.')],
   'Ley 2220 de 2022, art. 95; Res. PGN 035 de 2023, art. 3', lib='L2220', d=2, b=3, f='quien', r='Reparto del Procurador General: no necesariamente territorial.'),

 MQ('M36q23', 'En el Juzgado Administrativo de Leticia cursa la nulidad y restablecimiento de un docente sancionado con la retención de su salario sin procedimiento previo. Ya se dictó sentencia de primera instancia y está pendiente la apelación en el tribunal. El procurador judicial advierte que la entidad nunca discutió la falta de procedimiento. El docente es líder de su comunidad.',
   'Según el parágrafo del artículo 95 del CPACA, para terminar el proceso conforme a derecho el procurador judicial puede',
   ('pedir a la entidad una oferta de revocatoria aprobada por su comité, que cabe hasta antes de la sentencia de segunda instancia', 'Correcto. El parágrafo permite la oferta a petición del Ministerio Público; el juez la pone en conocimiento del demandante.'),
   [('pedir a la entidad una conciliación extrajudicial ante otro agente, porque iniciado el proceso solo cabe conciliar por fuera de él', 'La herramienta prevista en el proceso es la oferta de revocatoria.'),
    ('pedir la oferta de revocatoria, sabiendo que dictada la sentencia de primera instancia esa oferta ya no es procedente en el proceso', 'Cabe hasta antes de la sentencia de segunda instancia.'),
    ('pedir al juez que revoque él mismo el acto, porque el Ministerio Público puede solicitar la revocatoria directa al juez del proceso', 'La revocatoria la hace la administración, no el juez.')],
   'CPACA, art. 95, par.', lib='L1437', d=3, b=4, f='mejor', r='Oferta de revocatoria: hasta antes de la sentencia de segunda instancia.'),

 MQ('M36q24', 'Vuelve el caso del transportador de Neiva: el comité del departamento del Huila autorizó pagar «hasta el 70 % de los perjuicios materiales probados». En la audiencia, el apoderado ofrece el 60 %, sustentado en el peritaje, y el convocante acepta. El expediente prueba el daño, la falla de mantenimiento del puente y la cuantía. El convocante tenía el seguro del camión vencido.',
   'Según el Decreto 1069 de 2015 (art. 2.2.4.3.1.2.5) y los artículos 95 y 113 de la Ley 2220 de 2022, el procurador judicial debe',
   ('avalar el acuerdo y remitir el acta al juez, porque está dentro de los parámetros del comité y tiene respaldo probatorio', 'Correcto. Contrasta con el caso del 85 %: aquí el apoderado actuó dentro del margen autorizado.'),
   [('suspender la audiencia para que el comité ratifique el 60 %, porque el apoderado se apartó de la cifra exacta que fijó el comité', 'El comité fijó un tope, no una cifra única.'),
    ('no avalar el acuerdo, porque el convocante no tenía el seguro vigente y eso impide que la entidad le pague cualquier perjuicio', 'El seguro vencido no excluye la responsabilidad del departamento.'),
    ('avalar el acuerdo sin remitirlo al juez, porque cuando la cifra es inferior al tope del comité no se requiere aprobación judicial', 'En lo contencioso siempre se remite al juez (art. 113).')],
   'Decreto 1069 de 2015, art. 2.2.4.3.1.2.5, num. 5; Ley 2220 de 2022, arts. 95 y 113', lib='D1069C', d=3, b=4, f='contrastado', r='Dentro del tope del comité y con prueba: se avala y va al juez.'),

 MQ('M36q25', 'Un juez administrativo de Quibdó aprobó un acuerdo de reparación directa contra el departamento del Chocó. Al revisar el expediente, el procurador judicial advierte que el poder del apoderado del departamento lo facultaba para «recibir, notificarse y asistir a la audiencia», pero no para conciliar, y que no hay acta del comité. El convocante ya presentó la cuenta de cobro.',
   'Según los artículos 100 y 113 de la Ley 2220 de 2022 (el último según la C-071 de 2024), el procurador judicial',
   ('puede apelar el auto aprobatorio, porque la voluntad de la entidad no la expresó un apoderado con facultad expresa para conciliar', 'Correcto. Sin facultad expresa ni decisión del comité no hay acuerdo válido; el agente puede apelar.'),
   [('debe abstenerse, porque la cuenta de cobro ya presentada demuestra que el acuerdo se está cumpliendo y produce sus efectos', 'La ejecución no sanea la falta de representación.'),
    ('puede pedir al juez que corrija el poder de oficio, porque la falta de facultad para conciliar es un defecto meramente formal', 'La facultad expresa es requisito sustancial de la voluntad de la entidad.'),
    ('debe presentar una tutela contra el auto, porque el auto que aprueba un acuerdo no tiene recursos para el Ministerio Público', 'El auto es apelable por el Ministerio Público.')],
   'Ley 2220 de 2022, arts. 100 y 113; Corte Constitucional, C-071 de 2024', lib='L2220', d=3, b=5, f='quesigue', r='Apoderado sin facultad para conciliar: el agente apela la aprobación.'),

 MQ('M36q26', 'En Tumaco, la ESE municipal y un proveedor de oxígeno concilian una deuda de facturas recibidas a satisfacción. El acta que proyecta el apoderado dice: «La ESE pagará lo adeudado cuando su situación financiera lo permita». El proveedor acepta porque «lo importante es el reconocimiento». La deuda está probada con facturas y actas de recibo; el proveedor es también acreedor de otra ESE.',
   'De acuerdo con los artículos 64 y 95 de la Ley 2220 de 2022, antes de firmar el acta el procurador judicial debe',
   ('exigir que el acuerdo fije cuantía y modo, tiempo y lugar de pago, porque sin ellos el acta no contiene una obligación exigible', 'Correcto. Art. 64, num. 6: cuantía, modo, tiempo y lugar de cumplimiento.'),
   [('firmar el acta, porque el reconocimiento expreso de la deuda basta para que preste mérito ejecutivo aunque no se fije la fecha de pago', 'Sin plazo ni cuantía no hay obligación clara para ejecutar.'),
    ('firmar el acta, porque fijar un plazo de pago a una ESE en crisis financiera compromete el patrimonio público que debe proteger', 'Proteger el patrimonio no es dejar la obligación indeterminada.'),
    ('declarar no conciliable la deuda, porque las facturas recibidas a satisfacción solo pueden cobrarse mediante proceso ejecutivo', 'Razón no prevista: no es el caso del ejecutivo contractual del art. 90.')],
   'Ley 2220 de 2022, arts. 64 (num. 6) y 95', lib='L2220', d=3, b=4, f='mejor', r='Acta con acuerdo: cuantía, modo, tiempo y lugar.'),

 MQ('M36q27', 'El apoderado del municipio de Ocaña llega a la audiencia con la certificación del comité que dice: «Se autoriza al apoderado para conciliar en los términos que considere convenientes». La pretensión es de 900 millones por la ocupación de un predio. El apoderado propone pagar 800 millones; el convocante acepta. No hay avalúo en el expediente, solo uno aportado por el convocante.',
   'De acuerdo con el Decreto 1069 de 2015 (art. 2.2.4.3.1.2.5) y los artículos 95 y 98 de la Ley 2220 de 2022, el procurador judicial debe',
   ('suspender y pedir una decisión del comité con parámetros y prueba del valor, porque no hay posición institucional ni avalúo', 'Correcto. El comité debe fijar los parámetros; el agente puede pedir pruebas o apoyo técnico (nums. 6 y 7).'),
   [('avalar el acuerdo, porque la autorización amplia del comité permite al apoderado conciliar cualquier valor inferior a la pretensión', 'Un mandato sin parámetros no es la posición institucional que exige el decreto.'),
    ('avalar el acuerdo, porque el avalúo aportado por el convocante es prueba suficiente de la cuantía si el municipio no lo objeta', 'El agente verifica el respaldo probatorio de la cuantía.'),
    ('fijar él mismo el valor del predio con base en el avalúo del convocante, porque el agente dirige la audiencia y conoce el expediente', 'El agente no fija el valor.')],
   'Decreto 1069 de 2015, art. 2.2.4.3.1.2.5, num. 5; Ley 2220 de 2022, arts. 95 y 98', lib='D1069C', d=3, b=5, f='mejor', r='Autorización «en blanco»: no hay parámetros del comité.'),

 MQ('M36q28', 'Ahora la enfermera del hospital de Mitú reclama otra cosa: una bonificación cuya procedencia para su cargo está en disputa, porque hay sentencias de tribunales en uno y otro sentido y no hay unificación del Consejo de Estado. El comité ofrece pagar el 70 % de lo reclamado, sin tocar aportes ni otros derechos. Ella acepta. Su apoderado es su cuñado.',
   'Según los artículos 89 y 95 de la Ley 2220 de 2022 y el artículo 53 de la Constitución, el procurador judicial debe tener en cuenta que el acuerdo',
   ('puede avalarse, porque el derecho es incierto y discutible, y conciliarlo por debajo de lo pedido no afecta un mínimo', 'Correcto. A diferencia de los aportes, aquí el derecho es discutible y se concilia.'),
   [('no puede avalarse, porque en lo laboral administrativo todo pago inferior al 100 % de lo reclamado vulnera derechos irrenunciables', 'Solo lo cierto o mínimo es intocable.'),
    ('no puede avalarse, porque sin sentencia de unificación ningún derecho laboral es conciliable ante el agente del Ministerio Público', 'La ley no exige unificación para conciliar lo discutible.'),
    ('puede avalarse solo si la enfermera renuncia a demandar la parte restante, porque así lo exige la conciliación de derechos discutibles', 'El acuerdo hace cosa juzgada sobre lo conciliado; esa condición no es requisito.')],
   'Ley 2220 de 2022, arts. 89 (inc. 5) y 95 (par. 1); CP, art. 53', lib='L2220', d=3, b=4, f='contrastado', r='Derecho incierto y discutible: se concilia.'),
]

CARDS = [
 C('¿Qué vela el agente del Ministerio Público en la conciliación administrativa?', 'Que el acuerdo no lesione el patrimonio público, el orden jurídico ni los derechos fundamentales, y que hechos y derecho tengan respaldo probatorio.', 'Ley 2220, art. 95'),
 C('¿Qué derechos no pueden menoscabarse en el acuerdo?', 'Los derechos ciertos e indiscutibles y los derechos mínimos irrenunciables e imprescriptibles.', 'Ley 2220, art. 95, par. 1'),
 C('¿Quién fija los parámetros dentro de los cuales actúa el apoderado de la entidad?', 'El comité de conciliación, al señalar la posición institucional.', 'Decreto 1069, art. 2.2.4.3.1.2.5, num. 5'),
 C('¿Con qué quórum decide el comité de conciliación?', 'Con tres miembros, por mayoría simple.', 'Ley 2220, art. 119'),
 C('¿Cuándo puede el agente pedir al comité que reconsidere?', 'Ante alta probabilidad de condena, sentencias de unificación o jurisprudencia reiterada, o una fórmula que comprometa la legalidad.', 'Ley 2220, art. 98, num. 8'),
 C('¿Cuándo se concilian los efectos económicos de un acto particular?', 'Cuando concurre una causal del art. 93 del CPACA; aprobado el acuerdo, el acto se entiende revocado o modificado y sustituido.', 'Ley 2220, art. 89, inc. 6'),
 C('¿Puede el acuerdo revocar el nombramiento de un tercero ausente?', 'No sin su consentimiento previo, expreso y escrito.', 'CPACA, art. 97'),
 C('¿Qué debe indicar el acta si el acuerdo es parcial?', 'Los puntos acordados y los no acordados.', 'Ley 2220, art. 64, num. 7'),
 C('¿Qué debe fijar el acuerdo sobre las obligaciones?', 'La cuantía y el modo, tiempo y lugar de cumplimiento.', 'Ley 2220, art. 64, num. 6'),
 C('¿Necesita aprobación judicial un acta de conciliación laboral, civil o de familia?', 'No: presta mérito ejecutivo y hace cosa juzgada. La aprobación judicial es propia de lo contencioso administrativo.', 'Ley 2220, arts. 64 y 113'),
 C('¿Qué cuotas alimentarias pueden renunciarse?', 'Las pensiones alimenticias atrasadas; el derecho de pedir alimentos no se renuncia.', 'Código Civil, arts. 424 y 426'),
 C('¿Es válida la improbación por falta de concepto de la Contraloría?', 'No: la C-071 de 2024 declaró inexequible ese concepto previo; el Ministerio Público puede apelar.', 'Ley 2220, art. 113; C-071 de 2024'),
 C('¿Hasta cuándo cabe la oferta de revocatoria dentro del proceso?', 'Hasta antes de la sentencia de segunda instancia, con aprobación del comité; puede pedirla el Ministerio Público.', 'CPACA, art. 95, par.'),
]

PACK = MOD('M36', '36', 'Conciliación desde la silla del procurador: control de legalidad, patrimonio público y respaldo probatorio',
  'Competencia, facultad y parámetros del comité, caducidad, respaldo probatorio y acuerdo no lesivo, derechos ciertos y mínimos, revocatoria por acuerdo, acta parcial, envío al juez y apelación (C-071), y conciliación civil, de familia y laboral ante el agente',
  '#E6F4E0', 'oficial', [7, 2, 12],
  'Conocimiento esencial específico: conciliación extrajudicial ante los agentes del Ministerio Público · Funciones 7, 2 y 12', 4,
  LECC, MAPA, QS, CARDS)

EX = {
'M36q01': '''**La regla.** El comité de conciliación señala la posición institucional que fija los parámetros dentro de los cuales actúa el apoderado (Decreto 1069 de 2015, art. 2.2.4.3.1.2.5, num. 5). El agente vela porque el acuerdo no lesione el patrimonio público (Ley 2220, art. 95) y puede suspender la audiencia (art. 98, num. 10).
**Interpretación.** El poder con facultad para conciliar habilita al abogado para expresar la voluntad de la entidad, pero esa voluntad la forma el comité. Lo que excede su decisión no es voluntad de la entidad, por más que el apoderado prometa un respaldo posterior.
**En este caso.** El comité autorizó hasta el 70 % y el apoderado ofreció el 85 %. Hay ánimo conciliatorio de ambas partes: lo proporcionado es suspender para que el comité decida sobre la nueva cifra.
**Las trampas.** Confundir la facultad del poder con la decisión del comité; cerrar el trámite cuando cabe suspender; imponer una fórmula intermedia, lo cual excede el papel del agente.''',
'M36q02': '''**La regla.** La nulidad y restablecimiento caduca a los cuatro meses contados desde el día siguiente a la notificación (CPACA, art. 164, num. 2). Los términos de meses vencen el mismo día del mes respectivo y, si cae en día inhábil, se extienden al primer día hábil siguiente (CGP, art. 118). La solicitud oportuna suspende la caducidad (Ley 2220, art. 96).
**Interpretación.** El término es de meses calendario, no de días hábiles, y nunca se anticipa por caer en inhábil.
**Paso a paso.** Notificación: martes 2 mar. 2027. El término corre desde el miércoles 3 de marzo. Cuatro meses: sábado 3 jul. 2027, inhábil. Lunes 5 jul.: festivo. Primer día hábil: martes 6 de julio de 2027.
**En este caso.** La solicitud se radicó el 6 de julio: fue oportuna y suspendió la caducidad.
**Las trampas.** Adelantar el vencimiento al viernes 2; contar ciento veinte días hábiles; negar la extensión al día hábil siguiente.''',
'M36q03': '''**La regla.** No son conciliables los asuntos en los que haya caducado el medio de control (Ley 2220, art. 90, num. 3). El agente puede admitir, inadmitir o rechazar la solicitud (art. 98, num. 1), y para los asuntos no conciliables se expide la constancia correspondiente (art. 104).
**Interpretación.** La suspensión de la caducidad opera solo si el término no había vencido al radicar. La voluntad de pago de la entidad no sanea la caducidad: pagar sobre una acción caducada lesiona el patrimonio público.
**En este caso.** Con el cálculo del caso anterior, el término venció el martes 6 de julio de 2027; la solicitud del miércoles 7 llegó un día tarde. El agente no tramita la conciliación y expide la constancia de asunto no conciliable.
**Las trampas.** Creer que la disposición del comité vuelve conciliable el asunto; atribuir efecto suspensivo a una solicitud extemporánea; pensar que solo el juez examina la caducidad. Los hijos y la deuda de la docente son relleno.''',
'M36q04': '''**La regla.** En lo laboral y de seguridad social se concilia si no se afectan derechos ciertos e indiscutibles (Ley 2220, art. 89, inc. 5), y el agente cuida que no se menoscaben los derechos mínimos irrenunciables e imprescriptibles (art. 95, par. 1). La Constitución consagra la irrenunciabilidad de los beneficios mínimos (art. 53).
**Interpretación.** El agente no avala una cláusula ilegal ni la deja al juez: propone la fórmula ajustada (art. 98, num. 9). La necesidad económica de la trabajadora no vuelve renunciable lo irrenunciable.
**En este caso.** El pago de la prima reliquidada puede conciliarse; la renuncia a los aportes a pensión sobre ese valor no. El agente lo advierte y propone pagar la diferencia sin esa condición.
**Las trampas.** Validar la renuncia por su carácter voluntario; declarar que nada laboral es conciliable; trasladar al juez el control. La llegada tarde del apoderado es relleno.''',
'M36q05': '''**La regla.** Las entidades concilian total o parcialmente (Ley 2220, art. 89). Si el acuerdo es parcial, el acta indica los puntos acordados y los no acordados (art. 64, num. 7). Con acuerdo total o parcial, el procurador remite el acta y el expediente al juez en tres días hábiles (Res. PGN 035, art. 9; Ley 2220, art. 113).
**Interpretación.** Lo no acordado queda para el proceso: el convocante puede demandarlo. Dejarlo fuera del acta impediría saber qué quedó resuelto y qué no.
**En este caso.** El daño emergente está probado y autorizado; el lucro cesante carece de prueba y de autorización. Se extiende el acta parcial, se remite al juez, y el lucro cesante queda para el proceso.
**Las trampas.** Creer que solo cabe un acuerdo total; omitir lo no acordado; esperar una autorización que el comité no dio.''',
'M36q06': '''**La regla.** Cuando hay un acto particular, se concilia sobre sus efectos económicos si se configura una causal del art. 93 del CPACA (Ley 2220, art. 89, inc. 6). El art. 93 exige oposición manifiesta a la Constitución o la ley, disconformidad con el interés público o social, o agravio injustificado a una persona.
**Interpretación.** Las causales miran al acto, no a la conveniencia de la entidad. Si el propio comité reconoce que el acto es legal, no hay condena probable que evitar, y pagar sería lesivo.
**En este caso.** La resolución está bien motivada y ajustada a la jurisprudencia; la única razón para pagar es el costo del litigio. El agente no avala el acuerdo.
**Las trampas.** Tomar el ahorro como causal; creer que pagar la mitad protege el patrimonio cuando no hay riesgo; acertar con una razón falsa, la de que los actos en firme nunca se concilian.''',
'M36q07': '''**La regla.** Ley 2220, art. 89, inc. 6: con causal del art. 93 del CPACA se concilian los efectos económicos del acto particular, y aprobado el acuerdo el acto se entiende revocado o modificado y sustituido por él. La SU-917 de 2010: el retiro de un provisional debe motivarse.
**Interpretación.** Es el contraste con el caso anterior: aquí sí hay causal, la oposición manifiesta a la ley que resulta de un retiro sin motivación. El efecto de sustitución lo da la ley con la aprobación judicial, sin necesidad de un acto posterior.
**En este caso.** El comité reconoce la falta de motivación y concilia salarios y reintegro. El agente puede avalarlo y remitirlo al juez; aprobado, el acto queda sustituido.
**Las trampas.** Creer que el reintegro solo lo ordena la sentencia; exigir una resolución revocatoria adicional; revivir la tesis del retiro discrecional sin motivación. El dato de la hermana es relleno.''',
'M36q08': '''**La regla.** El acto que creó o modificó una situación particular y concreta no se revoca sin el consentimiento previo, expreso y escrito de su titular; si no lo da, la entidad debe demandarlo (CPACA, art. 97). La Ley 2220, art. 89, inc. 6, permite conciliar efectos económicos del acto con causal del art. 93.
**Interpretación.** La conciliación vincula a quienes la celebran. No puede disponer del derecho de un tercero que no consiente: su nombramiento solo cae por su consentimiento o por decisión judicial.
**En este caso.** El funcionario nombrado no fue citado y nada indica que consienta. El acuerdo no puede revocar su nombramiento; podría conciliarse lo económico del convocante, si concurre causal.
**Las trampas.** Creer que la entidad revoca libremente sus nombramientos; pensar que citarlo basta aunque se oponga; declarar inconciliable todo, incluso lo económico.''',
'M36q09': '''**La regla.** El agente vela porque el acuerdo no lesione el patrimonio público y tenga respaldo probatorio (Ley 2220, art. 95). Puede pedir al comité que reconsidere su decisión de conciliar o no conciliar cuando la fórmula comprometa la legalidad (art. 98, num. 8); si el comité insiste, expone sus razones. La decisión de conciliar no da lugar por sí sola a investigaciones (art. 117).
**Interpretación.** La reconsideración no es solo para el comité que se niega a pagar: también procede frente a una fórmula excesiva que desconoce la prueba.
**En este caso.** Hay informe de tránsito y dictamen que muestran embriaguez y exceso de velocidad: prueba de culpa de la víctima. Pagar el 100 % para evitar el pleito compromete la legalidad. El agente pide reconsideración.
**Las trampas.** Ver al agente como un notario; confundir la culpa de la víctima con inconciliabilidad; compulsar copias por decidir conciliar.''',
'M36q10': '''**La regla.** El comité sesiona con quórum de tres miembros y decide por mayoría simple (Ley 2220, art. 119). El agente puede suspender la audiencia (art. 98, num. 10).
**Interpretación.** La voluntad de la entidad la forma el comité en sesión, con quórum. Una adhesión posterior por correo no sustituye la deliberación ni el voto en la sesión, y el voto del gerente no reemplaza al comité.
**En este caso.** La certificación muestra dos asistentes. La decisión no es válida; hay ánimo conciliatorio de ambas partes, así que lo ajustado es suspender para que el comité sesione con quórum.
**Las trampas.** Completar el quórum con correos posteriores; dar al representante legal el poder del comité; declarar fallida la audiencia cuando la falla es subsanable. El retraso de la audiencia es relleno.''',
'M36q11': '''**La regla.** El agente vela porque los hechos y el derecho tengan respaldo probatorio (Ley 2220, art. 95) y puede pedir nuevas pruebas o que se complementen las presentadas (art. 98, num. 6).
**Interpretación.** El respaldo probatorio incluye la legitimación de quien cobra: no basta que haya un daño, debe probarse la relación de cada beneficiario con la víctima. La afirmación del apoderado no es prueba.
**En este caso.** Madre y hermanos tienen registros civiles; la compañera permanente, solo una afirmación. El agente pide prueba de la convivencia antes de avalar el pago a ella.
**Las trampas.** Presumir la unión; excluir a los hermanos, que acreditaron su parentesco; creer que solo el juez decreta pruebas. El intérprete es un dato de garantía, no decisivo.''',
'M36q12': '''**La regla.** La repetición procede contra el agente cuya conducta dolosa o gravemente culposa dio lugar a una condena, una conciliación u otra forma de terminación de un conflicto pagada por el Estado (Ley 678, art. 2). La decisión de conciliar no da lugar a repetición contra los miembros del comité (Ley 2220, art. 117). Ante alta probabilidad de condena, el agente puede pedir reconsideración (art. 98, num. 8).
**Interpretación.** Negarse a conciliar para «castigar» al médico no protege el patrimonio público: lo expone a una condena mayor y no cambia la vía para recuperar lo pagado.
**En este caso.** La condena es probable y la familia ofrece una rebaja. El agente explica que conciliar no cierra la repetición contra el médico.
**Las trampas.** Creer que la víctima debe demandar al médico; pensar que solo la sentencia habilita la repetición; temer una repetición contra el comité.''',
'M36q13': '''**La regla.** No son conciliables los asuntos en que haya caducado el medio de control (Ley 2220, art. 90, num. 3). El auto que aprueba o imprueba el acuerdo es apelable por las partes y por el Ministerio Público (art. 113, según la C-071 de 2024).
**Interpretación.** El aval del agente que presidió la audiencia no ata a quien lo sucede: el Ministerio Público actúa en defensa de la legalidad y del patrimonio público, y la apelación es el control previsto.
**En este caso.** La inundación es de 2022 y la solicitud de 2026: la reparación directa (dos años) parece caducada, y nada en el expediente explica lo contrario. El procurador puede apelar el auto aprobatorio.
**Las trampas.** Negar la legitimación del Ministerio Público; creer que el aval inicial obliga al sucesor; inventar una revocatoria ante el mismo juez.''',
'M36q14': '''**La regla.** El art. 113 de la Ley 2220 preveía un concepto previo de la Contraloría para acuerdos de más de 5.000 salarios mínimos y le permitía apelar. La C-071 de 2024 declaró inexequibles esas partes; quedaron la remisión al juez, los términos, la apelación de las partes y del Ministerio Público, y la improbación sin cosa juzgada.
**Interpretación.** Un juez que imprueba por falta de un requisito declarado inexequible incurre en un error de derecho que el Ministerio Público puede corregir con la apelación.
**En este caso.** El acuerdo tiene peritaje, actas y decisión del comité; la única razón de la improbación es el concepto de la Contraloría. El agente apela.
**Las trampas.** Pedir el concepto a la Contraloría; creer que la improbación hace cosa juzgada; pedir a la Contraloría que apele, facultad que también cayó.''',
'M36q15': '''**La regla.** El Decreto 1069 de 2015, art. 2.2.4.3.1.2.2, dice que la decisión de conciliar tomada en sus términos no da lugar a investigaciones disciplinarias ni fiscales y no constituye ordenación del gasto. La Ley 2220, art. 117, agrega que tampoco da lugar a repetición contra los miembros del comité.
**Interpretación.** La decisión del comité es un juicio sobre la procedencia de conciliar; el pago se ejecuta después por los trámites presupuestales. Ese temor no es razón para negar una fórmula razonable ante una condena casi segura.
**En este caso.** El procurador puede aclarar en la audiencia el alcance de la decisión del comité, y si el comité no concilia ante la alta probabilidad de condena, pedir reconsideración (art. 98, num. 8).
**Las trampas.** Igualar el voto a una orden de pago; inventar una incompatibilidad del ordenador del gasto; reservar la decisión al alcalde.''',
'M36q16': '''**La regla.** Los agentes del Ministerio Público en lo laboral son operadores de conciliación (Ley 2220, art. 13). En lo laboral se concilia si no se afectan derechos ciertos e indiscutibles (art. 7). La Constitución establece la irrenunciabilidad de los beneficios mínimos y permite conciliar derechos inciertos y discutibles (art. 53).
**Interpretación.** El agente separa lo cierto de lo discutible. Un salario certificado por el propio empleador es cierto; la indemnización depende de si hubo justa causa, que está en disputa.
**En este caso.** La fórmula rebaja a la mitad los salarios ciertos a cambio de pagar completa la indemnización discutida. El agente advierte que los salarios se pagan completos y que lo discutible sí puede negociarse.
**Las trampas.** Creer que la suma total compensa la renuncia; negar la competencia del agente; declarar todo inconciliable.''',
'M36q17': '''**La regla.** El acta con acuerdo presta mérito ejecutivo y hace tránsito a cosa juzgada (Ley 2220, art. 64). La aprobación judicial, en dos meses prorrogables, está prevista para la conciliación en lo contencioso administrativo (art. 113).
**Interpretación.** Es el contraste entre regímenes: el agente del Ministerio Público actúa en lo laboral como operador de esa materia (art. 13), no como conciliador administrativo; su acta vale por sí sola.
**En este caso.** El acuerdo respeta los salarios y concilia la indemnización discutida. El acta no se remite al juez laboral: es exigible por sí misma. Las dos cuotas deben quedar con su cuantía, modo, tiempo y lugar (art. 64, num. 6).
**Las trampas.** Generalizar la aprobación judicial; enviar el acta a un juez administrativo; inventar una refrendación del inspector.''',
'M36q18': '''**La regla.** El derecho de pedir alimentos no se transmite, vende, cede ni renuncia (Código Civil, art. 424). Por excepción, las pensiones alimenticias atrasadas pueden renunciarse o compensarse (art. 426). Los derechos de los niños, incluida la alimentación, prevalecen (CP, art. 44). El agente del Ministerio Público en familia es operador de conciliación (Ley 2220, art. 12).
**Interpretación.** Lo vencido es un crédito patrimonial disponible; lo futuro es el derecho mismo a los alimentos, que no está en el comercio.
**En este caso.** La condonación de las once cuotas a cambio de la motocicleta es válida; la renuncia a pedir alimentos en el futuro no lo es. El agente concilia lo primero y no avala lo segundo, dejando constancia de lo no acordado.
**Las trampas.** Ignorar la excepción del art. 426; creer que la madre puede disponer del derecho del niño; negar la competencia del agente.''',
'M36q19': '''**La regla.** La educación es un derecho fundamental de los niños y sus derechos prevalecen (CP, art. 44). El acta puede recoger un acuerdo parcial, con los puntos acordados y los no acordados (Ley 2220, art. 64, num. 7). El agente en familia es operador de conciliación (art. 12).
**Interpretación.** La patria potestad no autoriza a sacrificar el derecho a la educación. La cláusula ilegal no contamina el resto: custodia y visitas pueden conciliarse válidamente.
**En este caso.** Se concilian custodia y visitas; la cláusula que retira a la niña del colegio no se avala y se deja constancia de ello. Como el acta de familia no requiere aprobación judicial, el filtro es del agente.
**Las trampas.** Subordinar el derecho de la niña a la voluntad de los padres; declarar fallido todo; trasladar el control a un juez que no interviene. El buen rendimiento académico es contexto.''',
'M36q20': '''**La regla.** En lo civil concilian los conciliadores de centros, los delegados de la Defensoría, los agentes del Ministerio Público en materia civil y los notarios; los personeros y los jueces civiles o promiscuos municipales actúan solo a falta de todos ellos en el municipio (Ley 2220, art. 11).
**Interpretación.** La competencia del personero es subsidiaria; ser Ministerio Público municipal no le da prelación.
**En este caso.** En Chiquinquirá hay notaría, centro de conciliación y procurador judicial en lo civil. El procurador es competente; el personero no lo es mientras existan los demás.
**Las trampas.** Dar al personero competencia exclusiva; limitar la conciliación a la cámara de comercio; negar toda conciliación entre comerciantes.''',
'M36q21': '''**La regla.** El agente vela porque el acuerdo tenga respaldo probatorio y no lesione el patrimonio público (Ley 2220, art. 95); puede proponer fórmulas (art. 98, num. 9). El juez no aprueba parcialmente salvo aceptación expresa de las partes (art. 113).
**Interpretación.** Si el agente avala todo confiando en el juez, el acuerdo puede ser improbado entero. Pero el agente tampoco impone: propone excluir el rubro y las partes deciden.
**En este caso.** La reparación está probada con factura y peritaje; los perjuicios morales por un daño a un bien no tienen prueba alguna. El agente advierte y propone excluirlos.
**Las trampas.** Confiar en una aprobación parcial que no procede de oficio; excluir el rubro por cuenta propia; declarar fallida la audiencia cuando la parte probada puede conciliarse.''',
'M36q22': '''**La regla.** Los agentes adelantan las conciliaciones según las reglas de reparto del Procurador General, que no dependen necesariamente del factor territorial y buscan repartir la carga en forma equitativa (Ley 2220, art. 95, inc. 1). La Res. PGN 035, art. 3, regula el reparto entre procuradores judiciales I y II.
**Interpretación.** La competencia del agente no se pierde por tener sede en otra ciudad, más aún con audiencias virtuales como regla general (Res. 035, art. 4).
**En este caso.** El reparto a Barranquilla lo dispuso el Procurador General para equilibrar cargas: el agente es competente.
**Las trampas.** Exigir sede en el domicilio de la entidad; hacer depender la competencia del consentimiento; confundir con la asignación especial a delegados (art. 95, par. 2).''',
'M36q23': '''**La regla.** El parágrafo del art. 95 del CPACA permite que, en el curso del proceso y hasta antes de la sentencia de segunda instancia, la autoridad demandada formule oferta de revocatoria, de oficio, a petición del interesado o del Ministerio Público, con aprobación del comité. Si el juez la encuentra ajustada, la pone en conocimiento del demandante; si la acepta, el proceso termina con auto que presta mérito ejecutivo.
**Interpretación.** Es la herramienta autocompositiva dentro del proceso; la revocatoria la hace la administración, no el juez.
**En este caso.** Ya hay sentencia de primera instancia, pero falta la de segunda: la oferta aún cabe. El procurador puede pedirla a la entidad.
**Las trampas.** Creer que solo cabe una conciliación extrajudicial; cortar el plazo en la primera instancia; pedir al juez que revoque el acto.''',
'M36q24': '''**La regla.** El comité fija los parámetros dentro de los cuales actúa el apoderado (Decreto 1069, art. 2.2.4.3.1.2.5, num. 5). El agente verifica respaldo probatorio y no lesividad (Ley 2220, art. 95). En lo contencioso, el acta se remite al juez (art. 113).
**Interpretación.** Es la contracara del caso del 85 %: un parámetro «hasta el 70 %» es un tope; ofrecer menos está dentro de lo autorizado.
**En este caso.** El 60 % está dentro del margen y el expediente prueba daño, falla y cuantía. El agente avala y remite el acta al juez en tres días hábiles.
**Las trampas.** Exigir ratificación por no coincidir con la cifra exacta; tomar el seguro vencido como causa que excluye la responsabilidad; omitir la remisión al juez.''',
'M36q25': '''**La regla.** La solicitud y la actuación exigen un abogado con facultad expresa para conciliar (Ley 2220, art. 100), y la voluntad de la entidad debe expresarla un representante con esa facultad (Res. PGN 035, art. 9). El auto aprobatorio es apelable por el Ministerio Público (art. 113, según la C-071).
**Interpretación.** La facultad para conciliar no se presume de facultades para asistir o notificarse; es sustancial porque compromete el patrimonio de la entidad. La ejecución posterior no sanea el defecto.
**En este caso.** El poder no facultaba para conciliar y no hay acta del comité. El procurador puede apelar el auto aprobatorio.
**Las trampas.** Tener por saneado el acuerdo por la cuenta de cobro; tratar la falta de facultad como formalidad; acudir a la tutela existiendo apelación.''',
'M36q26': '''**La regla.** El acta debe contener el acuerdo, con su cuantía cuando aplique y el modo, tiempo y lugar de cumplimiento (Ley 2220, art. 64, num. 6); con acuerdo presta mérito ejecutivo y hace cosa juzgada. El agente vela por el orden jurídico y el patrimonio público (art. 95).
**Interpretación.** Una obligación sujeta a «cuando la situación lo permita» no es clara ni exigible: el acta no prestaría el mérito ejecutivo que la ley le atribuye, y el conflicto seguiría abierto.
**En este caso.** La deuda está probada. El agente exige fijar cuantía, plazo, modo y lugar antes de firmar; la situación financiera de la ESE puede reflejarse en cuotas, no en una fecha indeterminada.
**Las trampas.** Creer que el reconocimiento basta; confundir protección del patrimonio con indeterminación; inventar una inconciliabilidad de facturas.''',
'M36q27': '''**La regla.** El comité debe señalar la posición institucional que fija los parámetros del apoderado (Decreto 1069, art. 2.2.4.3.1.2.5, num. 5). El agente vela por el respaldo probatorio (Ley 2220, art. 95) y puede pedir pruebas o apoyo técnico (art. 98, nums. 6 y 7) y suspender (num. 10).
**Interpretación.** Una autorización «en los términos que considere convenientes» traslada al apoderado una decisión que es del comité. Además, el único avalúo es el del convocante: no hay prueba independiente del valor.
**En este caso.** Se pagaría 800 millones sin parámetros ni avalúo propio. El agente suspende y pide una decisión del comité con parámetros y prueba del valor, por ejemplo con apoyo técnico.
**Las trampas.** Validar el «cheque en blanco»; tomar el avalúo de parte como suficiente; fijar el agente el valor.''',
'M36q28': '''**La regla.** En lo laboral y de seguridad social se concilia si no se afectan derechos ciertos e indiscutibles (Ley 2220, art. 89, inc. 5); el agente protege los mínimos irrenunciables (art. 95, par. 1). La Constitución permite conciliar derechos inciertos y discutibles (art. 53).
**Interpretación.** Es el contraste con el caso de los aportes: cuando la existencia misma del derecho está en disputa, con sentencias en ambos sentidos y sin unificación, el derecho es incierto y una fórmula por debajo de lo pedido es legítima.
**En este caso.** La bonificación es discutible y el acuerdo no toca aportes ni otros mínimos. El agente puede avalar el 70 % y remitir el acta al juez. El acuerdo hace cosa juzgada sobre lo conciliado.
**Las trampas.** Exigir el 100 % en todo asunto laboral; exigir unificación para conciliar; imponer una renuncia adicional como requisito. El parentesco del apoderado es relleno.''',
}

ENSAYOS = [E('P36', 'g2', 'Una audiencia de conciliación paso a paso: lo que el procurador revisa antes de firmar', ['M36'], 9, '''
## Los hechos

A la procuraduría judicial I para asuntos administrativos de Sincelejo llega por reparto una solicitud de conciliación por reparación directa contra el departamento de Sucre. La convocan la viuda, dos hijos y una mujer que dice ser hermana de crianza de un conductor que murió cuando su vehículo cayó en un hueco sin señalizar en una vía departamental, el 10 de febrero de 2026. La solicitud se radicó el 4 de noviembre de 2026. Se piden 600 salarios mínimos por perjuicios morales y materiales. El apoderado del departamento llega con la certificación del comité: «se autoriza conciliar hasta el 60 % de los perjuicios morales según los topes jurisprudenciales y el 100 % del daño emergente probado».

## Primer paso: los filtros previos

**Competencia.** El reparto lo hace el Procurador General y no depende necesariamente del territorio (Ley 2220, art. 95). **Representación.** El poder del apoderado debe contener la facultad expresa para conciliar (art. 100), y la voluntad de la entidad la expresa quien tiene esa facultad (Res. PGN 035, art. 9). **Caducidad.** La reparación directa caduca a los dos años (CPACA, art. 164): el hecho ocurrió en febrero de 2026 y la solicitud se radicó en noviembre del mismo año, a tiempo; la solicitud suspendió la caducidad (art. 96). **Materia.** El asunto es conciliable y la conciliación es requisito de procedibilidad (art. 92).

## Segundo paso: la decisión del comité

El comité fijó parámetros (Decreto 1069 de 2015, art. 2.2.4.3.1.2.5, num. 5), sesionó con quórum y su decisión llegó por escrito. Si el apoderado ofreciera más de lo autorizado, el procurador suspendería la audiencia para que el comité decidiera; si la certificación mostrara una sesión sin quórum de tres miembros (art. 119), también. Ninguna de las dos cosas ocurre aquí.

## Tercer paso: el respaldo probatorio

Este es el centro del trabajo del agente. El art. 95 le ordena velar porque el acuerdo no lesione el patrimonio público, el orden jurídico ni los derechos fundamentales, y porque los hechos y el derecho tengan respaldo probatorio. El procurador revisa cuatro cosas.

1. **El daño:** hay registro civil de defunción y necropsia.
2. **La imputación:** hay un informe de tránsito y fotografías del hueco sin señales; no aparece prueba de culpa del conductor.
3. **La legitimación:** la viuda y los hijos aportan registros civiles. La hermana de crianza no aporta nada: la relación de crianza no se presume, y sin prueba el pago a ella carece de respaldo. El procurador pide prueba (art. 98, num. 6), por ejemplo declaraciones sobre la convivencia y el trato familiar.
4. **La cuantía:** el daño emergente (gastos funerarios) tiene facturas; el lucro cesante se apoya en una certificación de ingresos del empleador. Los perjuicios morales se ajustan a los topes que el comité tomó como parámetro.

Si el expediente mostrara, por ejemplo, que el conductor iba en estado de embriaguez, y aun así el comité quisiera pagar todo, el procurador pediría reconsideración porque la fórmula compromete la legalidad (art. 98, num. 8).

## Cuarto paso: la fórmula y el acta

En la audiencia, el departamento ofrece el 60 % de los morales para viuda e hijos, el daño emergente y el lucro cesante. Sobre la hermana de crianza, las partes acuerdan esperar la prueba. El procurador tiene dos caminos: suspender la audiencia hasta que llegue la prueba, o dejar un acuerdo parcial. Si opta por el segundo, el acta debe indicar lo acordado y lo no acordado (Ley 2220, art. 64, num. 7) y fijar la cuantía y el modo, tiempo y lugar de cumplimiento (num. 6). Una frase como «se pagará cuando haya disponibilidad» no sirve: el acta no tendría una obligación exigible.

## Quinto paso: el envío al juez y lo que sigue

Firmada el acta, el procurador la remite con el expediente al juez competente, por medios electrónicos, dentro de los tres días hábiles siguientes (Res. PGN 035, art. 9; Ley 2220, art. 113). El juez decide en dos meses, prorrogables una vez por dos meses para pruebas. No puede aprobar parcialmente salvo aceptación expresa de las partes. Si el juez improbara pidiendo un concepto de la Contraloría, el procurador apelaría: la C-071 de 2024 declaró inexequible esa exigencia. Si aprobara un acuerdo que el procurador considera ilegal (por caducidad o por falta de facultad del apoderado), también podría apelar, porque la ley legitima al Ministerio Público.

Pagado el acuerdo, el comité debe estudiar si repite contra algún servidor cuya culpa grave causó el daño: la Ley 678 incluye la conciliación como fuente de la repetición, y decidir conciliar no expone a los miembros del comité (Ley 2220, art. 117).

## La comparación con otras materias

Si el mismo procurador actuara como agente en lo laboral o en familia, el método sería igual, pero dos cosas cambian. Primero, el acta vale por sí sola, sin aprobación judicial (art. 64). Segundo, el límite de lo conciliable es distinto: en lo laboral no se tocan los derechos ciertos ni los mínimos irrenunciables (CP, art. 53); en familia, las cuotas alimentarias atrasadas pueden renunciarse, pero el derecho de pedir alimentos no (Código Civil, arts. 424 y 426).

> Para recordarlo: el procurador firma lo que está probado, lo que la entidad decidió de verdad y lo que la ley permite disponer.
''')]
