# -*- coding: utf-8 -*-
"""Explicaciones ampliadas · Fase 3 (M13 y M14)."""
EX = {
# ---------------- M13
'M13q01': '''**La regla.** El MIPG organiza la gestión en **siete dimensiones**, y dentro de ellas, **políticas** (Decreto 1499 de 2017). La **gestión documental** es una política de la dimensión **5, Información y comunicación**, junto con transparencia y acceso a la información e información estadística.

**Interpretación.** La dimensión 5 agrupa todo lo que tiene que ver con **producir, conservar y dar acceso a la información** de la entidad. Las TRD deciden cuánto se conserva cada documento: es gestión de la información.

**Truco para ubicar.** Pregúntese «¿de qué se trata la tarea?»:
- Personas y valores → 1, Talento humano.
- Planes y presupuesto → 2, Direccionamiento y planeación.
- Atender, tramitar, procesos, tecnología → 3, Gestión con valores para resultados.
- Medir → 4, Evaluación de resultados.
- Documentos e información → **5, Información y comunicación**.
- Aprender e innovar → 6, Conocimiento e innovación.
- Controlar → 7, Control interno.

**Las trampas.** «Control interno» porque las TRD «controlan» confunde propósito con política. «Talento humano» porque la aplican servidores aplicaría a todo. «Direccionamiento» porque las aprueba la dirección confunde la aprobación con la política.''',
'M13q02': '''**La regla.** El MIPG es un **marco de referencia** para dirigir, planear, ejecutar, hacer seguimiento, evaluar y controlar la gestión (Decreto 1083, art. 2.2.22.3.2). **No es una certificación**. Su avance se mide con el **FURAG**, que da el Índice de Desempeño Institucional (art. 2.2.22.3.10).

**Interpretación.** El ICONTEC certifica normas como la **ISO 9001** (calidad). El MIPG es otra cosa: un modelo del Estado que integra varios sistemas y que se evalúa periódicamente. La PGN adoptó su propia versión, el **MIPGN** (Resolución 124 de 2020), y mantiene un Sistema de Gestión de Calidad bajo ISO 9001 (Resolución 329 de 2021). Ambas cosas conviven, pero no son lo mismo.

**En este caso.** La compañera confunde una certificación ISO con el modelo de gestión, que se sigue reportando y mejorando.

**Las trampas.** «Una vez certificado no se evalúa» repite la confusión. «Solo aplica a alcaldías» olvida que la PGN tiene el MIPGN. «Lo certifica la Contraloría» es un dato inventado.''',
'M13q03': '''**La regla.** En un sistema de gestión de calidad (ISO 9001:2015, que sigue la PGN), ante una **no conformidad** se hace la **corrección** (arreglar el caso puntual) y la **acción correctiva** (eliminar la **causa** para que no se repita).

**Interpretación.** Completar las 20 horas es la corrección, pero solo con soporte real (por ejemplo, la hora que registró el sistema o el correo de llegada). Si la hora no se puede reconstruir, se deja la anotación de que no se registró. La acción correctiva pregunta **por qué pasó**: ¿el formato no tenía campo de hora?, ¿el sistema lo permitía en blanco?, ¿falta capacitación? Y ataca esa causa.

**Ejemplo de acción correctiva.** Volver obligatorio el campo de hora en el sistema y capacitar a quienes atienden la ventanilla; verificar en un mes que ya no ocurra.

**Las trampas.** Inventar la hora es **falsear información**. Esperar a la siguiente auditoría es **inacción**. Eliminar los registros destruye información y oculta la no conformidad.''',
'M13q04': '''**La regla.** El control interno funciona con **líneas de defensa** (MECI, actualizado por el Manual Operativo del MIPG). La **primera línea** son los responsables de los procesos y sus equipos, que **diseñan y ejecutan los controles** del día a día.

**Interpretación.** La planilla de préstamo con firma es un control que reduce el riesgo de pérdida de expedientes, y lo ejecuta el propio auxiliar mientras trabaja: eso es primera línea.

**Las cuatro líneas.**
- **Estratégica:** la alta dirección define políticas de riesgo.
- **Primera:** quien hace el proceso, ejecuta los controles.
- **Segunda:** quien monitorea (planeación, coordinadores del sistema).
- **Tercera:** la Oficina de Control Interno, que evalúa de forma independiente.

**Las trampas.** «Tercera línea porque es un control» confunde ejecutar con evaluar. «Estratégica porque lo decidió el jefe» confunde una instrucción del proceso con la política institucional. «Segunda porque todo registro es monitoreo» confunde registrar con supervisar a otros.''',
'M13q05': '''**La regla.** En la **operación por procesos** (Resolución PGN 329 de 2021), los procesos se clasifican en **estratégicos**, **misionales**, **de apoyo** y **de evaluación**.

**Interpretación.** Los **misionales** son los que cumplen la razón de ser de la entidad, la que le da la Constitución: en la PGN, el **preventivo**, el de **intervención** y el **disciplinario**. Los de **apoyo** dan los medios para que la misión funcione: gestión documental, talento humano, financiera, recursos físicos. Que sean indispensables no los vuelve misionales.

**En este caso.** De la lista, el misional es el disciplinario.

**Las trampas.** «Todos producen documentos», «sin presupuesto no hay misión» y «las personas cumplen la misión» son razones **ciertas pero que no responden**: confunden importancia con misionalidad.''',
'M13q06': '''**La regla.** Un **indicador** mide si se cumple una meta. Debe medir **exactamente** lo que la meta busca (fase «Verificar» del PHVA).

**Interpretación.** La meta es «responder **a tiempo** el 95 % de las peticiones». El indicador es una **proporción**:

**Fórmula.** Oportunidad = (peticiones respondidas dentro del término ÷ peticiones cuyo término venció en el período) × 100.

**Ejemplo.** Vencían 240 peticiones en el trimestre y 228 se respondieron a tiempo: 228 ÷ 240 × 100 = **95 %**. Se cumplió la meta.

**En Excel.** Con una columna «A tiempo» (Sí/No): `=CONTAR.SI(H2:H241;"Sí")/CONTARA(H2:H241)` con formato de porcentaje.

**Las trampas.** El total recibido mide **volumen**, no oportunidad. El número de servidores mide recursos. Los oficios firmados no dicen si se respondió a tiempo.''',
'M13q07': '''**La regla.** En la administración del riesgo (MIPG, control interno), un **riesgo** es la posibilidad de que ocurra un evento que afecte los objetivos; un **control** es la medida que lo reduce; un **indicador** mide el desempeño.

**Interpretación.** La pérdida de folios en expedientes prestados es un **riesgo** (afecta la integridad de los procesos disciplinarios). Su tratamiento es un **control**: registro de préstamo con número de folios, verificación al devolver y firma. Luego se puede medir con un indicador (folios faltantes por mes).

**Cómo se redacta en un mapa de riesgos.** «Posibilidad de pérdida de documentos de expedientes por préstamos sin registro ni verificación». Control: «El auxiliar registra en la planilla cada préstamo con número de folios y verifica la integridad en la devolución».

**Las trampas.** «Indicador» confunde medir con el evento. «Política del MIPG» confunde el marco general con un riesgo concreto. «Proceso misional» no aplica.''',
'M13q08': '''**La regla.** La política de **servicio al ciudadano** está en la dimensión **3, Gestión con valores para resultados**, junto con racionalización de trámites, participación ciudadana, gobierno digital, seguridad digital, defensa jurídica, mejora normativa y fortalecimiento organizacional (Decreto 1499 de 2017).

**Interpretación.** La dimensión 3 es la de **hacer**: es donde la entidad entrega valor al ciudadano. Atender en la ventanilla es la forma más directa de ese «hacer». La dimensión 5 se ocupa de la información como **recurso** (documentos, transparencia, estadísticas).

**En este caso.** Atención en ventanilla → dimensión 3, servicio al ciudadano.

**Las trampas.** «Información y comunicación porque se informa» es la más tentadora, pero allí van documental, transparencia y estadística. «Talento humano» y «Evaluación de resultados» no son la política de la tarea.''',
'M13q09': '''**La regla.** La **Oficina de Control Interno** es la **tercera línea de defensa**: hace **evaluación independiente** (auditorías, aseguramiento). Los controles los **diseñan y ejecutan** los responsables de cada proceso (primera línea).

**Interpretación.** Si Control Interno diseñara los controles, después tendría que auditar su propio trabajo y perdería la independencia. Lo que sí puede hacer es recomendar mejoras en sus informes de auditoría.

**En este caso.** La División Financiera debe diseñar los controles de su procedimiento de pagos (con apoyo de la segunda línea), y Control Interno los evaluará.

**Las trampas.** «Es la experta, que los diseñe» sacrifica la independencia. «Que los ejecute» la convierte en parte del proceso. «Solo audita controles certificados» es un **requisito inventado**.''',
'M13q10': '''**La regla.** La política de **integridad** (con el Código de Integridad: honestidad, respeto, compromiso, diligencia y justicia) está en la dimensión **1, Talento humano** (Decreto 1499 de 2017).

**Interpretación.** El MIPG pone al servidor público en el centro: la integridad es una característica de las **personas** que hacen la gestión, por eso va con talento humano y no con control interno.

**En este caso.** Dimensión 1.

**Las trampas.** Control interno, información y comunicación y direccionamiento estratégico son otras dimensiones: la integridad puede apoyarlas, pero no es su política.''',
'M13q11': '''**La regla.** El ciclo **PHVA** tiene cuatro fases: **Planear** (definir qué y cómo), **Hacer** (ejecutar), **Verificar** (medir y comparar lo hecho con lo planeado) y **Actuar** (corregir y mejorar).

**Interpretación.** El error ocurrió al **hacer** (nadie firma), pero se **detecta** al **verificar**: en la revisión trimestral se comparó la práctica con el procedimiento y se encontró la brecha. Después viene **actuar**: tomar la acción correctiva.

**En este caso.** La fase en que se detecta es Verificar.

**Las trampas.** «Planear» supone que el procedimiento está mal, y no lo está. «Hacer» es donde ocurrió el error, no donde se detectó. «Actuar» es lo que sigue después de detectar.''',
'M13q12': '''**La regla.** La **función preventiva** de la PGN incluye **velar por el ejercicio diligente y eficiente de las funciones administrativas** (CP, art. 277, num. 5). En ese marco, la PGN puede hacer seguimiento a la implementación del MIPG en las entidades.

**Interpretación.** La PGN no «certifica» ni «sanciona» a un municipio por el MIPG. Puede vigilar, requerir información, advertir y, si encuentra que un servidor incumplió sus deberes, iniciar la actuación disciplinaria contra ese servidor (no contra la entidad).

**En este caso.** El auxiliar puede informar al ciudadano que la PGN, en su función preventiva, puede hacer ese seguimiento, y radicar su solicitud.

**Las trampas.** «Es asunto exclusivo de Función Pública» desconoce la función preventiva. «Sancionar al municipio» confunde entidad con servidor y supone una certificación que no existe. «Tutela» es un **requisito inventado**.''',
# ---------------- M14
'M14q01': '''**La competencia.** **Orientación al usuario**, nivel **B**: capacidad para atender y satisfacer las necesidades de usuarios internos y externos. En el nivel B, la persona **se anticipa** a las necesidades y mantiene la relación **hasta lograr la satisfacción** (Diccionario de competencias de la PGN).

**Interpretación.** El señor ha venido tres veces porque nadie le informa. Responder solo «va bien» atiende la pregunta, pero no la necesidad (saber qué pasa sin tener que volver). Anticiparse es ofrecerle avisarle por su medio de contacto cuando haya una actuación, dentro de lo que permita el procedimiento y la reserva.

**Cómo se ve en la práctica.** Consultar el estado, explicarlo con palabras sencillas, decirle cuál es el siguiente paso y cuándo podría ocurrir, y registrar su teléfono o correo para la comunicación.

**Las trampas.** «Vuelva el próximo mes» no se anticipa. Exigirle un derecho de petición pone un obstáculo. Remitirlo al abogado traslada sin resolver.''',
'M14q02': '''**La competencia.** **Responsabilidad con la organización**, nivel **C**: asumir con compromiso los objetivos de la PGN. Conductas del nivel C: **dirige su trabajo a la obtención de resultados** y **busca solución** a los problemas que le asignan.

**Interpretación.** La falta de carpetas es un obstáculo, no una razón para detenerse. La respuesta de nivel C avanza con lo que se puede hacer (clasificar, ordenar, depurar), pide formalmente lo que falta y le da al jefe una ruta con fechas.

**Ejemplo de propuesta.** «Semana 1: clasificar y ordenar 2025. Semana 2: 2026. Solicito 80 carpetas y 10 cajas (memorando adjunto). Foliación y rotulado al llegar los insumos».

**Las trampas.** Esperar los insumos es **inacción**. Decir que no se puede no busca solución. Comprar con su dinero salta el procedimiento de pedidos.''',
'M14q03': '''**La competencia.** **Organización del trabajo**, nivel **C**: realizar actividades siguiendo procesos, procedimientos y estándares. Conducta del nivel C: **verifica que se apliquen las normas de calidad en sus actividades y en las de sus compañeros**, y asume las normas con disciplina.

**Interpretación.** En el nivel C no basta con cumplir uno mismo: hay que velar por que el equipo cumpla. La forma adecuada es gradual y respetuosa: primero el recordatorio directo; si persiste, el jefe, por el canal regular.

**En este caso.** Radicar sin hora rompe la regla de constancia de fecha y hora (Acuerdo 001 de 2024, art. 4.2.3). El auxiliar se lo recuerda a la compañera y, si continúa, lo informa.

**Las trampas.** «No es mi responsabilidad» contradice el nivel C. Inventar las horas **falsea**. Publicarlo en el chat expone a la compañera y no es el canal.''',
'M14q04': '''**La competencia.** **Cumplimiento de parámetros de trabajo**, nivel **D**: aplicar en sus labores la normatividad interna o externa. Conductas del nivel D: **sigue las normas y procedimientos** establecidos para tareas operativas y **cumple las indicaciones** de sus superiores.

**Interpretación.** Puede que la firma parezca innecesaria «porque todos se conocen», pero el procedimiento existe para cuando algo falla. En el nivel D se aplica el procedimiento tal como está y, si se cree que puede mejorar, se propone por el canal formal (por ejemplo, en la revisión del procedimiento con el líder del proceso).

**Las trampas.** No aplicarlo con conocidos rompe el control. Aplicarlo solo a nuevos es aplicación selectiva y desigual. Dejar de prestar paraliza el trabajo.''',
'M14q05': '''**La competencia.** **Gestión de recursos**, nivel **D**: usar eficientemente los recursos públicos. Conductas del nivel D: **programa** los recursos asignados para sus actividades y los **racionaliza**.

**Interpretación.** El problema no es la falta de papel, sino el uso ineficiente (imprimir borradores). La conducta de nivel D empieza por el propio trabajo: revisar en pantalla, imprimir solo versiones finales y pedir según el consumo real.

**Ejemplo práctico.** Revisar con el **control de cambios** de Word, imprimir a doble cara lo que debe ir en papel y llevar un registro sencillo del consumo mensual para programar el pedido.

**Las trampas.** Pedir el doble no racionaliza. Traer papel de la casa no resuelve el uso ineficiente. Dejar de imprimir lo que debe firmarse en físico es un extremo que afecta el trabajo.''',
'M14q06': '''**La regla.** Los asuntos se atienden en el **orden de llegada**, salvo prelación legal o urgencia (Ley 1952, art. 38, num. 13), con trato **imparcial** (num. 39). La competencia de **cumplimiento de parámetros** y el valor de **justicia** del Código de Integridad apuntan a lo mismo.

**Interpretación.** La amistad con el procurador delegado no es una prelación legal. Lo que el auxiliar sí puede hacer es atender bien al ciudadano: informarle el estado y los tiempos, con amabilidad.

**En este caso.** Se le explica el orden de llegada y se le da la información del estado de su queja.

**Las trampas.** Adelantarla es **favorecimiento**. Mandarlo a hablar con el delegado traslada el favorecimiento. Negarse a informar desatiende al usuario.''',
'M14q07': '''**El formato.** En la prueba de **elección forzada** (la que usó la PGN en su concurso de 2012-2013), cada ítem presenta dos frases y se escoge la que **más** (o **menos**) lo identifica. Cada frase se asocia a una competencia; el puntaje sale de las elecciones a lo largo de toda la prueba.

**Interpretación.** «Termino mis tareas aunque surjan obstáculos» expresa **responsabilidad con la organización** (orientarse a resultados, buscar solución). «Me gusta que todos sepan cuánto trabajo» no se relaciona con ninguna competencia del cargo. Escoger la primera es coherente con el perfil, **siempre que** sea cierta en usted: la prueba repite ideas con otras palabras para medir coherencia.

**Consejo.** Responda pensando en cómo actúa realmente en el trabajo, con las cinco competencias del cargo en mente. Evite contradecirse entre ítems parecidos.

**Las trampas.** «Muestra compromiso visible» confunde reconocimiento con compromiso. «Todas pesan igual» es falso: se asocian a competencias. Dejar en blanco pierde puntos.''',
'M14q08': '''**La regla.** El valor de **honestidad** del Código de Integridad y la competencia de **cumplimiento de parámetros** exigen que la información sea veraz. Redondear cifras que no coinciden es alterar la información de un informe.

**Interpretación.** Entre cumplir el plazo con datos falsos y entregar un poco después con datos correctos, lo correcto es lo segundo, **informando** al jefe antes del plazo. Ayudar a encontrar la causa de la diferencia es, además, responsabilidad con la organización.

**Cómo buscar la diferencia en Excel.** Comparar las dos fuentes con `=BUSCARV(A2;Fuente2!A:C;3;FALSO)` y una columna de diferencia `=C2-D2`; filtrar las diferencias distintas de cero.

**Las trampas.** Redondear **maquilla** la información. Negarse sin decir nada no contribuye. Entregar sin firmar evade la responsabilidad.''',
'M14q09': '''**La competencia.** **Responsabilidad con la organización** (nivel C) y **orientación al usuario** (nivel B): comprometerse con los objetivos de la entidad y con la satisfacción de los usuarios. Además, el servidor dedica todo el tiempo reglamentario a sus funciones (Ley 1952, art. 38, num. 12).

**Interpretación.** Terminar las tareas propias no cierra la jornada. Ofrecer apoyo **a través del jefe** asegura que la ayuda sea ordenada (quién atiende, con qué permisos en el sistema) y no genere errores.

**En este caso.** Se ofrece al jefe para apoyar la ventanilla según el procedimiento.

**Las trampas.** Irse temprano incumple el tiempo reglamentario. Atender sin avisar desordena la atención y puede generar errores de radicación. Criticar al compañero no ayuda.''',
'M14q10': '''**La competencia.** **Cumplimiento de parámetros de trabajo** (nivel D: seguir normas y procedimientos en tareas operativas) y **responsabilidad con la organización** (nivel C: buscar solución a lo asignado).

**Interpretación.** Si existe un instructivo, el primer paso es estudiarlo; las dudas se resuelven preguntando, no improvisando. Así la tarea queda bien hecha desde el principio y conforme al procedimiento (nombres de archivo, resolución del escaneo, metadatos).

**Paso a paso sugerido.** Leer el instructivo completo → hacer una prueba con un expediente pequeño → pedir al responsable que la revise → seguir con el resto.

**Las trampas.** Pedir que se lo asignen a otro no busca solución. Hacerlo «a su manera» incumple el procedimiento. Esperar una capacitación formal retrasa sin necesidad si el instructivo existe.''',
'M14q11': '''**La regla.** El Decreto 1166 de 2016 regula las **peticiones verbales en lengua nativa o dialecto oficial**: si no hay intérprete, se deja **constancia** y se **graba** la petición para traducirla y responderla (art. 2.2.3.12.9). También ordena medidas de inclusión y atención diferencial (art. 2.2.3.12.8).

**Interpretación.** El idioma no puede ser una barrera para el derecho de petición. Las lenguas de los pueblos indígenas son oficiales en sus territorios (CP, art. 10), y en Guainía es una situación frecuente. La competencia de **orientación al usuario** pide resolver, no excluir.

**Paso a paso.**
1. Recibir a la usuaria con respeto.
2. Buscar un intérprete (servidor, autoridad indígena, institución local).
3. Si no hay, grabar la petición con su consentimiento y dejar constancia.
4. Radicar y gestionar la traducción para responder.

**Las trampas.** Exigir un familiar que hable español pone un obstáculo. No recibirla niega el derecho. Escribir lo que el auxiliar supone que pide inventa el contenido.''',
'M14q12': '''**La regla.** Toda comunicación recibida se **radica** (Acuerdo 001 de 2024, art. 4.2.3), y las que no corresponden se **devuelven o remiten** con registro. La competencia de **cumplimiento de parámetros** pide aplicar el procedimiento, y la de **gestión de recursos** incluye garantizar el acceso a la información y evitar la discrecionalidad indebida.

**Interpretación.** Las estadísticas deben reflejar lo que realmente entra a la entidad. Si se archivan comunicaciones sin radicar «para no inflar», se ocultan datos y se pierde la trazabilidad de documentos que alguien envió. La forma honesta es radicarlas y clasificarlas como «devueltas por error de dirección», para que el indicador lo muestre.

**En este caso.** El auxiliar explica la regla y propone tramitar la devolución o remisión con registro.

**Las trampas.** Cumplir la orden archiva sin control. Botarlas destruye documentos. Guardarlas en un cajón las deja sin trámite.''',
}
