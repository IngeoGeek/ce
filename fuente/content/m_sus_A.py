# -*- coding: utf-8 -*-
"""Paquete A · Sustanciador 4SU-11 · M19 y M20 (conciliación extrajudicial ante el Ministerio Público).
Ley 2220 de 2022, arts. 1-100 leídos en Función Pública y Cancillería; arts. 101-114 y 117 tomados de la Res. PGN 035 de 2023
(mod. Res. 333 de 2024), del Memorando PGN 015 de 2023 y de la sentencia C-071 de 2024. Fechas calculadas con Python
y los festivos de 2027. Textos y casos propios."""
from _h import MOD, MQ, L, C, T

# ---------------------------------------------------------------- M19
M19 = MOD('M19', '6', 'Conciliación extrajudicial I: qué se concilia, requisito de procedibilidad y solicitud',
 'Ley 2220 de 2022: quién concilia, asuntos conciliables y no conciliables, cuándo es obligatoria antes de demandar, cómo se presenta la solicitud y qué pasa con la caducidad',
 '#E3F1E4', 'oficial', [1, 2, 5, 12, 15],
 'Conocimiento esencial específico: Estatuto de Conciliación; CPACA', 3,
 [L('M19l1', 'Qué es la conciliación y quién concilia', '''
La conciliación es un mecanismo en el que **las propias partes** arreglan su conflicto con ayuda de un **tercero neutral y calificado**, el conciliador, que puede proponer fórmulas y **da fe** del acuerdo (Ley 2220 de 2022, art. 3). La Ley 2220 es hoy el **Estatuto de Conciliación**: rige desde el **30 de diciembre de 2022** y reemplazó a la Ley 640 de 2001, que quedó derogada.

| Clase | Dónde ocurre | Ejemplo |
|---|---|---|
| **Judicial** | Dentro de un proceso, ante el juez | Audiencia inicial ante el juez administrativo |
| **Extrajudicial en derecho** | Antes o fuera del proceso, ante centros, notarios o **autoridades con funciones conciliatorias** | Procurador judicial para asuntos administrativos |
| **Extrajudicial en equidad** | Ante conciliadores en equidad | Conflicto vecinal |

**En lo contencioso administrativo** (conflictos con el Estado) la conciliación extrajudicial **solo** se adelanta ante un **agente del Ministerio Público**, y las partes actúan **por medio de apoderado** (art. 88). La competencia se reparte según las reglas del Procurador General, que no dependen necesariamente del territorio (art. 95). Mientras no haya sistema nacional único, la PGN reparte entre procuradores judiciales I y II con las reglas de competencia del CPACA (Res. PGN 035 de 2023, art. 3).

**Fines especiales** en lo contencioso administrativo: además de dar acceso a la justicia, proteger el **patrimonio público** y el **interés general** (art. 3). El agente vela porque el acuerdo no lesione el patrimonio público, el orden jurídico ni los derechos fundamentales, y tenga **respaldo probatorio** (art. 95).

**Gratuidad:** ante servidores públicos facultados para conciliar el servicio es **gratuito** (art. 8). La Procuraduría no cobra tarifa.

**El Ministerio Público también concilia en otras áreas:** los agentes del Ministerio Público en materia **civil**, de **familia** y **laboral** figuran entre los operadores de esas materias (arts. 11, 12 y 13).

> Para recordarlo: **contra el Estado se concilia ante el Ministerio Público, con abogado y sin costo; la ley que manda es la 2220, no la 640.**
''', rec='Contencioso administrativo: ante agente del Ministerio Público, por apoderado, gratis. Fines: patrimonio público e interés general. Ley 640 de 2001: derogada.', trampa='Mandar al usuario a un centro de conciliación privado o a una notaría para conciliar con una entidad pública.', fuentes=['L2220', 'R035']),
  L('M19l2', 'Qué se concilia y qué no', '''
**Regla:** son conciliables los conflictos que conocería la jurisdicción de lo contencioso administrativo, salvo prohibición legal (art. 89). Las entidades públicas concilian **por apoderado**, total o parcialmente, y las partes pueden conciliar **de común acuerdo aunque no piensen demandar**.

**Lo que no se concilia (art. 90):**

| Numeral | Asunto | Pista en el caso |
|---|---|---|
| 1 | Conflictos **tributarios** | Impuesto predial, ICA, retención |
| 2 | Lo que debe ir por **proceso ejecutivo de contratos estatales** | Cobro de un título ejecutivo contractual |
| 3 | Cuando la acción **ya caducó** | Fechas: el plazo venció antes de la solicitud |
| 4 | Nulidad y restablecimiento con **recursos pendientes** o sin agotar la vía | Apelación sin resolver |
| 5 | Acto que la administración cree obtenido por **medios fraudulentos** | Documentos falsos |

**Matices que el examen pregunta:**
- **Efectos económicos de un acto particular:** se concilian si se da una causal de revocación del art. 93 del CPACA. Si el juez aprueba el acuerdo, el acto se entiende **revocado o modificado** y sustituido por el acuerdo (art. 89).
- **Laboral y seguridad social:** se concilia solo si no se afectan **derechos ciertos e indiscutibles** (arts. 89 y 95, par. 1).
- **Principios especiales (art. 91):** salvaguarda del patrimonio público y del interés general, de los derechos ciertos e indiscutibles y **protección reforzada de la legalidad**.

> Para recordarlo: **«TECAF»: Tributario, Ejecutivo contractual, Caducado, Apelación pendiente, Fraude: no se concilian.**
''', rec='No conciliables: tributario, ejecutivo contractual, caducado, NyR con recursos pendientes, acto fraudulento. Derechos ciertos e indiscutibles: no se negocian.', trampa='Creer que todo lo que tiene contenido económico es conciliable, aunque sea un impuesto o la acción ya haya caducado.', fuentes=['L2220']),
  L('M19l3', 'El requisito de procedibilidad', '''
**Requisito de procedibilidad** = paso previo obligatorio para poder demandar. En lo contencioso administrativo, si el asunto es conciliable, la conciliación es requisito para tres medios de control (Ley 2220, art. 92; CPACA, art. 161, num. 1, modificado por la Ley 2080 de 2021, art. 34):

| Obligatoria | Facultativa (art. 93) |
|---|---|
| Nulidad y restablecimiento del derecho | Ejecutivos distintos a los de la Ley 1551 de 2012 |
| Reparación directa | Cuando se piden medidas cautelares patrimoniales |
| Controversias contractuales | Repetición |
| **Siempre que ambas partes sean entidades públicas** (art. 92, par.) | Cuando demanda una entidad pública (salvo que la contraparte también lo sea) |

Si se demanda sin agotarla, en lo contencioso administrativo el juez **rechaza de plano** la demanda (art. 92). En las jurisdicciones ordinarias la regla es otra: el juez **inadmite** y la constancia se aporta al subsanar (art. 71).

**Se entiende cumplido (art. 94):** audiencia sin acuerdo; inasistencia de una o ambas partes; **tres meses** desde la solicitud sin audiencia (se demanda con la sola solicitud); o improbación judicial del acuerdo. Los dos primeros se prueban con la **constancia**.

**Otras áreas (Ministerio Público en civil, familia y laboral):**
- **Civil:** requisito en procesos **declarativos**; no en divisorios, expropiación, monitorios ni restitución de inmueble arrendado (art. 68).
- **Familia:** requisito en alimentos, custodia y visitas, unión marital, separación de bienes y de cuerpos, entre otros (art. 69).
- **Laboral:** **no** es requisito de procedibilidad (art. 67, par. 1).

> Para recordarlo: **N y R, reparación directa y contractual: primero se concilia. Si falta en lo administrativo, rechazo de plano; en lo civil, inadmisión.**
''', rec='Obligatoria en NyR, reparación directa y controversias contractuales, y siempre entre dos entidades públicas. Sin ella: rechazo de plano (contencioso) o inadmisión (ordinaria). Laboral: no es requisito.', trampa='Aplicar al juez administrativo la inadmisión del art. 71, que es para las jurisdicciones ordinarias.', fuentes=['L2220', 'L2080', 'L1437']),
  L('M19l4', 'La solicitud y la caducidad', '''
**Cómo se presenta (art. 100; Res. PGN 035, art. 2):**
- Por **medios electrónicos**, en la **sede electrónica** de la PGN. En físico solo por excepción, si el interesado acredita barreras de acceso o que no tiene medios tecnológicos; el punto de radicación la digitaliza y la remite.
- La firma un **abogado inscrito** con **facultad expresa para conciliar**, que debe asistir a todas las audiencias.
- **Poder:** puede ser un mensaje de datos con antefirma; se presume auténtico. Debe indicar el correo del apoderado **igual al inscrito en el Registro Nacional de Abogados**. El de una entidad pública se envía desde el **correo institucional** de quien lo otorga.
- **Agente oficioso:** puede pedir a nombre de otro, por medio de abogado; si el interesado **no ratifica en los diez días** siguientes a la admisión, la solicitud se entiende **desistida** y **no presentada**.

**Qué hace el agente con la solicitud (art. 98, nums. 1 y 2):** admitirla, **inadmitirla**, rechazarla o declararla desistida; puede pedir que se **complemente**. El convocante puede aclararla, adicionarla o reformarla (art. 102, par. 3, según el Memorando PGN 015 de 2023).

**Caducidad (art. 96):** presentar la solicitud **suspende** la caducidad hasta lo primero que ocurra:

| Evento que termina la suspensión |
|---|
| Ejecutoria del auto que **imprueba** el acuerdo |
| Expedición de las **constancias** |
| Vencimiento de **tres meses** desde la solicitud |

Las partes pueden **prorrogar** de común acuerdo los tres meses, pero **durante la prórroga la caducidad no se suspende**.

**El papel del sustanciador:** revisar que la solicitud traiga poder y anexos, proyectar el auto o el requerimiento, incorporar la correspondencia al expediente electrónico y orientar al usuario (funciones 1, 2, 5 y 15).

> Para recordarlo: **abogado con facultad expresa, correo igual al del registro, sede electrónica; la solicitud congela la caducidad máximo tres meses.**
''', rec='Solicitud electrónica, por abogado con facultad expresa. Agente oficioso: ratificar en 10 días o desistida. Suspensión de caducidad: hasta constancia, auto que imprueba o 3 meses; la prórroga no suspende.', trampa='Creer que la prórroga de los tres meses también prolonga la suspensión de la caducidad.', fuentes=['L2220', 'R035']),
 ],
 T('Conciliación extrajudicial I', T('!Quién concilia', 'Contencioso: agente del Ministerio Público', 'Partes por apoderado', 'Gratuita', 'Civil, familia y laboral: también el MP'),
   T('!No conciliable', 'Tributario', 'Ejecutivo contractual', 'Caducado', 'NyR con recursos pendientes', 'Acto fraudulento'),
   T('!Requisito de procedibilidad', 'NyR, reparación directa, contractual', 'Siempre entre entidades públicas', 'Facultativa: repetición, cautelares, entidad demandante', 'Sin ella: rechazo de plano'),
   T('!Solicitud', 'Sede electrónica de la PGN', 'Abogado con facultad expresa', 'Agente oficioso: 10 días', 'Suspende caducidad hasta 3 meses')),
 [
 MQ('M19q01', 'En la Procuraduría 100 Judicial I para Asuntos Administrativos de Bucaramanga se presenta una señora cuya casa se agrietó, según ella, por una obra de alcantarillado del municipio terminada en mayo de 2026. Llega con fotos y dos cotizaciones de reparación, y cuenta que un vecino le aconsejó ir primero a la cámara de comercio. Quiere saber ante quién se intenta el arreglo antes de demandar al municipio.',
   'De acuerdo con la Ley 2220 de 2022, el sustanciador que la atiende le explica que la conciliación extrajudicial de este conflicto con el municipio se adelanta',
  ('ante un agente del Ministerio Público, porque es un asunto de lo contencioso administrativo y las partes deben actuar por apoderado', 'Correcto. Arts. 88 y 95: en lo contencioso administrativo concilia el agente del Ministerio Público.'),
  [('ante el centro de conciliación de la cámara de comercio, porque cualquier conciliador inscrito puede tramitar un conflicto con el municipio', 'Competencia ajena: los centros no concilian asuntos de lo contencioso administrativo.'),
   ('ante un notario del lugar de la obra, porque los notarios están autorizados para conciliar en derecho y dar fe del acuerdo con el Estado', 'Los notarios concilian en materias privadas, no conflictos que conoce la jurisdicción administrativa.'),
   ('ante el juez administrativo del circuito, porque la conciliación con una entidad pública solo puede hacerse dentro del proceso judicial', 'Confunde la conciliación judicial con la extrajudicial, que es previa al proceso.')],
  'Ley 2220 de 2022, arts. 88 y 95', lib='L2220', d=1, b=2, f='quien', r='Conflicto con el Estado: se concilia ante el agente del Ministerio Público.'),

 MQ('M19q02', 'Un estudiante de derecho que hace la judicatura en la Procuraduría Judicial II Administrativa de Tunja redacta una cartilla para los usuarios. En el borrador escribió que la conciliación con entidades públicas sirve «solo para descongestionar los juzgados». La procuradora le pide corregir el texto antes de enviarlo a impresión y le recuerda que el Estatuto le asigna fines adicionales en esta materia.',
   'De acuerdo con el artículo 3 de la Ley 2220 de 2022, en los asuntos de lo contencioso administrativo la conciliación busca además',
  ('proteger el patrimonio público y el interés general, porque el acuerdo compromete recursos del Estado y no solo intereses de las partes', 'Correcto. Art. 3: fines especiales en lo contencioso administrativo.'),
  [('garantizar que la entidad pague siempre la totalidad de lo pedido, porque el conciliador debe proteger a la parte más débil frente al Estado', 'El agente es neutral; además vela por el patrimonio público.'),
   ('reemplazar el control fiscal de la Contraloría, porque el procurador revisa cuentas y declara la responsabilidad fiscal de los servidores', 'Competencia ajena: el control fiscal es de las contralorías.'),
   ('evitar que el juez revise los acuerdos, porque lo conciliado ante el procurador queda en firme sin ninguna otra actuación posterior', 'Falso: el acuerdo contencioso administrativo requiere aprobación judicial.')],
  'Ley 2220 de 2022, arts. 3 y 91', lib='L2220', d=2, b=2, f='comprension', r='Fines especiales: patrimonio público e interés general.'),

 MQ('M19q03', 'Un tendero de Barrancabermeja llama a la Procuraduría Judicial I para Asuntos Administrativos porque quiere conciliar con la empresa de servicios públicos del municipio el valor de unos equipos dañados. Ya contrató un abogado y pregunta cuánto le cobrará la Procuraduría por el trámite, porque un conocido pagó una tarifa en un centro de conciliación por un pleito con su arrendador.',
   'De acuerdo con el artículo 8 de la Ley 2220 de 2022, la respuesta correcta sobre el costo del trámite ante el agente del Ministerio Público es que',
  ('no tiene costo, porque la conciliación ante servidores públicos facultados para conciliar se presta de manera gratuita', 'Correcto. Art. 8: gratuidad ante servidores públicos facultados.'),
  [('se paga la tarifa que fija el Ministerio de Justicia para los centros, porque todo trámite conciliatorio en derecho tiene el mismo costo', 'Las tarifas son de los centros; ante servidores públicos es gratuito.'),
   ('se cobra un porcentaje del valor de lo pedido, porque las conciliaciones con entidades públicas comprometen recursos del presupuesto', 'Regla inventada.'),
   ('se paga el arancel judicial al radicar, porque la conciliación con el Estado es un requisito para presentar luego la demanda ante el juez', 'El arancel judicial no aplica a la conciliación extrajudicial ante la PGN.')],
  'Ley 2220 de 2022, art. 8', lib='L2220', d=1, b=2, f='quepasa', r='Ante la Procuraduría la conciliación es gratuita.'),

 MQ('M19q04', 'Un conductor de Socorro quiere conciliar con el departamento de Santander los daños que sufrió su camión al caer en un hueco de una vía departamental. Llega a la Procuraduría Judicial I Administrativa con su solicitud escrita y firmada por él, sin abogado, porque dice que «la conciliación es informal». Trae el croquis del accidente y el certificado de tradición del vehículo.',
   'De acuerdo con los artículos 88 y 100 de la Ley 2220 de 2022, el sustanciador debe orientarlo en el sentido de que la solicitud',
  ('debe presentarla un abogado inscrito con facultad expresa para conciliar, porque en este asunto las partes actúan por medio de apoderado', 'Correcto. Art. 88 (por apoderado) y art. 100 (abogado con facultad expresa).'),
  [('puede presentarla él mismo, porque el principio de informalidad permite a cualquier persona conciliar sin apoderado ante la Procuraduría', 'Razón legal falsa: la informalidad no elimina el apoderado obligatorio.'),
   ('puede presentarla él mismo si el sustanciador la revisa y la firma como apoderado, porque la Procuraduría asesora gratuitamente a los usuarios', 'Extralimitación: el sustanciador no puede ser apoderado de una parte.'),
   ('debe presentarla un abogado solo si la cuantía supera cien salarios mínimos, porque por debajo de ese monto se permite actuar en nombre propio', 'Umbral inventado.')],
  'Ley 2220 de 2022, arts. 88 y 100', lib='L2220', d=2, b=3, f='quien', r='En lo contencioso administrativo se concilia por apoderado.'),

 MQ('M19q05', 'Una solicitud de conciliación por un contrato de concesión vial de gran cuantía, con impacto en varias regiones, llegó por reparto a un procurador judicial II para asuntos administrativos de Bogotá. Días después se comunica que el Procurador General, por la importancia del asunto para el interés general, asignó de manera especial su trámite a un procurador delegado ante el Consejo de Estado. El apoderado del convocante alega que eso viola el reparto.',
   'De acuerdo con el artículo 95 de la Ley 2220 de 2022 y las reglas de competencia del Ministerio Público, la asignación al procurador delegado',
  ('es válida, porque el Procurador General puede asignar el asunto a un procurador delegado cuando el interés general lo amerite', 'Correcto. Art. 95, par. 2: asignación especial que desplaza al procurador judicial.'),
  [('es nula, porque el reparto inicial fija de forma definitiva la competencia en el procurador judicial que recibió la solicitud', 'Desconoce la facultad de asignación especial del parágrafo 2.'),
   ('es válida solo si el convocante acepta por escrito el cambio, porque la competencia del conciliador depende del acuerdo de las partes', 'La competencia no depende del consentimiento del convocante.'),
   ('es nula, porque la competencia para conciliar se determina siempre por el factor territorial del lugar donde se ejecutó el contrato', 'El art. 95 dice que el reparto no depende necesariamente del territorio.')],
  'Ley 2220 de 2022, art. 95', lib='L2220', d=3, b=4, f='quien', r='El Procurador General puede asignar el asunto a un delegado por interés general.'),

 MQ('M19q06', 'A la Procuraduría Judicial I Administrativa de Cúcuta llega una solicitud de conciliación en la que una sociedad pide al distrito que reduzca a la mitad el impuesto predial liquidado para 2026 sobre su bodega. Anexa el avalúo comercial, la factura del impuesto y el certificado de existencia de la sociedad. El poder tiene facultad expresa para conciliar y el correo del apoderado coincide con el del registro.',
   'De acuerdo con el artículo 90 de la Ley 2220 de 2022, frente a esta solicitud el procurador debe tener en cuenta que el asunto',
  ('no es conciliable, porque los conflictos tributarios están excluidos de la conciliación en lo contencioso administrativo', 'Correcto. Art. 90, num. 1.'),
  [('es conciliable, porque tiene contenido económico y la sociedad aportó un poder con facultad expresa y el avalúo de la bodega', 'Cierta en lo formal, pero no responde: el tema tributario no se concilia.'),
   ('debe remitirse al centro de conciliación de la cámara de comercio, porque el conflicto es entre una sociedad comercial y el distrito', 'Competencia ajena y además el asunto no es conciliable en ninguna sede.'),
   ('es conciliable si el comité de conciliación del distrito lo autoriza, porque la entidad puede disponer libremente de sus ingresos', 'La prohibición legal no la levanta el comité de la entidad.')],
  'Ley 2220 de 2022, art. 90, num. 1', lib='L2220', d=1, b=3, f='quepasa', r='Lo tributario no se concilia.'),

 MQ('M19q07', 'Un profesor fue retirado del servicio por una resolución de la secretaría de educación de Boyacá que le notificaron el 1 de febrero de 2027. Interpuso apelación el 8 de febrero y la secretaría aún no la resuelve. El 1 de marzo su abogado radica solicitud de conciliación para que le paguen los salarios dejados de percibir. Anexa la resolución, el recurso y la constancia de radicación del recurso.',
   'De acuerdo con el artículo 90 de la Ley 2220 de 2022, frente a esta solicitud de nulidad y restablecimiento del derecho, el procurador debe advertir que',
  ('no es conciliable por ahora, porque la vía administrativa no está agotada mientras la apelación interpuesta siga sin resolverse', 'Correcto. Art. 90, num. 4: recursos pendientes o vía sin agotar.'),
  [('es conciliable, porque reclamar salarios es un efecto económico del acto y la solicitud se presentó dentro de los cuatro meses', 'Misma conclusión de fondo, razón equivocada: falta agotar la vía.'),
   ('es conciliable, porque al conciliar el profesor renuncia de manera tácita al recurso de apelación que interpuso contra el retiro', 'Razón legal falsa: no hay renuncia tácita al recurso.'),
   ('no es conciliable, porque los asuntos laborales de los docentes oficiales están excluidos por completo de la conciliación', 'Lo laboral se concilia si no se afectan derechos ciertos e indiscutibles.')],
  'Ley 2220 de 2022, art. 90, num. 4', lib='L2220', d=3, b=4, f='contrastado', r='NyR con recursos pendientes: no conciliable.'),

 MQ('M19q08', 'Un motociclista se accidentó el 3 de marzo de 2025 en un puente peatonal en mal estado del municipio de San Gil. Estuvo incapacitado varios meses y su abogado radicó la solicitud de conciliación por reparación directa el 10 de marzo de 2027 en la Procuraduría Judicial I Administrativa. No consta ninguna circunstancia que hubiera impedido conocer el daño en la fecha del accidente.',
   'Al contar el término de caducidad de dos años de la reparación directa (CPACA, art. 164) y aplicar el artículo 90 de la Ley 2220 de 2022, el procurador concluye que',
  ('el asunto no es conciliable, porque la acción caducó el 3 de marzo de 2027, una semana antes de la radicación de la solicitud', 'Correcto. Dos años desde el hecho: 3 de marzo de 2027. Art. 90, num. 3.'),
  [('el asunto es conciliable, porque los dos años de la reparación directa se cuentan desde que terminó la incapacidad del motociclista', 'Sin hechos que lo justifiquen, el término corre desde el hecho.'),
   ('el asunto es conciliable, porque la solicitud suspende la caducidad aunque se presente después de vencido el término para demandar', 'La suspensión opera sobre un término vigente; el vencido no revive.'),
   ('el asunto es conciliable, porque la caducidad de la reparación directa se cuenta en días hábiles y descuenta la Semana Santa de 2025', 'El término de dos años se cuenta en años, no en días hábiles.')],
  'Ley 2220 de 2022, art. 90, num. 3; Ley 1437 de 2011, art. 164', lib='L2220', d=3, b=4, f='calculo', r='Acción caducada: no conciliable.'),

 MQ('M19q09', 'El mismo motociclista del puente peatonal de San Gil, accidentado el 3 de marzo de 2025, cambia de abogado. El nuevo apoderado radica la solicitud de conciliación por reparación directa el 1 de marzo de 2027, con poder de facultad expresa para conciliar, la historia clínica y las fotos del puente. El municipio contesta que el asunto «ya no es conciliable por el tiempo transcurrido».',
   'De acuerdo con los artículos 90 y 96 de la Ley 2220 de 2022 y el término de dos años del CPACA, el sustanciador proyecta que el asunto',
  ('es conciliable, porque se radicó antes del 3 de marzo de 2027 y la solicitud suspendió la caducidad que todavía estaba corriendo', 'Correcto. Término vigente al radicar; art. 96 suspende la caducidad.'),
  [('no es conciliable, porque al radicarse a solo dos días del vencimiento ya no queda tiempo útil para demandar después de la audiencia', 'Razón falsa: la suspensión conserva los días que faltaban.'),
   ('es conciliable solo si el municipio acepta que la caducidad no ha vencido, porque la caducidad la pueden disponer las partes', 'La caducidad es de orden público; las partes no la disponen.'),
   ('no es conciliable, porque la solicitud debía radicarse en los seis meses siguientes al accidente para que suspendiera la caducidad', 'Plazo inventado.')],
  'Ley 2220 de 2022, arts. 90 y 96; Ley 1437 de 2011, art. 164', lib='L2220', d=3, b=4, f='contrastado', r='Radicada antes del vencimiento: conciliable, y la caducidad se suspende.'),

 MQ('M19q10', 'Una alcaldía reconoció por resolución una pensión de jubilación a una exfuncionaria. Meses después, la oficina jurídica obtuvo un dictamen que indica que los certificados laborales aportados eran falsos. La exfuncionaria, por medio de abogado, pide conciliar el pago de unas mesadas atrasadas, y la alcaldía quiere demandar su propio acto. El sustanciador revisa la solicitud con el procurador.',
   'De acuerdo con el artículo 90 de la Ley 2220 de 2022 y el artículo 161 del CPACA, modificado por la Ley 2080 de 2021, lo correcto es concluir que',
  ('el asunto no es conciliable y la alcaldía puede demandar su acto sin conciliación previa, porque tiene elementos de que se obtuvo con fraude', 'Correcto. Art. 90, num. 5, y art. 161, num. 1, CPACA.'),
  [('el asunto es conciliable, porque la pensión es un derecho cierto e indiscutible, y la entidad no puede negarse a pagar las mesadas atrasadas', 'No es indiscutible un derecho que se cree obtenido con fraude.'),
   ('el asunto debe conciliarse primero, porque toda demanda de nulidad y restablecimiento exige agotar la conciliación sin excepción', 'Hay excepción para el acto obtenido por medios ilegales o fraudulentos.'),
   ('el procurador debe abrir proceso disciplinario contra la exfuncionaria, porque el uso de documentos falsos es una falta gravísima', 'Competencia ajena: la exfuncionaria ya no es servidora y el fraude es penal.')],
  'Ley 2220 de 2022, art. 90, num. 5; Ley 2080 de 2021, art. 34', lib='L2220', d=2, b=4, f='quepasa', r='Acto obtenido con fraude: no se concilia y la entidad demanda sin conciliar.'),

 MQ('M19q11', 'Un contratista de obra del municipio de Málaga tiene un acta de liquidación firmada en la que la entidad reconoce que le debe un saldo, y la entidad no paga. Su abogado radica solicitud de conciliación para cobrar ese saldo con intereses. En otra carpeta, un segundo contratista pide conciliar porque considera que el municipio incumplió el contrato y le causó sobrecostos que no constan en ningún acta.',
   'De acuerdo con los artículos 90 y 92 de la Ley 2220 de 2022, sobre las dos solicitudes es correcto afirmar que',
  ('la del saldo liquidado no es conciliable porque se cobra por proceso ejecutivo, y la de sobrecostos sí lo es como controversia contractual', 'Correcto. Art. 90, num. 2, y art. 92.'),
  [('ambas son conciliables, porque las dos provienen de un mismo contrato estatal y la conciliación es requisito previo en las controversias contractuales', 'Ignora la exclusión del ejecutivo contractual.'),
   ('ninguna es conciliable, porque los conflictos derivados de contratos estatales solo se resuelven ante tribunales de arbitramento', 'Razón legal falsa: los contratos estatales sí se concilian.'),
   ('la de sobrecostos no es conciliable porque no consta en un acta, y la del saldo sí lo es porque la deuda ya está reconocida', 'Invierte las dos reglas.')],
  'Ley 2220 de 2022, arts. 90, num. 2, y 92', lib='L2220', d=2, b=4, f='contrastado', r='Ejecutivo contractual: no se concilia; controversia contractual: sí, y es requisito.'),

 MQ('M19q12', 'Una entidad departamental expidió un acto particular que le negó a un servidor el reajuste de una prima. La oficina jurídica reconoce ahora que el acto es contrario a la ley y el comité de conciliación quiere pagar el reajuste mediante una conciliación. El convocante pregunta qué pasará con la resolución que le negó la prima si el juez aprueba el acuerdo.',
   'De acuerdo con el artículo 89 de la Ley 2220 de 2022, si se concilian los efectos económicos del acto y el juez aprueba el acuerdo, el acto',
  ('se entiende revocado o modificado y sustituido por el acuerdo, porque se concilió sobre un acto en el que se da una causal de revocación', 'Correcto. Art. 89, sobre los efectos económicos del acto particular.'),
  [('sigue vigente hasta que la entidad expida otro acto que lo revoque, porque el acuerdo aprobado solo produce efectos económicos entre las partes', 'Art. 89: el acuerdo aprobado sustituye al acto.'),
   ('queda anulado por el procurador en la misma audiencia, porque el agente del Ministerio Público tiene facultad para declarar la nulidad', 'Extralimitación: el procurador no anula actos.'),
   ('se mantiene y el servidor debe demandarlo de todas formas, porque los actos particulares no pueden ser objeto de conciliación', 'Sus efectos económicos sí son conciliables.')],
  'Ley 2220 de 2022, art. 89', lib='L2220', d=2, b=3, f='quepasa', r='Acuerdo aprobado sobre un acto particular: el acto queda revocado o modificado y sustituido.'),

 MQ('M19q13', 'En una conciliación sobre una pensión de sobrevivientes ya reconocida por resolución en firme, la entidad propone pagar solo el 60 % de las mesadas atrasadas a cambio de que la beneficiaria desista de cualquier reclamación futura. La beneficiaria, una adulta mayor, dice que acepta porque necesita el dinero pronto. El procurador revisa la fórmula con el sustanciador.',
   'De acuerdo con los artículos 89, 91 y 95 de la Ley 2220 de 2022, frente a la fórmula propuesta el procurador debe tener en cuenta que',
  ('no puede avalarla, porque negociar mesadas de una pensión reconocida afecta derechos ciertos e indiscutibles que la ley protege', 'Correcto. Arts. 89, 91, num. 2, y 95, par. 1.'),
  [('puede avalarla, porque la beneficiaria la acepta y en la conciliación las partes deciden con plena libertad el monto de todos sus derechos', 'La voluntad no basta: los derechos ciertos e indiscutibles no se negocian.'),
   ('puede avalarla, porque la conciliación no exige renunciar a derechos y la beneficiaria conserva el 60 % de lo que reclamaba', 'Cierta en parte, pero aquí sí hay renuncia a un derecho cierto.'),
   ('debe suspender la audiencia y remitir el caso a la Defensoría del Pueblo, porque la beneficiaria es una persona adulta mayor', 'Competencia ajena; el deber de no avalar la fórmula es del propio agente.')],
  'Ley 2220 de 2022, arts. 89, 91 y 95', lib='L2220', d=2, b=4, f='mejor', r='Derechos ciertos e indiscutibles: no se concilian a la baja.'),

 MQ('M19q14', 'Una empresa de transporte y un área metropolitana tienen una diferencia sobre el valor de unos servicios prestados en 2026. Ninguna de las dos quiere demandar: solo quieren dejar el arreglo con validez legal. Los apoderados de ambas llaman a la Procuraduría Judicial II Administrativa de Bucaramanga para saber si pueden pedir la conciliación de común acuerdo.',
   'De acuerdo con el artículo 89 de la Ley 2220 de 2022, la respuesta que el sustanciador debe darles es que',
  ('sí pueden, porque las partes pueden acudir de común acuerdo a la conciliación aunque no tengan la intención de demandar', 'Correcto. Art. 89.'),
  [('no pueden, porque la conciliación ante la Procuraduría solo procede como requisito previo a una demanda judicial ya decidida', 'Art. 89 permite conciliar sin intención de demandar.'),
   ('sí pueden, pero solo ante un centro de conciliación privado, porque la Procuraduría atiende únicamente conflictos que irán a juicio', 'Competencia ajena: es asunto contencioso administrativo.'),
   ('no pueden, porque una entidad pública solo concilia cuando el juez la cita a la audiencia inicial dentro del proceso', 'Confunde la conciliación judicial con la extrajudicial.')],
  'Ley 2220 de 2022, art. 89', lib='L2220', d=1, b=2, f='quien', r='Se puede conciliar de común acuerdo sin intención de demandar.'),

 MQ('M19q15', 'Un ganadero de Puerto Wilches perdió parte de su hato por una inundación que atribuye a una compuerta que la gobernación dejó abierta en octubre de 2026. Su abogado llama a la Procuraduría Judicial I Administrativa de Barrancabermeja y dice que prefiere demandar de una vez, porque «la conciliación es una pérdida de tiempo». El sustanciador atiende la llamada.',
   'De acuerdo con el artículo 92 de la Ley 2220 de 2022 y el artículo 161 del CPACA, el sustanciador le explica al abogado que, para demandar en reparación directa,',
  ('debe agotar primero la conciliación extrajudicial, porque es requisito de procedibilidad cuando el asunto es conciliable', 'Correcto. Art. 92 y CPACA, art. 161, num. 1.'),
  [('puede demandar directamente, porque la conciliación es facultativa en todos los asuntos en los que el demandante es un particular', 'Al revés: es obligatoria en reparación directa.'),
   ('puede demandar directamente si en la demanda ofrece conciliar en la audiencia inicial del proceso ante el juez administrativo', 'Ofrecer conciliar en el proceso no sustituye el requisito previo.'),
   ('debe agotar primero la conciliación, pero ante un notario, porque el daño lo sufrió un particular en su propiedad privada', 'Competencia ajena: se concilia ante el Ministerio Público.')],
  'Ley 2220 de 2022, art. 92; Ley 1437 de 2011, art. 161', lib='L2220', d=2, b=3, f='quesigue', r='Reparación directa: primero se concilia.'),

 MQ('M19q16', 'Una veeduría ciudadana de Vélez quiere demandar la nulidad de un decreto municipal de carácter general que modificó el horario de funcionamiento de los establecimientos, porque considera que viola un acuerdo del concejo. No pide indemnización ni restablecimiento de ningún derecho particular. Su abogado pregunta en la Procuraduría si debe pedir primero conciliación.',
   'De acuerdo con los artículos 92 y 93 de la Ley 2220 de 2022 y el artículo 161 del CPACA, la respuesta es que la conciliación',
  ('no es requisito para la nulidad simple, porque solo se exige en nulidad y restablecimiento, reparación directa y controversias contractuales', 'Correcto. Art. 92: en los demás asuntos es facultativa.'),
  [('es requisito, porque toda demanda contra un acto administrativo exige agotar antes la conciliación ante el Ministerio Público', 'Generaliza un requisito que la ley limita a tres medios de control.'),
   ('es requisito, porque la veeduría actúa como particular frente al municipio y la conciliación protege siempre el patrimonio público del municipio', 'Cierta en parte, pero no responde: el medio de control no la exige.'),
   ('está prohibida, porque la legalidad de los actos generales no se negocia y la ley prohíbe expresamente conciliar sobre ellos', 'La pregunta es por el requisito; no hay tal prohibición expresa en el art. 90.')],
  'Ley 2220 de 2022, arts. 92 y 93; Ley 1437 de 2011, art. 161', lib='L2220', d=3, b=4, f='contrastado', r='Nulidad simple: la conciliación no es requisito.'),

 MQ('M19q17', 'Un proveedor demandará en controversias contractuales a una empresa social del Estado de Santander por el no pago de suministros. Su abogado quiere pedir en la demanda el embargo de unas cuentas de la entidad como medida cautelar patrimonial, porque teme que los recursos se agoten. Pregunta en la Procuraduría si de todas formas debe radicar antes la conciliación.',
   'De acuerdo con el artículo 93 de la Ley 2220 de 2022, en esta situación el agotamiento de la conciliación extrajudicial',
  ('es facultativo, porque el demandante pide medidas cautelares de carácter patrimonial y la ley le permite acudir directo al juez', 'Correcto. Art. 93: facultativa cuando se piden cautelares patrimoniales.'),
  [('es obligatorio, porque las controversias contractuales exigen siempre conciliar antes, aunque en la demanda se pidan medidas cautelares', 'Regla general aplicada donde rige la excepción.'),
   ('es obligatorio, porque las medidas cautelares contra entidades públicas solo se pueden pedir en la audiencia de conciliación', 'Razón legal falsa.'),
   ('está prohibido, porque una demanda con medida cautelar no puede ser conciliada ni dentro ni fuera del proceso judicial', 'Facultativo no significa prohibido.')],
  'Ley 2220 de 2022, art. 93', lib='L2220', d=3, b=4, f='contrastado', r='Con cautelares patrimoniales, la conciliación es facultativa.'),

 MQ('M19q18', 'La Nación condenada a indemnizar a una familia pagó la condena en 2026 y ahora quiere demandar en repetición al servidor cuya conducta gravemente culposa causó el daño. La abogada de la entidad llama a la Procuraduría para saber si debe radicar antes una solicitud de conciliación contra el exservidor, que vive en otro departamento.',
   'De acuerdo con el artículo 93 de la Ley 2220 de 2022, para demandar en repetición la conciliación extrajudicial',
  ('es facultativa, porque la ley exceptúa de manera expresa el medio de control de repetición de la conciliación obligatoria', 'Correcto. Art. 93.'),
  [('es obligatoria, porque la repetición busca un pago en dinero y todo conflicto económico con el Estado exige conciliar antes', 'Generalización falsa.'),
   ('es obligatoria, porque el exservidor vive en otro departamento y la conciliación define la competencia territorial del juez', 'Dato de relleno usado como razón legal falsa.'),
   ('no procede, porque la repetición es una acción penal y en los asuntos penales no cabe la conciliación ante la Procuraduría', 'La repetición es un medio de control contencioso administrativo.')],
  'Ley 2220 de 2022, art. 93', lib='L2220', d=2, b=3, f='quien', r='Repetición: conciliación facultativa.'),

 MQ('M19q19', 'El municipio de Charalá y el departamento de Santander discuten el valor de un convenio interadministrativo para pavimentar una vía. El municipio quiere demandar en controversias contractuales y su jefe jurídico sostiene que no necesita conciliar, porque el artículo 93 dice que la conciliación es facultativa cuando quien demanda es una entidad pública. El sustanciador revisa el punto.',
   'De acuerdo con los artículos 92 y 93 de la Ley 2220 de 2022, la conclusión correcta es que la conciliación',
  ('es obligatoria, porque cuando ambas partes son entidades públicas la ley la exige, aunque la demandante sea una entidad pública', 'Correcto. Art. 92, par., que el art. 93 deja a salvo.'),
  [('es facultativa, porque el artículo 93 exceptúa sin condiciones todas las demandas presentadas por una entidad pública', 'Ignora la salvedad del parágrafo del art. 92.'),
   ('es facultativa, porque los convenios interadministrativos no son contratos estatales y por eso no generan controversias contractuales entre ellas', 'Razón legal falsa.'),
   ('está prohibida, porque dos entidades públicas no pueden disponer de recursos del presupuesto mediante un acuerdo conciliatorio', 'Las entidades públicas sí concilian entre sí.')],
  'Ley 2220 de 2022, arts. 92, par., y 93', lib='L2220', d=3, b=5, f='contrastado', r='Entre dos entidades públicas la conciliación es obligatoria.'),

 MQ('M19q20', 'Un juez administrativo de San Gil recibe una demanda de reparación directa por la muerte de una vaca atropellada por una volqueta oficial. Con la demanda no viene ninguna constancia de conciliación y el asunto es conciliable. El abogado pide en un memorial que, si falta algo, se le dé el término para subsanar, como ocurre en la jurisdicción civil. El procurador judicial pide al sustanciador un concepto.',
   'De acuerdo con el artículo 92 de la Ley 2220 de 2022, sin el agotamiento del requisito de procedibilidad el juez administrativo debe',
  ('rechazar de plano la demanda, porque esa es la consecuencia que el Estatuto prevé para los asuntos de lo contencioso administrativo', 'Correcto. Art. 92: rechazo de plano.'),
  [('inadmitirla y conceder el término para subsanar, porque la constancia se puede aportar después, como lo prevé el artículo 71 del Estatuto', 'Norma de otra jurisdicción: el art. 71 rige en las ordinarias.'),
   ('admitirla y citar a conciliación dentro del proceso, porque la audiencia inicial suple el requisito de procedibilidad omitido', 'La conciliación judicial no suple el requisito previo.'),
   ('rechazarla con base en la Ley 640 de 2001, porque esa ley regula la conciliación contencioso administrativa ante el Ministerio Público', 'Norma vieja: la Ley 640 fue derogada por la Ley 2220.')],
  'Ley 2220 de 2022, arts. 71 y 92', lib='L2220', d=2, b=3, f='quepasa', r='Contencioso sin conciliación previa: rechazo de plano.'),

 MQ('M19q21', 'Una señora demanda ante un juez civil municipal de Zapatoca a su vecino por los daños que le causó una filtración de agua desde la casa de él. Es un proceso declarativo y el asunto es conciliable, pero no aportó constancia de conciliación. El procurador judicial que interviene en asuntos civiles comenta el caso con el sustanciador, que lo compara con un caso administrativo similar.',
   'De acuerdo con los artículos 68 y 71 de la Ley 2220 de 2022, que regulan la conciliación como requisito en materia civil, en este proceso el juez debe',
  ('inadmitir la demanda, porque la constancia de conciliación puede aportarse en el término para subsanar y solo si no se aporta se rechaza', 'Correcto. Arts. 68 y 71.'),
  [('rechazar de plano la demanda, porque la falta del requisito de procedibilidad tiene la misma consecuencia en todas las jurisdicciones', 'Aplica a lo civil la regla del art. 92, que es de lo contencioso administrativo.'),
   ('admitir la demanda, porque la conciliación previa no es requisito en los procesos declarativos civiles entre vecinos de un mismo municipio', 'Los declarativos sí la exigen (art. 68).'),
   ('remitir la demanda a un centro de conciliación para que este celebre la audiencia y luego devuelva el expediente al juzgado', 'Trámite inexistente.')],
  'Ley 2220 de 2022, arts. 68 y 71', lib='L2220', d=3, b=4, f='contrastado', r='En lo civil, falta de conciliación: inadmisión; en lo contencioso: rechazo de plano.'),

 MQ('M19q22', 'Un arrendador de Floridablanca quiere recuperar un local porque el arrendatario lleva cuatro meses sin pagar el canon. Llama a la Procuraduría, donde trabaja un sobrino suyo, para preguntar si antes de demandar la restitución debe intentar conciliar. El sustanciador que lo atiende le aclara primero que la Procuraduría no puede representarlo.',
   'De acuerdo con el artículo 68 de la Ley 2220 de 2022, para el proceso de restitución de inmueble arrendado la conciliación previa',
  ('no es obligatoria para el demandante, porque la ley le permite presentar la demanda de restitución directamente ante el juez', 'Correcto. Art. 68.'),
  [('es obligatoria, porque todo proceso civil declarativo exige agotar antes la conciliación extrajudicial en derecho', 'La restitución del arrendado está exceptuada.'),
   ('es obligatoria y debe hacerse ante la Procuraduría Judicial Administrativa, porque el local está en un municipio del área metropolitana', 'Competencia ajena y regla equivocada.'),
   ('está prohibida, porque los conflictos de arrendamiento solo se resuelven ante el inspector de policía del lugar del inmueble', 'Razón legal falsa.')],
  'Ley 2220 de 2022, art. 68', lib='L2220', d=1, b=2, f='quien', r='Restitución de inmueble arrendado: no exige conciliación previa.'),

 MQ('M19q23', 'Una madre de Socorro quiere que el padre de su hija aporte una cuota alimentaria mensual. En el municipio no hay centro de conciliación, pero sí funciona una comisaría de familia y actúa una procuradora judicial de familia. La madre pregunta en la oficina de la procuradora si tiene que intentar un arreglo antes de demandar y ante quién.',
   'De acuerdo con los artículos 12 y 69 de la Ley 2220 de 2022, la orientación correcta es que la conciliación',
  ('es requisito de procedibilidad en alimentos y puede adelantarse ante el agente del Ministerio Público en asuntos de familia', 'Correcto. Art. 69, num. 2, y art. 12.'),
  [('no es requisito, porque los alimentos de un menor son derechos irrenunciables que solo el juez de familia puede fijar en sentencia', 'Los alimentos están en la lista del art. 69.'),
   ('es requisito, pero solo puede hacerse ante un notario, porque en el municipio no funciona ningún centro de conciliación', 'El art. 12 incluye al Ministerio Público y a los comisarios.'),
   ('es requisito, pero debe hacerse ante la procuraduría judicial administrativa, porque el padre es empleado de la alcaldía', 'Silla equivocada: el empleo del padre no vuelve administrativo el asunto.')],
  'Ley 2220 de 2022, arts. 12 y 69', lib='L2220', d=2, b=3, f='quien', r='Alimentos: requisito de procedibilidad; el MP de familia puede conciliar.'),

 MQ('M19q24', 'Un trabajador de una empresa privada de Bucaramanga fue despedido y quiere demandar el pago de sus prestaciones. Llega a la sede de la Procuraduría porque leyó que el agente del Ministerio Público en materia laboral puede conciliar, y pregunta si el juez laboral le rechazará la demanda si no trae una constancia de conciliación.',
   'De acuerdo con el artículo 67 de la Ley 2220 de 2022, la respuesta correcta es que en materia laboral la conciliación extrajudicial',
  ('no es requisito de procedibilidad, aunque puede intentarse de forma voluntaria ante los operadores autorizados en materia laboral', 'Correcto. Art. 67, par. 1, y art. 13.'),
  [('es requisito de procedibilidad, porque todos los asuntos conciliables exigen agotar la conciliación antes de demandar', 'Ignora la exclusión expresa del parágrafo 1.'),
   ('es requisito de procedibilidad solo si la empresa tiene más de cincuenta trabajadores, porque así lo exige el código laboral vigente', 'Umbral inventado.'),
   ('no es posible, porque los derechos laborales son irrenunciables y por eso ningún conflicto laboral puede ser conciliado', 'Lo laboral se concilia sin afectar derechos ciertos e indiscutibles.')],
  'Ley 2220 de 2022, arts. 13 y 67', lib='L2220', d=1, b=2, f='quepasa', r='En lo laboral la conciliación no es requisito de procedibilidad.'),

 MQ('M19q25', 'Una solicitud de conciliación por reparación directa contra el INVÍAS se radicó el martes 2 de marzo de 2027 en la Procuraduría Judicial II Administrativa de Bogotá. Por congestión, la audiencia no se ha celebrado y las partes no acordaron prórroga. El jueves 10 de junio de 2027 el abogado del convocante pregunta si ya puede demandar o debe seguir esperando la audiencia.',
   'De acuerdo con el artículo 94 de la Ley 2220 de 2022, la respuesta del sustanciador es que el convocante',
  ('ya puede demandar con la sola solicitud, porque el 2 de junio vencieron tres meses sin que se celebrara la audiencia', 'Correcto. Art. 94, num. 3.'),
  [('debe esperar la audiencia, porque el requisito solo se entiende cumplido con la constancia que expide el procurador al final', 'El num. 3 permite demandar con la sola solicitud.'),
   ('debe esperar hasta el 2 de septiembre, porque el plazo para celebrar la audiencia es de seis meses contados desde la radicación', 'Plazo inventado.'),
   ('debe radicar una nueva solicitud, porque la primera pierde efectos si no se celebra la audiencia dentro de los noventa días hábiles', 'Regla inventada.')],
  'Ley 2220 de 2022, art. 94, num. 3', lib='L2220', d=2, b=3, f='cuando', r='Tres meses sin audiencia: se demanda con la sola solicitud.'),

 MQ('M19q26', 'En la misma solicitud contra el INVÍAS, radicada el martes 2 de marzo de 2027, las partes firmaron el 25 de mayo una prórroga de común acuerdo para celebrar la audiencia el martes 22 de junio de 2027. Ese día no hubo acuerdo y se expidió la constancia. El abogado del convocante calcula la caducidad como si hubiera estado suspendida hasta el 22 de junio.',
   'De acuerdo con el artículo 96 de la Ley 2220 de 2022, la suspensión del término de caducidad en este trámite operó',
  ('hasta el 2 de junio, porque al vencer los tres meses termina la suspensión y durante la prórroga acordada no se suspende la caducidad', 'Correcto. Art. 96, num. 3, y parágrafo.'),
  [('hasta el 22 de junio, porque la suspensión termina con la expedición de la constancia, que fue el último evento de todo el trámite', 'Termina con lo primero que ocurra, y la prórroga no suspende.'),
   ('hasta el 25 de mayo, porque la firma de la prórroga de común acuerdo pone fin a la suspensión de la caducidad desde ese mismo día', 'La prórroga no adelanta el fin de la suspensión de los tres meses.'),
   ('hasta el 22 de junio, porque las partes pueden prorrogar el trámite y con él la suspensión de la caducidad por el tiempo acordado', 'El parágrafo dice lo contrario: en la prórroga no hay suspensión.')],
  'Ley 2220 de 2022, art. 96', lib='L2220', d=3, b=4, f='calculo', r='La caducidad se suspende máximo tres meses; la prórroga no suspende.'),

 MQ('M19q27', 'Una solicitud de conciliación por nulidad y restablecimiento se radicó el 4 de agosto de 2027. La audiencia se celebró el 30 de agosto sin acuerdo y el procurador expidió la constancia ese mismo día. El abogado de la convocante cree que la caducidad seguirá suspendida hasta el 4 de noviembre, cuando se cumplirían tres meses desde la radicación.',
   'De acuerdo con el artículo 96 de la Ley 2220 de 2022, la suspensión de la caducidad en este caso terminó',
  ('el 30 de agosto, porque la suspensión cesa con lo primero que ocurra y la constancia se expidió antes de cumplirse los tres meses', 'Correcto. Art. 96, num. 2.'),
  [('el 4 de noviembre, porque la solicitud suspende siempre la caducidad durante tres meses completos, haya o no haya audiencia de conciliación', 'Los tres meses son el tope, no un plazo fijo.'),
   ('el 4 de agosto, porque la solicitud no suspende la caducidad en nulidad y restablecimiento sino solo en reparación directa', 'Razón legal falsa: el art. 96 no distingue.'),
   ('cuando el juez decida sobre la demanda, porque la suspensión se mantiene hasta que se resuelva el conflicto de forma definitiva', 'Regla inventada.')],
  'Ley 2220 de 2022, art. 96, num. 2', lib='L2220', d=2, b=3, f='cuando', r='Con la constancia termina la suspensión de la caducidad.'),

 MQ('M19q28', 'El sustanciador revisa una solicitud recién radicada contra la Gobernación de Santander. El poder, enviado como mensaje de datos con antefirma, tiene facultad expresa para conciliar, pero indica como correo del apoderado una dirección distinta de la que aparece en el Registro Nacional de Abogados. El apoderado dice que es su correo nuevo y que «da lo mismo».',
   'De acuerdo con el artículo 100 de la Ley 2220 de 2022, al proyectar la revisión del poder el sustanciador debe advertir que',
  ('el correo indicado en el poder debe coincidir con el inscrito en el Registro Nacional de Abogados, y aquí no coincide', 'Correcto. Art. 100.'),
  [('el poder no sirve porque le falta la firma manuscrita o digital y la presentación personal ante notario del poderdante', 'El poder electrónico con antefirma se presume auténtico.'),
   ('el poder está completo, porque basta con que tenga facultad expresa para conciliar y el correo lo puede escoger el apoderado', 'Cierta en lo de la facultad, pero falla en el correo.'),
   ('el apoderado debe actualizar su correo en la Procuraduría, porque la PGN lleva el registro oficial de los abogados del país', 'Competencia ajena: el registro no lo lleva la PGN.')],
  'Ley 2220 de 2022, art. 100', lib='L2220', d=2, b=3, f='quien', r='Correo del apoderado: el mismo del Registro Nacional de Abogados.'),

 MQ('M19q29', 'Para una conciliación convocada contra el municipio de Lebrija, la jefe de la oficina jurídica, que tiene la facultad de otorgar poderes, envía el poder del abogado externo desde su cuenta personal de correo porque el correo institucional estaba caído ese día. El sustanciador recibe el mensaje y debe incorporarlo al expediente.',
   'De acuerdo con el artículo 100 de la Ley 2220 de 2022, frente a ese poder el sustanciador debe advertir al procurador que',
  ('el poder de una entidad pública debe remitirse desde el correo institucional del funcionario facultado para otorgarlo', 'Correcto. Art. 100.'),
  [('el poder es válido, porque se presume auténtico todo poder enviado como mensaje de datos, sin importar la cuenta de origen', 'La presunción opera con los requisitos de remisión del art. 100.'),
   ('el poder es válido si la jefe jurídica lo confirma por teléfono, porque así se verifica la identidad de quien lo otorgó', 'Atajo sin respaldo legal.'),
   ('el poder debe enviarse desde el correo del abogado externo, porque es él quien representará al municipio en la audiencia', 'Silla equivocada: lo remite quien otorga el poder.')],
  'Ley 2220 de 2022, art. 100', lib='L2220', d=2, b=3, f='quesigue', r='Poder de entidad pública: desde el correo institucional de quien lo otorga.'),

 MQ('M19q30', 'Un abogado actuó como agente oficioso de un campesino hospitalizado y radicó solicitud de conciliación contra una corporación autónoma regional. El procurador admitió la solicitud el jueves 6 de mayo de 2027. El campesino salió del hospital pero no ha ratificado la actuación. El sustanciador debe anotar en el tablero de términos el último día para la ratificación.',
   'Al contar los diez días que fija el artículo 100 de la Ley 2220 de 2022, con los festivos de 2027, el último día para ratificar es',
  ('el viernes 21 de mayo, porque los diez días hábiles corren desde el día siguiente a la admisión y el lunes 10 de mayo es festivo', 'Correcto. 7, 11 a 14 y 17 a 21 de mayo.'),
  [('el jueves 20 de mayo, porque los diez días hábiles se cuentan desde el mismo día en que el procurador admitió la solicitud', 'El día de la admisión no se cuenta.'),
   ('el domingo 16 de mayo, porque el término de diez días para ratificar la actuación del agente oficioso se cuenta en días calendario', 'Los términos en días son hábiles.'),
   ('el lunes 24 de mayo, porque al término se le suma un día por cada festivo y además se excluyen los sábados del cómputo', 'Cómputo inventado.')],
  'Ley 2220 de 2022, arts. 98 y 100', lib='L2220', d=3, b=4, f='calculo', r='Agente oficioso: ratificación en 10 días hábiles desde la admisión.'),

 MQ('M19q31', 'En el caso del agente oficioso del campesino, venció el término sin que el interesado ratificara la solicitud y el procurador la declaró desistida. Un mes después, el campesino, ya con su propio abogado, quiere demandar y alega que la caducidad quedó suspendida desde que el agente oficioso radicó la solicitud. El sustanciador revisa el efecto de la decisión.',
   'De acuerdo con los artículos 98 y 100 de la Ley 2220 de 2022, que regulan la solicitud del agente oficioso, la solicitud declarada desistida',
  ('se tiene como no presentada, porque así lo dispone la ley para la solicitud desistida, y no puede invocarse como presentada', 'Correcto. Art. 98, num. 1, y art. 100.'),
  [('conserva todos sus efectos, porque el agente oficioso actuó por medio de abogado y la ley no le exige prestar caución', 'Cierta en lo de la caución, pero no responde al efecto del desistimiento.'),
   ('se convierte en una constancia de no acuerdo, porque el campesino no se presentó y eso equivale a no asistir a la audiencia', 'No hubo audiencia; la consecuencia legal es otra.'),
   ('queda suspendida hasta que el campesino la ratifique, porque la ley permite ratificar en cualquier tiempo mientras no se demande', 'El término de diez días es perentorio.')],
  'Ley 2220 de 2022, arts. 98 y 100', lib='L2220', d=2, b=4, f='quepasa', r='Solicitud desistida: se tiene por no presentada.'),

 MQ('M19q32', 'Un adulto mayor de una vereda de Guadalupe llega a la sede de la Procuraduría Provincial con su solicitud de conciliación impresa, firmada por su abogado, contra la empresa departamental de servicios públicos. Dice que en su vereda no hay internet y que el abogado tampoco tiene computador. El funcionario de ventanilla duda si recibirla.',
   'De acuerdo con el artículo 2 de la Resolución PGN 035 de 2023, modificado por la Resolución 333 de 2024, lo correcto es',
  ('recibirla por excepción, dejando la manifestación de que no cuentan con medios tecnológicos, y digitalizarla para su trámite', 'Correcto. Radicación física excepcional, digitalizada y remitida.'),
  [('negarse a recibirla, porque la Ley 2220 exige medios electrónicos en todas las actuaciones y no admite ninguna excepción', 'La resolución prevé la excepción por barreras de acceso.'),
   ('recibirla y guardarla en la carpeta física del despacho, porque el expediente de conciliación se lleva en papel cuando llega así', 'El expediente es electrónico: se digitaliza.'),
   ('recibirla solo si el abogado firma un compromiso de enviarla luego por correo, porque la radicación física no produce efectos', 'Requisito inventado.')],
  'Resolución PGN 035 de 2023, art. 2; Ley 2220 de 2022, art. 99', lib='R035', d=2, b=3, f='mejor', r='Radicación física: excepcional, con barreras acreditadas, y se digitaliza.'),

 MQ('M19q33', 'El procurador judicial I de Pamplona recibe una solicitud contra una universidad pública en la que el convocante relata los hechos pero no precisa cuánto pide ni aporta la resolución que dice haberle causado el daño. El auxiliar del despacho propone rechazarla de inmediato para «no perder tiempo». El sustanciador proyecta la decisión.',
   'De acuerdo con el artículo 98 de la Ley 2220 de 2022, la actuación más ajustada frente a una solicitud incompleta es',
  ('inadmitirla o pedir que se complemente, porque el agente tiene esas atribuciones antes de decidir si admite o rechaza la solicitud', 'Correcto. Art. 98, nums. 1 y 2.'),
  [('rechazarla de plano, porque toda solicitud que no trae completas las pretensiones ni los anexos carece de objeto conciliable', 'Atajo: hay que permitir corregir antes de rechazar.'),
   ('admitirla y fijar fecha, porque en la audiencia el convocante podrá decir cuánto pide y aportar ese mismo día la resolución que cita', 'Inacción: se debe pedir el complemento.'),
   ('devolverla por correo sin auto, porque la solicitud incompleta se entiende no presentada sin que el procurador deba decidir', 'Sin decisión motivada se desconoce el trámite.')],
  'Ley 2220 de 2022, art. 98, nums. 1 y 2', lib='L2220', d=2, b=3, f='quesigue', r='Solicitud incompleta: se inadmite o se pide complementar.'),

 MQ('M19q34', 'Una procuradora judicial II para asuntos administrativos dirigió una conciliación fallida entre un contratista y el departamento. Meses después, el contratista demanda y, por reparto, ella debe intervenir como agente del Ministerio Público ante el tribunal en ese mismo proceso. El apoderado del departamento la recusa porque «ya conoció el asunto en la conciliación».',
   'De acuerdo con el artículo 97 de la Ley 2220 de 2022, que regula los impedimentos y recusaciones del agente, sobre esta recusación es correcto afirmar que',
  ('no procede por ese motivo, porque haber intervenido en la conciliación no genera impedimento para actuar después ante la jurisdicción', 'Correcto. Art. 97.'),
  [('procede, porque quien dirigió la conciliación conoció las pruebas y por eso no puede actuar con imparcialidad en el proceso', 'Razón falsa: la ley dice lo contrario.'),
   ('procede, porque los impedimentos del agente se rigen por el Código General del Proceso, que impide actuar dos veces', 'Las causales son las del art. 11 del CPACA.'),
   ('no procede, porque los agentes del Ministerio Público no pueden ser recusados en ninguna etapa de los procesos judiciales en que intervienen', 'Misma conclusión, razón equivocada: sí pueden ser recusados.')],
  'Ley 2220 de 2022, art. 97; Ley 1437 de 2011, art. 11', lib='L2220', d=3, b=4, f='quien', r='Conciliar el asunto no impide intervenir después en el proceso.'),

 MQ('M19q35', 'El sustanciador de la Procuraduría Judicial I Administrativa de Ibagué proyecta un auto en una solicitud radicada el 15 de febrero de 2023. Copia el modelo de 2021 que tiene en su equipo, donde se citan los artículos de la Ley 640 de 2001 como fundamento del trámite. El procurador lo revisa antes de firmar.',
   'Sobre la norma que debe citarse como fundamento del trámite en el auto de esa solicitud radicada en 2023, el procurador le indica que la correcta es',
  ('la Ley 2220 de 2022, porque rige desde el 30 de diciembre de 2022 y reemplazó a la Ley 640 de 2001 en el trámite conciliatorio', 'Correcto. La Ley 2220 derogó la Ley 640.'),
  [('la Ley 640 de 2001, porque regula la conciliación contencioso administrativa ante el Ministerio Público y sigue en vigor', 'Norma vieja: derogada.'),
   ('la Ley 640 de 2001, porque la Ley 2220 solo se aplica a las solicitudes radicadas a partir de enero de 2024 en la sede electrónica', 'Fecha de vigencia inventada.'),
   ('el Código General del Proceso, porque la conciliación extrajudicial con el Estado se rige solo por las normas procesales civiles', 'El CGP es supletorio; la norma principal es la Ley 2220.')],
  'Ley 2220 de 2022, arts. 87, 145 y 146', lib='L2220', d=3, b=3, f='comprension', r='Desde el 30 de diciembre de 2022: Ley 2220, no Ley 640.'),
 ],
 [C('¿Ante quién se concilia un conflicto con una entidad pública?', 'Ante un agente del Ministerio Público (procuradores judiciales para asuntos administrativos), con las partes representadas por apoderado.', 'Ley 2220, arts. 88 y 95'),
  C('¿Cuánto cuesta conciliar en la Procuraduría?', 'Nada: ante servidores públicos facultados la conciliación es gratuita.', 'Ley 2220, art. 8'),
  C('Cinco asuntos no conciliables en lo contencioso administrativo', 'Tributario, ejecutivo de contratos estatales, acción caducada, NyR con recursos pendientes, acto obtenido con fraude.', 'Ley 2220, art. 90'),
  C('¿En qué medios de control la conciliación es requisito de procedibilidad?', 'Nulidad y restablecimiento del derecho, reparación directa y controversias contractuales; y siempre que ambas partes sean entidades públicas.', 'Ley 2220, art. 92; CPACA, art. 161'),
  C('¿Cuándo es facultativa?', 'Ejecutivos distintos a los de la Ley 1551, cautelares patrimoniales, repetición y cuando demanda una entidad pública (salvo que la otra parte también lo sea).', 'Ley 2220, art. 93'),
  C('Demanda contencioso administrativa sin conciliación previa', 'Rechazo de plano (en las jurisdicciones ordinarias: inadmisión y se aporta al subsanar).', 'Ley 2220, arts. 71 y 92'),
  C('Cuatro formas de cumplir el requisito', 'Audiencia sin acuerdo; inasistencia; tres meses sin audiencia; improbación judicial del acuerdo.', 'Ley 2220, art. 94'),
  C('¿Hasta cuándo suspende la caducidad la solicitud?', 'Hasta lo primero: auto que imprueba ejecutoriado, constancias o tres meses. La prórroga no suspende.', 'Ley 2220, art. 96'),
  C('Agente oficioso en la conciliación', 'Actúa por abogado; si el interesado no ratifica en diez días desde la admisión, la solicitud se tiene por desistida y no presentada.', 'Ley 2220, arts. 98 y 100'),
  C('¿Dónde se radica la solicitud?', 'En la sede electrónica de la PGN; en físico solo si se acreditan barreras de acceso.', 'Res. PGN 035 de 2023, art. 2'),
  C('¿Es requisito la conciliación en lo laboral?', 'No. En familia sí (alimentos, custodia, unión marital…) y en civil en los declarativos.', 'Ley 2220, arts. 67, 68 y 69')])

