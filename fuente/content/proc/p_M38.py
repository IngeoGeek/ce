# -*- coding: utf-8 -*-
"""Módulo M38 · Derecho ambiental y procedimiento sancionatorio ambiental. Fuentes leídas el 15 dic. 2026:
https://apps.procuraduria.gov.co/Normograma/compilacion/docs/ley_1333_2009.htm (texto compilado con la Ley 2387 de 2024);
https://cancilleria.gov.co/normograma/compilacion/docs/ley_2387_2024.htm;
https://apps.procuraduria.gov.co/Normograma/compilacion/docs/ley_0099_1993.htm (arts. 1 y 31);
https://www.anla.gov.co/wanla/eureka/normativa/leyes/ley-99-de-1993-ley-de-principios-e-instituciones-ambientales (arts. 49, 50, 72 y 76);
https://apps.procuraduria.gov.co/Normograma/compilacion/docs/decreto_2041_2014.htm (compilado en el Decreto 1076 de 2015);
https://apps.procuraduria.gov.co/Normograma/compilacion/docs/constitucion_politica_1991.htm (arts. 8, 58, 79, 80 y 95);
https://apps.procuraduria.gov.co/normograma/compilacion/docs/ley_2111_2021.htm;
https://apps.procuraduria.gov.co/Normograma/compilacion/docs/ley_0472_1998.htm (arts. 9, 15, 17, 25 y 34);
https://apps.procuraduria.gov.co/Normograma/compilacion/docs/ley_1437_2011.htm (arts. 47, 48, 49 y 52);
https://www.corteconstitucional.gov.co/relatoria/2016/t-622-16.htm (datos, hechos y decisión general; la parte resolutiva quedó fuera de la página leída);
https://atrato.minambiente.gov.co/wp-content/uploads/2021/11/Primer-Informe-de-avance-de-cumplimiento-de-la-sentencia-T-622.pdf (órdenes de la T-622 de 2016);
https://www.corteconstitucional.gov.co/relatoria/autos/2022/a1772-22.htm (seguimiento de la T-622 de 2016);
https://www.corteconstitucional.gov.co/relatoria/2002/C-339-02.htm (principio de precaución en zonas excluibles);
https://www.corteconstitucional.gov.co/relatoria/2025/C-255-25.htm (texto del art. 144 del CPACA, incisos 2 y 3; fallo inhibitorio).
Nota: el art. 330 del Código Penal figura en el normograma como condicionalmente exequible; no se leyó la sentencia que lo condiciona.
Casos y textos propios. Fechas calculadas con tools/festivos.py."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

PGN = "https://apps.procuraduria.gov.co/Normograma/compilacion/docs/"

LIB = [
 LB("L1333", "Ley 1333 de 2009 (procedimiento sancionatorio ambiental), modificada por la Ley 2387 de 2024", "Potestad sancionatoria, medidas preventivas y sanciones ambientales", "Procuraduría · Normograma", PGN + "ley_1333_2009.htm",
  [("Art. 1 (mod. Ley 2387, art. 2)", "El Estado es titular de la potestad sancionatoria ambiental y la ejerce por medio del Ministerio de Ambiente, la ANLA, las corporaciones autónomas regionales y de desarrollo sostenible, las unidades ambientales de los grandes centros urbanos, los establecimientos públicos ambientales y Parques Nacionales Naturales. Parágrafo: en materia ambiental se presume la culpa o el dolo del infractor; si no la desvirtúa, será sancionado definitivamente; tiene la carga de la prueba y puede usar todos los medios probatorios legales."),
   ("Art. 2 (mod. Ley 2387, art. 5)", "Facultad a prevención: el Ministerio de Ambiente, Parques Nacionales, las CAR y de desarrollo sostenible, la ANLA, las entidades territoriales y los demás centros urbanos, y las delegaciones de asuntos ambientales de la Armada, el Ejército, la Fuerza Aérea y la Policía Nacional pueden imponer y ejecutar medidas preventivas; deben trasladar lo actuado a la autoridad ambiental competente dentro de los cinco días hábiles siguientes. Par. 1: las sanciones las impone la autoridad competente para otorgar la licencia, permiso, concesión o autorización o, si la actividad no tiene instrumento, la autoridad con jurisdicción donde ocurrió la infracción, previo agotamiento del procedimiento."),
   ("Art. 5 (mod. Ley 2387, art. 6)", "Es infracción toda acción u omisión que viole las normas ambientales (Decreto 2811 de 1974, Ley 99 de 1993, Ley 165 de 1994 y demás) y los actos administrativos con contenido ambiental; también lo es causar un daño ambiental con los elementos de la responsabilidad civil extracontractual (daño, hecho generador con culpa o dolo y vínculo causal). Par. 1: se presume la culpa o el dolo. Par. 2: el infractor responde ante terceros. Par. 4: el incumplimiento de actos sin contenido ambiental se rige por el art. 90 del CPACA."),
   ("Art. 6 (mod. Ley 2387, art. 13)", "Atenuantes: confesar antes de iniciado el procedimiento, salvo flagrancia; reparar, mitigar, compensar o corregir por iniciativa propia antes de iniciado el procedimiento, sin generar un daño mayor; que la infracción no cause daño al ambiente, los recursos naturales, el paisaje o la salud."),
   ("Art. 7, par. 2 (adic. Ley 2387, art. 12)", "La reincidencia como agravante se aplica también a las personas jurídicas, aunque actúen en consorcios, uniones temporales u otras estructuras societarias o contractuales."),
   ("Art. 8", "Eximentes de responsabilidad: la fuerza mayor o el caso fortuito, y el hecho de un tercero, el sabotaje o el acto terrorista."),
   ("Art. 9 (mod. Ley 2387, art. 14)", "Causales de cesación: muerte del investigado o liquidación definitiva de la persona jurídica; que el hecho no sea infracción ambiental; que la conducta no sea imputable al presunto infractor; que la actividad esté legalmente amparada o autorizada. Las causales 1 y 4 no impiden seguir contra los demás investigados."),
   ("Art. 10 y parágrafo (adic. Ley 2387, art. 18)", "La acción sancionatoria caduca a los 20 años del hecho u omisión; en hechos sucesivos el término corre desde el último día, y mientras persistan las condiciones de violación o de daño la acción puede iniciarse en cualquier tiempo. Parágrafo: iniciado el procedimiento, no podrá extenderse más allá de cinco años, prorrogables por resolución motivada hasta por otro tanto cuando la complejidad lo exija; un año después de su vigencia, las autoridades debían formular un plan de descongestión para los procesos de más de 15 años próximos a cumplir 20, que deben resolverse en tres años; incumplir el plan es falta disciplinaria."),
   ("Arts. 12 y 13", "Las medidas preventivas buscan prevenir o impedir hechos o actividades que atenten contra el ambiente, los recursos naturales, el paisaje o la salud humana. Conocido el hecho, de oficio o a petición de parte, la autoridad lo comprueba y, si se requiere, impone la medida por acto administrativo motivado; puede comisionar su ejecución a autoridades administrativas y a la Fuerza Pública."),
   ("Arts. 14 y 15", "En flagrancia se imponen medidas que garanticen la presencia del agente; se levanta un acta en el lugar (motivos, autoridad, lugar, fecha y hora, funcionario y persona o actividad afectada), que firma el presunto infractor, o un testigo, o solo el funcionario con constancia; la medida se legaliza por acto administrativo en un término no mayor a tres días."),
   ("Art. 16", "Legalizada la medida, en un término no mayor a diez días se evalúa si hay mérito para iniciar el procedimiento sancionatorio; si no lo hay, la medida se levanta."),
   ("Art. 17", "La indagación preliminar verifica la ocurrencia de la conducta, si es infracción o si opera una eximente; dura máximo seis meses y termina con archivo definitivo o auto de apertura de investigación; solo comprende los hechos objeto de la denuncia, queja o iniciación oficiosa y los que les sean conexos."),
   ("Art. 18 y art. 18A (adic. Ley 2387, art. 10)", "El procedimiento se inicia de oficio, a petición de parte o tras una medida preventiva, por acto que se notifica personalmente. Art. 18A: hasta antes de la decisión de responsabilidad, a petición del presunto infractor, la autoridad puede suspender la potestad sancionatoria si se proponen medidas técnicamente viables de corrección o compensación; garantía de cumplimiento en cinco días hábiles; suspensión máxima de dos años, prorrogable hasta la mitad; cumplidas las medidas, terminación anticipada; incumplidas, se levanta la suspensión. Par. 4: no se aplica a quien se haya beneficiado de esta figura en los cinco años anteriores."),
   ("Art. 20 (mod. Ley 2387, art. 24)", "Cualquier persona puede intervenir para aportar pruebas o auxiliar al funcionario, en los términos de los arts. 69 y 70 de la Ley 99 de 1993; la autoridad cuenta con el apoyo de la policía, de las entidades de control y del SINA, y puede pedir apoyo técnico a universidades o expertos."),
   ("Art. 21", "Si los hechos pueden constituir delito, falta disciplinaria u otra infracción administrativa, la autoridad ambiental los pone en conocimiento de las autoridades correspondientes con copia de lo pertinente. La existencia de un proceso penal, disciplinario o administrativo no da lugar a suspender el procedimiento sancionatorio ambiental."),
   ("Art. 23", "La cesación del procedimiento se declara por acto motivado solo antes del auto de formulación de cargos, salvo el fallecimiento del infractor; contra ella procede reposición."),
   ("Arts. 24 y 25 (art. 24 mod. Ley 2387, art. 16)", "Los cargos se formulan por acto motivado, notificado al presunto infractor, que precisa las acciones u omisiones, las normas violadas o el daño y, si hay riesgo o afectación, los agravantes; contra él no procede recurso. Dentro de los diez días hábiles siguientes a su notificación, el presunto infractor presenta descargos y pide o aporta pruebas; los gastos de la prueba son de quien la pide."),
   ("Art. 26 y alegatos (Ley 2387, art. 8)", "Las pruebas se practican en treinta días, prorrogables por una sola vez hasta sesenta días con concepto técnico que lo justifique; contra la negativa de pruebas procede reposición. Los alegatos de conclusión se rigen por el art. 48 del CPACA y solo proceden si se practicaron pruebas en el período probatorio."),
   ("Art. 27 (mod. Ley 2387, art. 9)", "Dentro de los ochenta días siguientes al vencimiento del término de descargos o de alegatos de conclusión, la autoridad declara la responsabilidad e impone las sanciones y las medidas de corrección y compensación, o exonera, por acto motivado. Si excede el término, debe informarlo a la Procuraduría General de la Nación."),
   ("Arts. 30 y 31", "Contra la decisión final proceden reposición y, si hay superior, apelación. La sanción no exime de las medidas compensatorias o de restauración, que deben guardar estricta proporcionalidad."),
   ("Arts. 32, 34 y 35", "Las medidas preventivas son de ejecución inmediata, tienen carácter preventivo y transitorio, surten efectos desde su imposición, no admiten recurso alguno y se aplican sin perjuicio de las sanciones. Sus costos son del infractor y deben pagarse antes de devolver el bien o reiniciar la obra. Se levantan de oficio o a petición de parte cuando desaparecen las causas que las originaron."),
   ("Art. 36 (mod. Ley 2387, art. 19)", "Medidas preventivas: decomiso preventivo; aprehensión preventiva de especímenes; suspensión del proyecto, obra o actividad cuando pueda causar daño o peligro, cuando se inició sin permiso, concesión, autorización o licencia, o cuando se ejecuta incumpliendo sus términos; y realización de estudios y evaluaciones del daño. Par. 2: la decisión que pone fin al procedimiento se pronuncia sobre el levantamiento."),
   ("Art. 37 (mod. Ley 2387, art. 20)", "La amonestación escrita es una llamada de atención que se publica en el sitio web de la autoridad y en la alcaldía, se inscribe en el RUIA e incluye cursos de educación ambiental o servicio comunitario; se aplica solo a personas naturales; quien la incumple puede ser multado hasta con cinco salarios mínimos (art. 90 del CPACA)."),
   ("Art. 40 (mod. Ley 2387, art. 17)", "Sanciones principales o accesorias, por resolución motivada y según la gravedad: amonestación escrita; multa hasta por cien mil salarios mínimos mensuales legales vigentes; cierre temporal o definitivo; revocatoria o caducidad de la licencia ambiental, autorización, concesión, permiso o registro; demolición a costa del infractor; decomiso definitivo; restitución de especímenes. Par. 1: no excluye responsabilidad civil, penal, fiscal o disciplinaria ni la obligación de restaurar. Par. 5: la multa se liquida con el salario mínimo vigente a la fecha del acto que impone la sanción."),
   ("Art. 56", "Los procuradores judiciales ambientales y agrarios, con el procurador delegado, velan por el cumplimiento de la Constitución, las leyes, los decretos y los actos administrativos sobre protección del ambiente y uso de los recursos naturales. Las autoridades que adelanten procesos sancionatorios ambientales deben comunicarles los autos de apertura y de terminación."),
   ("Arts. 57 a 59", "Registro Único de Infractores Ambientales (RUIA): información pública que sirve como prueba suficiente de la reincidencia; todas las autoridades que sancionan deben reportarla, y omitir el reporte es falta disciplinaria.")],
  vig="Texto compilado en el Normograma de la PGN con las modificaciones de la Ley 2387 de 2024 (D. O. 52.828 del 25 de julio de 2024), que rige desde su promulgación.",
  nota="Los artículos 19, 28 y 30 remiten al Código Contencioso Administrativo; hoy se aplica el CPACA. Los días de los plazos legales se entienden hábiles (Ley 4 de 1913, art. 62), salvo los que la propia norma ya califica."),
 LB("L2387", "Ley 2387 de 2024 (reforma al procedimiento sancionatorio ambiental)", "Artículos propios de la reforma", "Cancillería · Normograma", "https://cancilleria.gov.co/normograma/compilacion/docs/ley_2387_2024.htm",
  [("Art. 3", "Principios rectores: los constitucionales y legales de las actuaciones administrativas y los ambientales del art. 9 del Decreto Ley 2811 de 1974, del art. 1 de la Ley 99 de 1993, de la Ley 165 de 1994 y de la Ley 388 de 1997."),
   ("Art. 4 (art. 3A de la Ley 1333)", "Define daño ambiental (deterioro, alteración o destrucción, total o parcial, del ambiente), medidas de compensación y medidas de corrección."),
   ("Art. 7 (art. 42 de la Ley 1333)", "Los actos que imponen multas prestan mérito ejecutivo y se cobran por jurisdicción coactiva; también los actos en firme que liquidan los costos de la restauración ejecutada directamente por la autoridad."),
   ("Art. 8", "Alegatos de conclusión conforme al art. 48 del CPACA, solo si se practicaron pruebas en el período probatorio."),
   ("Art. 11", "La confesión se valora según el art. 191 y siguientes del CGP. Si se confiesa antes de iniciarse el procedimiento, la multa se reduce en 30 %; si se confiesa antes del auto de formulación de cargos, en 15 %. No aplica en flagrancia."),
   ("Art. 23", "Desde la indagación preliminar, las autoridades ambientales pueden exigir el acompañamiento obligatorio, dentro de sus competencias, de entidades como los ministerios de Defensa y de Justicia, la Procuraduría, la Fiscalía y la Cancillería."),
   ("Art. 27", "Rige desde su promulgación y deroga las disposiciones contrarias.")],
  vig="Vigente. D. O. 52.828 del 25 de julio de 2024."),
 LB("L99", "Ley 99 de 1993 (Ministerio de Ambiente y SINA)", "Principios ambientales, CAR y licencia ambiental", "Procuraduría · Normograma", PGN + "ley_0099_1993.htm",
  [("Art. 1, num. 6 (precaución)", "Las políticas ambientales se basan en la investigación científica, pero las autoridades y los particulares aplican el principio de precaución: cuando haya peligro de daño grave e irreversible, la falta de certeza científica absoluta no debe usarse como razón para postergar medidas eficaces que impidan la degradación del ambiente."),
   ("Art. 1, nums. 4, 5 y 11", "Protección especial de páramos, subpáramos, nacimientos de agua y zonas de recarga de acuíferos; prioridad del consumo humano del agua; el estudio de impacto ambiental es el instrumento básico para decidir sobre obras que afecten significativamente el medio natural o artificial."),
   ("Art. 31, nums. 2, 9, 11, 12 y 17", "Las CAR ejercen la máxima autoridad ambiental en su jurisdicción; otorgan concesiones, permisos, autorizaciones y licencias ambientales; evalúan, controlan y hacen seguimiento ambiental de la exploración, explotación, beneficio, transporte, uso y depósito de recursos no renovables (con exclusión de las competencias del Ministerio); controlan los usos del agua, el suelo y el aire, vertimientos y emisiones; e imponen y ejecutan medidas de policía y sanciones, y exigen la reparación de los daños."),
   ("Arts. 49 y 50", "Requieren licencia ambiental los proyectos, obras o actividades que puedan producir deterioro grave a los recursos naturales renovables, al ambiente o al paisaje. La licencia es la autorización de la autoridad competente, sujeta al cumplimiento de los requisitos para prevenir, mitigar, corregir, compensar y manejar los efectos ambientales."),
   ("Art. 72", "Audiencia pública ambiental: la pueden pedir el Procurador General o el delegado para asuntos ambientales, el Defensor del Pueblo, el Ministro de Ambiente, las demás autoridades ambientales, los gobernadores, los alcaldes o por lo menos cien personas o tres entidades sin ánimo de lucro; se celebra antes del acto que pone fin a la actuación, se convoca por edicto con 30 días de anticipación y suspende los términos; también procede durante la ejecución cuando haya violación manifiesta de los requisitos de la licencia o de las normas ambientales."),
   ("Art. 76", "La explotación de recursos naturales debe hacerse sin desmedro de la integridad cultural, social y económica de las comunidades indígenas y negras tradicionales, y las decisiones se toman previa consulta a sus representantes.")],
  nota="Arts. 1 y 31 leídos en el Normograma de la PGN; arts. 49, 50, 72 y 76 leídos en la página oficial de la ANLA (Eureka). Los arts. 51 a 62 y 69 a 71 no pudieron leerse completos en fuente oficial (páginas truncadas)."),
 LB("D2041", "Decreto 2041 de 2014 (licencias ambientales), compilado en el Decreto 1076 de 2015 (arts. 2.2.2.3.1.1 y siguientes)", "Licencia ambiental: concepto y competencias", "Procuraduría · Normograma", PGN + "decreto_2041_2014.htm",
  [("Art. 2 (2.2.2.3.1.2)", "Autoridades ambientales competentes: la ANLA, las CAR y de desarrollo sostenible (que pueden delegar en entidades territoriales), los municipios o distritos con más de un millón de habitantes urbanos y las autoridades de la Ley 768 de 2002."),
   ("Art. 3 (2.2.2.3.1.3)", "La licencia autoriza ejecutar un proyecto que pueda producir deterioro grave a los recursos naturales o al paisaje, sujeta a medidas de prevención, mitigación, corrección, compensación y manejo; lleva implícitos los permisos de uso de recursos naturales necesarios durante la vida útil del proyecto; debe obtenerse antes de iniciarlo; ningún proyecto requiere más de una licencia; las CAR no pueden otorgar permisos que hagan parte de un proyecto cuya licencia corresponda privativamente a la ANLA."),
   ("Art. 7 (2.2.2.3.2.1)", "Solo están sujetos a licencia los proyectos de los arts. 8 y 9; las autoridades no pueden imponer planes de manejo a otros."),
   ("Art. 8, num. 2 (2.2.2.3.2.2)", "Minería, competencia privativa de la ANLA: carbón, explotación proyectada de 800.000 t/año o más; arcillas, 600.000 t/año o más, y otros materiales de construcción o minerales industriales no metálicos, 250.000 m³/año o más; metálicos y piedras preciosas o semipreciosas, remoción total de 2.000.000 t/año o más; otros minerales, 1.000.000 t/año o más."),
   ("Art. 9, num. 1 (2.2.2.3.2.3)", "Minería, competencia de las CAR y de desarrollo sostenible: los mismos minerales por debajo de esos umbrales."),
   ("Art. 31 (2.2.2.3.8.1)", "En la modificación de la licencia, la audiencia pública suspende los términos para decidir.")],
  nota="Leído en el Normograma de la PGN, que indica la compilación en el Decreto 1076 de 2015. No se revisaron las modificaciones posteriores del Decreto 1076 en otros sectores (por ejemplo, energía)."),
 LB("CPAMB", "Constitución Política de 1991: constitución ecológica", "Deberes y derechos ambientales", "Procuraduría · Normograma", PGN + "constitucion_politica_1991.htm",
  [("Art. 8", "Es obligación del Estado y de las personas proteger las riquezas culturales y naturales de la Nación."),
   ("Art. 58, inc. 2", "La propiedad es una función social que implica obligaciones, y le es inherente una función ecológica."),
   ("Art. 79", "Todas las personas tienen derecho a gozar de un ambiente sano; la ley garantiza la participación de la comunidad en las decisiones que puedan afectarlo; el Estado protege la diversidad e integridad del ambiente y conserva las áreas de especial importancia ecológica."),
   ("Art. 80", "El Estado planifica el manejo y aprovechamiento de los recursos naturales para garantizar el desarrollo sostenible, su conservación, restauración o sustitución; previene y controla los factores de deterioro ambiental, impone las sanciones legales y exige la reparación de los daños."),
   ("Art. 95, num. 8", "Es deber de la persona y del ciudadano proteger los recursos culturales y naturales del país y velar por la conservación de un ambiente sano.")]),
 LB("L2111", "Ley 2111 de 2021 (sustituye el título XI del Código Penal: delitos contra los recursos naturales y el medio ambiente)", "Delitos ambientales", "Procuraduría · Normograma", "https://apps.procuraduria.gov.co/normograma/compilacion/docs/ley_2111_2021.htm",
  [("Art. 330 CP", "Deforestación: tala, quema, corte o destrucción de al menos una hectárea de bosque natural; prisión de 60 a 144 meses y multa de 134 a 50.000 SMMLV; la pena aumenta en la mitad, entre otros casos, cuando la deforestación supera 30 hectáreas contiguas (o su equivalente acumulado en seis meses)."),
   ("Art. 330A CP", "Promoción y financiación de la deforestación: prisión de 96 a 180 meses y multa de 300 a 50.000 SMMLV."),
   ("Art. 333 CP", "Daños en los recursos naturales y ecocidio: prisión de 60 a 135 meses y multa de 167 a 18.750 SMMLV; define el ecocidio como el daño masivo y la destrucción generalizada grave y sistémica de los ecosistemas."),
   ("Art. 334 CP", "Contaminación ambiental: prisión de 69 a 140 meses y multa de 140 a 50.000 SMMLV, con aumentos por vertimientos clandestinos, desconocimiento de órdenes de la autoridad o residuos peligrosos, entre otros."),
   ("Art. 338 CP", "Agravantes (de una tercera parte a la mitad), entre ellas cometer la conducta en áreas protegidas, ecosistemas estratégicos o territorios étnicos, o por quien ejerce funciones de seguimiento, control y vigilancia o funciones públicas."),
   ("Ley 2111, art. 9", "Crea en la Fiscalía la Dirección Especializada para los Delitos contra los Recursos Naturales y el Medio Ambiente.")],
  vig="Vigente desde el 29 de julio de 2021 (D. O. 51.750)."),
 LB("T622", "Sentencia T-622 de 2016 de la Corte Constitucional (río Atrato, sujeto de derechos)", "Minería ilegal, comunidades étnicas y derechos bioculturales", "Corte Constitucional · Relatoría", "https://www.corteconstitucional.gov.co/relatoria/2016/t-622-16.htm",
  [("Datos", "10 de noviembre de 2016; Sala Sexta de Revisión; M. P. Jorge Iván Palacio Palacio. Accionantes: consejos comunitarios y organizaciones étnicas del Chocó, por medio del centro Tierra Digna; accionados: Presidencia, ministerios y municipios, por la minería ilegal con maquinaria pesada y mercurio en la cuenca del Atrato."),
   ("Decisión", "Reconoce al río Atrato, su cuenca y afluentes como entidad sujeto de derechos a la protección, conservación, mantenimiento y restauración a cargo del Estado y de las comunidades étnicas; ordena un plan de descontaminación y un plan para neutralizar y erradicar la minería ilegal."),
   ("Órdenes cuarta a octava", "Tutoría y representación legal del río por el Gobierno nacional junto con las comunidades étnicas, con guardianes de ambas partes (el Decreto 1148 de 2017 designó al Ministerio de Ambiente); plan de descontaminación en un año; plan contra la minería ilegal en seis meses; plan de seguridad alimentaria; estudios toxicológicos y epidemiológicos."),
   ("Orden novena", "La Procuraduría, la Defensoría y la Contraloría acompañan y hacen seguimiento a todas las órdenes; la Procuraduría lidera y coordina, bajo la supervisión del Tribunal Administrativo de Cundinamarca y de la Corte, y convoca un panel de expertos."),
   ("Auto 1772 de 2022", "Rechaza por extemporánea una solicitud de aclaración del Ministerio de Ambiente y recuerda que el juez de seguimiento es el Tribunal Administrativo de Cundinamarca (Sección Cuarta, Subsección B).")],
  nota="La página de la relatoría está truncada antes de la parte resolutiva; las órdenes se tomaron del Primer Informe de avance de cumplimiento publicado por el Ministerio de Ambiente y del Auto 1772 de 2022."),
 LB("L472", "Ley 472 de 1998", "Acción popular: procedencia, jurisdicción y medidas cautelares", "Procuraduría · Normograma", PGN + "ley_0472_1998.htm",
  [("Art. 9", "La acción popular procede contra toda acción u omisión de autoridades o particulares que haya violado o amenace violar los derechos e intereses colectivos."),
   ("Art. 15", "Conoce la jurisdicción de lo contencioso administrativo cuando la causa son actos, acciones u omisiones de entidades públicas o de particulares con funciones administrativas; en los demás casos, la ordinaria civil."),
   ("Art. 25", "Antes de notificar la demanda y en cualquier estado del proceso, el juez puede decretar, de oficio o a petición de parte, medidas previas para prevenir un daño inminente o hacer cesar el causado: cesación inmediata de la actividad, ejecución de los actos necesarios cuando el daño viene de una omisión, caución y estudios con cargo al Fondo para la Defensa de los Derechos e Intereses Colectivos."),
   ("Art. 34", "La sentencia favorable contiene órdenes de hacer o no hacer, puede condenar al pago de perjuicios a favor de la entidad no culpable que tiene a su cargo el derecho y exigir que se restablezcan las cosas al estado anterior cuando sea posible.")]),
 LB("L1437", "Ley 1437 de 2011 (CPACA): procedimiento administrativo sancionatorio general", "Reglas supletivas del sancionatorio", "Procuraduría · Normograma", PGN + "ley_1437_2011.htm",
  [("Art. 47", "Los procedimientos sancionatorios sin regulación especial se rigen por la Parte Primera del CPACA, que también se aplica de manera supletiva; descargos en quince días."),
   ("Art. 48", "Período probatorio no mayor de treinta días (sesenta con tres o más investigados o pruebas en el exterior); vencido, se da traslado por diez días para alegatos."),
   ("Art. 52", "En el régimen general, la facultad sancionatoria caduca a los tres años del hecho, y la sanción en firme prescribe a los cinco años de su ejecutoria; los recursos se resuelven en un año.")],
  nota="Arts. leídos en el Normograma de la PGN. El sancionatorio ambiental tiene reglas especiales (Ley 1333 de 2009), que prevalecen sobre estas."),
]

LECC = [
 L('M38l1', 'Constitución ecológica y principios de la Ley 99 de 1993', '''
Se suele llamar **Constitución ecológica** al conjunto de normas que convierten el ambiente en un asunto de todos:

| Norma | Qué ordena | Cómo la usa el procurador |
|---|---|---|
| CP, art. 8 | Estado y personas protegen las riquezas naturales | Nadie puede alegar que proteger el ambiente «no le toca» |
| CP, art. 58 | La propiedad tiene **función ecológica** | El dueño de un predio no puede rellenar el humedal de su finca |
| CP, art. 79 | Derecho al **ambiente sano** y participación de la comunidad | Base de acciones populares y audiencias públicas |
| CP, art. 80 | El Estado previene, **sanciona** y **exige reparar** | La CAR no puede quedarse quieta ante el daño |
| CP, art. 95, num. 8 | Deber de conservar un ambiente sano | Deber también de los particulares |
| CP, art. 277, num. 4 | El Procurador defiende los intereses colectivos, **en especial el ambiente** | Título de la intervención del procurador judicial ambiental y agrario |

**Ley 99 de 1993, art. 1: principios que el examen pregunta.**
- **Precaución (num. 6):** ante **peligro de daño grave e irreversible**, la falta de certeza científica absoluta **no** sirve para postergar medidas eficaces. No exige probar el daño: exige probar el riesgo serio. La Corte lo aplicó a las zonas excluibles de la minería (C-339 de 2002: la autoridad ambiental debe aplicar el principio de precaución).
- **Nums. 4 y 5:** protección especial de páramos, nacimientos de agua y zonas de recarga; prioridad del **consumo humano** del agua.
- **Num. 11:** el estudio de impacto ambiental es el instrumento básico de decisión.

**Las CAR (art. 31):** son la **máxima autoridad ambiental** en su jurisdicción (num. 2), otorgan licencias, concesiones y permisos (num. 9), hacen seguimiento a la minería y a los recursos no renovables (num. 11), controlan vertimientos y emisiones (num. 12) e **imponen y ejecutan medidas de policía y sanciones** y exigen reparar (num. 17). Por eso son el sujeto que más vigila el procurador judicial ambiental y agrario (función 11 de la OPEC: seguimiento a las autoridades que imponen y ejecutan medidas y sanciones).

> Para recordarlo: **la propiedad tiene función ecológica, y ante riesgo grave e irreversible la duda no paraliza: se actúa.**
''', rec='Arts. 8, 58, 79, 80 y 95-8 CP; 277-4: el Procurador defiende el ambiente. Precaución: riesgo grave e irreversible + incertidumbre = medidas.', trampa='Exigir certeza científica del daño para adoptar una medida, o creer que el derecho de propiedad permite destruir un ecosistema del predio.', fuentes=['CPAMB', 'CP', 'L99']),
 L('M38l2', 'La licencia ambiental: qué es, quién la otorga y cómo se vigila', '''
**Qué es.** La autorización que otorga la autoridad ambiental para un proyecto que **pueda producir deterioro grave** al ambiente, al paisaje o a los recursos naturales renovables (Ley 99, arts. 49 y 50). Somete al titular a medidas de **prevención, mitigación, corrección, compensación y manejo**.

**Reglas del Decreto 2041 de 2014 (compilado en el Decreto 1076 de 2015):**
- Se obtiene **antes** de iniciar el proyecto, y **ningún proyecto requiere más de una licencia** (art. 3).
- La licencia **lleva implícitos los permisos** de uso de recursos naturales (agua, vertimientos, aprovechamiento forestal) que necesite el proyecto. Por eso una CAR **no puede** otorgar permisos que hagan parte de un proyecto licenciado **privativamente por la ANLA** (art. 3).
- La lista de proyectos sujetos a licencia es **taxativa** (arts. 7, 8 y 9).

**Minería: ¿ANLA o CAR?** (arts. 8, num. 2, y 9, num. 1)

| Mineral | ANLA si la explotación proyectada es | CAR si es |
|---|---|---|
| Carbón | 800.000 t/año o más | menos de 800.000 t/año |
| Arcillas | 600.000 t/año o más | menos |
| Otros materiales de construcción | 250.000 m³/año o más | menos |
| Metálicos y piedras preciosas | remoción total de 2.000.000 t/año o más | menos |
| Otros minerales | 1.000.000 t/año o más | menos |

**Participación (Ley 99, arts. 72 y 76).** La **audiencia pública ambiental** la pueden pedir, entre otros, el Procurador General o el delegado para asuntos ambientales, el Defensor del Pueblo, alcaldes, gobernadores, o **cien personas o tres entidades sin ánimo de lucro**. Se hace antes del acto que pone fin a la actuación, se convoca con 30 días de anticipación, **suspende los términos** y procede también **durante la ejecución** si hay violación manifiesta de la licencia. Si el proyecto afecta comunidades indígenas o negras, rige la **consulta previa** (art. 76).

**Qué vigila el procurador.** Que la autoridad sea la competente (umbral), que no se fraccione el proyecto ni se otorguen permisos sueltos por fuera de la licencia, que se aplique el principio de precaución y que la comunidad haya podido participar.

> Para recordarlo: **una licencia por proyecto, con los permisos adentro, y otorgada antes de empezar.**
''', rec='Licencia previa, única y con permisos implícitos. Carbón: 800.000 t/año marca el límite ANLA-CAR. Audiencia pública: 100 personas o 3 ESAL, también en la ejecución.', trampa='Aceptar que la CAR expida concesiones de agua para un proyecto que licencia la ANLA, o que la audiencia pública solo procede antes de otorgar la licencia.', fuentes=['L99', 'D2041']),
 L('M38l3', 'Sancionatorio ambiental tras la Ley 2387 de 2024 (I): quién, presunción, medidas preventivas y caducidad', '''
**Quién sanciona.** El Estado, por medio del Ministerio de Ambiente, la ANLA, las CAR y de desarrollo sostenible, las autoridades de los grandes centros urbanos, los establecimientos públicos ambientales y Parques Nacionales (Ley 1333, art. 1). Sanciona la autoridad **competente para otorgar el instrumento** o, si no hay instrumento, la del **lugar** (art. 2, par. 1).

**A prevención (art. 2).** Las entidades territoriales y las delegaciones ambientales de la Armada, el Ejército, la Fuerza Aérea y la **Policía** pueden **imponer y ejecutar medidas preventivas**, pero deben **trasladar lo actuado en cinco días hábiles** a la autoridad ambiental. **No sancionan.**

**Presunción de culpa o dolo (arts. 1 y 5, par.).** El infractor **debe desvirtuarla**: tiene la **carga de la prueba**. Se exonera probando una eximente (art. 8: fuerza mayor o caso fortuito; hecho de un tercero, sabotaje o acto terrorista) o una causal de cesación.

**Medidas preventivas (arts. 12 a 16, 32 a 36).**
- **Ejecución inmediata**, **transitorias**, **sin recurso**, sin perjuicio de la sanción (art. 32).
- Tipos: decomiso, aprehensión, **suspensión** (cuando hay daño o peligro, cuando se inició **sin licencia** o se incumplen sus términos) y estudios (art. 36).
- **Flagrancia:** acta en el sitio y legalización en **no más de tres días** (art. 15); legalizada, en **diez días** se evalúa el mérito para iniciar el sancionatorio, y si no lo hay se levanta (art. 16).
- Se levantan cuando **desaparecen las causas**, previo pago de los costos (arts. 34 y 35).

**Caducidad (art. 10).**

| Regla | Contenido |
|---|---|
| General | **20 años** desde el hecho u omisión |
| Hechos sucesivos | desde el **último día** |
| Daño que persiste | la acción puede iniciarse **en cualquier tiempo** |
| Parágrafo (Ley 2387) | iniciado el procedimiento, **máximo 5 años**, prorrogables otros 5 por resolución motivada; plan de descongestión para procesos de más de 15 años; incumplirlo es **falta disciplinaria** |

Ojo: el **art. 52 del CPACA** (tres años) es la regla **general** y **no** se aplica al ambiental, que tiene norma especial.

> Para recordarlo: **se presume la culpa; la medida preventiva no tiene recurso; la acción caduca en 20 años y el trámite no debe pasar de 5.**
''', rec='Presunción de culpa o dolo con carga de la prueba al infractor. Medida preventiva: inmediata, transitoria y sin recurso. Policía: previene y traslada en 5 días hábiles. Caducidad: 20 años.', trampa='Aplicar los tres años del art. 52 del CPACA al sancionatorio ambiental, o tramitar un recurso contra una medida preventiva.', fuentes=['L1333', 'L2387', 'L1437']),
 L('M38l4', 'Sancionatorio ambiental (II): trámite, sanciones y cómo interviene el procurador judicial ambiental y agrario', '''
**Ruta del trámite (Ley 1333 con la Ley 2387).**

| Etapa | Regla clave |
|---|---|
| Indagación preliminar (art. 17) | máximo **6 meses**; termina en archivo o apertura; solo los hechos denunciados y sus conexos |
| Apertura (art. 18) | auto notificado personalmente; **se comunica al procurador judicial ambiental y agrario** (art. 56) |
| Cesación (arts. 9 y 23) | solo **antes de los cargos**, salvo muerte del investigado |
| Cargos (art. 24) | sin recurso |
| Descargos (art. 25) | **10 días hábiles** |
| Pruebas (art. 26) | 30 días, prorrogables **una vez** hasta 60 con concepto técnico |
| Alegatos (Ley 2387, art. 8) | solo si se practicaron pruebas (CPACA, art. 48: diez días) |
| Decisión (art. 27) | **80 días**; si se excede, **informar a la PGN** |
| Recursos (art. 30) | reposición y apelación |

**Sanciones (art. 40):** amonestación escrita (**solo personas naturales**, art. 37), multa **hasta 100.000 SMMLV** (con el salario del año del acto), cierre, revocatoria o caducidad del instrumento ambiental, demolición, decomiso definitivo y restitución de especímenes. No eximen de **restaurar** ni de la responsabilidad penal, civil, fiscal o disciplinaria.

**Figuras nuevas:** confesión con rebaja del **30 %** (antes de iniciado el procedimiento) o del **15 %** (antes de los cargos), salvo flagrancia (Ley 2387, art. 11); **suspensión para corregir o compensar** hasta antes de la decisión, con garantía y máximo dos años más la mitad, que no procede para quien la usó en los **cinco años anteriores** (art. 18A).

**Otras autoridades (art. 21):** si hay delito o falta, se informa a la Fiscalía o a la autoridad disciplinaria, y el sancionatorio **no se suspende**. La Ley 2111 de 2021 tipifica, entre otros, la **deforestación** (art. 330 CP) y el **ecocidio** (art. 333 CP).

**El procurador judicial ambiental y agrario:**
1. **Recibe** los autos de apertura y terminación (art. 56) y vigila términos, competencia y debido proceso.
2. **Interviene** en la actuación (CP, art. 277; Ley 1333, art. 20) y puede ser llamado a acompañar desde la indagación (Ley 2387, art. 23).
3. **Requiere** a la autoridad omisiva y **compulsa copias** (disciplinarias o penales); omitir el reporte al RUIA es falta disciplinaria (art. 59).
4. **Demanda**: acción popular con **medidas cautelares** (Ley 472, arts. 12 y 25), previa reclamación a la autoridad salvo perjuicio irremediable (CPACA, art. 144).
5. **Hace seguimiento** a órdenes judiciales ambientales, como las de la **T-622 de 2016** (río Atrato), cuyo seguimiento lidera la Procuraduría bajo la supervisión del Tribunal Administrativo de Cundinamarca.

> Para recordarlo: **10 días hábiles para descargos, 80 para decidir y, si no, aviso a la Procuraduría.**
''', rec='Descargos 10 días hábiles; pruebas 30+30; decisión en 80 días; amonestación solo a personas naturales; multa hasta 100.000 SMMLV. El procurador recibe apertura y terminación (art. 56).', trampa='Declarar la cesación después de formulados los cargos, o suspender el sancionatorio porque hay un proceso penal por los mismos hechos.', fuentes=['L1333', 'L2387', 'L472', 'L2111', 'T622']),
]

MAPA = T('Derecho ambiental y sancionatorio',
  T('!Constitución ecológica', 'Arts. 8, 58, 79, 80 y 95-8', 'Art. 277-4: el Procurador defiende el ambiente'),
  T('!Ley 99 de 1993', 'Precaución (art. 1-6)', 'CAR: máxima autoridad (art. 31)', 'Licencia previa y única (arts. 49 y 50)', 'Audiencia pública (art. 72)'),
  T('!Ley 1333 con la Ley 2387', 'Presunción de culpa o dolo', 'Medidas preventivas sin recurso', 'Caducidad: 20 años; trámite: 5', 'Decisión en 80 días; aviso a la PGN'),
  T('!Procurador judicial ambiental y agrario', 'Apertura y terminación comunicadas (art. 56)', 'Intervenir y pedir pruebas', 'Acción popular y medidas cautelares', 'Compulsas penales y disciplinarias'))

CARDS = [
 C('¿Quién debe desvirtuar la presunción de culpa o dolo en el sancionatorio ambiental?', 'El presunto infractor, que tiene la carga de la prueba y puede usar todos los medios legales.', 'Ley 1333, art. 1, par. (mod. Ley 2387)'),
 C('¿En cuánto tiempo traslada la Policía una medida preventiva impuesta a prevención?', 'Dentro de los cinco días hábiles siguientes, a la autoridad ambiental competente; la Policía no sanciona.', 'Ley 1333, art. 2 (mod. Ley 2387)'),
 C('¿Procede recurso contra una medida preventiva?', 'No: es de ejecución inmediata, transitoria y no admite recurso alguno.', 'Ley 1333, art. 32'),
 C('¿En qué plazo se legaliza la medida impuesta en flagrancia?', 'Por acto administrativo, en un término no mayor a tres días; luego, diez días para evaluar el mérito.', 'Ley 1333, arts. 15 y 16'),
 C('¿Cuándo caduca la acción sancionatoria ambiental?', 'A los 20 años del hecho; en hechos sucesivos, desde el último día; si el daño persiste, en cualquier tiempo.', 'Ley 1333, art. 10'),
 C('¿Cuánto puede durar el procedimiento ya iniciado?', 'Cinco años, prorrogables por otro tanto mediante resolución motivada.', 'Ley 1333, art. 10, par. (Ley 2387)'),
 C('¿Hasta cuándo puede declararse la cesación del procedimiento?', 'Solo antes del auto de formulación de cargos, salvo el fallecimiento del infractor.', 'Ley 1333, art. 23'),
 C('¿Cuánto tiempo hay para los descargos?', 'Diez días hábiles desde la notificación del pliego de cargos.', 'Ley 1333, art. 25'),
 C('¿En qué plazo se decide el sancionatorio y qué pasa si se excede?', 'Ochenta días tras los descargos o alegatos; si se excede, se informa a la Procuraduría General.', 'Ley 1333, art. 27 (mod. Ley 2387)'),
 C('¿A quién se aplica la amonestación escrita?', 'Solo a personas naturales.', 'Ley 1333, art. 37 (mod. Ley 2387)'),
 C('¿Qué rebaja da la confesión?', '30 % de la multa si es antes de iniciado el procedimiento; 15 % si es antes de los cargos; nada en flagrancia.', 'Ley 2387, art. 11'),
 C('¿Qué autos deben comunicarse al procurador judicial ambiental y agrario?', 'Los de apertura y terminación de los procesos sancionatorios ambientales.', 'Ley 1333, art. 56'),
 C('¿Cuál es el umbral que separa ANLA y CAR en la licencia de carbón?', 'Explotación proyectada de 800.000 t/año: desde ahí, ANLA; por debajo, CAR.', 'Decreto 2041 de 2014, arts. 8 y 9'),
]

QS = [
 MQ('M38q01', 'La Corporación Autónoma Regional de Santander investiga a una planta extractora de aceite de palma de Barrancabermeja por un vertimiento de aguas residuales sin tratar a una ciénaga, ocurrido el 9 de febrero de 2027. En los descargos, la empresa alega que la Corporación no probó su culpa y que el desbordamiento de la laguna de oxidación lo causó un aguacero extraordinario, pero no aporta registros de lluvia ni otra prueba. También anexa su certificación de calidad ISO.',
   'Con base en los artículos 1 y 5 de la Ley 1333 de 2009, modificados por la Ley 2387 de 2024, y en el artículo 8 de esa ley, el concepto del procurador judicial ambiental y agrario debe sostener que',
  ('la empresa debe desvirtuar la presunción probando la fuerza mayor que alega, porque la ley le asigna la carga de probar que no actuó con culpa', 'Correcto. Se presume la culpa o el dolo y el infractor tiene la carga de la prueba (art. 1, par.); la fuerza mayor es eximente, pero hay que probarla (art. 8).'),
  [('la corporación debe archivar si no demuestra el dolo de la empresa, porque en todo sancionatorio la carga de probar la culpa recae en el Estado', 'En materia ambiental la regla es la contraria: la culpa o el dolo se presumen.'),
   ('la empresa queda exonerada por la certificación de calidad aportada, porque cumplir estándares técnicos desvirtúa por sí solo la presunción', 'La certificación es un dato de relleno: no prueba fuerza mayor ni ausencia de culpa en este vertimiento.'),
   ('la corporación puede sancionar sin estudiar la fuerza mayor alegada, porque la presunción de culpa o dolo ambiental no admite prueba en contrario', 'La presunción es desvirtuable: el infractor puede probar una eximente con todos los medios legales.')],
  'Ley 1333 de 2009, arts. 1, par., 5, par. 1, y 8 (mod. Ley 2387 de 2024)', lib='L1333', d=3, b=5, f='mejor', r='Ambiental: se presume la culpa; el infractor prueba la eximente.'),

 MQ('M38q02', 'Cortolima formuló cargos a un molino de arroz de Ibagué por emisiones sin permiso. El pliego se notificó personalmente el lunes 15 de marzo de 2027 y el apoderado radicó los descargos con solicitud de pruebas el jueves 1 de abril. La abogada de Cortolima propone rechazarlos por extemporáneos, porque a su juicio los diez días vencieron el 25 de marzo. El procurador judicial ambiental y agrario revisa el expediente antes del auto de pruebas.',
   'De acuerdo con el artículo 25 de la Ley 1333 de 2009, con el artículo 62 de la Ley 4 de 1913 y con el calendario de festivos de 2027, los descargos',
  ('fueron oportunos, porque los diez días hábiles corrieron del 16 de marzo al 1 de abril, sin contar los festivos del 22, 25 y 26 de marzo', 'Correcto. El término es de diez días hábiles y empieza a correr el día siguiente a la notificación.'),
  [('fueron extemporáneos, porque los diez días para presentar descargos se cuentan en días calendario y vencieron el jueves 25 de marzo de 2027', 'La ley habla de días hábiles y, en todo caso, los plazos de días de la ley se entienden hábiles.'),
   ('fueron extemporáneos, porque el término empezó a correr el mismo día de la notificación y venció el miércoles 31 de marzo de 2027', 'El término corre desde el día siguiente a la notificación.'),
   ('fueron oportunos, porque en el sancionatorio ambiental rige el término general de quince días para descargos del artículo 47 del CPACA', 'Misma conclusión, razón equivocada: la Ley 1333 tiene término especial de diez días hábiles.')],
  'Ley 1333 de 2009, art. 25; Ley 4 de 1913, art. 62', lib='L1333', d=3, b=4, f='calculo', r='Descargos: diez días hábiles desde el día siguiente a la notificación del pliego.'),

 MQ('M38q03', 'En junio de 2010 una agropecuaria de Yopal construyó un dique que desvió un caño y secó un morichal de su predio. El dique sigue en pie y el morichal no se ha recuperado. En octubre de 2026 Corporinoquia abrió investigación, y la empresa pidió archivarla por caducidad: invoca los tres años del CPACA y, en subsidio, los cinco años que según ella fijó la Ley 2387 de 2024. Los propietarios vecinos piden al procurador judicial que intervenga.',
   'De acuerdo con el artículo 10 de la Ley 1333 de 2009 y su parágrafo adicionado por la Ley 2387 de 2024, la intervención del procurador judicial debe sostener que',
  ('la acción no ha caducado, porque el término especial es de veinte años y, mientras persista el daño, el procedimiento puede iniciarse en cualquier tiempo', 'Correcto. El art. 10 fija 20 años y permite actuar en cualquier tiempo mientras persistan las condiciones de daño.'),
  [('la acción caducó, porque la facultad sancionatoria de las autoridades administrativas vence a los tres años de ocurrido el hecho según el artículo 52 del CPACA', 'El art. 52 del CPACA es la regla general; el ambiental tiene norma especial.'),
   ('la acción caducó, porque los cinco años del parágrafo del artículo 10 se cuentan desde el hecho y no desde la apertura del procedimiento', 'Los cinco años limitan la duración del trámite ya iniciado, no el plazo para iniciarlo.'),
   ('la acción no ha caducado, porque la Ley 2387 de 2024 eliminó la caducidad ambiental y convirtió la acción en imprescriptible', 'Misma conclusión, razón falsa: la caducidad de 20 años sigue vigente.')],
  'Ley 1333 de 2009, art. 10 y par. (Ley 2387 de 2024, art. 18); Ley 1437 de 2011, art. 52', lib='L1333', d=3, b=4, f='cuando', r='Caducidad ambiental: 20 años; si el daño persiste, en cualquier tiempo.'),

 MQ('M38q04', 'En diciembre de 2026, la procuradora judicial ambiental y agraria de Santa Marta revisa en Corpamag un sancionatorio abierto en 2009 por el relleno de un manglar ocurrido en 2008, que aún no tiene decisión. Corpamag reconoce que no formuló plan de descongestión para sus procesos antiguos. El investigado le pide a la procuradora que ella misma ordene el archivo porque el trámite supera los cinco años.',
   'De acuerdo con el parágrafo del artículo 10 de la Ley 1333 de 2009, adicionado por la Ley 2387 de 2024, la actuación más ajustada de la procuradora es',
  ('requerir el plan y la decisión del caso y dar traslado disciplinario por la omisión, porque la ley califica como falta incumplir el plan de descongestión', 'Correcto. Los procesos de más de 15 años debían entrar en un plan de descongestión formulado un año después de la vigencia de la ley; incumplirlo es falta disciplinaria.'),
  [('declarar ella misma la caducidad del procedimiento y ordenar el archivo, porque el trámite superó con creces los cinco años que permite la ley', 'Silla equivocada: el agente del Ministerio Público no decide el sancionatorio.'),
   ('abstenerse de actuar hasta que se cumplan veinte años del hecho, porque antes de esa fecha la autoridad conserva intacta toda su potestad sancionatoria ambiental', 'Inacción: la ley ordenó resolver estos procesos dentro de un plan con plazo.'),
   ('pedir a la corporación que archive el expediente, porque los procesos de más de quince años terminaron de pleno derecho con la Ley 2387', 'La ley no terminó esos procesos: ordenó descongestionarlos y resolverlos en tres años.')],
  'Ley 1333 de 2009, art. 10, par. (Ley 2387 de 2024, art. 18); CP, art. 277', lib='L1333', d=3, b=5, f='mejor', r='Procesos de más de 15 años: plan de descongestión; incumplirlo es falta.'),

 MQ('M38q05', 'Una patrulla de la Policía Ambiental en Mocoa decomisó preventivamente 40 m³ de madera transportada sin salvoconducto. Tres semanas después, la madera sigue en la estación y el comandante anuncia que impondrá una multa al transportador. Corpoamazonia no ha recibido ningún documento. El transportador acude al procurador judicial ambiental y agrario, a quien también le cuenta que es su primera infracción.',
   'De acuerdo con el artículo 2 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, el procurador judicial debe',
  ('exigir que la Policía traslade lo actuado a Corpoamazonia, porque podía imponer la medida a prevención, pero debía remitirla en cinco días hábiles', 'Correcto. La Policía tiene facultad a prevención para medidas preventivas, debe trasladar en cinco días hábiles y no impone sanciones.'),
  [('avalar que la Policía imponga la multa, porque la autoridad que impuso la medida preventiva asume la competencia para tramitar todo el sancionatorio ambiental', 'Las sanciones las impone la autoridad ambiental competente, no la que previno.'),
   ('pedir a la Policía que devuelva la madera al transportador, porque el decomiso es ilegal si no lo ordena una autoridad ambiental', 'La Policía sí está habilitada a prevención para el decomiso preventivo.'),
   ('pedir al juez de control de garantías que legalice el decomiso, porque toda retención de bienes de un particular exige control judicial previo', 'Es una medida administrativa ambiental, no una incautación penal.')],
  'Ley 1333 de 2009, art. 2 (mod. Ley 2387 de 2024)', lib='L1333', d=3, b=4, f='quien', r='A prevención: se impone la medida y se traslada en cinco días hábiles; sanciona la autoridad ambiental.'),

 MQ('M38q06', 'El jueves 18 de marzo de 2027, funcionarios de Corponor sorprendieron en flagrancia a un particular que extraía material de arrastre del río Pamplonita, en Cúcuta, sin ningún permiso. Levantaron en el sitio el acta de suspensión de la actividad, firmada por un testigo porque el infractor se negó. El procurador judicial ambiental y agrario lleva el control del término para que la medida no quede sin soporte.',
   'De acuerdo con el artículo 15 de la Ley 1333 de 2009, con el artículo 62 de la Ley 4 de 1913 y con los festivos de 2027, la medida debía legalizarse a más tardar el',
  ('miércoles 24 de marzo, porque los tres días se cuentan hábiles desde el día siguiente al acta y el lunes 22 de marzo es festivo', 'Correcto. Días hábiles: 19, 23 y 24 de marzo.'),
  [('domingo 21 de marzo, porque los tres días del artículo 15 se cuentan en días calendario desde el día siguiente al del acta', 'Los plazos de días de la ley se entienden hábiles.'),
   ('martes 23 de marzo, porque los tres días se cuentan hábiles, pero el día en que se levantó el acta cuenta como el primero', 'El término empieza el día siguiente al acta.'),
   ('martes 6 de abril, porque la legalización puede hacerse dentro de los diez días que la ley da para evaluar el mérito del sancionatorio', 'Confunde los tres días para legalizar con los diez para evaluar el mérito, que corren después.')],
  'Ley 1333 de 2009, arts. 15 y 16; Ley 4 de 1913, art. 62', lib='L1333', d=3, b=4, f='calculo', r='Flagrancia: acta y legalización en no más de tres días hábiles.'),

 MQ('M38q07', 'La CAM impuso la suspensión preventiva de una extracción de gravas en el río Magdalena, en Garzón, porque operaba sin licencia ambiental. El operador presentó recurso de reposición y la oficina jurídica de la CAM propone admitirlo y suspender los efectos de la medida mientras se decide. El operador también alega que su actividad genera 30 empleos. El procurador judicial ambiental y agrario emite concepto.',
   'De acuerdo con los artículos 32 y 36 de la Ley 1333 de 2009, el concepto del procurador judicial debe señalar que',
  ('la medida se cumple de inmediato y el recurso es improcedente, porque las medidas preventivas no admiten recurso y surten efectos desde su imposición', 'Correcto. Art. 32: ejecución inmediata, efectos desde la imposición y sin recurso alguno.'),
  [('el recurso debe tramitarse en el efecto suspensivo, porque todo acto que afecte derechos admite reposición antes de quedar en firme', 'Regla general donde rige la excepción del art. 32.'),
   ('la medida debe revocarse para oír primero al operador en descargos, porque el debido proceso impide suspender sin defensa previa', 'La medida preventiva es transitoria y se impone sin descargos previos; la defensa se ejerce en el sancionatorio.'),
   ('el recurso es improcedente, porque la medida preventiva es una sanción definitiva que solo puede discutirse ante la jurisdicción de lo contencioso administrativo', 'Misma conclusión, razón falsa: la medida no es sanción, es transitoria.')],
  'Ley 1333 de 2009, arts. 32 y 36, num. 3 (mod. Ley 2387 de 2024)', lib='L1333', d=3, b=4, f='quepasa', r='Medida preventiva: inmediata, transitoria y sin recurso.'),

 MQ('M38q08', 'En mayo de 2024 Corpocesar suspendió en flagrancia una curtiembre de Valledupar por verter cromo a un caño, y legalizó la medida a los dos días. Desde entonces no ha evaluado si inicia el sancionatorio ni ha levantado la suspensión. En diciembre de 2026 el dueño se queja ante la procuradora judicial ambiental y agraria, a quien además pide que lo «absuelva». Corpocesar dice que la medida dura hasta cuando ella quiera.',
   'De acuerdo con los artículos 16, 32 y 35 de la Ley 1333 de 2009, la actuación más ajustada de la procuradora es',
  ('requerir a Corpocesar que decida si hay mérito para el sancionatorio o levante la medida, porque es transitoria y debía evaluarse en diez días', 'Correcto. Legalizada la medida, en no más de diez días se evalúa el mérito; la medida es transitoria (arts. 16 y 32).'),
  [('dejar la medida vigente sin requerir nada, porque la suspensión dura mientras la autoridad no la levante y no está sujeta a ningún término legal', 'Inacción: la medida es transitoria y la ley fija un término para evaluar el mérito.'),
   ('ordenar ella misma el levantamiento de la medida, porque el procurador judicial puede revocar las decisiones de la autoridad que vigila', 'Silla equivocada: el agente del Ministerio Público no revoca actos de la CAR.'),
   ('pedir que la medida se convierta en cierre definitivo, porque a los dos años la suspensión preventiva se transforma en sanción', 'No existe esa conversión: la sanción exige agotar el procedimiento.')],
  'Ley 1333 de 2009, arts. 16, 32 y 35', lib='L1333', d=3, b=5, f='mejor', r='Legalizada la medida, diez días para decidir si se abre el sancionatorio.'),

 MQ('M38q09', 'El operador de gravas de Garzón al que la CAM suspendió por operar sin licencia obtuvo después la licencia ambiental, y una visita técnica verificó que cumple sus condiciones. Pide levantar la suspensión. La CAM responde que la levantará solo al terminar el sancionatorio y, además, que el operador debe primero pagar el parqueo de la volqueta retenida. El procurador judicial ambiental y agrario emite concepto.',
   'De acuerdo con los artículos 34, 35 y 36 de la Ley 1333 de 2009, el concepto del procurador judicial debe señalar que la CAM debe',
  ('levantar la medida, previo pago de los costos que causó, porque desaparecieron sus causas y la ley no exige esperar la decisión final', 'Correcto. La medida se levanta de oficio o a petición cuando desaparecen las causas, previo pago de los costos (arts. 34 y 35).'),
  [('mantener la medida hasta la decisión final, porque solo el acto que pone fin al sancionatorio puede pronunciarse sobre su levantamiento', 'El art. 36, par. 2, permite levantarla cuando se cumplen las condiciones del art. 35, no solo al final.'),
   ('levantar la medida sin exigir pago alguno, porque los costos de las medidas preventivas los asume la autoridad que las impuso', 'Los costos son del infractor y se pagan antes de devolver el bien.'),
   ('levantar la medida y archivar el sancionatorio, porque obtener la licencia borra la infracción cometida cuando no la tenía', 'La licencia posterior no hace desaparecer la infracción anterior.')],
  'Ley 1333 de 2009, arts. 34, 35 y 36, par. 2', lib='L1333', d=3, b=4, f='contrastado', r='Desaparecida la causa y pagados los costos, la medida se levanta; el sancionatorio sigue.'),

 MQ('M38q10', 'Por una queja de tala en una finca de Montería, la CVS abrió indagación preliminar en febrero de 2026. En diciembre sigue abierta. En una visita, el técnico encontró que el mismo propietario tiene en otra finca un vertimiento porcícola sin permiso, sin relación con la tala, y la CVS quiere ampliar la misma indagación. El propietario aporta fotos de su ganado. La procuradora judicial ambiental y agraria revisa el expediente.',
   'De acuerdo con el artículo 17 de la Ley 1333 de 2009, que regula la indagación preliminar, la procuradora judicial debe pedir que',
  ('la indagación termine con archivo o apertura y el vertimiento se tramite aparte, porque dura máximo seis meses y no cubre hechos no conexos', 'Correcto. La indagación dura máximo seis meses, termina con archivo o auto de apertura y solo cubre los hechos denunciados y sus conexos.'),
  [('la indagación continúe y se amplíe, porque no tiene término legal y puede abarcar cualquier hecho que se descubra del mismo investigado', 'Tiene término de seis meses y un objeto limitado.'),
   ('se declare la caducidad de la acción por la tala, porque vencidos los seis meses de indagación la autoridad pierde la potestad sancionatoria', 'Vencer la indagación no extingue la acción, que caduca en 20 años.'),
   ('se formulen cargos de inmediato por ambos hechos, porque vencida la indagación la ley ordena pasar directamente al pliego de cargos', 'La indagación termina con archivo o auto de apertura de investigación, no con cargos.')],
  'Ley 1333 de 2009, arts. 17 y 18', lib='L1333', d=3, b=4, f='mejor', r='Indagación: seis meses, hechos denunciados y conexos; termina en archivo o apertura.'),

 MQ('M38q11', 'Corpoboyacá formuló cargos al dueño de una cantera de Tunja por explotar sin licencia. En el período probatorio quedó demostrado que la licencia existía y estaba vigente, de modo que la actividad estaba amparada. La subdirectora propone declarar la cesación del procedimiento por auto, y el apoderado del investigado está de acuerdo. El procurador judicial ambiental y agrario revisa la propuesta.',
   'De acuerdo con los artículos 9, 23 y 27 de la Ley 1333 de 2009, el procurador judicial debe advertir que',
  ('ya no cabe la cesación y la exoneración debe darse en la decisión de fondo, porque tras los cargos la cesación solo procede por muerte del infractor', 'Correcto. La cesación solo se declara antes del auto de cargos, salvo fallecimiento (art. 23); después se exonera en la decisión del art. 27.'),
  [('debe declararse la cesación por auto, porque las causales del artículo 9 pueden declararse de oficio o a petición en cualquier etapa del procedimiento', 'El art. 23 limita la cesación al tiempo anterior a los cargos.'),
   ('debe declararse la cesación, porque basta el acuerdo del investigado y de la autoridad para terminar anticipadamente el procedimiento', 'El acuerdo de las partes no es causal de terminación.'),
   ('debe sancionarse al investigado, porque formulados los cargos la autoridad ya no puede exonerar y solo le queda graduar la sanción', 'El art. 27 permite exonerar en la decisión de fondo.')],
  'Ley 1333 de 2009, arts. 9, 23 y 27 (mod. Ley 2387 de 2024)', lib='L1333', d=3, b=4, f='quepasa', r='Cesación: solo antes de los cargos; después, exoneración en el fallo.'),

 MQ('M38q12', 'Corporinoquia investiga a una empresa de Arauca por vertimientos a un caño. Notificado el pliego y antes de la decisión de fondo, la empresa pide suspender la potestad sancionatoria y ofrece un plan técnicamente viable de corrección y compensación con garantía. El expediente muestra que en 2023 la misma empresa obtuvo esa suspensión y la terminación anticipada en otro proceso. El procurador judicial ambiental y agrario conceptúa.',
   'De acuerdo con el artículo 18A de la Ley 1333 de 2009, adicionado por la Ley 2387 de 2024, el concepto debe señalar que',
  ('no procede la suspensión, porque queda excluido quien se benefició de esa figura en los cinco años anteriores, aunque la pida a tiempo', 'Correcto. El par. 4 del art. 18A excluye a quien se haya beneficiado en los cinco años anteriores.'),
  [('procede la suspensión, porque se puede pedir en cualquier momento antes de la decisión de responsabilidad y la ley no le fija otro límite', 'Olvida la exclusión del par. 4.'),
   ('no procede la suspensión, porque solo puede pedirse antes de la formulación de cargos y aquí ya se notificó el pliego', 'Misma conclusión, razón falsa: se puede pedir hasta antes de la decisión de responsabilidad.'),
   ('procede la suspensión por un máximo de cinco años, porque ese es el término que da la ley para ejecutar la compensación', 'La suspensión dura máximo dos años, prorrogables hasta la mitad.')],
  'Ley 1333 de 2009, art. 18A (Ley 2387 de 2024, art. 10)', lib='L1333', d=3, b=4, f='quepasa', r='Suspensión para corregir o compensar: hasta antes del fallo; no para quien la usó en los últimos cinco años.'),

 MQ('M38q13', 'La CARDER abrió sancionatorio el 2 de febrero de 2027 contra una granja porcícola de Pereira por vertimientos detectados en una visita programada, no en flagrancia. El 1 de marzo, antes de que se formularan cargos, el representante legal confesó por escrito la infracción. Al decidir, la CARDER tasó la multa en 400 salarios mínimos antes de cualquier rebaja. El procurador judicial ambiental y agrario revisa el cálculo.',
   'De acuerdo con el artículo 11 de la Ley 2387 de 2024 y con el artículo 6 de la Ley 1333 de 2009, la multa que corresponde es de',
  ('340 salarios mínimos, porque confesó antes de los cargos y no en flagrancia, lo que da una rebaja del 15 % sobre los 400 tasados', 'Correcto. 400 × 0,85 = 340. La rebaja del 30 % es para la confesión anterior al inicio del procedimiento.'),
  [('280 salarios mínimos, porque toda confesión anterior a la decisión de fondo reduce la multa en un 30 % de su valor', 'El 30 % solo aplica si se confiesa antes de iniciado el procedimiento.'),
   ('400 salarios mínimos, porque la confesión solo beneficia al infractor si se produce antes de iniciado el procedimiento', 'Olvida la rebaja del 15 % por confesar antes de los cargos.'),
   ('200 salarios mínimos, porque la confesión del infractor en el sancionatorio ambiental reduce la multa a la mitad', 'Porcentaje inventado.')],
  'Ley 2387 de 2024, art. 11; Ley 1333 de 2009, art. 6', lib='L2387', d=3, b=3, f='calculo', r='Confesión: 30 % antes del inicio, 15 % antes de los cargos, nada en flagrancia.'),

 MQ('M38q14', 'Codechocó tramitó un sancionatorio contra una sociedad minera de Quibdó por no entregar los informes de cumplimiento ambiental exigidos en su licencia. Al decidir, la directora propone imponer a la sociedad, como única sanción, una amonestación escrita publicada en la página web, por considerar que la falta fue leve. La sociedad tiene 120 trabajadores. El procurador judicial ambiental y agrario revisa el proyecto.',
   'De acuerdo con los artículos 37 y 40 de la Ley 1333 de 2009, modificados por la Ley 2387 de 2024, la autoridad',
  ('no puede imponerla a la sociedad, porque la amonestación escrita solo se aplica a personas naturales y debe escoger otra sanción', 'Correcto. El art. 37 restringe la amonestación escrita a personas naturales.'),
  [('puede imponerla, porque la autoridad escoge libremente entre las sanciones del artículo 40 sin importar la naturaleza del infractor', 'Ignora la restricción expresa del art. 37.'),
   ('puede imponerla, pero debe reemplazarla por cursos de educación ambiental cuando el infractor sea una persona jurídica', 'Mezcla reglas: los cursos acompañan la amonestación de personas naturales.'),
   ('no puede imponerla, porque la amonestación escrita desapareció como sanción con la reforma de la Ley 2387 de 2024', 'Misma conclusión, razón falsa: la amonestación sigue en el art. 40.')],
  'Ley 1333 de 2009, arts. 37 y 40 (mod. Ley 2387 de 2024)', lib='L1333', d=2, b=3, f='quien', r='Amonestación escrita: solo personas naturales.'),
]

QS += [
 MQ('M38q15', 'Cardique investiga a una marina turística de Cartagena por rellenar un manglar. Los alegatos se presentaron el 1 de julio de 2026 y, en diciembre, han pasado más de cien días hábiles sin decisión ni informe a la Procuraduría. El apoderado de la marina pide al procurador judicial ambiental y agrario que solicite declarar la nulidad de todo lo actuado, porque a su juicio la corporación perdió la competencia al vencer el término.',
   'De acuerdo con el artículo 27 de la Ley 1333 de 2009, modificado por la Ley 2387 de 2024, la actuación más ajustada del procurador judicial es',
  ('requerir que se decida el caso y valorar la falta disciplinaria por la mora, porque la ley ordena informar a la Procuraduría y no prevé pérdida de competencia', 'Correcto. Vencidos los 80 días sin decisión, la ley impone informar a la Procuraduría; no establece nulidad ni pérdida de competencia.'),
  [('solicitar la nulidad de todo lo actuado, porque vencidos los ochenta días la corporación pierde automáticamente y de pleno derecho la competencia para decidir el caso', 'La ley no prevé esa consecuencia; anular dejaría impune el daño al manglar.'),
   ('pedir que se archive la investigación, porque el vencimiento del término para decidir equivale a una decisión tácita favorable al investigado', 'No existe silencio positivo en el sancionatorio ambiental.'),
   ('abstenerse de intervenir, porque el término de ochenta días para decidir es apenas orientador y su vencimiento no tiene consecuencia alguna', 'Inacción: la ley exige informar a la Procuraduría y la mora puede ser falta disciplinaria.')],
  'Ley 1333 de 2009, art. 27 (Ley 2387 de 2024, art. 9)', lib='L1333', d=3, b=5, f='mejor', r='Ochenta días para decidir; la mora se informa a la Procuraduría.'),

 MQ('M38q16', 'Un contratista de obra arrojó escombros al río Quindío, en Armenia. La CRQ abrió sancionatorio y, a la vez, la Fiscalía inició indagación por contaminación ambiental. El contratista pide a la CRQ suspender el sancionatorio hasta que termine el proceso penal, invocando prejudicialidad y el principio de que nadie puede ser juzgado dos veces. La CRQ consulta al procurador judicial ambiental y agrario.',
   'De acuerdo con el artículo 21 de la Ley 1333 de 2009, el concepto del procurador judicial debe ser que la CRQ',
  ('continúe el sancionatorio, porque la ley ordena informar a la Fiscalía y dispone que el proceso penal no da lugar a suspender el procedimiento ambiental', 'Correcto. El art. 21 manda informar a la Fiscalía y a las autoridades disciplinarias y aclara que ello no suspende el sancionatorio.'),
  [('suspenda el sancionatorio, porque el proceso penal tiene prelación y la decisión del juez penal condiciona por completo la responsabilidad administrativa ambiental', 'No hay prejudicialidad: las dos responsabilidades son autónomas.'),
   ('archive el sancionatorio, porque adelantar a la vez la acción penal y la administrativa por los mismos hechos viola la prohibición de doble juzgamiento', 'Responden a bienes y fines distintos; la ley prevé expresamente que coexistan.'),
   ('remita el expediente a la Fiscalía, porque cuando la conducta es delito la autoridad ambiental pierde su competencia sancionatoria administrativa', 'La autoridad informa a la Fiscalía, pero conserva su competencia.')],
  'Ley 1333 de 2009, art. 21', lib='L1333', d=3, b=4, f='quepasa', r='Penal y ambiental corren en paralelo; el penal no suspende el sancionatorio.'),

 MQ('M38q17', 'La procuradora judicial ambiental y agraria de Popayán se entera por la prensa de que la CRC archivó un sancionatorio contra una empresa de asfaltos por emisiones que afectaban a una escuela rural. Revisa sus registros y encuentra que la CRC nunca le comunicó el auto de apertura ni el de archivo. El gerente de la empresa declara a la prensa que «todo quedó en regla».',
   'De acuerdo con el artículo 56 de la Ley 1333 de 2009 y con el artículo 277 de la Constitución, la actuación más ajustada de la procuradora es',
  ('requerir la comunicación omitida y revisar el archivo para intervenir, porque la autoridad debía comunicarle la apertura y la terminación del procedimiento', 'Correcto. El art. 56 obliga a comunicar a los procuradores judiciales ambientales y agrarios los autos de apertura y terminación.'),
  [('archivar su propia actuación, porque comunicar los autos al procurador judicial es una facultad discrecional que la corporación puede no ejercer', 'Es un deber legal, no una facultad.'),
   ('declarar ella misma nulo el auto de archivo, porque la falta de comunicación al Ministerio Público invalida de pleno derecho todo lo decidido por la corporación', 'La procuradora no anula actos de la CAR.'),
   ('denunciar a la empresa ante la Fiscalía, porque la omisión de comunicar los autos al procurador es un delito que comete el investigado', 'El deber es de la autoridad, no del investigado.')],
  'Ley 1333 de 2009, art. 56; CP, art. 277', lib='L1333', d=3, b=5, f='mejor', r='Apertura y terminación del sancionatorio se comunican al procurador judicial ambiental.'),

 MQ('M38q18', 'Tras los descargos de una porcícola de Melgar, Cortolima decretó pruebas por 30 días, luego prorrogó el término hasta 60 con base en un concepto técnico y, al vencer, quiere prorrogarlo otros 30 días porque el laboratorio no entregó un análisis. La porcícola se opone y pide que se le dé traslado para alegar. El procurador judicial ambiental y agrario conceptúa.',
   'De acuerdo con el artículo 26 de la Ley 1333 de 2009 y con la remisión a los alegatos del CPACA que hizo la Ley 2387 de 2024, el concepto debe señalar que',
  ('no cabe otra prórroga y debe correrse traslado para alegatos, porque el período probatorio se prorroga una sola vez hasta 60 días y hubo pruebas', 'Correcto. Art. 26: 30 días prorrogables una vez hasta 60. Si hubo pruebas, siguen los alegatos (CPACA, art. 48).'),
  [('cabe una nueva prórroga, porque el término probatorio puede extenderse cuantas veces lo exija la obtención de una prueba técnica decretada en el expediente', 'La ley permite una sola prórroga.'),
   ('no cabe otra prórroga y debe decidirse de fondo sin alegatos, porque en el sancionatorio ambiental no existe en ningún caso la etapa de alegar', 'La Ley 2387 incorporó los alegatos cuando hubo período probatorio.'),
   ('cabe una nueva prórroga, porque el término de pruebas es de 90 días según el CPACA y aplica cuando la ley especial es insuficiente', 'Ni el CPACA prevé 90 días ni la ley especial es insuficiente aquí.')],
  'Ley 1333 de 2009, art. 26; Ley 2387 de 2024, art. 8; Ley 1437 de 2011, art. 48', lib='L1333', d=3, b=4, f='quesigue', r='Pruebas: 30 días, una prórroga hasta 60; luego alegatos.'),

 MQ('M38q19', 'Una mina de carbón a cielo abierto en La Guajira produce 1.200.000 toneladas al año y tiene licencia ambiental de la ANLA. Para ampliar su captación de agua, la empresa pidió y obtuvo directamente de Corpoguajira una concesión de aguas superficiales. Una comunidad de Riohacha se queja ante el procurador judicial ambiental y agrario, porque el río ya tiene déficit en verano.',
   'De acuerdo con los artículos 3 y 8 del Decreto 2041 de 2014, compilado en el Decreto 1076 de 2015, el concepto del procurador judicial debe advertir que',
  ('la corporación no era competente, porque el proyecto es de la ANLA por su volumen y los permisos de recursos naturales quedan dentro de esa licencia', 'Correcto. La licencia lleva implícitos los permisos y las CAR no otorgan permisos para proyectos que licencia la ANLA.'),
  [('la corporación era competente, porque las concesiones de agua siempre las otorga la corporación autónoma regional de la jurisdicción donde está la fuente', 'Regla general que cede ante la licencia de competencia de la ANLA.'),
   ('la concesión es válida pero requiere aval del Ministerio de Minas, porque toda decisión sobre recursos de un proyecto minero es concurrente', 'El Ministerio de Minas no avala permisos ambientales.'),
   ('la corporación no era competente, porque las concesiones de agua para minería las otorga la Agencia Nacional de Minería dentro del título', 'Misma conclusión, razón falsa: la ANM no es autoridad ambiental.')],
  'Decreto 2041 de 2014, arts. 3 y 8, num. 2 (Decreto 1076 de 2015)', lib='D2041', d=3, b=4, f='quien', r='Proyecto ANLA: sus permisos van dentro de la licencia; la CAR no los otorga aparte.'),

 MQ('M38q20', 'Una empresa de Sogamoso proyecta una mina de carbón a cielo abierto que producirá 600.000 toneladas al año. Pidió la licencia ambiental a la ANLA, que la devolvió por falta de competencia, y la empresa sostiene que «todo el carbón es nacional». Corpoboyacá pregunta al procurador judicial ambiental y agrario si debe tramitarla ella.',
   'De acuerdo con los artículos 8 y 9 del Decreto 2041 de 2014, compilado en el Decreto 1076 de 2015, la licencia de este proyecto la otorga',
  ('la corporación regional, porque la ANLA solo licencia la explotación de carbón desde 800.000 toneladas al año y por debajo es competente la corporación', 'Correcto. El umbral de la ANLA para carbón es de 800.000 toneladas/año; por debajo licencia la CAR.'),
  [('la ANLA, porque la explotación de carbón es una actividad estratégica que siempre licencia la autoridad nacional, sin importar el volumen anual de producción', 'Hay un umbral de producción.'),
   ('la Agencia Nacional de Minería, porque la licencia ambiental de la explotación se otorga junto con el contrato de concesión minera', 'La ANM es autoridad minera, no ambiental.'),
   ('el Ministerio de Ambiente, porque cuando la ANLA declina la competencia el trámite pasa al Ministerio y no a la corporación regional', 'Mecanismo inexistente.')],
  'Decreto 2041 de 2014, arts. 8, num. 2, y 9, num. 1 (Decreto 1076 de 2015)', lib='D2041', d=3, b=3, f='contrastado', r='Carbón: desde 800.000 t/año, ANLA; por debajo, la CAR.'),

 MQ('M38q21', 'La ANLA evalúa la licencia de un campo de producción de hidrocarburos cerca de Aguachica. Los estudios muestran un riesgo de contaminación grave e irreversible del acuífero que abastece a tres veredas, pero no hay certeza científica absoluta. La empresa sostiene que, mientras no se pruebe el daño, la ANLA debe otorgar la licencia sin condiciones. El procurador judicial ambiental y agrario interviene en el trámite.',
   'De acuerdo con el numeral 6 del artículo 1 de la Ley 99 de 1993 y con el artículo 80 de la Constitución, el procurador judicial debe sostener que',
  ('la falta de certeza absoluta no impide negar la licencia o exigir medidas eficaces, porque así lo ordena el principio de precaución ante peligro grave', 'Correcto. Ante peligro de daño grave e irreversible, la falta de certeza científica absoluta no es razón para postergar medidas eficaces.'),
  [('la ANLA debe otorgar la licencia sin condiciones, porque solo puede negarla o condicionarla cuando el daño al acuífero esté plenamente demostrado', 'Es justamente lo que el principio de precaución excluye.'),
   ('la ANLA debe aplazar indefinidamente la decisión, porque el principio de precaución impide decidir mientras exista cualquier incertidumbre', 'La precaución exige medidas eficaces, no aplazar sin término.'),
   ('el procurador puede negar la licencia por precaución, porque el Ministerio Público decide en las actuaciones ambientales que vigila', 'Silla equivocada: decide la ANLA; el procurador conceptúa.')],
  'Ley 99 de 1993, art. 1, num. 6; CP, art. 80', lib='L99', d=3, b=4, f='mejor', r='Precaución: sin certeza absoluta igual se adoptan medidas eficaces.'),

 MQ('M38q22', 'El relleno sanitario de Turbo está colapsando: los lixiviados ya llegan a una ciénaga de la que pescan 200 familias, y los informes técnicos prevén un derrame mayor en las próximas lluvias, dentro de pocos días. El procurador judicial ambiental y agrario decide presentar acción popular con medidas cautelares contra el municipio y la empresa operadora. Su asistente le advierte que primero debe pedir medidas al municipio y esperar 15 días.',
   'De acuerdo con el artículo 144 del CPACA y con los artículos 12 y 25 de la Ley 472 de 1998, el procurador judicial',
  ('puede demandar sin la reclamación previa, porque la ley exceptúa ese requisito cuando hay inminente peligro de perjuicio irremediable y él lo sustenta', 'Correcto. El art. 144 permite prescindir de la reclamación previa ante inminente perjuicio irremediable, que debe sustentarse en la demanda.'),
  [('debe esperar los quince días de la reclamación previa, porque el requisito de procedibilidad de la acción popular no admite ninguna excepción', 'Hay una excepción expresa por perjuicio irremediable.'),
   ('no puede demandar, porque el Ministerio Público solo actúa en la acción popular como interviniente y no tiene legitimación propia para presentarla ante el juez', 'La Ley 472 legitima a la Procuraduría para presentarla.'),
   ('debe presentar acción de tutela y no popular, porque los derechos colectivos solo se protegen por tutela cuando el daño es inminente', 'La vía propia para derechos colectivos es la acción popular.')],
  'Ley 1437 de 2011, art. 144; Ley 472 de 1998, arts. 12 y 25', lib='L1437P2', d=3, b=5, f='mejor', r='Acción popular: reclamación previa, salvo perjuicio irremediable inminente sustentado.'),

 MQ('M38q23', 'En Magangué, una planta de beneficio animal vierte sangre al caño que pasa por el barrio. Los informes no muestran un peligro inminente, sino una afectación sostenida que se agravaría con los años. Unos vecinos piden al procurador judicial ambiental y agrario que presente de inmediato acción popular, sin dirigirse antes al municipio, porque «la autoridad nunca responde».',
   'De acuerdo con el artículo 144 del CPACA, que regula la acción de protección de los derechos e intereses colectivos, antes de demandar el procurador judicial debe',
  ('pedir al municipio que adopte las medidas de protección y esperar quince días o su negativa, porque no hay peligro inminente que releve del requisito', 'Correcto. Sin inminente perjuicio irremediable, la reclamación previa es requisito de procedibilidad.'),
  [('presentar la demanda de inmediato, porque cuando el demandante es el Ministerio Público no se le exige la reclamación previa ante la autoridad', 'El requisito no exime al Ministerio Público.'),
   ('agotar la conciliación extrajudicial ante otro procurador, porque es requisito de procedibilidad de todas las demandas que se presentan contra el Estado', 'La acción popular no exige conciliación previa.'),
   ('presentar la demanda de inmediato, porque basta afirmar que la autoridad no suele responder para que se entienda negada la reclamación', 'La negativa debe producirse frente a una reclamación efectivamente presentada.')],
  'Ley 1437 de 2011, art. 144', lib='L1437P2', d=3, b=4, f='contrastado', r='Sin peligro inminente: primero reclamación y quince días.'),

 MQ('M38q24', 'En Buenaventura, la ampliación de un muelle con licencia ambiental está rellenando un manglar que la licencia ordenaba conservar, según informes técnicos y fotografías. Sesenta pescadores y dos juntas de acción comunal acuden al procurador judicial ambiental y agrario y le preguntan si todavía puede pedirse una audiencia pública ambiental, ya que la obra empezó hace un año.',
   'De acuerdo con el artículo 72 de la Ley 99 de 1993, el procurador judicial debe explicar que la audiencia',
  ('procede durante la ejecución por la violación manifiesta de requisitos, y la pueden pedir, entre otros, cien personas o tres entidades sin ánimo de lucro', 'Correcto. El art. 72 la admite durante la ejecución cuando la violación es manifiesta; sesenta personas y dos juntas no bastan solas.'),
  [('ya no procede, porque la audiencia pública ambiental solo puede celebrarse antes de que se expida el acto administrativo que otorga o niega la licencia ambiental', 'Olvida la audiencia durante la ejecución.'),
   ('procede a solicitud de cualquier persona, porque la audiencia pública es un mecanismo de participación sin requisitos de legitimación', 'La ley exige número mínimo de personas o entidades, o ciertas autoridades.'),
   ('procede y su sola convocatoria suspende la licencia, porque mientras se celebra la audiencia la obra no puede continuar ejecutándose', 'La convocatoria no suspende la licencia.')],
  'Ley 99 de 1993, art. 72', lib='L99', d=3, b=4, f='quepasa', r='Audiencia ambiental: también durante la ejecución si la violación es manifiesta.'),

 MQ('M38q25', 'En diciembre de 2026, el procurador judicial ambiental y agrario de Quibdó recibe fotos y coordenadas de una draga que explota oro sin título en el río Atrato, río reconocido como sujeto de derechos. Codechocó no ha impuesto medidas. Un concejal le propone presentar una nueva tutela ante la Corte Constitucional para que ordene destruir la draga.',
   'De acuerdo con la Sentencia T-622 de 2016, sus órdenes de seguimiento y la Ley 1333 de 2009, la actuación más ajustada del procurador judicial es',
  ('requerir a Codechocó medidas preventivas y reportar el hecho en el seguimiento que lidera la Procuraduría ante el Tribunal Administrativo de Cundinamarca', 'Correcto. La orden novena encargó el seguimiento a la Procuraduría (con Defensoría y Contraloría) bajo supervisión del Tribunal Administrativo de Cundinamarca; la CAR tiene facultad preventiva.'),
  [('presentar una nueva tutela ante la Corte Constitucional, porque cada hecho nuevo que afecte al río Atrato exige un amparo distinto, autónomo y directo', 'La tutela no se presenta ante la Corte y ya existe un fallo con seguimiento.'),
   ('abstenerse de actuar, porque al declarar al río sujeto de derechos la Corte asumió en forma exclusiva toda medida de protección', 'Inacción: la sentencia reparte responsabilidades y la autoridad ambiental conserva sus funciones.'),
   ('ordenar él mismo la destrucción de la draga, porque la sentencia autorizó al Ministerio Público para ejecutar las operaciones contra la minería', 'Silla equivocada: el procurador no ejecuta operativos.')],
  'Sentencia T-622 de 2016, órdenes cuarta a novena; Ley 1333 de 2009, art. 36', lib='T622', d=3, b=5, f='mejor', r='Atrato: seguimiento con la Procuraduría ante el Tribunal Administrativo de Cundinamarca.'),

 MQ('M38q26', 'Un informe de Corpoamazonia, con imágenes satelitales, muestra que un particular taló 40 hectáreas contiguas de bosque natural en Cartagena del Chairá para potrerizar. La corporación propone no abrir sancionatorio y limitarse a enviar copia a la Fiscalía, «porque el delito absorbe la infracción». El procurador judicial ambiental y agrario de Florencia revisa la propuesta.',
   'De acuerdo con el artículo 330 del Código Penal, modificado por la Ley 2111 de 2021, y con el artículo 21 de la Ley 1333 de 2009, la actuación más ajustada del procurador judicial es',
  ('pedir que se abra el sancionatorio con medidas y se informe a la Fiscalía la posible deforestación agravada, porque ambas responsabilidades son autónomas', 'Correcto. Art. 330: deforestación, con pena aumentada a la mitad si supera 30 hectáreas; el proceso penal no impide el sancionatorio.'),
  [('avalar que solo se envíe copia a la Fiscalía, porque cuando la conducta es delito la responsabilidad administrativa ambiental queda absorbida por la responsabilidad penal', 'No hay absorción: la Ley 1333 prevé que coexistan.'),
   ('pedir solo el sancionatorio, porque la deforestación es delito únicamente cuando ocurre dentro de parques nacionales o reservas forestales', 'El tipo del art. 330 no exige área protegida; esa es una agravante.'),
   ('pedir solo el sancionatorio, porque la tala para potrerizar es una infracción administrativa que la ley penal nunca ha tipificado', 'La Ley 2111 tipificó la deforestación.')],
  'Código Penal, art. 330 (Ley 2111 de 2021, art. 1); Ley 1333 de 2009, art. 21', lib='L2111', d=3, b=4, f='mejor', r='Deforestación: delito y sancionatorio, en paralelo.'),

 MQ('M38q27', 'El propietario de un predio de Zipaquirá está drenando un humedal dentro de su finca para sembrar pasto. Cuando la CAR le advierte que debe suspender, responde que el predio es suyo, que tiene escritura registrada y que en su propiedad privada puede hacer lo que quiera. Los vecinos consultan al procurador judicial ambiental y agrario.',
   'De acuerdo con los artículos 58, 79 y 80 de la Constitución, el procurador judicial debe sostener que',
  ('la propiedad privada tiene una función ecológica inherente, por lo que su ejercicio está limitado por la protección del ambiente y del humedal', 'Correcto. El art. 58 establece que la propiedad es una función social a la que es inherente una función ecológica.'),
  [('el propietario puede drenar el humedal, porque el derecho de propiedad privada registrado es absoluto y prevalece sobre el interés ambiental', 'La propiedad no es absoluta: tiene función social y ecológica.'),
   ('el propietario puede drenar solo si indemniza a los vecinos, porque el daño ambiental en predio propio se resuelve con una compensación civil', 'No es una cuestión de indemnizar a vecinos; es protección del ambiente.'),
   ('la CAR debe expropiar el predio antes de intervenir, porque solo después de adquirirlo puede limitar el uso que el propietario haga del humedal', 'La autoridad puede imponer medidas sin expropiar.')],
  'CP, arts. 58, 79 y 80', lib='CPAMB', d=2, b=3, f='comprension', r='La propiedad tiene función ecológica.'),

 MQ('M38q28', 'Corpoamazonia, en Leticia, investiga a un comerciante por tráfico de fauna. El investigado fue sancionado por la misma corporación en 2023 por una conducta similar, pero esa sanción nunca se reportó al Registro Único de Infractores Ambientales. La subdirectora dice que, como no hay reporte, no puede considerar la reincidencia y que reportar «es opcional». El procurador judicial ambiental y agrario revisa el caso.',
   'De acuerdo con los artículos 57 a 59 de la Ley 1333 de 2009, la actuación más ajustada del procurador judicial es',
  ('pedir que se reporte la sanción omitida y dar traslado disciplinario, porque reportar al registro es obligatorio y omitirlo es una falta disciplinaria', 'Correcto. El reporte al RUIA es obligatorio y su omisión es falta disciplinaria; el registro sirve para establecer la reincidencia.'),
  [('aceptar que el reporte es opcional, porque el registro de infractores es una herramienta estadística sin consecuencias jurídicas en los procesos sancionatorios', 'El registro es obligatorio y sirve para probar reincidencia.'),
   ('inscribir él mismo la sanción en el registro, porque el procurador judicial es quien administra el Registro Único de Infractores Ambientales', 'Silla equivocada: lo administra el sector ambiental y reporta la autoridad.'),
   ('pedir que se archive la nueva investigación, porque la sanción no reportada impide adelantar otro proceso contra el mismo infractor', 'La falta de reporte no impide investigar nuevos hechos.')],
  'Ley 1333 de 2009, arts. 57 a 59', lib='L1333', d=3, b=4, f='mejor', r='Reportar al RUIA es obligatorio; omitirlo es falta disciplinaria.'),
]

PACK = MOD('M38', '38', 'Derecho ambiental y procedimiento sancionatorio ambiental',
  'Constitución ecológica, Ley 99 de 1993, licencia ambiental, Ley 1333 de 2009 reformada por la Ley 2387 de 2024, delitos ambientales de la Ley 2111 de 2021 y el seguimiento al río Atrato',
  '#DDF2E3', 'inferido', [1, 3, 11],
  'Funciones 1, 3 y 11: intervenir como agente del Ministerio Público en asuntos ambientales y hacer seguimiento a las autoridades que imponen y ejecutan medidas y sanciones ambientales', 4,
  LECC, MAPA, QS, CARDS)

EX = {
'M38q01': '''**La regla.** En materia ambiental **se presume la culpa o el dolo** del infractor, que tiene la carga de la prueba y puede desvirtuarla con todos los medios legales (Ley 1333, art. 1, par., y art. 5, par. 1). La fuerza mayor o el caso fortuito y el hecho de un tercero son **eximentes** (art. 8), pero quien los alega debe probarlos.

**Interpretación.** La presunción invierte la regla del derecho sancionatorio común: la autoridad prueba el hecho y la afectación; el investigado prueba que no actuó con culpa o que operó una eximente. Es una presunción legal, no de derecho: admite prueba en contrario.

**En este caso.** La empresa alega un aguacero extraordinario sin registros de lluvia ni otra prueba. No desvirtuó la presunción. El concepto debe decirlo así.

**Las trampas.** Exigir al Estado probar la culpa es aplicar la regla general donde rige la especial. La certificación ISO es relleno. Afirmar que la presunción no admite prueba en contrario es el error opuesto: la eximente probada sí libera.''',
'M38q02': '''**La regla.** Dentro de los **diez días hábiles** siguientes a la notificación del pliego de cargos, el presunto infractor puede presentar descargos y solicitar pruebas (Ley 1333, art. 25). Los plazos de días señalados en la ley se entienden hábiles (Ley 4 de 1913, art. 62).

**Interpretación.** El término especial de la Ley 1333 desplaza al de quince días del artículo 47 del CPACA. Empieza a correr el día siguiente a la notificación y excluye sábados, domingos y festivos.

**Paso a paso.** Notificación: lunes 15 de marzo de 2027. Días hábiles: 16, 17, 18 y 19 de marzo (4); el 22 es festivo; 23 y 24 (6); el 25 y el 26 son festivos (Jueves y Viernes Santo); 29, 30 y 31 de marzo (9) y jueves 1 de abril (10). Vence el **jueves 1 de abril de 2027**.

**En este caso.** Los descargos se radicaron el último día: son oportunos.

**Las trampas.** Contar días calendario o desde el día de la notificación da un vencimiento anterior. Llegar a «oportunos» por los quince días del CPACA es acertar con la razón equivocada.''',
'M38q03': '''**La regla.** La acción sancionatoria ambiental **caduca a los veinte años** de sucedido el hecho u omisión; si son sucesivos, el término corre desde el último día, y **mientras las condiciones de violación persistan, la acción puede iniciarse en cualquier tiempo** (Ley 1333, art. 10). El parágrafo que adicionó la Ley 2387 de 2024 fija en cinco años, prorrogables por igual término mediante resolución motivada, la duración del procedimiento.

**Interpretación.** Son dos reglas distintas: una fija el plazo para iniciar (veinte años o en cualquier tiempo si persiste la afectación) y otra limita cuánto puede durar el trámite ya iniciado. La regla general de tres años del CPACA (art. 52) no aplica porque hay norma especial.

**En este caso.** El dique sigue en pie y el morichal no se recupera: la violación persiste y, además, no han pasado veinte años. La acción no ha caducado.

**Las trampas.** Los tres años del CPACA son la regla general desplazada. Los cinco años del parágrafo no se cuentan desde el hecho. Y la ley no volvió imprescriptible la acción.''',
'M38q04': '''**La regla.** El parágrafo del artículo 10 de la Ley 1333, adicionado por el artículo 18 de la Ley 2387 de 2024, ordenó a las autoridades formular, dentro del año siguiente a la vigencia de la ley, un **plan de descongestión** para los procesos con más de quince años, resolverlos en tres años, y calificó como **falta disciplinaria** su incumplimiento. El procurador vigila la conducta de quienes desempeñan funciones públicas (CP, art. 277).

**Interpretación.** La ley no terminó esos procesos ni previó que caducaran de pleno derecho: impuso un deber de gestión con consecuencia disciplinaria. El agente del Ministerio Público no decide el sancionatorio; requiere, conceptúa y da traslado.

**En este caso.** Corpamag no formuló plan para un proceso de 2009. Lo ajustado es requerir el plan y la decisión del caso y dar traslado disciplinario por la omisión.

**Las trampas.** Declarar la caducidad o archivar es la silla de la autoridad. Esperar veinte años ignora el plan. Afirmar que los procesos terminaron de pleno derecho inventa un efecto que la ley no previó.''',
'M38q05': '''**La regla.** Además de las autoridades ambientales, las entidades territoriales y la **Policía Nacional**, entre otras, están investidas **a prevención** para imponer y ejecutar las medidas preventivas; deben trasladar lo actuado a la autoridad ambiental competente **dentro de los cinco días hábiles** siguientes, y las sanciones las impone la autoridad ambiental competente (Ley 1333, art. 2, modificado por la Ley 2387 de 2024).

**Interpretación.** La facultad a prevención es para actuar de inmediato, no para quedarse con el caso: la competencia sancionatoria sigue en la autoridad ambiental.

**En este caso.** La Policía decomisó la madera en Mocoa; pasaron tres semanas sin traslado a Corpoamazonia y el comandante anuncia una multa. El procurador debe exigir el traslado: la Policía no sanciona.

**Las trampas.** Creer que quien previene asume la competencia confunde medida con sanción. El decomiso preventivo de la Policía no es ilegal per se. Y no es una incautación penal que legalice un juez de garantías. Que sea la primera infracción es relleno.''',
'M38q06': '''**La regla.** En flagrancia, la medida preventiva se impone mediante acta en la que consten los motivos, firmada por el funcionario y por el infractor o, si se niega, por un testigo, y debe **legalizarse en un término no mayor a tres días** (Ley 1333, art. 15). Los plazos de días de la ley se cuentan hábiles (Ley 4 de 1913, art. 62).

**Interpretación.** Después, la autoridad tiene hasta diez días para evaluar si hay mérito para el sancionatorio (art. 16); son dos términos sucesivos que no se confunden.

**Paso a paso.** Acta: jueves 18 de marzo de 2027. Hábiles siguientes: viernes 19 (1); sábado y domingo no cuentan; lunes 22 es festivo; martes 23 (2) y miércoles 24 (3). Vence el **miércoles 24 de marzo de 2027**.

**En este caso.** La firma del testigo por negativa del infractor es válida; lo que el procurador controla es el término.

**Las trampas.** Días calendario dan el domingo 21. Contar el día del acta da el 23. Los diez días del art. 16 son otro término.''',
'M38q07': '''**La regla.** Las medidas preventivas son de **ejecución inmediata**, tienen carácter preventivo y transitorio, surten efectos inmediatos, **contra ellas no procede recurso alguno** y se aplican sin perjuicio de las sanciones (Ley 1333, art. 32). La suspensión de obra o actividad procede, entre otros casos, cuando se ejecuta sin licencia (art. 36).

**Interpretación.** La medida no es sanción: no exige descargos previos ni define responsabilidad. La defensa del afectado se ejerce en el procedimiento sancionatorio y pidiendo el levantamiento cuando desaparezcan las causas.

**En este caso.** La CAM suspendió la extracción en Garzón por falta de licencia. El recurso de reposición es improcedente y la medida se cumple de inmediato.

**Las trampas.** Aplicar la regla general de recursos del CPACA ignora la norma especial. Exigir descargos antes de la medida confunde medida y sanción. Llamar a la medida «sanción definitiva» acierta en la improcedencia por una razón falsa. Los treinta empleos son relleno.''',
'M38q08': '''**La regla.** Legalizada la medida impuesta en flagrancia, la autoridad debe, en un término **no mayor a diez días**, evaluar si existe mérito para iniciar el procedimiento sancionatorio; si no lo hay, procede el **levantamiento** inmediato de la medida (Ley 1333, art. 16). Las medidas son **transitorias** (art. 32) y se levantan cuando desaparecen sus causas (art. 35).

**Interpretación.** La transitoriedad impide que la suspensión funcione como sanción sin proceso. La función de seguimiento a las autoridades que imponen medidas se ejerce requiriendo que la autoridad decida.

**En este caso.** Corpocesar dejó la suspensión vigente más de dos años sin evaluar el mérito. Lo ajustado es requerirle decidir si abre el sancionatorio o levanta la medida.

**Las trampas.** La medida no dura «lo que la autoridad quiera». La procuradora no revoca actos de la corporación ni «absuelve» al usuario. Y la suspensión no se convierte en cierre definitivo por el paso del tiempo.''',
'M38q09': '''**La regla.** Las medidas preventivas se levantan de oficio o a petición cuando se compruebe que **desaparecieron las causas** que las originaron (Ley 1333, art. 35). Los costos en que incurra la autoridad con ocasión de las medidas son a cargo del infractor y **deben cancelarse antes de poder devolver el bien** o reiniciar la actividad (art. 34).

**Interpretación.** El levantamiento no depende del fin del sancionatorio: la medida es transitoria. Pero levantarla no extingue la infracción ya cometida; el procedimiento sigue su curso.

**En este caso.** El operador obtuvo la licencia y una visita verificó que la cumple: desapareció la causa. La CAM debe levantar la medida, previo pago de los costos, como el parqueo de la volqueta.

**Las trampas.** Exigir esperar la decisión final confunde medida y sanción. Levantar sin cobrar costos olvida el art. 34. Archivar el sancionatorio porque ya hay licencia supone que la licencia posterior borra la explotación anterior sin ella.''',
'M38q10': '''**La regla.** La indagación preliminar busca verificar la ocurrencia de la conducta, si es constitutiva de infracción o si hay causal eximente; tiene un **término máximo de seis meses**, culmina con el **archivo definitivo o el auto de apertura** de la investigación y **se limita a los hechos denunciados y los que le sean conexos** (Ley 1333, art. 17).

**Interpretación.** El límite temporal protege al indagado; el límite objetivo evita indagaciones genéricas. Un hecho nuevo no conexo exige su propia actuación.

**En este caso.** La indagación por la tala lleva diez meses y la CVS quiere ampliarla a un vertimiento en otra finca sin relación. Debe cerrarse con archivo o apertura, y el vertimiento tramitarse aparte.

**Las trampas.** No es indefinida ni universal. Vencer los seis meses no extingue la acción, que caduca a los veinte años. Y la indagación no termina con cargos, sino con archivo o apertura. Las fotos del ganado son relleno.''',
'M38q11': '''**La regla.** Las causales de cesación (muerte del investigado, inexistencia del hecho, que la conducta no sea imputable o que la actividad esté legalmente amparada) están en el art. 9 de la Ley 1333. La cesación **solo puede declararse antes del auto de formulación de cargos, excepto en el caso de fallecimiento** del infractor (art. 23). Después, la autoridad decide de fondo y puede **exonerar** de responsabilidad (art. 27).

**Interpretación.** Formulados los cargos, el procedimiento debe cerrarse con una decisión motivada sobre la responsabilidad. El resultado práctico (no sancionar) es el mismo, pero la forma importa.

**En este caso.** Se probó que había licencia vigente después de los cargos. Ya no cabe cesación: debe exonerarse en la decisión de fondo.

**Las trampas.** Decir que la cesación cabe en cualquier etapa ignora el art. 23. El acuerdo entre investigado y autoridad no es causal. Y la autoridad sí puede exonerar después de los cargos.''',
'M38q12': '''**La regla.** El art. 18A de la Ley 1333, adicionado por la Ley 2387 de 2024, permite al presunto infractor pedir, **hasta antes de la decisión** de responsabilidad, la suspensión del procedimiento para ejecutar un plan de corrección o compensación, con garantía. La suspensión dura máximo dos años, prorrogables hasta la mitad. El **parágrafo 4** excluye a quien **se haya beneficiado de esta figura en los cinco años anteriores**.

**Interpretación.** La figura premia la reparación, pero no puede convertirse en un beneficio recurrente que vacíe el sancionatorio.

**En este caso.** La empresa la pidió a tiempo y con plan viable, pero en 2023 ya obtuvo la suspensión en otro proceso: está excluida.

**Las trampas.** Decir que no tiene límite olvida el parágrafo 4. Decir que solo procede antes de los cargos llega a la conclusión correcta con la razón falsa. Y el plazo no es de cinco años.''',
'M38q13': '''**La regla.** El art. 11 de la Ley 2387 de 2024 premia la **confesión** con una rebaja de la multa: **30 %** si se confiesa antes del inicio del procedimiento sancionatorio y **15 %** si se confiesa después de iniciado y antes de la formulación de cargos. No procede en flagrancia.

**Interpretación.** El beneficio decrece a medida que avanza el procedimiento, porque la confesión ahorra menos actividad estatal. La rebaja se aplica sobre la multa ya tasada con los criterios ordinarios.

**Paso a paso.** Apertura: 2 de febrero de 2027. Confesión: 1 de marzo, después de la apertura y antes de los cargos → 15 %. Multa tasada: 400 SMMLV. 15 % de 400 = 60. 400 − 60 = **340 SMMLV**.

**En este caso.** La infracción se detectó en visita programada, no en flagrancia: la rebaja procede.

**Las trampas.** El 30 % exige confesar antes de que el procedimiento empiece (daría 280). Negar toda rebaja olvida el 15 %. La mitad es una cifra inventada.''',
'M38q14': '''**La regla.** El art. 40 de la Ley 1333 enumera las sanciones (multas, cierre, revocatoria o caducidad, demolición, decomiso, restitución, trabajo comunitario y amonestación escrita). El art. 37, modificado por la Ley 2387 de 2024, dispone que la **amonestación escrita** se aplica **solo a personas naturales**.

**Interpretación.** La autoridad elige la sanción con los criterios de gravedad y proporcionalidad, pero dentro de las restricciones de la ley: la naturaleza del infractor es una de ellas.

**En este caso.** El infractor es una sociedad minera. La amonestación no procede; Codechocó debe escoger otra sanción proporcional, como la multa.

**Las trampas.** La libertad de elección no supera la restricción expresa del art. 37. Los cursos de educación ambiental acompañan la amonestación de personas naturales; no la reemplazan para las jurídicas. La amonestación no fue suprimida. El número de trabajadores es relleno.''',
}

EX.update({
'M38q15': '''**La regla.** Dentro de los **ochenta días hábiles** siguientes a los descargos o a los alegatos, la autoridad debe declarar o no la responsabilidad; si excede el término, debe **informar a la Procuraduría** (Ley 1333, art. 27, modificado por la Ley 2387 de 2024, art. 9).

**Interpretación.** La consecuencia que prevé la ley para la mora es el aviso al órgano de control, que permite valorar la responsabilidad disciplinaria del funcionario. La ley no establece pérdida de competencia, nulidad ni silencio positivo; inferirlos dejaría sin protección el bien ambiental.

**En este caso.** Cardique superó el término y no informó. Lo ajustado es requerir la decisión y valorar la falta disciplinaria por la mora y por no informar.

**Las trampas.** La nulidad y la pérdida automática de competencia no están en la ley. El archivo por «decisión tácita favorable» inventa un silencio positivo. Y decir que el término es orientador y sin consecuencias olvida el deber de informar a la Procuraduría.''',
'M38q16': '''**La regla.** Si los hechos materia del procedimiento sancionatorio fueren constitutivos de delito, falta disciplinaria u otro tipo de infracción administrativa, la autoridad ambiental **pondrá en conocimiento** a las autoridades correspondientes y acompañará copia de los documentos; **la existencia de un proceso penal, disciplinario o administrativo no dará lugar a la suspensión** del procedimiento sancionatorio ambiental (Ley 1333, art. 21).

**Interpretación.** Las responsabilidades penal y administrativa ambiental son autónomas: protegen fines distintos y la ley previó expresamente su coexistencia. No hay prejudicialidad.

**En este caso.** La CRQ debe continuar el sancionatorio contra el contratista e informar a la Fiscalía, que ya actúa.

**Las trampas.** Suspender por prelación penal contradice el texto del art. 21. Invocar el doble juzgamiento desconoce que se trata de responsabilidades distintas. Remitir el expediente a la Fiscalía supone que la autoridad pierde competencia, cuando solo debe informar.''',
'M38q17': '''**La regla.** Las autoridades que adelanten procesos sancionatorios ambientales deben **comunicar a los procuradores judiciales ambientales y agrarios los autos de apertura y terminación** de los procesos (Ley 1333, art. 56). El Procurador General y sus delegados intervienen en los procesos y ante las autoridades administrativas cuando sea necesario en defensa del orden jurídico y del ambiente (CP, art. 277, nums. 4 y 7).

**Interpretación.** La comunicación permite que el agente del Ministerio Público decida si interviene; omitirla es un incumplimiento de un deber legal de la autoridad.

**En este caso.** La CRC nunca comunicó apertura ni archivo. La procuradora debe requerir la comunicación omitida y revisar el auto de archivo para valorar su intervención y las acciones que procedan.

**Las trampas.** Comunicar no es potestativo. La procuradora no declara nulos los actos de la corporación. Y el deber omitido es de la autoridad, no de la empresa investigada; la declaración del gerente a la prensa es relleno.''',
'M38q18': '''**La regla.** Cuando hay pruebas por practicar, se decretan por un término de **treinta días**, que puede **prorrogarse por una sola vez y hasta por sesenta días**, con base en concepto técnico que lo justifique (Ley 1333, art. 26). La Ley 2387 de 2024 (art. 8) remitió al art. 48 del CPACA: vencido el período probatorio, se da traslado para **alegatos** por diez días.

**Interpretación.** El término probatorio es preclusivo: no puede extenderse indefinidamente por demoras de un laboratorio. Los alegatos solo proceden si hubo período probatorio.

**En este caso.** Cortolima ya decretó 30 días y prorrogó hasta 60. No cabe una segunda prórroga: debe correr traslado para alegar, porque hubo pruebas.

**Las trampas.** «Cuantas veces se necesite» contradice el «por una sola vez». Negar los alegatos ignora la reforma de 2024. Y el CPACA no prevé noventa días para pruebas.''',
'M38q19': '''**La regla.** La licencia ambiental **lleva implícitos todos los permisos, autorizaciones o concesiones** para el uso y aprovechamiento de recursos naturales renovables necesarios para el proyecto, y las autoridades ambientales regionales no pueden otorgar esos permisos para proyectos de competencia de la ANLA (Decreto 2041 de 2014, art. 3, compilado en el Decreto 1076 de 2015). La ANLA licencia la explotación de carbón cuando la producción proyectada es **igual o superior a 800.000 toneladas al año** (art. 8, num. 2).

**Interpretación.** La licencia es única: integra los permisos para evitar decisiones fragmentadas por distintas autoridades sobre un mismo proyecto.

**En este caso.** La mina produce 1.200.000 toneladas al año: es de la ANLA. Corpoguajira no podía otorgar por separado la concesión de aguas; el aprovechamiento debe tramitarse dentro de la licencia (por modificación, si es el caso).

**Las trampas.** La competencia general de la CAR por jurisdicción cede ante la regla especial. El Ministerio de Minas no avala permisos ambientales. Atribuir la concesión a la ANM confunde autoridad minera y ambiental.''',
'M38q20': '''**La regla.** La ANLA otorga la licencia de explotación de carbón cuando la producción proyectada es **igual o mayor a 800.000 toneladas al año** (Decreto 2041 de 2014, art. 8, num. 2). Por debajo de ese umbral, la competencia es de las **corporaciones autónomas regionales** (art. 9, num. 1), compilados en el Decreto 1076 de 2015.

**Interpretación.** El reparto se hace por umbrales objetivos de magnitud del proyecto, no por la naturaleza «estratégica» del mineral.

**En este caso.** El proyecto de Sogamoso producirá 600.000 toneladas al año: lo licencia Corpoboyacá. Contrasta con el caso de 1.200.000 toneladas, que es de la ANLA.

**Las trampas.** No todo el carbón es de competencia nacional. La ANM es autoridad minera y no otorga licencias ambientales. El Ministerio de Ambiente no recibe por defecto lo que la ANLA no tramita.''',
'M38q21': '''**La regla.** El proceso de desarrollo económico y social se orienta, entre otros, por el **principio de precaución**: cuando exista peligro de daño grave e irreversible, la falta de certeza científica absoluta no debe utilizarse como razón para postergar la adopción de medidas eficaces para impedir la degradación del medio ambiente (Ley 99, art. 1, num. 6). El Estado debe prevenir y controlar los factores de deterioro ambiental (CP, art. 80).

**Interpretación.** La precaución opera en la evaluación de la licencia: permite negarla o condicionarla con medidas eficaces sin esperar la prueba del daño. No es un mandato de parálisis indefinida.

**En este caso.** Hay riesgo de daño grave e irreversible al acuífero sin certeza absoluta. El procurador debe sostener que la ANLA puede negar la licencia o exigir medidas eficaces.

**Las trampas.** Exigir la prueba plena del daño es lo que el principio prohíbe. Aplazar sin término no es una medida eficaz. Y el procurador no decide la licencia: conceptúa.''',
'M38q22': '''**La regla.** Antes de presentar la demanda de protección de derechos colectivos, el demandante debe pedir a la autoridad que adopte las medidas necesarias; si no responde en **quince días** o se niega, puede acudir al juez. **Excepcionalmente** se puede prescindir de este requisito cuando exista **inminente peligro de ocurrir un perjuicio irremediable**, situación que debe sustentarse en la demanda (CPACA, art. 144). La Procuraduría está legitimada para presentar acciones populares (Ley 472, art. 12) y pueden pedirse medidas cautelares (art. 25).

**Interpretación.** La reclamación previa da a la administración la oportunidad de corregir; la excepción evita que ese trámite haga inútil la protección.

**En este caso.** Los informes prevén un derrame mayor en días: hay peligro inminente. El procurador puede demandar sin reclamación previa, sustentando el perjuicio.

**Las trampas.** El requisito sí admite excepción. El Ministerio Público no es solo interviniente: puede demandar. La tutela no es la vía para derechos colectivos.''',
'M38q23': '''**La regla.** El art. 144 del CPACA exige, como requisito previo a la acción popular, pedir a la autoridad que adopte las medidas de protección y esperar **quince días** o su negativa. Solo se prescinde del requisito si hay **inminente peligro de perjuicio irremediable**, que debe sustentarse.

**Interpretación.** La excepción es estricta. Una afectación sostenida que se agravaría con los años no es un peligro inminente. La regla no distingue entre demandantes: también obliga al Ministerio Público.

**En este caso.** En Magangué no hay peligro inminente. El procurador debe primero presentar la reclamación al municipio y esperar el plazo o la negativa. Contrasta con el relleno de Turbo, donde el derrame era cuestión de días.

**Las trampas.** El Ministerio Público no está exento. La acción popular no exige conciliación extrajudicial. Y la creencia de que «la autoridad nunca responde» no equivale a una negativa frente a una reclamación presentada.''',
'M38q24': '''**La regla.** El Procurador General o el Delegado para Asuntos Ambientales, el Defensor del Pueblo, el Ministro de Ambiente, las autoridades ambientales, los gobernadores, los alcaldes o **por lo menos cien personas o tres entidades sin ánimo de lucro** pueden solicitar una audiencia pública ambiental. La audiencia se celebra antes del acto que otorga la licencia y **también puede celebrarse durante la ejecución** de una obra autorizada **cuando fuere manifiesta la violación de los requisitos** exigidos para su otorgamiento (Ley 99, art. 72).

**Interpretación.** La audiencia es un mecanismo de participación con legitimación reglada. Durante la ejecución exige un supuesto calificado: violación manifiesta.

**En este caso.** El relleno del manglar que la licencia ordenaba conservar está documentado. La audiencia procede, pero sesenta personas y dos juntas no bastan solas: deben sumar cien personas o tres entidades, o acudir a uno de los sujetos legitimados.

**Las trampas.** No solo procede antes de la licencia. No la pide cualquier persona. Su convocatoria no suspende la licencia.''',
'M38q25': '''**La regla.** La Sentencia T-622 de 2016 reconoció al río Atrato como sujeto de derechos y dio órdenes sobre descontaminación, minería ilegal y seguridad alimentaria. La **orden novena** encargó el seguimiento a la Procuraduría, la Defensoría y la Contraloría, con la Procuraduría a la cabeza, bajo la supervisión del **Tribunal Administrativo de Cundinamarca** y de la Corte. Independientemente, la autoridad ambiental conserva su facultad de imponer **medidas preventivas** (Ley 1333, arts. 2 y 36).

**Interpretación.** La sentencia no desplaza las competencias ordinarias: las coordina. El canal para hechos nuevos es el mecanismo de seguimiento, más la exigencia a la autoridad competente.

**En este caso.** Una draga sin título opera en el Atrato y Codechocó no actúa. El procurador debe requerir la medida preventiva y reportar el hecho en el seguimiento.

**Las trampas.** No se presenta una nueva tutela ante la Corte (además, la tutela se presenta ante jueces de instancia). La Corte no asumió en exclusiva la protección. El procurador no ejecuta operativos.''',
'M38q26': '''**La regla.** El art. 330 del Código Penal, modificado por la Ley 2111 de 2021, sanciona la **deforestación**: talar, quemar, cortar, arrancar o destruir, sin permiso o con incumplimiento de la normativa, una hectárea o más de bosque natural, continua o discontinua, con prisión de 60 a 144 meses y multa; la pena **se aumenta en la mitad cuando se afectan más de 30 hectáreas contiguas** o la misma superficie de forma acumulada en hasta seis meses, o cuando la conducta busca acaparar tierras, cultivos ilícitos o infraestructura ilegal. A la vez, la existencia de un proceso penal no suspende el sancionatorio ambiental (Ley 1333, art. 21).

**Interpretación.** El delito no absorbe la infracción administrativa: son responsabilidades autónomas. La autoridad ambiental debe imponer medidas, adelantar el sancionatorio e informar a la Fiscalía.

**En este caso.** Cuarenta hectáreas taladas para potrerizar. El procurador debe pedir el sancionatorio con medidas y que se informe a la Fiscalía la posible deforestación con pena aumentada.

**Las trampas.** La absorción penal no existe. La deforestación no exige área protegida (eso agrava, art. 338). Y la Ley 2111 sí tipificó la conducta.''',
'M38q27': '''**La regla.** La propiedad es una **función social que implica obligaciones** y le es inherente una **función ecológica** (CP, art. 58, inc. 2). Todas las personas tienen derecho a un ambiente sano; el Estado protege la diversidad e integridad del ambiente y las áreas de especial importancia ecológica (art. 79), y previene y controla los factores de deterioro (art. 80).

**Interpretación.** El dominio privado no habilita a destruir un ecosistema: su ejercicio está limitado por la función ecológica. Por eso la autoridad ambiental puede imponer medidas en predios privados sin expropiarlos.

**En este caso.** El propietario de Zipaquirá no puede ampararse en la escritura para drenar el humedal.

**Las trampas.** La propiedad no es absoluta. El daño ambiental no se resuelve solo con indemnizar a los vecinos. Y la autoridad no necesita expropiar para limitar el uso.''',
'M38q28': '''**La regla.** La Ley 1333 creó el **Registro Único de Infractores Ambientales (RUIA)**. Las autoridades ambientales **deben reportar** las sanciones impuestas, el registro sirve para establecer la reincidencia y **la omisión del reporte constituye falta disciplinaria** (Ley 1333, arts. 57 a 59).

**Interpretación.** El registro es un instrumento obligatorio, no estadístico: sin él, la agravante por reincidencia pierde su soporte. El agente del Ministerio Público requiere el reporte y da traslado disciplinario.

**En este caso.** Corpoamazonia no reportó la sanción de 2023 y dice que reportar es opcional. Lo ajustado es pedir el reporte y dar traslado disciplinario.

**Las trampas.** El reporte no es opcional. El procurador no administra el registro ni inscribe sanciones. Y la omisión del reporte no impide investigar nuevos hechos.''',
})

ENSAYOS = [E('P38', 'g2', 'Un sancionatorio ambiental de punta a punta: de la draga en el río a la decisión', ['M38'], 9, '''
El examen no pregunta qué es una medida preventiva: lo sienta en la silla del procurador judicial ambiental y agrario y le pide escoger qué hacer frente a una autoridad que actúa, que no actúa o que actúa mal. Esta lectura sigue un solo expediente desde el primer día hasta la decisión, con el orden **hechos → problema jurídico → norma → valoración de la prueba → decisión**, y marca en cada etapa la trampa que el examen suele poner.

## Los hechos

Un sábado, una patrulla de la Policía encuentra en un río del Caquetá una retroexcavadora que extrae material de arrastre sin ningún permiso. Los policías levantan un acta, suspenden la actividad y dejan la máquina bajo custodia. El dueño se niega a firmar y firma un testigo. Diez días después la corporación autónoma regional no ha recibido nada; el comandante, en cambio, anuncia que impondrá una multa. Meses más tarde, ya con el expediente en la corporación, aparecen una confesión, una solicitud de suspensión para compensar, un proceso penal paralelo y una decisión que no llega. El procurador judicial recibe la queja de un líder comunitario y empieza a revisar.

## Primer problema: quién podía actuar y quién puede sancionar

La Ley 1333 de 2009, reformada por la Ley 2387 de 2024, inviste **a prevención** a varias autoridades, la Policía entre ellas, para imponer y ejecutar medidas preventivas. Esa facultad tiene dos límites: el traslado de lo actuado a la autoridad ambiental competente dentro de los **cinco días hábiles** siguientes y la imposibilidad de imponer sanciones, que corresponden a la autoridad ambiental (art. 2). El procurador, entonces, no pide al juez de garantías que «legalice» nada ni avala la multa del comandante: **exige el traslado**.

Como hubo flagrancia, la medida debía constar en acta y **legalizarse en no más de tres días** (art. 15), contados como hábiles desde el día siguiente al acta. Legalizada, la autoridad tiene **diez días** para evaluar si hay mérito para el sancionatorio; si no lo hay, la medida se levanta (art. 16). La trampa clásica es confundir esos dos términos o contar días calendario.

## Segundo problema: la medida preventiva no es una sanción

El dueño de la máquina interpone reposición contra la suspensión. La medida es de ejecución inmediata, transitoria, surte efectos desde que se impone y **no admite recurso** (art. 32). Tampoco exige descargos previos: la defensa se ejerce en el procedimiento sancionatorio y pidiendo el levantamiento cuando desaparezcan las causas (art. 35), previo pago de los costos que la medida causó (art. 34). Si la corporación deja la medida vigente años sin decidir, el procurador no la revoca: **requiere a la autoridad** que decida o levante. Esa es la función de seguimiento a quienes imponen y ejecutan medidas.

## Tercer problema: el procedimiento y sus términos

Si hay dudas, la autoridad puede abrir **indagación preliminar**, que dura máximo **seis meses**, se limita a los hechos denunciados y sus conexos y termina con archivo o auto de apertura (art. 17). Abierta la investigación, el auto se comunica al procurador judicial ambiental y agrario, igual que el de terminación (art. 56). Si la corporación no lo hace, el procurador requiere la comunicación y revisa lo actuado.

En la investigación **se presume la culpa o el dolo**: el infractor tiene la carga de desvirtuarla, por ejemplo probando una fuerza mayor (arts. 1 y 8). Formulados los cargos, que no tienen recurso, corren **diez días hábiles** para descargos (art. 25); luego, pruebas por **treinta días**, prorrogables **una sola vez hasta sesenta** (art. 26), y, si hubo pruebas, alegatos según el art. 48 del CPACA. La decisión debe llegar dentro de los **ochenta días** siguientes; si no, la autoridad debe **informar a la Procuraduría** (art. 27). La ley no prevé pérdida de competencia ni nulidad por la mora: prevé control.

Dos figuras de la reforma de 2024 aparecen en el examen. La **confesión** rebaja la multa en 30 % si se hace antes de iniciado el procedimiento y en 15 % si se hace antes de los cargos, nunca en flagrancia. Y la **suspensión para corregir o compensar** (art. 18A) puede pedirse hasta antes de la decisión, con plan y garantía, pero no la obtiene quien se benefició de ella en los cinco años anteriores.

## Cuarto problema: la caducidad y el tiempo del proceso

La acción caduca a los **veinte años** y, mientras persista la afectación, puede iniciarse en cualquier tiempo (art. 10). El parágrafo agregado en 2024 limita la **duración** del procedimiento a cinco años prorrogables y ordenó planes de descongestión para procesos de más de quince años, cuyo incumplimiento es falta disciplinaria. El examen mezcla aquí los tres años del CPACA, que son la regla general desplazada.

## Quinto problema: el delito y el sancionatorio a la vez

La extracción ilícita de material de arrastre por medios capaces de causar graves daños es delito (art. 332 del Código Penal, en la redacción de la Ley 2111 de 2021). La corporación debe **informar a la Fiscalía**, pero el proceso penal **no suspende** el sancionatorio (art. 21). No hay prejudicialidad ni doble juzgamiento: son responsabilidades autónomas.

## La decisión del procurador

Con todo el expediente a la vista, la decisión ajustada del agente del Ministerio Público combina tres verbos que el examen premia: **requerir** a la autoridad que cumpla sus términos, **conceptuar** con la norma especial y **dar traslado** disciplinario cuando haya omisiones (no reportar al RUIA, no comunicar autos, no informar la mora). Los distractores suelen ponerlo en otra silla: decidir el sancionatorio, anular actos, ejecutar operativos o, en el otro extremo, quedarse quieto porque «es asunto de la corporación».
''')]