# ---------------------------------------------------------------- M20
M20 = MOD('M20', '7', 'Conciliación extrajudicial II: trámite, audiencia, acta y aprobación judicial',
 'Admisión y citaciones, comité de conciliación de la entidad, audiencia virtual o presencial, inasistencia, constancias, plazo del trámite, remisión al juez y efectos del acuerdo',
 '#F4E6D7', 'mixto', [1, 7, 10, 11, 12, 13, 14],
 'Conocimiento esencial específico: Estatuto de Conciliación; funciones 11 y 12 (control de audiencias y citaciones)', 3,
 [L('M20l1', 'Admisión, citaciones y comunicaciones', '''
**Admitida la solicitud**, el procurador fija **fecha y hora** de la audiencia y ordena **comunicar a la Agencia Nacional de Defensa Jurídica del Estado** (art. 106, citado en la C-071 de 2024). El auto que fija la fecha debe tener como mínimo lo que exige ese artículo (Res. PGN 035, art. 6).

**Citar es tarea diaria del sustanciador (función 12):**
- El agente cita **por el medio más expedito** (art. 98, num. 3).
- Todas las actuaciones son **electrónicas** (art. 99). A las **entidades públicas** se les comunica al **buzón de notificaciones judiciales** del art. 197 del CPACA; el convocante debe dar un canal digital.
- Una comunicación electrónica se entiende **recibida** con el **acuse de recibo** o cuando se puede **constatar el acceso**, y eso se deja en el expediente.
- Puede citarse al **ordenador del gasto** de la entidad o a su delegado (art. 98, num. 5).

**Modalidad de la audiencia (Res. PGN 035):**

| Regla | Detalle |
|---|---|
| General: **virtual sincrónica** (art. 4) | Por Microsoft Teams, **grabada** en audio y video; la grabación va al expediente electrónico |
| Excepción: **presencial** (art. 5) | A solicitud **justificada** de un interviniente, con **no menos de cinco días** de antelación; el procurador la resuelve de plano y puede disponerla de oficio o mixta |

**Registro y archivo (funciones 13 y 14):** el expediente se forma y se guarda **íntegramente por medios electrónicos** (art. 99). Cada citación, acuse y constancia se incorpora.

> Para recordarlo: **admite, fija fecha y avisa a la Agencia; cita por el medio más rápido, al buzón judicial de la entidad, y guarda el acuse.**
''', rec='Auto de admisión: fecha, hora y comunicación a la ANDJE. Citación por el medio más expedito; entidades al buzón del art. 197 CPACA. Audiencia virtual grabada; presencial solo justificada y con 5 días de antelación.', trampa='Dar por citada a una entidad sin acuse de recibo ni constancia de acceso.', fuentes=['L2220', 'R035', 'C071']),
  L('M20l2', 'El comité de conciliación y la defensa de la entidad', '''
La entidad pública **no improvisa** en la audiencia: su apoderado lleva la **decisión del comité de conciliación**, que estudia si concilia o no y en qué términos. Las entidades concilian **por apoderado** (art. 89) con **facultad expresa** (art. 100); en el acta debe constar la voluntad de las partes expresada por **representantes con facultad para conciliar** (Res. PGN 035, art. 9).

**Lo que puede hacer el agente del Ministerio Público frente al comité (art. 98, num. 8):** pedirle que **reconsidere** su decisión, positiva o negativa, cuando haya:
1. **Alta probabilidad de condena**.
2. **Sentencias de unificación** o jurisprudencia reiterada sobre el tema.
3. Una fórmula que **comprometa la legalidad** o cause un **agravio injustificado**.

Si el comité mantiene su posición, debe **exponer sus razones**.

**Protección de los miembros del comité:** la sola decisión de conciliar no da lugar a investigaciones disciplinarias, fiscales ni a repetición (Ley 2220, art. 117).

**Plazo del comité:** **quince días** desde el recibo de la solicitud; la decisión se comunica en la audiencia con copia auténtica del acta o certificación con los fundamentos (Ley 2220, art. 119). El comité sesiona al menos dos veces al mes y decide por mayoría simple con quórum de tres miembros.

**La Agencia Nacional de Defensa Jurídica del Estado:** recibe la comunicación de la admisión para evaluar si participa; su ausencia no impide la audiencia.

> Para recordarlo: **el comité decide, el apoderado lo lleva por escrito, el procurador puede pedir que lo reconsidere y el comité, si insiste, explica por qué.**
''', rec='Reconsideración del comité: alta probabilidad de condena, sentencias de unificación o fórmula ilegal o injusta. Si insiste, motiva. Conciliar no es, por sí solo, causa de investigación.', trampa='Creer que el procurador puede ordenar al comité que concilie o imponer la fórmula.', fuentes=['L2220', 'R035', 'D1069C']),
  L('M20l3', 'La audiencia, la inasistencia y las constancias', '''
**Quién la dirige:** el agente del Ministerio Público, en forma **personal, directa e indelegable**; informa a las partes el objeto, alcance y límites de la conciliación, puede proponer **fórmulas**, hacer **audiencias privadas** con cada parte, pedir **pruebas** y apoyo técnico de la Dirección Nacional de Investigaciones Especiales, y **suspender** la audiencia (art. 98).

**Plazo del trámite:** la ley cuenta **tres meses** desde la solicitud. Si se vencen sin audiencia, el requisito se entiende cumplido (art. 94, num. 3). Las partes pueden **prorrogarlos de común acuerdo**, pero la caducidad deja de estar suspendida durante la prórroga (art. 96).

**Inasistencia (Res. PGN 035, art. 10):**

| Situación | Consecuencia |
|---|---|
| Una o ambas partes no asisten sin justificación previa por caso fortuito o fuerza mayor | No hay ánimo conciliatorio: trámite **fallido** y constancia del art. 105, num. 2 |
| La parte ausente, dentro de los **tres días** que se le dan, justifica y **manifiesta ánimo conciliatorio** | Se **revoca** la declaratoria y se fija **nueva fecha** |
| Constancia por inasistencia | Debe indicar las **excusas**, si las hubo (art. 94, num. 2) |

**Constancias:** si no hay acuerdo o el asunto no es conciliable, la constancia se envía al interesado por **correo institucional**, garantizando su autenticidad, **el mismo día de la audiencia** (Res. PGN 035, art. 8). Con ella se prueba que se agotó el requisito (art. 94, par.).

**El abogado que se niega sin justificación:** puede ordenarse la comparecencia del representante legal o de la persona natural y compulsar copias contra el abogado (art. 108, num. 4).

> Para recordarlo: **el procurador dirige sin delegar; si alguien falta, fallido y constancia, salvo que en tres días justifique y quiera conciliar.**
''', rec='Audiencia: personal e indelegable. Inasistencia sin justificar: fallido y constancia (num. 2 del art. 105); tres días para justificar. Constancia de no acuerdo: el mismo día, por correo institucional.', trampa='Dejar que el sustanciador dirija la audiencia porque el procurador está ocupado.', fuentes=['L2220', 'R035']),
  L('M20l4', 'Acta, aprobación judicial y efectos', '''
**Si hay acuerdo** (total o parcial), se levanta el **acta** con la voluntad expresa de las partes, y el procurador la **remite con el expediente al juez o corporación competente** dentro de los **tres días** siguientes a la audiencia (Ley 2220, art. 113), que la Res. PGN 035 (art. 9, mod. Res. 333 de 2024) precisa como **días hábiles** y por **medios electrónicos**.

**Ya no se envía a la Contraloría:** la sentencia **C-071 de 2024** declaró inexequibles el concepto previo de la Contraloría y su facultad de apelar.

**La decisión del juez (art. 113):**

| Punto | Regla |
|---|---|
| Plazo | **Dos meses**, prorrogables **una vez** hasta por dos meses para practicar pruebas; términos perentorios |
| Recursos | El auto que **aprueba o imprueba** es apelable por las **partes** y el **Ministerio Público** |
| Aprobación parcial | **No**, salvo que las partes lo acepten expresamente |
| Si imprueba | No hace tránsito a cosa juzgada; el requisito de procedibilidad queda cumplido (art. 94, num. 4) y la suspensión de la caducidad termina con la ejecutoria (art. 96) |
| Si aprueba | El acta y el auto aprobatorio ejecutoriado **hacen tránsito a cosa juzgada** y **prestan mérito ejecutivo**. Si se concilió sobre un acto particular, el acto queda **revocado o modificado** (art. 89) |

**El agente frente a un acuerdo lesivo:** debe velar porque no afecte el **patrimonio público**, el orden jurídico ni los derechos fundamentales, y porque tenga **respaldo probatorio** (art. 95). Si las pruebas no sostienen lo que la entidad ofrece, pide pruebas o no avala la fórmula; el juez aplica después los principios especiales del art. 91.

**El sustanciador:** proyecta el oficio de remisión, controla el término de tres días hábiles (función 7), registra la actuación (13) y recibe la notificación del auto del juez (10).

> Para recordarlo: **acuerdo → acta → juez en tres días hábiles → aprueba (cosa juzgada y mérito ejecutivo) o imprueba (sin cosa juzgada). La Contraloría ya no conceptúa.**
''', rec='Acta al juez en 3 días (hábiles, según la Res. 035). Juez: 2 meses + 1 prórroga de 2 para pruebas. Apelan partes y MP. Aprobado: cosa juzgada y mérito ejecutivo. Improbado: sin cosa juzgada.', trampa='Seguir enviando el acta a la Contraloría para concepto previo, regla que la Corte retiró en 2024.', fuentes=['L2220', 'C071', 'R035']),
 ],
 T('Conciliación extrajudicial II', T('!Citar', 'Admisión: fecha y aviso a la ANDJE', 'Medio más expedito', 'Entidades: buzón art. 197 CPACA', 'Acuse o constancia de acceso'),
   T('!Comité', 'Decide si concilia', 'Apoderado con facultad expresa', 'Reconsideración a pedido del MP'),
   T('!Audiencia', 'Virtual grabada; presencial justificada (5 días)', 'Personal e indelegable', 'Inasistencia: fallido, 3 días para justificar', 'Constancia el mismo día'),
   T('!Juez', 'Acta en 3 días hábiles', '2 meses + 1 prórroga', 'Aprueba: cosa juzgada y mérito ejecutivo', 'Imprueba: sin cosa juzgada', 'Sin Contraloría (C-071/24)')),
 [
 MQ('M20q01', 'El procurador judicial II de Bogotá admitió una solicitud de conciliación por reparación directa contra el Ministerio de Transporte, entidad del orden nacional, por los daños de una obra. Le pide al sustanciador proyectar el auto que fija la fecha. El sustanciador tiene a mano el modelo del despacho y revisa a quién debe comunicarse la admisión, además de las partes.',
   'De acuerdo con el artículo 106 de la Ley 2220 de 2022, el auto de admisión debe ordenar comunicar a',
  ('la Agencia Nacional de Defensa Jurídica del Estado, porque la ley ordena comunicarle la admisión de la solicitud de conciliación', 'Correcto. Art. 106 (C-071 de 2024).'),
  [('la Contraloría General de la República, para que emita concepto obligatorio sobre la fórmula antes de fijar la fecha de audiencia', 'Norma retirada: la Corte declaró inexequible el concepto de la Contraloría en el art. 113.'),
   ('el juez administrativo de reparto, porque el juez debe autorizar la audiencia antes de que el procurador cite a las partes', 'Trámite inexistente: el juez interviene después, para aprobar.'),
   ('la oficina de control interno del ministerio, porque debe auditar el comité de conciliación antes de que este decida', 'Competencia ajena.')],
  'Ley 2220 de 2022, art. 106; sentencia C-071 de 2024', lib='C071', d=2, b=2, f='quien', r='Admitida la solicitud: se comunica a la Agencia Nacional de Defensa Jurídica del Estado.'),

 MQ('M20q02', 'El sustanciador de la Procuraduría Judicial I Administrativa de Bucaramanga debe citar a la audiencia al municipio de Girón, convocado en una conciliación. En el expediente hay tres datos: el correo personal del alcalde que aparece en una tarjeta, el correo del jefe jurídico que escribió el convocante y el buzón de notificaciones judiciales que el municipio publica en su página.',
   'De acuerdo con el artículo 99 de la Ley 2220 de 2022, que regula el uso de medios electrónicos en el trámite, la citación al municipio debe enviarse',
  ('al buzón de notificaciones judiciales de la entidad del artículo 197 del CPACA, por ser una entidad pública convocada', 'Correcto. Art. 99, par. 1.'),
  [('al correo personal del alcalde, porque es el representante legal del municipio y la citación debe llegarle a él directamente', 'Las entidades se citan en su buzón de notificaciones judiciales.'),
   ('al correo del jefe jurídico que indicó el convocante, porque el convocante es quien debe informar el canal de la parte convocada', 'El convocante da su canal; la entidad se cita en el buzón del art. 197.'),
   ('por correo certificado a la dirección física de la alcaldía, porque las citaciones a entidades públicas deben ir en papel', 'La regla es electrónica.')],
  'Ley 2220 de 2022, art. 99, par. 1; Ley 1437 de 2011, art. 197', lib='L2220', d=2, b=3, f='quesigue', r='Entidad pública: se cita al buzón de notificaciones judiciales (art. 197 CPACA).'),

 MQ('M20q03', 'El sustanciador envió por correo la citación a una empresa de servicios públicos convocada. El sistema no devolvió acuse de recibo, pero al día siguiente la abogada de la empresa respondió ese mismo correo pidiendo copia de los anexos de la solicitud. Ahora el procurador pregunta si la empresa puede darse por enterada de la citación.',
   'De acuerdo con el artículo 99 de la Ley 2220 de 2022, la comunicación electrónica se entiende recibida',
  ('cuando se puede constatar por otro medio el acceso del destinatario, como ocurre con la respuesta, y de ello se deja constancia', 'Correcto. Art. 99: acuse de recibo o constatación del acceso.'),
  [('solo con el acuse de recibo automático del servidor de correo, de modo que el despacho debe repetir el envío hasta obtenerlo', 'La ley admite también constatar el acceso por otro medio.'),
   ('solo cuando la empresa la confirme por escrito firmado por su representante legal y radicado en la sede de la Procuraduría', 'Requisito inventado.'),
   ('desde el momento del envío, aunque no haya acuse ni respuesta, porque el envío electrónico se presume siempre recibido', 'Sin acuse ni constatación no se entiende recibida.')],
  'Ley 2220 de 2022, art. 99', lib='L2220', d=2, b=3, f='quepasa', r='Recibida: acuse de recibo o acceso constatado, con constancia en el expediente.'),

 MQ('M20q04', 'En la Procuraduría Judicial I Administrativa de Tunja se fijó una audiencia de conciliación entre una docente y la secretaría de educación. Ninguna parte pidió nada especial sobre la modalidad. El sustanciador debe proyectar la citación y anotar en la agenda del despacho cómo se hará la audiencia de ese caso.',
   'De acuerdo con el artículo 4 de la Resolución PGN 035 de 2023, por regla general la audiencia se realiza',
  ('de forma no presencial sincrónica por la herramienta de la entidad, con grabación de audio y video que se incorpora al expediente', 'Correcto. Res. 035, art. 4.'),
  [('de forma presencial en la sede del despacho, porque la virtualidad solo procede cuando una de las partes la pide de manera justificada', 'Invierte la regla y la excepción.'),
   ('por escrito, con intercambio de memoriales entre las partes, porque la Ley 2220 suprimió las audiencias de conciliación', 'Falso: la audiencia existe.'),
   ('de forma virtual, pero sin grabación, porque la confidencialidad de la conciliación impide grabar lo que dicen las partes', 'La resolución exige grabarla.')],
  'Resolución PGN 035 de 2023, art. 4', lib='R035', d=1, b=2, f='quien', r='Regla general: audiencia virtual sincrónica y grabada.'),

 MQ('M20q05', 'Una audiencia virtual está fijada para el miércoles 14 de julio de 2027. El lunes 12 de julio el apoderado del convocante, que vive cerca de la sede, pide que se haga presencial porque «prefiere el trato personal». No alega ningún problema de conectividad ni otra razón. El procurador pide al sustanciador proyectar la decisión.',
   'De acuerdo con el artículo 5 de la Resolución PGN 035 de 2023, que regula la audiencia presencial por excepción, la petición del apoderado',
  ('no cumple, porque debió presentarse con al menos cinco días de antelación y justificarse, aunque el procurador puede disponerla de oficio', 'Correcto. Res. 035, art. 5.'),
  [('debe aceptarse, porque cualquier interviniente tiene derecho a escoger la modalidad presencial hasta el mismo día de la audiencia', 'Exige antelación y justificación.'),
   ('debe aceptarse, porque el apoderado vive cerca de la sede y eso basta para justificar la presencialidad de toda la audiencia', 'Dato de relleno; la preferencia no es justificación.'),
   ('debe remitirse al Procurador Delegado para la Conciliación Administrativa, que es el único que decide la modalidad', 'La resuelve de plano el procurador de conocimiento.')],
  'Resolución PGN 035 de 2023, art. 5', lib='R035', d=3, b=4, f='cuando', r='Presencial: pedida con 5 días de antelación y justificada; el procurador decide de plano.'),

 MQ('M20q06', 'El procurador judicial I de Barrancabermeja tiene programadas a la misma hora una audiencia de conciliación y una diligencia ante un tribunal. Le sugiere al sustanciador, que conoce bien el expediente, que «abra y dirija la audiencia» de conciliación y que luego él firma el acta. El sustanciador lleva el control de audiencias del despacho.',
   'De acuerdo con el artículo 98 de la Ley 2220 de 2022, que fija las atribuciones del agente del Ministerio Público, lo correcto es que el sustanciador',
  ('advierta que la audiencia la dirige el agente en forma personal e indelegable, y proponga reprogramarla en la agenda del despacho', 'Correcto. Art. 98, num. 4; funciones 11 y 12.'),
  [('dirija la audiencia, porque el procurador puede delegar la conducción en un servidor del despacho que conozca el caso', 'La dirección es indelegable.'),
   ('dirija la audiencia, pero sin proponer fórmulas de arreglo, porque así el acta que firme después el procurador será válida', 'Sigue siendo una delegación prohibida.'),
   ('instale la audiencia y la suspenda de inmediato, porque cualquier servidor del despacho puede suspenderla por razones de agenda', 'La suspensión también es atribución del agente.')],
  'Ley 2220 de 2022, art. 98, num. 4', lib='L2220', d=2, b=3, f='quien', r='La audiencia la dirige el agente del MP: personal e indelegable.'),

 MQ('M20q07', 'En una conciliación contra un hospital departamental por la deuda de unos servicios, el apoderado del hospital dice en la audiencia que no puede comprometer el pago porque no sabe si hay disponibilidad presupuestal. El procurador nota que sin esa información la fórmula queda en el aire. El sustanciador toma nota para la siguiente sesión.',
   'De acuerdo con el artículo 98 de la Ley 2220 de 2022, que fija las atribuciones del agente del Ministerio Público, una medida que puede adoptar es',
  ('citar al ordenador del gasto del hospital o a su delegado, porque la ley le da esa atribución para que el acuerdo sea viable', 'Correcto. Art. 98, num. 5.'),
  [('ordenar al tesorero del hospital que expida la disponibilidad presupuestal, porque el procurador es quien dirige la audiencia', 'Extralimitación: no ordena actos de gestión de la entidad.'),
   ('dar por fallida la audiencia, porque el apoderado que no conoce el presupuesto carece de facultad para conciliar', 'Atajo: antes puede citar al ordenador del gasto.'),
   ('pedir a la Contraloría un certificado de disponibilidad, porque el control fiscal incluye certificar recursos de la entidad', 'Competencia ajena.')],
  'Ley 2220 de 2022, art. 98, num. 5', lib='L2220', d=2, b=3, f='mejor', r='El procurador puede citar al ordenador del gasto.'),

 MQ('M20q08', 'El comité de conciliación de una alcaldía decidió no conciliar la reliquidación de unas horas extras de los bomberos, aunque el Consejo de Estado tiene sentencia de unificación sobre el tema y en casos idénticos el municipio ha sido condenado con intereses. El procurador judicial considera que la negativa expone el patrimonio del municipio.',
   'De acuerdo con el artículo 98 de la Ley 2220 de 2022, que regula las atribuciones del agente frente al comité, la actuación más ajustada del procurador es',
  ('pedir al comité que reconsidere su decisión ante la sentencia de unificación y, si este la mantiene, que exponga sus razones', 'Correcto. Art. 98, num. 8.'),
  [('ordenar al comité que concilie, porque la sentencia de unificación obliga a la entidad a aceptar la fórmula del procurador', 'Extralimitación: el agente pide reconsiderar, no ordena.'),
   ('expedir de una vez la constancia de no acuerdo, porque la decisión del comité es definitiva y no admite ninguna revisión', 'Inacción: la ley le da la herramienta de la reconsideración.'),
   ('compulsar copias para que se investigue disciplinariamente a los miembros del comité por no aceptar la conciliación propuesta', 'Desproporcionado y sin base: primero la reconsideración.')],
  'Ley 2220 de 2022, art. 98, num. 8', lib='L2220', d=3, b=5, f='mejor', r='Sentencia de unificación y negativa del comité: el agente pide reconsideración.'),

 MQ('M20q09', 'Los miembros del comité de conciliación de una gobernación dudan en aprobar una fórmula razonable para pagar una condena casi segura, porque temen que la Contraloría o la oficina de control disciplinario los investigue «por haber entregado dinero público». El apoderado de la gobernación lo comenta con el procurador antes de la audiencia.',
   'De acuerdo con el artículo 117 de la Ley 2220 de 2022, sobre ese temor es correcto afirmar que',
  ('la sola decisión de conciliar no da lugar a investigaciones disciplinarias, fiscales ni a repetición contra los miembros del comité', 'Correcto. Ley 2220, art. 117.'),
  [('el temor es fundado, porque toda conciliación que implique pagar dinero público genera responsabilidad fiscal de los miembros del comité', 'Contradice la protección legal.'),
   ('los miembros del comité quedan protegidos solo si el procurador firma también la decisión del comité de conciliación', 'Requisito inventado.'),
   ('el temor es fundado, porque la Ley 640 de 2001 ordenaba abrir investigación cada vez que una entidad pública conciliaba', 'Norma vieja usada como razón falsa.')],
  'Ley 2220 de 2022, art. 117', lib='L2220', d=2, b=3, f='quepasa', r='Conciliar, por sí solo, no es causa de investigación.'),

 MQ('M20q10', 'Instalada la audiencia, el apoderado del departamento convocado informa que el comité de conciliación todavía no ha sesionado sobre el caso y que, por eso, no trae ninguna decisión ni tiene instrucción para conciliar. Faltan cinco semanas para que se cumplan los tres meses desde la solicitud. El convocante pide que se declare fallida de una vez.',
   'De acuerdo con los artículos 96 y 98 de la Ley 2220 de 2022, la actuación más ajustada del procurador es',
  ('suspender la audiencia y fijar nueva fecha dentro del plazo, para que el apoderado comparezca con la decisión del comité', 'Correcto. Art. 98, num. 10, y art. 96.'),
  [('declararla fallida por inasistencia, porque un apoderado sin decisión del comité equivale a una parte que no asistió', 'El apoderado asistió; hay una salida que preserva la conciliación.'),
   ('aprobar el acuerdo que proponga el convocante, porque la entidad no se opuso y su silencio en la audiencia se entiende como aceptación', 'No hay aceptación tácita en la conciliación.'),
   ('fijar nueva fecha para dentro de cuatro meses, porque las partes siempre pueden extender el trámite sin ningún efecto', 'Supera el plazo y, sin prórroga acordada, cesa la suspensión.')],
  'Ley 2220 de 2022, arts. 96 y 98, num. 10', lib='L2220', d=3, b=4, f='mejor', r='Si falta la decisión del comité: suspender y nueva fecha dentro de los tres meses.'),

 MQ('M20q11', 'La secretaria técnica del comité de conciliación de un instituto descentralizado recibió el 1 de septiembre la citación a una audiencia fijada para el 30 de septiembre. Pregunta al sustanciador de la Procuraduría, que la llama para confirmar asistencia, con qué plazo cuenta el comité para estudiar el caso.',
   'Según el artículo 119 de la Ley 2220 de 2022, el comité decide sobre la procedencia de la conciliación',
  ('dentro de los quince días siguientes al recibo de la solicitud, y lleva a la audiencia el acta o certificación con sus fundamentos', 'Correcto. Ley 2220, art. 119.'),
  [('dentro de los tres meses que dura el trámite, porque el comité puede decidir hasta el mismo día de la audiencia sin tener un plazo propio', 'La ley fija un plazo propio de quince días.'),
   ('dentro de los diez días hábiles siguientes a la audiencia, porque primero se escucha la propuesta del convocante', 'Invierte el orden: la decisión se lleva a la audiencia.'),
   ('dentro de los cinco días siguientes a la citación, porque ese es el término para pedir la audiencia presencial', 'Confunde dos reglas distintas.')],
  'Ley 2220 de 2022, art. 119', lib='L2220', d=2, b=2, f='cuando', r='Comité: quince días desde el recibo de la solicitud para decidir.'),

 MQ('M20q12', 'La Agencia Nacional de Defensa Jurídica del Estado fue comunicada de la admisión de una conciliación contra un ministerio, pero el día de la audiencia no se conecta ni envía ningún escrito. El apoderado del ministerio asiste con la decisión del comité. El convocante pregunta si la audiencia puede seguir sin la Agencia.',
   'De acuerdo con el artículo 106 de la Ley 2220 de 2022, frente a la ausencia de la Agencia lo correcto es',
  ('continuar la audiencia, porque a la Agencia se le comunica la admisión para que evalúe si participa, y su ausencia no la impide', 'Correcto. Art. 106 (C-071 de 2024).'),
  [('suspender la audiencia hasta que la Agencia se pronuncie, porque su concepto es obligatorio en las conciliaciones con ministerios', 'No hay concepto obligatorio de la Agencia.'),
   ('declarar fallida la audiencia por inasistencia de una parte, porque la Agencia es parte convocada en todos los asuntos nacionales', 'La Agencia no es parte por la sola comunicación.'),
   ('remitir el expediente a la Agencia para que ella dirija la audiencia, porque es la que defiende los intereses de la Nación', 'Competencia ajena: la dirige el agente del MP.')],
  'Ley 2220 de 2022, art. 106; sentencia C-071 de 2024', lib='C071', d=2, b=3, f='quesigue', r='La Agencia se comunica; su participación es su decisión.'),

 MQ('M20q13', 'A la audiencia virtual de conciliación entre un comerciante y una alcaldía se conectan el procurador y el apoderado de la alcaldía, pero el apoderado del convocante no se conecta ni ha enviado antes ninguna excusa. El sustanciador espera el tiempo prudencial e informa al procurador. Este pide proyectar lo que corresponde.',
   'De acuerdo con el artículo 10 de la Resolución PGN 035 de 2023, ante la inasistencia sin justificación previa corresponde',
  ('declarar fallido el trámite por falta de ánimo conciliatorio y ordenar la constancia, dando a la parte ausente tres días para justificar', 'Correcto. Res. 035, art. 10; Ley 2220, art. 94, num. 2.'),
  [('fijar de inmediato una nueva fecha, porque la primera inasistencia del convocante no produce ningún efecto en el trámite', 'Sin justificación se declara fallido.'),
   ('archivar la solicitud como desistida y no presentada, porque quien convoca y no asiste pierde el derecho a demandar', 'Confunde inasistencia con desistimiento; se expide constancia.'),
   ('celebrar la audiencia solo con la alcaldía y aprobar la fórmula que esta proponga, porque la parte ausente acepta lo que se decida allí', 'Sin las dos partes no hay acuerdo.')],
  'Resolución PGN 035 de 2023, art. 10; Ley 2220 de 2022, art. 94, num. 2', lib='R035', d=1, b=3, f='quesigue', r='Inasistencia sin excusa previa: fallido, constancia y tres días para justificar.'),

 MQ('M20q14', 'En el caso anterior, dos días después de la audiencia el apoderado del comerciante envía la incapacidad médica que tuvo ese día por una cirugía de urgencia y manifiesta por escrito que su cliente quiere conciliar. El procurador había declarado fallido el trámite y ordenado la constancia, que aún no se ha usado para demandar.',
   'De acuerdo con el artículo 10 de la Resolución PGN 035 de 2023, frente a ese escrito lo que corresponde es',
  ('revocar la declaratoria de fallido y fijar nueva fecha, porque justificó dentro de los tres días y manifestó ánimo conciliatorio', 'Correcto. Res. 035, art. 10.'),
  [('mantener la declaratoria, porque la justificación por caso fortuito o fuerza mayor solo vale si se presenta antes de la audiencia', 'La resolución da tres días posteriores para justificar.'),
   ('mantener la declaratoria y anexar la excusa a la constancia, porque una vez ordenada la constancia el trámite no puede reabrirse', 'Con ánimo conciliatorio la resolución ordena revocar.'),
   ('exigir que radique una nueva solicitud de conciliación, porque la primera quedó terminada con la constancia de inasistencia', 'Trámite innecesario: se revoca y se fija nueva fecha.')],
  'Resolución PGN 035 de 2023, art. 10', lib='R035', d=3, b=4, f='contrastado', r='Justificó en tres días y quiere conciliar: se revoca el fallido y se fija nueva fecha.'),

 MQ('M20q15', 'Una alcaldía no asistió a la audiencia. Dentro de los tres días siguientes, su apoderado envía un escrito: explica que no se conectó por una falla eléctrica general en el edificio, pero agrega que el comité ya decidió no conciliar y que «no tiene caso» otra fecha. El convocante pide la constancia para demandar.',
   'De acuerdo con el artículo 94 de la Ley 2220 de 2022 y el artículo 10 de la Resolución PGN 035 de 2023, lo que corresponde es',
  ('mantener la constancia de inasistencia indicando la excusa presentada, porque la entidad no manifestó ánimo conciliatorio', 'Correcto. Sin ánimo conciliatorio no se revoca; la constancia indica las excusas (art. 94, num. 2).'),
  [('revocar la declaratoria y fijar nueva fecha, porque la falla eléctrica es fuerza mayor y basta la excusa para reabrir el trámite', 'Falta el ánimo conciliatorio que exige la resolución.'),
   ('expedir constancia de no acuerdo como si la audiencia se hubiera celebrado, porque la alcaldía ya dijo que no concilia', 'La audiencia no se celebró: la constancia es por inasistencia.'),
   ('negar la constancia hasta que la alcaldía asista, porque sin la audiencia el convocante no puede acreditar el requisito', 'La inasistencia también cumple el requisito.')],
  'Ley 2220 de 2022, art. 94, num. 2; Resolución PGN 035 de 2023, art. 10', lib='R035', d=3, b=5, f='contrastado', r='Excusa sin ánimo conciliatorio: constancia con la excusa, sin nueva fecha.'),

 MQ('M20q16', 'Terminó sin acuerdo, a las 4:30 p. m., una audiencia virtual de conciliación por reparación directa. El procurador firmó la constancia y le pide al sustanciador que la envíe. El sustanciador piensa dejarla para el día siguiente, porque «hay tres días» y quiere agruparla con otros envíos del despacho.',
   'De acuerdo con el artículo 8 de la Resolución PGN 035 de 2023, la constancia de no acuerdo debe remitirse',
  ('al interesado por el correo institucional, garantizando su autenticidad, en la misma fecha en que se realizó la audiencia', 'Correcto. Res. 035, art. 8.'),
  [('dentro de los tres días hábiles siguientes, porque ese es el término general que tiene el despacho para remitir los documentos', 'Los tres días hábiles son para remitir el acta de acuerdo al juez.'),
   ('al juez administrativo de reparto, porque es el juez quien la entrega al convocante cuando este presente su demanda', 'La constancia se entrega al interesado.'),
   ('solo cuando el interesado la pida por escrito, porque la constancia se expide a solicitud de parte y no de oficio', 'La resolución ordena remitirla el mismo día.')],
  'Resolución PGN 035 de 2023, art. 8', lib='R035', d=1, b=2, f='cuando', r='Constancia de no acuerdo: el mismo día, por correo institucional.'),

 MQ('M20q17', 'El jueves 12 de agosto de 2027 la Procuraduría Judicial II Administrativa de Bucaramanga celebró una audiencia en la que la gobernación y un contratista llegaron a un acuerdo total. El procurador le pide al sustanciador remitir el acta y el expediente al tribunal y anotar el vencimiento del término en el control de términos.',
   'Al contar los tres días hábiles del artículo 9 de la Resolución PGN 035 de 2023, con los festivos de 2027, el último día para remitir es',
  ('el miércoles 18 de agosto, porque el término corre desde el día siguiente a la audiencia y el lunes 16 de agosto es festivo', 'Correcto. 13, 17 y 18 de agosto.'),
  [('el lunes 16 de agosto, porque los tres días se cuentan como calendario desde la audiencia, incluido el fin de semana', 'Son días hábiles y el 16 es festivo.'),
   ('el martes 17 de agosto, porque el término empieza a contarse el mismo día de la audiencia en que se firmó el acta del acuerdo', 'El día de la audiencia no se cuenta.'),
   ('el viernes 20 de agosto, porque al término de tres días se le suman dos días de distancia para remitir al tribunal', 'Días de distancia inventados.')],
  'Resolución PGN 035 de 2023, art. 9; Ley 2220 de 2022, art. 113', lib='R035', d=3, b=4, f='calculo', r='Acta de acuerdo al juez: tres días hábiles.'),

 MQ('M20q18', 'El jueves 14 de octubre de 2027 se firmó un acuerdo parcial entre un municipio y una asociación de vendedores. El procurador viaja el viernes y le pide al sustanciador dejar remitida el acta con el expediente al juez competente sin que se venza el término, mientras él firma electrónicamente desde donde esté.',
   'Al contar los tres días hábiles del artículo 9 de la Resolución PGN 035 de 2023, con los festivos de 2027, el último día para remitir es',
  ('el miércoles 20 de octubre, porque se cuentan el viernes 15, el martes 19 y el miércoles 20, ya que el lunes 18 es festivo', 'Correcto. 18 de octubre de 2027 es festivo.'),
  [('el martes 19 de octubre, porque se cuentan el viernes 15, el lunes 18 y el martes 19 como días hábiles para la remisión al juez', 'El 18 de octubre de 2027 es festivo.'),
   ('el lunes 18 de octubre, porque el acuerdo parcial se remite en menos tiempo que el acuerdo total para no retrasar al juez', 'No hay un plazo distinto para el acuerdo parcial.'),
   ('el viernes 22 de octubre, porque el término se suspende los días en que el procurador está de viaje fuera de su sede', 'El viaje no suspende el término.')],
  'Resolución PGN 035 de 2023, art. 9; Ley 2220 de 2022, art. 113', lib='R035', d=3, b=4, f='calculo', r='Tres días hábiles desde el día siguiente; descuente festivos.'),

 MQ('M20q19', 'El sustanciador encuentra en el equipo del despacho una plantilla de 2023 para remitir las actas de acuerdo: el oficio va dirigido al juez y, con copia, a la Contraloría General «para su concepto previo dentro de los treinta días». El procurador le pide actualizar la plantilla antes de usarla en un acuerdo de esta semana.',
   'De acuerdo con la sentencia C-071 de 2024 y la Resolución PGN 333 de 2024, la plantilla debe quedar dirigida',
  ('solo al juez o corporación competente, porque la Corte retiró la remisión a la Contraloría para concepto previo', 'Correcto. C-071 de 2024; Res. 333 de 2024.'),
  [('al juez y a la Contraloría, porque el concepto fiscal previo sigue siendo obligatorio en las conciliaciones de cualquier cuantía', 'Norma retirada por la Corte.'),
   ('a la Contraloría, porque es ella la que remite luego el acta al juez con su concepto sobre el patrimonio público', 'Invierte el trámite y usa una regla inexequible.'),
   ('al juez y a la Contraloría solo si el acuerdo supera cinco mil salarios mínimos, porque en esos casos el concepto es obligatorio', 'Ese inciso fue declarado inexequible.')],
  'Ley 2220 de 2022, art. 113; sentencia C-071 de 2024; Resolución PGN 333 de 2024', lib='C071', d=1, b=2, f='quien', r='El acta va al juez; la Contraloría ya no conceptúa.'),

 MQ('M20q20', 'Un juez administrativo aprobó mediante auto ejecutoriado el acuerdo por el cual un municipio se obligó a pagar a un contratista 80 millones de pesos el 30 de junio. Llegó la fecha y el municipio no pagó. El contratista llama a la Procuraduría y pregunta si debe empezar un proceso ordinario para que le reconozcan la deuda.',
   'De acuerdo con el artículo 113 de la Ley 2220 de 2022, que regula la aprobación judicial y sus efectos, la orientación correcta es que',
  ('el acta y el auto aprobatorio ejecutoriado prestan mérito ejecutivo, de modo que puede cobrar directamente la obligación', 'Correcto. Art. 113: mérito ejecutivo y cosa juzgada.'),
  [('debe iniciar un proceso ordinario, porque el acuerdo conciliatorio solo reconoce la deuda y no permite cobrarla por la vía ejecutiva', 'El acuerdo aprobado presta mérito ejecutivo.'),
   ('debe pedir al procurador que obligue al municipio a pagar, porque el agente del Ministerio Público vigila el cumplimiento del acuerdo', 'Competencia ajena: el cobro es judicial.'),
   ('debe pedir una nueva conciliación, porque el incumplimiento del acuerdo lo deja sin efectos y las partes vuelven al punto inicial', 'El acuerdo hace tránsito a cosa juzgada.')],
  'Ley 2220 de 2022, art. 113', lib='L2220', d=2, b=3, f='quepasa', r='Acuerdo aprobado: cosa juzgada y mérito ejecutivo.'),

 MQ('M20q21', 'Un tribunal improbó, por falta de pruebas del daño, el acuerdo al que llegaron una familia y la Policía por reparación directa, y el auto quedó ejecutoriado. El abogado de la familia pregunta tres cosas: si el asunto quedó cerrado, si debe conciliar de nuevo antes de demandar y hasta cuándo estuvo suspendida la caducidad.',
   'De acuerdo con los artículos 94, 96 y 113 de la Ley 2220 de 2022, sobre las tres preguntas del abogado, la respuesta correcta es que',
  ('la improbación no hace tránsito a cosa juzgada, el requisito quedó cumplido y la suspensión terminó con la ejecutoria del auto', 'Correcto. Arts. 113, 94, num. 4, y 96, num. 1.'),
  [('la improbación hace tránsito a cosa juzgada, de modo que la familia ya no puede demandar por los mismos hechos', 'La improbación no hace tránsito a cosa juzgada.'),
   ('la familia debe conciliar de nuevo antes de demandar, porque la conciliación improbada no cumple el requisito de procedibilidad exigido', 'El art. 94, num. 4, la tiene por cumplida.'),
   ('la caducidad siguió suspendida hasta la sentencia del proceso, porque la improbación reabre el término para conciliar', 'La suspensión terminó con la ejecutoria.')],
  'Ley 2220 de 2022, arts. 94, 96 y 113', lib='L2220', d=3, b=4, f='quepasa', r='Improbado: sin cosa juzgada, requisito cumplido, la suspensión cesa con la ejecutoria.'),

 MQ('M20q22', 'Un juez administrativo aprobó un acuerdo en el que una ESE pagaría a una clínica una suma que el procurador considera superior a lo probado. El procurador judicial quiere controvertir la decisión. Un compañero sostiene que solo las partes pueden recurrir y que la Contraloría es la única autoridad que puede apelar por el patrimonio público.',
   'De acuerdo con el artículo 113 de la Ley 2220 de 2022 y la sentencia C-071 de 2024, el auto que aprueba el acuerdo',
  ('puede ser apelado por las partes y por el Ministerio Público, de modo que el procurador judicial sí puede recurrirlo', 'Correcto. Art. 113; la C-071 retiró la legitimación de la Contraloría.'),
  [('solo puede ser apelado por la Contraloría, porque es la autoridad encargada de proteger el patrimonio público en estos acuerdos', 'Esa legitimación fue declarada inexequible.'),
   ('no admite recursos, porque el auto que aprueba una conciliación hace tránsito a cosa juzgada desde que se profiere', 'Es apelable; la cosa juzgada llega con la ejecutoria.'),
   ('solo puede ser apelado por la ESE, porque es la única que paga y por tanto la única que puede alegar un perjuicio', 'El Ministerio Público también puede apelar.')],
  'Ley 2220 de 2022, art. 113; sentencia C-071 de 2024', lib='C071', d=2, b=3, f='quien', r='Apelan el auto que aprueba o imprueba: las partes y el Ministerio Público.'),

 MQ('M20q23', 'En un acuerdo conciliatorio un departamento se comprometió a pagar a un contratista dos conceptos: el saldo de obra, bien probado, y unos intereses de mora sin soporte. El juez considera aprobable el saldo pero no los intereses y piensa aprobar solo el saldo. Las partes no han dicho nada sobre una aprobación parcial.',
   'De acuerdo con el artículo 113 de la Ley 2220 de 2022, que regula la aprobación judicial de los acuerdos, la aprobación de solo una parte del acuerdo',
  ('no procede, salvo que las partes la acepten expresamente, porque la ley no permite la aprobación parcial sin esa aceptación', 'Correcto. Art. 113.'),
  [('procede siempre, porque el juez puede separar lo probado de lo no probado y aprobar lo que se ajuste a la legalidad', 'Regla general equivocada: se requiere aceptación expresa.'),
   ('procede si el procurador lo pide en el oficio de remisión, porque el Ministerio Público representa en ese trámite el interés de las partes', 'El procurador no sustituye la voluntad de las partes.'),
   ('procede y además obliga a pagar los intereses en un proceso posterior, porque lo improbado se cobra por vía ejecutiva', 'Lo improbado no presta mérito ejecutivo.')],
  'Ley 2220 de 2022, art. 113', lib='L2220', d=3, b=4, f='quepasa', r='Aprobación parcial: solo con aceptación expresa de las partes.'),

 MQ('M20q24', 'En la audiencia, el apoderado de un municipio ofrece pagar a un constructor el 100 % de lo pedido, más intereses, por unas obras adicionales. En el expediente no hay actas de recibo, ni interventoría, ni prueba de que las obras se ejecutaron. El constructor acepta de inmediato. El procurador analiza qué hacer antes de dejar constancia de un acuerdo.',
   'De acuerdo con los artículos 95 y 98 de la Ley 2220 de 2022, la actuación más ajustada del procurador es',
  ('pedir las pruebas que soporten la obra antes de avalar el acuerdo, porque debe tener respaldo probatorio y no lesionar el patrimonio', 'Correcto. Arts. 95 y 98, num. 6.'),
  [('dejar constancia del acuerdo, porque si las dos partes están de acuerdo el procurador no puede oponerse a la fórmula', 'Inacción: el agente vela por el patrimonio público y la prueba.'),
   ('dejar constancia del acuerdo y advertir al juez, porque al juez le corresponde valorar las pruebas del acuerdo y no al Ministerio Público', 'Misma salida que la anterior: el deber de velar es también del agente.'),
   ('declarar nulo el ofrecimiento del municipio, porque el procurador puede anular los actos que comprometen el presupuesto', 'Extralimitación.')],
  'Ley 2220 de 2022, arts. 95 y 98, num. 6', lib='L2220', d=3, b=5, f='mejor', r='Acuerdo sin respaldo probatorio: el agente pide pruebas; no lo avala así.'),

 MQ('M20q25', 'En una conciliación por la ocupación de un predio para una vía, la entidad y el propietario no se ponen de acuerdo en el valor del terreno: cada uno trae un avalúo muy distinto. El procurador considera que necesita un análisis técnico independiente para orientar una fórmula y no tiene peritos propios en el despacho.',
   'De acuerdo con el artículo 98 de la Ley 2220 de 2022, una herramienta con la que cuenta el procurador es',
  ('solicitar apoyo técnico a la Dirección Nacional de Investigaciones Especiales de la Procuraduría, cuyos informes sirven como prueba', 'Correcto. Art. 98, num. 7.'),
  [('ordenar al Instituto Geográfico Agustín Codazzi que expida un avalúo obligatorio para las partes, que se conocerá dentro de la audiencia', 'Extralimitación.'),
   ('escoger el avalúo más bajo, porque el Ministerio Público debe proteger siempre el patrimonio de la entidad pública', 'El agente es neutral y pide prueba; no escoge a ciegas.'),
   ('dar por fallida la audiencia, porque cuando hay avalúos distintos el asunto deja de ser conciliable ante la Procuraduría', 'Razón falsa: la diferencia de avalúos no lo vuelve no conciliable.')],
  'Ley 2220 de 2022, art. 98, num. 7', lib='L2220', d=2, b=3, f='mejor', r='El agente puede pedir apoyo técnico a la Dirección Nacional de Investigaciones Especiales.'),

 MQ('M20q26', 'Una solicitud se radicó el 3 de febrero de 2027. En la audiencia del 15 de marzo las partes se acercan a una fórmula, pero la entidad necesita una sesión adicional de su comité. El procurador decide suspender la audiencia y le pide al sustanciador proponer una nueva fecha en la agenda del despacho, que ya tiene varias diligencias programadas.',
   'De acuerdo con los artículos 96 y 98 de la Ley 2220 de 2022, al programar la continuación conviene tener en cuenta que',
  ('la nueva fecha debe quedar antes del 3 de mayo, porque hasta ese día la solicitud suspende la caducidad, salvo prórroga sin suspensión', 'Correcto. Tres meses desde la solicitud (art. 96).'),
  [('la nueva fecha puede fijarse en cualquier momento, porque la suspensión de la audiencia también suspende el plazo de tres meses del trámite', 'Suspender la audiencia no detiene el plazo.'),
   ('la nueva fecha debe quedar dentro de los diez días hábiles siguientes, porque ese es el término máximo de toda suspensión', 'Plazo inventado.'),
   ('la nueva fecha debe acordarla el comité de la entidad, porque la suspensión fue pedida para que el comité sesione otra vez', 'La fecha la fija el agente.')],
  'Ley 2220 de 2022, arts. 96 y 98, num. 10', lib='L2220', d=2, b=4, f='cuando', r='Suspender la audiencia no detiene los tres meses.'),

 MQ('M20q27', 'Una solicitud contra una empresa industrial del Estado se radicó el 2 de marzo de 2027. La audiencia, suspendida el 20 de mayo, se quiere continuar el 15 de junio porque la empresa espera una autorización de su junta. El sustanciador advierte que el 2 de junio se cumplen tres meses y el convocante teme que su demanda caduque.',
   'De acuerdo con los artículos 94 y 96 de la Ley 2220 de 2022, para continuar el 15 de junio lo correcto es que',
  ('las partes acuerden la prórroga, sabiendo que durante ella no se suspende la caducidad y el convocante debe vigilar su término', 'Correcto. Art. 96, parágrafo.'),
  [('el procurador prorrogue de oficio el trámite, porque la suspensión de la audiencia le permite extender la caducidad que estaba suspendida', 'La prórroga es de común acuerdo y no suspende.'),
   ('el convocante no se preocupe, porque la caducidad queda suspendida hasta que se expida la constancia, sin importar la fecha', 'Lo primero que ocurra: los tres meses vencen el 2 de junio.'),
   ('se radique una nueva solicitud el 3 de junio, porque así vuelven a contarse tres meses completos de suspensión de la caducidad', 'Maniobra sin respaldo para burlar el límite legal.')],
  'Ley 2220 de 2022, arts. 94, num. 3, y 96', lib='L2220', d=3, b=5, f='calculo', r='Después de los tres meses: prórroga de común acuerdo y sin suspensión.'),

 MQ('M20q28', 'Una audiencia virtual de conciliación se grabó en audio y video. Al terminar, el procurador le pide al sustanciador «organizar el expediente». El sustanciador duda si basta con guardar el acta firmada en la carpeta compartida del despacho o si debe hacer algo con la grabación, que pesa varios gigabytes.',
   'De acuerdo con el artículo 4 de la Resolución PGN 035 de 2023 y el artículo 99 de la Ley 2220 de 2022, lo que corresponde es',
  ('incorporar la grabación al expediente electrónico y dejar constancia de ella en el acta, porque el expediente es electrónico', 'Correcto. Res. 035, art. 4; art. 99.'),
  [('borrar la grabación una vez firmada el acta, porque el principio de confidencialidad impide conservar lo dicho por las partes en la audiencia', 'La resolución ordena incorporarla.'),
   ('entregar la grabación al convocante en una memoria USB, porque es quien la necesita para presentar la demanda posterior', 'Sacar del expediente una pieza que debe custodiarse.'),
   ('guardar solo el acta en papel en el archivo del despacho, porque la grabación no forma parte del expediente de conciliación', 'El expediente es electrónico e incluye la grabación.')],
  'Resolución PGN 035 de 2023, art. 4; Ley 2220 de 2022, art. 99', lib='R035', d=2, b=3, f='quesigue', r='La grabación va al expediente electrónico y se anota en el acta.'),

 MQ('M20q29', 'Un abogado pide al sustanciador revisar el expediente de una conciliación terminada para preparar la demanda de su cliente. El sustanciador encuentra que algunos correos de citación y los acuses están solo en la bandeja de entrada de un compañero que salió a vacaciones, y no en el expediente del caso.',
   'De acuerdo con el artículo 99 de la Ley 2220 de 2022, que regula la formación y guarda del expediente, lo que debe hacer el sustanciador es',
  ('incorporar esos correos y acuses al expediente electrónico, porque la formación y guarda del expediente es íntegramente electrónica', 'Correcto. Art. 99; funciones 9, 13 y 14.'),
  [('decirle al abogado que espere el regreso del compañero, porque solo quien envió los correos puede incorporarlos al expediente del caso', 'Inacción.'),
   ('imprimir los correos y guardarlos en una carpeta física, porque los mensajes de datos no tienen valor dentro del expediente', 'Falso: el expediente es electrónico.'),
   ('reenviar los correos al abogado para que él los aporte, porque las partes son las responsables de completar el expediente', 'Silla equivocada: la custodia es del despacho.')],
  'Ley 2220 de 2022, art. 99', lib='L2220', d=2, b=3, f='mejor', r='El expediente de conciliación se forma y se guarda en medios electrónicos.'),

 MQ('M20q30', 'En una audiencia, el apoderado de una empresa de servicios públicos convocada dice que acepta la fórmula, pero su poder solo lo faculta para «asistir a la audiencia» y no menciona la facultad de conciliar. El convocante insiste en que se firme el acuerdo de inmediato. El sustanciador proyecta el acta.',
   'De acuerdo con el artículo 9 de la Resolución PGN 035 de 2023 y la Ley 2220 de 2022, para que haya acuerdo válido es necesario que',
  ('la voluntad de la entidad la exprese un representante con facultad expresa para conciliar, y así conste en el acta', 'Correcto. Res. 035, art. 9; Ley 2220, art. 100.'),
  [('el apoderado asista a la audiencia, porque la sola presencia del apoderado autoriza cualquier acuerdo en nombre de la empresa', 'Sin facultad expresa no puede conciliar.'),
   ('el procurador firme el acuerdo en representación de la empresa, porque está presente y conoce el contenido de la fórmula', 'Extralimitación: el agente es neutral.'),
   ('el convocante firme un compromiso de no reclamar si la empresa luego desconoce el acuerdo firmado por su apoderado', 'Atajo sin efecto legal.')],
  'Resolución PGN 035 de 2023, art. 9; Ley 2220 de 2022, art. 100', lib='R035', d=2, b=3, f='quien', r='Acuerdo: lo expresa un representante con facultad expresa para conciliar.'),

 MQ('M20q31', 'En una conciliación sobre una resolución que negó a una servidora una bonificación, el comité de la entidad reconoce que el acto incurrió en una causal de revocación y acepta pagar. El juez aprueba el acuerdo. Meses después, la oficina de talento humano sigue aplicando la resolución que negó la bonificación, porque «nadie la revocó».',
   'De acuerdo con el artículo 89 de la Ley 2220 de 2022, la oficina de talento humano está equivocada porque',
  ('aprobado el acuerdo, el acto se entiende revocado o modificado y sustituido por el acuerdo, sin necesidad de otro acto', 'Correcto. Art. 89.'),
  [('el procurador debía revocar el acto en la audiencia, y al no hacerlo el acuerdo quedó sin efectos frente a la resolución', 'El agente no revoca actos; el efecto lo da la ley.'),
   ('la entidad debía demandar su propio acto después de aprobado el acuerdo, para que el juez lo anulara de manera definitiva', 'Trámite innecesario.'),
   ('el acuerdo solo obliga a pagar una vez y la resolución sigue vigente para los meses siguientes a la aprobación judicial', 'El acto queda sustituido por el acuerdo.')],
  'Ley 2220 de 2022, art. 89', lib='L2220', d=3, b=4, f='quepasa', r='Acuerdo aprobado sobre un acto: el acto queda sustituido por el acuerdo.'),

 MQ('M20q32', 'Un tribunal recibió un acta de acuerdo y, por la complejidad del caso, decretó pruebas y prorrogó por dos meses el término para decidir. Vencida esa prórroga, el magistrado ponente quiere prorrogar otra vez por la carga del despacho. El procurador judicial que interviene pide al sustanciador revisar la regla.',
   'De acuerdo con el artículo 113 de la Ley 2220 de 2022, que regula la aprobación judicial del acuerdo conciliatorio, el plazo del juez para aprobar o improbar',
  ('es de dos meses, prorrogable una sola vez hasta por dos meses para practicar pruebas, y los términos son perentorios', 'Correcto. Art. 113.'),
  [('es de dos meses prorrogables cuantas veces lo necesite el despacho, porque la carga laboral justifica ampliar el término', 'Solo una prórroga, y para pruebas.'),
   ('es de treinta días contados desde el concepto de la Contraloría, que el juez debe esperar antes de empezar a decidir', 'Regla declarada inexequible.'),
   ('no existe, porque el juez decide cuando termine de valorar las pruebas del acuerdo sin sujeción a ningún término legal', 'La ley fija términos perentorios.')],
  'Ley 2220 de 2022, art. 113', lib='L2220', d=2, b=3, f='cuando', r='Juez: dos meses, una prórroga de dos para pruebas; términos perentorios.'),

 MQ('M20q33', 'Al terminar sin acuerdo una audiencia, el procurador sale a otra diligencia y le dice al sustanciador: «expida usted la constancia y fírmela, que yo después la reviso». El sustanciador sabe redactarla y tiene el modelo del despacho. El convocante, que viajó desde otro municipio, espera el documento para demandar.',
   'De acuerdo con la Ley 2220 de 2022 y la Resolución PGN 035 de 2023, lo correcto es que el sustanciador',
  ('proyecte la constancia para que la firme y expida el procurador, porque esa decisión es del agente del Ministerio Público', 'Correcto. La constancia la expide el agente; el sustanciador la proyecta (función 1).'),
  [('la firme él mismo, porque la constancia de no acuerdo es un trámite secretarial que puede expedir cualquier servidor del despacho', 'Extralimitación.'),
   ('la firme él mismo con la anotación «por ausencia del procurador», porque así queda válida y el convocante no espera', 'Atajo: sigue siendo firma de quien no es competente.'),
   ('le diga al convocante que la pida al juez, porque las constancias de conciliación las expide el juzgado de reparto', 'Competencia ajena.')],
  'Ley 2220 de 2022, arts. 94 y 98; Resolución PGN 035 de 2023, art. 8', lib='R035', d=1, b=2, f='quien', r='El sustanciador proyecta; el procurador firma y expide.'),

 MQ('M20q34', 'El procurador suspendió una audiencia y fijó su continuación para el 9 de septiembre de 2027 a las 9:00 a. m. Ese mismo día el despacho ya tenía otra audiencia a esa hora, que el sustanciador había agendado en el tablero hace un mes. El sustanciador lleva el control de audiencias del despacho y debe enviar hoy las citaciones.',
   'De acuerdo con las funciones de control de audiencias y citaciones del cargo, lo más adecuado es que el sustanciador',
  ('advierta al procurador el cruce antes de citar y, con lo que él decida, registre la nueva hora y cite a las partes', 'Correcto. Funciones 11, 12 y 13; la fecha la fija el agente (art. 98).'),
  [('cite a las dos audiencias a la misma hora y deje que el procurador escoja ese mismo día a cuál de ellas asiste primero', 'Inacción: genera un cruce previsible.'),
   ('cambie por su propia cuenta la hora de la audiencia más antigua y avise después a las partes por correo electrónico', 'Extralimitación: la fecha la fija el agente.'),
   ('cancele la audiencia suspendida, porque la que se agendó primero tiene prelación legal y la otra pierde su fecha', 'Regla inventada.')],
  'Ley 2220 de 2022, art. 98, nums. 3 y 10', lib='L2220', d=1, b=3, f='mejor', r='Cruce de audiencias: avisar al procurador antes de citar.'),

 MQ('M20q35', 'En una conciliación por reparación directa, la entidad convocada trae decisión favorable del comité, pero el apoderado del convocante se niega a aceptar una fórmula que su propio cliente, presente en la audiencia, dice querer. No da ninguna razón y amenaza con retirarse. El procurador busca una salida dentro de la ley.',
   'De acuerdo con el artículo 108, numeral 4, de la Ley 2220 de 2022, frente a la negativa injustificada del abogado procede',
  ('ordenar la comparecencia de la persona natural y compulsar copias contra el abogado, por negarse sin justificación a conciliar', 'Correcto. Ley 2220, art. 108, num. 4.'),
  [('declarar fallida la audiencia de inmediato, porque la voluntad del apoderado es la única que cuenta en la conciliación', 'Desconoce la herramienta del num. 4.'),
   ('firmar el acuerdo con la sola manifestación verbal del cliente, aunque su abogado se oponga y se retire de la audiencia virtual', 'Atajo: en lo contencioso se concilia por apoderado.'),
   ('sancionar al abogado con multa en la misma audiencia, porque el procurador ejerce poder disciplinario sobre los abogados', 'Competencia ajena: compulsa copias, no sanciona.')],
  'Ley 2220 de 2022, art. 108, num. 4', lib='L2220', d=2, b=4, f='mejor', r='Abogado que se niega sin razón: comparecencia del cliente y compulsa de copias.'),
 ],
 [C('¿Qué ordena el auto que admite la solicitud?', 'Fija fecha y hora de la audiencia y ordena comunicar a la Agencia Nacional de Defensa Jurídica del Estado.', 'Ley 2220, art. 106 (C-071/24)'),
  C('¿Dónde se cita a una entidad pública?', 'En su buzón de notificaciones judiciales (art. 197 del CPACA), por el medio más expedito.', 'Ley 2220, arts. 98 y 99'),
  C('¿Cuándo se entiende recibida una comunicación electrónica?', 'Con el acuse de recibo o cuando se constata el acceso del destinatario; se deja constancia.', 'Ley 2220, art. 99'),
  C('Modalidad de la audiencia', 'Regla: virtual sincrónica y grabada. Presencial: pedida con 5 días de antelación y justificada.', 'Res. PGN 035, arts. 4 y 5'),
  C('¿Quién dirige la audiencia?', 'El agente del Ministerio Público, en forma personal, directa e indelegable.', 'Ley 2220, art. 98, num. 4'),
  C('Causales para pedir al comité que reconsidere', 'Alta probabilidad de condena; sentencias de unificación o jurisprudencia reiterada; fórmula que comprometa la legalidad.', 'Ley 2220, art. 98, num. 8'),
  C('Inasistencia sin excusa previa', 'Trámite fallido y constancia (art. 105, num. 2); tres días para justificar; si hay ánimo conciliatorio, nueva fecha.', 'Res. PGN 035, art. 10'),
  C('¿Cuándo se envía la constancia de no acuerdo?', 'El mismo día de la audiencia, por correo institucional.', 'Res. PGN 035, art. 8'),
  C('¿En cuánto tiempo va el acta de acuerdo al juez?', 'Tres días (hábiles, según la Res. 035), por medios electrónicos. Ya no se envía a la Contraloría.', 'Ley 2220, art. 113; Res. 333 de 2024'),
  C('Efectos del acuerdo aprobado', 'Cosa juzgada y mérito ejecutivo. La improbación no hace tránsito a cosa juzgada.', 'Ley 2220, art. 113'),
  C('Plazo del juez para aprobar o improbar', 'Dos meses, prorrogables una vez hasta por dos más para pruebas; perentorios.', 'Ley 2220, art. 113')])

MODS = [M19, M20]
