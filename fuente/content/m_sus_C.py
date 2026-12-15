# -*- coding: utf-8 -*-
"""Paquete C · fase f2.
M23 términos, notificaciones y audiencias en el despacho judicial (funciones 3, 7, 8, 9, 10, 11 y 13 de la OPEC 4SU-11)
· M24 el proceso disciplinario paso a paso (Ley 1952 de 2019 con la Ley 2094 de 2021), desde la silla del sustanciador.
Textos y casos propios, verificados en la compilación jurídica oficial de la PGN (15 dic. 2026); fechas calculadas con
el calendario de festivos de 2027 y sin tocar la vacancia colectiva ni la Semana Santa."""
from _h import MOD, MQ, L, C, T

# ---------------------------------------------------------------- M23
M23 = MOD('M23', '11', 'Términos, notificaciones y audiencias en el despacho judicial',
 'Cómo se cuentan los días, meses y años; buzón, estado y estrados en lo contencioso; recibir, registrar y vigilar; agenda de audiencias y custodia del expediente',
 '#DCEFE6', 'oficial', [3, 7, 8, 9, 10, 11, 13],
 'Conocimiento específico: apoyo al agente del Ministerio Público ante la jurisdicción de lo contencioso administrativo', 3,
 [L('M23l1', 'Cómo se cuentan los términos: días, meses y años', '''
En una procuraduría judicial casi todo depende de una fecha: cuándo se entiende notificado el Ministerio Público, desde cuándo corre el término y qué día vence. Las reglas están en el **Código General del Proceso, art. 118**, y en la **Ley 4 de 1913, arts. 59 a 62**.

| Pregunta | Regla | Norma |
|---|---|---|
| ¿Desde cuándo corre un término concedido **fuera de audiencia**? | Desde el **día siguiente** al de la notificación de la providencia | CGP, art. 118 |
| ¿Y si se concedió **en audiencia**? | Desde su otorgamiento, para quienes debían concurrir | CGP, art. 118 |
| ¿Y si es **común** a varias partes? | Desde el día siguiente al de la notificación **a todas** | CGP, art. 118 |
| ¿Qué días cuentan en un término de **días**? | Solo los hábiles: no se cuentan feriados, vacancia judicial ni los días en que el juzgado permanezca **cerrado** | CGP, art. 118; Ley 4 de 1913, art. 62 |
| ¿Cómo vence un término de **meses o años**? | El mismo número de día del mes o año; si ese día no existe, el **último del mes**; si cae en inhábil, el **primer hábil siguiente** | CGP, art. 118; Ley 4 de 1913, art. 62 |
| ¿Hasta qué hora vale un memorial el último día? | Hasta el **cierre del despacho** de ese día, también para los mensajes de datos | CGP, art. 109 |

**Tres situaciones que mueven el término:**
- **Recurso contra el auto que concede el término:** el término se **interrumpe** y vuelve a correr desde el día siguiente a la notificación del auto que resuelve el recurso.
- **Expediente al despacho:** mientras esté al despacho no corren términos; si entró por una petición urgente mientras corría un término, este se **suspende** y se reanuda al día siguiente de la notificación de lo que se decida.
- **Juzgado cerrado** por cualquier circunstancia: esos días no se cuentan.

**Ley 4 de 1913 frente al CGP.** La Ley 4 dice que el plazo termina a la medianoche del último día (arts. 59 y 60). Para los memoriales dentro de un proceso, la regla especial es la del CGP: vale lo recibido **antes del cierre del despacho** (art. 109).

> Para recordarlo: **día siguiente a la notificación · solo días hábiles · meses: mismo número o último del mes · el memorial, antes del cierre.**
''', rec='Fuera de audiencia: desde el día siguiente a la notificación. Días: solo hábiles, sin vacancia ni cierre del juzgado. Meses: mismo número; si no existe, último del mes; inhábil → primer hábil.', trampa='Contar el día de la notificación como primer día, o contar días calendario.', fuentes=['L1564', 'L0004']),
  L('M23l2', 'Notificaciones en lo contencioso: buzón, estado y estrados', '''
El agente del Ministerio Público ante la jurisdicción de lo contencioso administrativo recibe las notificaciones en un **buzón de correo electrónico exclusivo para notificaciones judiciales**, y lo que llega por él **se entiende notificado personalmente** (CPACA, art. 197).

| Forma | Qué se notifica así | Cuándo produce efectos | Norma |
|---|---|---|---|
| **Personal por buzón** | Al Ministerio Público: el **auto admisorio** (salvo que sea demandante) y el auto admisorio del recurso en segunda instancia o extraordinario | Los términos se cuentan a los **dos días hábiles siguientes al envío** y corren **desde el día siguiente** | CPACA, arts. 198, 199 y 205 (Ley 2080) |
| **Estado electrónico** | Los autos que no exigen notificación personal | Se inserta el **día siguiente** a la fecha del auto, con la providencia; el término corre desde el día siguiente | CPACA, art. 201; CGP, art. 118 |
| **Estrados** | Lo decidido en audiencia o diligencia | En la misma audiencia, **aunque la parte no haya asistido** | CPACA, art. 202 |
| **Sentencia** | Envío de su texto al buzón | Dentro de los **tres días** siguientes a su fecha | CPACA, art. 203 |
| **Sin notificación** | Autos con órdenes solo al secretario («cúmplase») | No se notifican | CPACA, art. 204 |

**El mensaje al Ministerio Público** debe identificar la notificación, traer copia de la providencia y, además, **copia de la demanda y sus anexos** (art. 199). Se presume el recibo con el acuse o cuando se constata el acceso.

**Ejemplo con la regla de los dos días.** Envío el lunes 1 de febrero de 2027 → días hábiles siguientes: martes 2 y miércoles 3 → el término empieza el **jueves 4**.

**Lo que agrega la Ley 2213 de 2022:** las audiencias se hacen con medios tecnológicos y un empleado autorizado puede concertar la herramienta (art. 7); el estado no inserta providencias que decretan **medidas cautelares**, mencionan **menores** o tienen reserva (art. 9); si una parte no informa el cambio de canal, las notificaciones siguen siendo válidas en el anterior (art. 3).

> Para recordarlo: **buzón = personal; envío + dos días hábiles; el término arranca al día siguiente. Estado: día siguiente al auto. Audiencia: estrados, aunque no asista.**
''', rec='Buzón: notificación personal; términos desde el día siguiente a los dos días hábiles posteriores al envío. Estado: se inserta el día siguiente al auto. Lo de audiencia queda notificado en estrados.', trampa='Contar el término desde el envío o desde que alguien abre el correo.', fuentes=['CPAJ', 'L2213', 'L2080']),
  L('M23l3', 'Del buzón al registro: recibir, registrar y vigilar', '''
Las funciones 10 (recibir notificaciones), 13 y 3 (registrar actuaciones y actualizar los sistemas) y 7 (verificar vencimientos y fechas de diligencias) de la OPEC forman una sola cadena. Si un eslabón falla, el procurador se entera tarde.

| Paso | Qué hace el sustanciador | Por qué |
|---|---|---|
| 1. Recibir | Revisa el buzón cada día y abre todos los mensajes del juzgado o tribunal | La fecha que manda es la del **envío**, no la de lectura |
| 2. Verificar | Comprueba que venga la providencia y, si es el auto admisorio, la demanda y sus anexos | El art. 199 del CPACA los exige para el Ministerio Público |
| 3. Calcular | Fecha de envío → dos días hábiles → primer día del término → vencimiento | CPACA, arts. 199 y 205; CGP, art. 118 |
| 4. Registrar | Anota en el sistema de información misional de la entidad las fechas, la providencia y el soporte | Funciones 3 y 13 |
| 5. Avisar | Informa al procurador lo que vence primero y lo que falta | Función 7 |

**Qué no le toca:** decidir que un término «no corre», pedir aplazamientos en nombre del procurador o contestar al juzgado sobre el fondo. Esas son decisiones del agente del Ministerio Público.

**La estadística mensual (función 8)** sale de los registros. Si el registro se hace el día en que ocurre la actuación, la estadística es exacta; si se reconstruye a fin de mes, se pierden audiencias y conceptos. Un registro tardío se hace con la **fecha real** de la actuación y su soporte, nunca con la fecha del día en que se registra.

> Para recordarlo: **abrir · verificar · calcular · registrar · avisar; la estadística solo es tan buena como el registro diario.**
''', rec='Recibir, verificar anexos, calcular desde el envío, registrar en el sistema misional y avisar al procurador. Registro tardío: con la fecha real y el soporte.', trampa='Registrar la fecha de lectura del correo o la del día en que se digita.', fuentes=['CPAJ', 'L1564']),
  L('M23l4', 'Audiencias y expediente: agenda, enlace virtual y custodia', '''
**Control de audiencias (función 11).** El sustanciador lleva la agenda del procurador: fecha, hora, juzgado, enlace y estado de cada audiencia. Detecta los cruces y los informa **de inmediato**, con los datos de los dos procesos, para que el procurador decida qué hacer.

| Situación | Regla | Norma |
|---|---|---|
| El escribiente del juzgado escribe para concertar la plataforma | Válido si tiene **autorización del titular del despacho** | Ley 2213, art. 7 |
| El procurador no asistió a la audiencia | Lo decidido allí queda **notificado en estrados** | CPACA, art. 202 |
| Un término se concede en audiencia | Corre desde que se otorga, para quienes debían asistir | CGP, art. 118 |
| La audiencia virtual se suspende y fijan nueva fecha | La nueva fecha queda notificada en la audiencia; se actualiza la agenda | CPACA, art. 202 |

**Custodia del expediente (función 9).** El sustanciador da a conocer el expediente a **quien legalmente pueda examinarlo** y vigila que no se extravíe ni se altere. La consulta se hace en la oficina o por los medios oficiales, nunca entregando la carpeta para que salga del despacho, y se deja registro de quién consultó y qué. Toda persona puede consultar documentos públicos y obtener copias **salvo reserva legal** (Ley 594 de 2000, art. 27), y el servidor debe impedir la sustracción, destrucción u ocultamiento de la documentación a su cargo (Ley 1952 de 2019, art. 38, num. 6).

> Para recordarlo: **agenda al día, cruces al procurador; lo de audiencia se notifica en estrados; el expediente se muestra, no se presta.**
''', rec='Cruce de audiencias: informar ya al procurador. Empleado autorizado puede concertar la herramienta. Expediente: se consulta en la oficina y queda registro.', trampa='Pedir el aplazamiento a nombre del procurador o prestar la carpeta para fotocopiar afuera.', fuentes=['L2213', 'CPAJ', 'L594', 'L1952']),
 ],
 T('Términos y notificaciones', T('!Cómputo', 'Día siguiente a la notificación', 'Solo días hábiles', 'Meses: mismo número o último del mes', 'Memorial: antes del cierre'),
   T('!Lo que mueve el término', 'Recurso: interrumpe', 'Expediente al despacho: no corre', 'Juzgado cerrado: no cuenta'),
   T('!Notificar en lo contencioso', 'Buzón = personal', 'Envío + 2 días hábiles', 'Estado: día siguiente al auto', 'Estrados aunque no asista', 'Sentencia: 3 días', 'Cúmplase: sin notificación'),
   T('!En la oficina', 'Recibir y verificar anexos', 'Registrar en el sistema misional', 'Avisar vencimientos', 'Agenda y cruces', 'Expediente: consultar, no prestar')),
 [
 MQ('M23q01', 'La Procuraduría 58 Judicial I para Asuntos Administrativos de Neiva recibe en su buzón de notificaciones judiciales, el lunes 1 de febrero de 2027 a las 10:15 a. m., el mensaje del Juzgado Tercero Administrativo con el auto admisorio de una demanda de nulidad y restablecimiento del derecho contra el municipio, con copia de la demanda y sus anexos. Andrés, sustanciador del despacho, debe anotar en el sistema de información misional la fecha desde la cual corre el traslado. Ese día también llegaron dos peticiones de usuarios.',
   'De acuerdo con el artículo 199 del CPACA, modificado por la Ley 2080 de 2021, la fecha que Andrés debe registrar como primer día del término es el',
   ('jueves 4 de febrero de 2027, porque los dos días hábiles posteriores al envío son el 2 y el 3 y el término corre desde el día siguiente', 'Correcto. CPACA, art. 199: los términos se cuentan a los dos días hábiles siguientes al del envío y corren desde el día siguiente.'),
   [('lunes 1 de febrero de 2027, porque lo que llega al buzón de notificaciones judiciales se entiende notificado de forma personal en el acto', 'El art. 197 dice que es notificación personal, pero el art. 199 aplaza el inicio del término dos días hábiles.'),
    ('martes 2 de febrero de 2027, porque todo término concedido fuera de audiencia corre desde el día siguiente al de la notificación de la providencia', 'Es la regla general del CGP; para el auto admisorio notificado al buzón rige la regla especial de los dos días.'),
    ('miércoles 3 de febrero de 2027, porque al cumplirse los dos días hábiles la notificación queda surtida y ese mismo día arranca el término', 'El término empieza el día siguiente a esos dos días, no el segundo de ellos.')],
   'CPACA, arts. 197 y 199 (mod. Ley 2080 de 2021, art. 48)', lib='CPAJ', d=2, b=3, f='calculo', r='Envío lunes 1 → 2 y 3 → el término arranca el jueves 4.'),
 MQ('M23q02', 'El Tribunal Administrativo del Tolima envía el lunes 1 de febrero de 2027 al buzón de la Procuraduría 27 Judicial II para Asuntos Administrativos el auto que admite el recurso de apelación contra una sentencia. El auto dispone que las partes y el Ministerio Público pueden presentar sus escritos dentro de los diez (10) días siguientes. Valeria, la sustanciadora, debe programar el vencimiento en la agenda del procurador. En febrero no hay festivos ni cierres del tribunal.',
   'Según los artículos 199 y 205 del CPACA y el artículo 118 del CGP, el último día para radicar el escrito del Ministerio Público es el',
   ('miércoles 17 de febrero de 2027, porque los diez días hábiles se cuentan desde el jueves 4, después de los dos días hábiles siguientes al envío', 'Correcto. Primer día: jueves 4; décimo día hábil: miércoles 17 de febrero.'),
   [('lunes 15 de febrero de 2027, porque los diez días hábiles corren desde el martes 2, que es el día siguiente al envío del mensaje al buzón judicial del despacho', 'Omite los dos días hábiles que el CPACA intercala antes de empezar a contar.'),
    ('jueves 11 de febrero de 2027, porque son diez días calendario contados desde la fecha del envío, como lo prevé la Ley 4 de 1913', 'La Ley 4 de 1913 excluye los feriados en los plazos de días; aquí se cuentan días hábiles.'),
    ('viernes 19 de febrero de 2027, porque a los dos días del envío se suman otros dos días para que el tribunal reciba el acuse del buzón', 'La norma no agrega días por el acuse de recibo; solo los dos días hábiles posteriores al envío.')],
   'CPACA, arts. 199 y 205 (mod. Ley 2080 de 2021); CGP, art. 118', lib='CPAJ', d=3, b=3, f='calculo', r='Inicio jueves 4 + 10 hábiles = miércoles 17.'),
 MQ('M23q03', 'El Juzgado Segundo Administrativo de Pasto profiere el lunes 12 de abril de 2027 un auto que requiere a la entidad demandada para que, en cinco (5) días, aporte el expediente administrativo. El auto se notifica por estado electrónico fijado el martes 13 de abril y el juzgado envía además un mensaje de datos al canal digital de los sujetos procesales. Camilo, sustanciador de la procuraduría judicial, debe anotar cuándo vence ese término para que el procurador vigile su cumplimiento.',
   'De acuerdo con el artículo 201 del CPACA y el artículo 118 del CGP, el término de la entidad vence el',
   ('martes 20 de abril de 2027, porque corre desde el miércoles 14, día siguiente al estado del martes 13, y el mensaje de datos no le añade días', 'Correcto. El estado notifica el día en que se fija; el término corre desde el día siguiente. El mensaje al canal digital acompaña el estado.'),
   [('jueves 22 de abril de 2027, porque el mensaje de datos del estado se entiende recibido dos días hábiles después y desde allí corren los cinco días', 'La regla de los dos días es de la notificación personal electrónica y de los traslados por canal digital, no del estado.'),
    ('lunes 19 de abril de 2027, porque los cinco días se cuentan desde la fecha del auto, que es la que aparece inserta en el estado electrónico', 'El término corre desde el día siguiente a la notificación, no desde la fecha del auto.'),
    ('sábado 17 de abril de 2027, porque los cinco días son calendario y corren desde el día en que se fijó el estado electrónico del juzgado', 'En los términos de días se cuentan solo los hábiles.')],
   'CPACA, art. 201 (mod. Ley 2080 de 2021, art. 50); CGP, art. 118', lib='CPAJ', d=3, b=3, f='calculo', r='Estado martes 13 → corre miércoles 14 → vence martes 20.'),
 MQ('M23q04', 'El nuevo Procurador 31 Judicial I para Asuntos Administrativos de Montería propone usar el buzón de notificaciones judiciales del despacho también para recibir oficios de alcaldías, invitaciones a capacitaciones y peticiones de ciudadanos, «para no tener tantos correos». Luisa, la sustanciadora, recuerda que el despacho actúa ante los juzgados administrativos del circuito y que por ese buzón llegan los autos admisorios.',
   'Según el artículo 197 del CPACA, Luisa le explica al procurador que el buzón de notificaciones judiciales del Ministerio Público',
   ('debe destinarse solo a recibir notificaciones judiciales, y lo que llega por él se entiende como una notificación personal al despacho', 'Correcto. CPACA, art. 197: buzón exclusivo para notificaciones judiciales; las notificaciones por él son personales.'),
   [('puede recibir cualquier correspondencia, porque la norma solo exige que el despacho tenga una cuenta de correo institucional activa', 'La norma exige un buzón exclusivamente para notificaciones judiciales.'),
    ('solo sirve para enterarse de las providencias, porque la notificación personal exige que el procurador firme el acta en la secretaría', 'El art. 197 da a las notificaciones por buzón el carácter de personales.'),
    ('puede reemplazarse por el correo personal del procurador, siempre que el juzgado lo tenga registrado en el expediente del proceso', 'El buzón es de la entidad y exclusivo para notificaciones judiciales.')],
   'CPACA, art. 197', lib='CPAJ', d=1, b=2, f='comprension', r='Buzón exclusivo; lo que llega por él es notificación personal.'),
 MQ('M23q05', 'El Tribunal Administrativo de Antioquia admite el recurso de apelación interpuesto por el municipio contra una sentencia que lo condenó. En ese proceso el Ministerio Público no es demandante ni demandado. La secretaría solo publica el auto en el estado electrónico y no envía nada al buzón de la Procuraduría 112 Judicial II. Sebastián, sustanciador, lo descubre revisando el portal y el procurador le pregunta cómo debió notificarse.',
   'Conforme al artículo 198 del CPACA, el auto que admitió el recurso de apelación debía notificarse al Ministerio Público',
   ('personalmente, mediante mensaje a su buzón, porque el Ministerio Público no actúa en ese proceso como demandante ni como demandado', 'Correcto. CPACA, art. 198, num. 3: el auto admisorio del recurso en segunda instancia se notifica personalmente al Ministerio Público.'),
   [('por estado electrónico, porque solo el auto admisorio de la demanda exige notificación personal al Ministerio Público en lo contencioso', 'El num. 3 del art. 198 también incluye el auto admisorio del recurso en segunda instancia.'),
    ('en estrados, en la audiencia de segunda instancia, porque allí quedan notificadas todas las decisiones adoptadas en el trámite del recurso', 'El auto que admite el recurso se dicta por escrito y tiene notificación personal propia.'),
    ('por conducta concluyente, porque el procurador conocía el recurso desde que asistió a la audiencia en que se profirió la sentencia', 'Conocer el recurso no equivale a manifestar que se conoce el auto que lo admite.')],
   'CPACA, art. 198, num. 3', lib='CPAJ', d=2, b=3, f='quien', r='Auto admisorio de la apelación: personal al Ministerio Público.'),
 MQ('M23q06', 'El 8 de septiembre de 2027 llega al buzón de la Procuraduría 15 Judicial I de Valledupar el mensaje del Juzgado Cuarto Administrativo con el auto admisorio de una demanda de reparación directa contra el departamento. El mensaje trae el auto, pero no la demanda ni sus anexos. Paula, la sustanciadora, debe decidir qué hacer con ese mensaje; el procurador está en una audiencia hasta la tarde.',
   'Teniendo en cuenta el artículo 199 del CPACA y la función 10 de la OPEC, lo más adecuado es que Paula',
   ('registre la recepción con su fecha y hora, informe al procurador y pida al juzgado la demanda y sus anexos, que deben anexarse al Ministerio Público', 'Correcto. Al Ministerio Público debe anexársele copia de la demanda y sus anexos; la sustanciadora registra, avisa y pide lo que falta.'),
   [('devuelva el mensaje al juzgado sin registrarlo, porque una notificación incompleta no existe y no debe quedar huella en el sistema misional', 'Sin registro se pierde la fecha del envío, que es la que cuenta para los términos.'),
    ('pida la demanda directamente al apoderado del demandante y archive el mensaje del juzgado como simple comunicación informativa', 'La obligación de anexar la demanda es del juzgado que notifica; además, el mensaje es una notificación.'),
    ('espere a que el juzgado advierta el error, porque mientras falten los anexos ningún término puede correr contra el Ministerio Público en el proceso judicial', 'Decidir si el término corre no le corresponde a la sustanciadora; su tarea es registrar, avisar y pedir.')],
   'CPACA, art. 199 (mod. Ley 2080 de 2021, art. 48); función 10 de la OPEC', lib='CPAJ', d=2, b=4, f='mejor', r='Falta la demanda: registrar, avisar y pedirla al juzgado.'),
 MQ('M23q07', 'El Juzgado Primero Administrativo de Tunja dicta sentencia el lunes 3 de mayo de 2027 en un proceso de nulidad y restablecimiento del derecho en el que interviene la Procuraduría 46 Judicial I. Al revisar el buzón, Natalia, la sustanciadora, encuentra el mensaje con la sentencia recibido el martes 18 de mayo. El procurador quiere saber qué plazo tenía el juzgado para notificarla.',
   'De acuerdo con el artículo 203 del CPACA, que regula la notificación de las sentencias en esta jurisdicción, el juzgado debía notificarla',
   ('dentro de los tres días siguientes a su fecha, mediante el envío de su texto al buzón electrónico para notificaciones judiciales', 'Correcto. CPACA, art. 203.'),
   [('dentro de los diez días siguientes a su fecha, que es el plazo con que cuentan los jueces para dictar autos fuera de audiencia', 'Los diez días del art. 120 del CGP son para dictar autos, no para notificar sentencias.'),
    ('el mismo día de su fecha, por estado electrónico, porque las sentencias escritas se notifican junto con los autos de trámite del día', 'La sentencia se notifica por mensaje al buzón, no por estado.'),
    ('en cualquier momento antes de la ejecutoria, porque la ley no fija un plazo para enviar la sentencia a las partes y al Ministerio Público', 'La ley sí fija el plazo: tres días siguientes a su fecha.')],
   'CPACA, art. 203', lib='CPAJ', d=1, b=2, f='cuando', r='Sentencia: al buzón dentro de los tres días siguientes a su fecha.'),
 MQ('M23q08', 'En un proceso de controversias contractuales, el Juzgado Sexto Administrativo de Cali dicta un auto que ordena a la secretaría librar un oficio a la Cámara de Comercio y termina con la palabra «cúmplase». Mauricio, sustanciador de la procuraduría judicial, lo ve en el expediente digital y quiere saber si debe esperar su notificación para registrar algún término en el sistema misional. Esa semana el despacho atiende cuatro audiencias.',
   'Según el artículo 204 del CPACA, que señala qué autos no requieren notificación, frente a ese auto Mauricio debe tener en cuenta que',
   ('no requiere notificación, porque contiene una orden dirigida solo al secretario y por eso termina con la orden de cumplirlo', 'Correcto. CPACA, art. 204: los autos con órdenes exclusivas al secretario no se notifican.'),
   [('debe notificarse por estado al día siguiente, porque todo auto que no exige notificación personal se inserta en el estado electrónico', 'Es la regla general del art. 201, pero el art. 204 exceptúa los autos de cúmplase.'),
    ('debe notificarse personalmente al Ministerio Público, porque todas las providencias que se dictan después del auto admisorio se le notifican así', 'La notificación personal es solo para las providencias que la ley señala.'),
    ('solo produce efectos cuando el procurador firme el recibido en la secretaría, porque contiene una orden de trámite dentro del proceso', 'La orden se cumple por la secretaría sin intervención del Ministerio Público.')],
   'CPACA, art. 204', lib='CPAJ', d=2, b=3, f='quesigue', r='Auto de cúmplase: no se notifica.'),
 MQ('M23q09', 'El Procurador 70 Judicial I para Asuntos Administrativos de Bucaramanga no pudo conectarse a la audiencia inicial del Juzgado Noveno Administrativo porque a la misma hora atendía una diligencia en otro despacho. En esa audiencia el juez decretó pruebas y fijó fecha para la audiencia de pruebas. Al día siguiente, Diana, la sustanciadora, debe registrar en el sistema misional la fecha de notificación de esas decisiones.',
   'Según el artículo 202 del CPACA, las decisiones adoptadas en la audiencia quedaron notificadas al Ministerio Público',
   ('en estrados, el mismo día de la audiencia, porque las partes se consideran notificadas de lo decidido allí aunque no hayan concurrido', 'Correcto. CPACA, art. 202.'),
   [('cuando se publique el estado del día siguiente, porque quien no asistió a la audiencia se entera de lo decidido por estado electrónico', 'Lo decidido en audiencia no se notifica por estado.'),
    ('cuando el juzgado remita el acta al buzón, porque al ausente se le notifica de forma personal por mensaje de datos a su buzón judicial', 'La ley considera notificado al ausente en estrados.'),
    ('cuando el procurador vea la grabación, porque desde ese momento la notificación se entiende surtida por conducta concluyente', 'La notificación ya se surtió en estrados el día de la audiencia.')],
   'CPACA, art. 202', lib='CPAJ', d=2, b=3, f='cuando', r='Audiencia: notificado en estrados aunque no asista.'),
 MQ('M23q10', 'En un proceso ejecutivo ante el Juzgado Quinto Administrativo de Manizales, un auto concedió a la entidad ejecutada el término de un (1) mes para remitir unos certificados de pago. Según la constancia secretarial, el término empezó a correr el miércoles 31 de marzo de 2027. Óscar, sustanciador de la procuraduría judicial, debe registrar el vencimiento en la agenda; abril de 2027 no tiene festivos después de Semana Santa.',
   'De acuerdo con las reglas del artículo 118 del CGP para los términos de meses y años, aplicables en este proceso, ese término vence el',
   ('viernes 30 de abril de 2027, porque abril no tiene día 31 y en ese caso el término vence el último día del respectivo mes', 'Correcto. Si el mes de vencimiento no tiene el día en que empezó a correr, vence el último día de ese mes.'),
   [('lunes 3 de mayo de 2027, porque al no existir el 31 de abril el vencimiento pasa al primer día hábil del mes siguiente', 'La norma manda al último día del mes, no al mes siguiente.'),
    ('jueves 29 de abril de 2027, porque los términos de meses terminan el día anterior al mismo número del mes siguiente, según la Ley 4 de 1913', 'La Ley 4 de 1913 dice que el plazo termina a la medianoche del último día, no el día anterior.'),
    ('martes 27 de abril de 2027, porque el mes del término se convierte en veinte días hábiles contados desde el día en que empezó a correr', 'Los términos de meses se cuentan por el calendario, no por días hábiles.')],
   'CGP, art. 118; Ley 4 de 1913, arts. 59 y 62', lib='L1564', d=3, b=3, f='calculo', r='Mes que no tiene el día: vence el último del mes.'),
 MQ('M23q11', 'Un término de diez días concedido a las partes y al Ministerio Público venía corriendo cuando empezó la vacancia judicial colectiva de los despachos de la jurisdicción de lo contencioso administrativo. El procurador judicial le pregunta a Jorge, el sustanciador, si los días de la vacancia se cuentan dentro de ese término, porque la Procuraduría sí trabajó durante ese periodo.',
   'Según el último inciso del artículo 118 del CGP, sobre los días que no se toman en cuenta, en ese término de días los días de vacancia judicial',
   ('no se cuentan, porque en los términos de días se excluyen los de vacancia judicial y aquellos en que el juzgado permanece cerrado', 'Correcto. CGP, art. 118, último inciso; Ley 4 de 1913, art. 62.'),
   [('se cuentan, porque la Procuraduría trabajó en esas fechas y el término corre según el calendario de la entidad que debe actuar', 'El cómputo depende del despacho judicial ante el que corre el término.'),
    ('se cuentan solo para el Ministerio Público, porque sus agentes no forman parte de la Rama Judicial ni disfrutan su vacancia colectiva', 'El término es del proceso; la regla de exclusión no distingue entre sujetos procesales.'),
    ('se cuentan a la mitad, porque la vacancia suspende los términos pero obliga a sumar los días transcurridos cuando el juzgado reabre', 'La norma no prevé cómputos parciales: esos días simplemente no se cuentan.')],
   'CGP, art. 118; Ley 4 de 1913, art. 62', lib='L1564', d=1, b=2, f='comprension', r='Vacancia judicial: no cuenta en los términos de días.'),
 MQ('M23q12', 'El auto que concede diez (10) días al Ministerio Público llegó al buzón de la Procuraduría 9 Judicial II de Cartagena el lunes 1 de febrero de 2027, de modo que el término empezó el jueves 4. Luego el Consejo Seccional ordenó cerrar el tribunal el martes 9 y el miércoles 10 de febrero por el traslado de su sede. Laura, la sustanciadora, debe corregir el vencimiento que había anotado; febrero no tiene festivos.',
   'Aplicando el artículo 118 del CGP, que excluye de los términos de días aquellos en que el juzgado permanece cerrado, el nuevo vencimiento es el',
   ('viernes 19 de febrero de 2027, porque los dos días en que el tribunal permaneció cerrado no se cuentan y el décimo día se corre dos días', 'Correcto. Sin el cierre vencía el miércoles 17; los días 9 y 10 no cuentan y vence el viernes 19.'),
   [('miércoles 17 de febrero de 2027, porque el cierre fue una decisión administrativa y los términos judiciales solo se suspenden por auto del juez', 'La norma excluye los días en que el juzgado permanece cerrado «por cualquier circunstancia».'),
    ('martes 23 de febrero de 2027, porque el cierre suspende el término y obliga a contar de nuevo los diez días desde la reapertura del tribunal', 'Los días de cierre simplemente no se cuentan; no se reinicia el término.'),
    ('lunes 22 de febrero de 2027, porque a los dos días de cierre se suma un día adicional para que las partes conozcan la nueva sede del tribunal', 'La norma no agrega días por el traslado de sede.')],
   'CGP, art. 118; CPACA, art. 199', lib='L1564', d=3, b=3, f='calculo', r='Días de cierre del juzgado: no cuentan; el vencimiento se corre.'),
 MQ('M23q13', 'El último día de un término, el Procurador 21 Judicial II firma su concepto a las 7:20 p. m. y Esteban, el sustanciador, lo envía al correo del Tribunal Administrativo de Santander a las 7:40 p. m. Según el acuerdo de horarios publicado, el tribunal atiende hasta las 5:00 p. m. A la mañana siguiente, el apoderado de la entidad alega que el concepto es extemporáneo; el procurador pide a Esteban la norma aplicable.',
   'De acuerdo con el artículo 109 del CGP, que fija cuándo se entienden presentados a tiempo los memoriales, el concepto que se envió a las 7:40 de la noche',
   ('es extemporáneo, porque los memoriales, incluidos los mensajes de datos, son oportunos si se reciben antes del cierre del despacho ese día', 'Correcto. CGP, art. 109: la oportunidad se mide frente al cierre del despacho del día en que vence el término.'),
   [('es oportuno, porque la Ley 4 de 1913 permite ejecutar el acto hasta la medianoche del último día del plazo legal', 'Es la regla general de los plazos; para los memoriales en el proceso rige la regla especial del CGP.'),
    ('es oportuno, porque los correos se entienden recibidos dos días hábiles después y por eso siempre quedan dentro del término', 'Los dos días hábiles son para la notificación electrónica de providencias, no para los memoriales de las partes.'),
    ('es oportuno solo si el tribunal acusa recibo esa misma noche, porque la Ley 2213 hace depender la presentación del acuse del destinatario del correo', 'La oportunidad del memorial se define por la hora de recepción frente al cierre del despacho.')],
   'CGP, art. 109; Ley 4 de 1913, art. 60', lib='L1564', d=3, b=4, f='contrastado', r='Memorial: oportuno si llega antes del cierre del despacho del último día.'),
 MQ('M23q14', 'El Juzgado Octavo Administrativo de Medellín concede a las partes y al Ministerio Público cinco (5) días para pronunciarse sobre un dictamen pericial. Al segundo día, la entidad demandada interpone recurso de reposición contra ese auto. Andrea, sustanciadora de la procuraduría judicial, tenía anotado el vencimiento para el viernes y debe saber qué pasa con el término mientras el juez decide el recurso.',
   'Según el artículo 118 del CGP, a partir de la interposición del recurso contra el auto que concedió el término',
   ('el término se interrumpe y comienza a correr de nuevo desde el día siguiente al de la notificación del auto que resuelva el recurso', 'Correcto. CGP, art. 118, inciso cuarto.'),
   [('el término sigue corriendo, porque los términos del CGP son perentorios e improrrogables y un recurso no altera su curso', 'La perentoriedad no impide la interrupción que la misma norma prevé para este caso.'),
    ('el término se suspende y se reanuda con los tres días que faltaban, una vez el juez resuelva el recurso con un auto de cúmplase', 'La norma habla de interrupción: el término corre completo desde la notificación del auto que resuelve.'),
    ('el término queda sin efecto y el juzgado debe fijar uno nuevo, porque la providencia recurrida pierde validez mientras se decide el recurso interpuesto', 'El término no desaparece; vuelve a correr completo cuando se notifica la decisión del recurso.')],
   'CGP, art. 118', lib='L1564', d=2, b=3, f='quepasa', r='Recurso contra el auto que da el término: se interrumpe y corre de nuevo.'),
 MQ('M23q15', 'Mientras corría un término de diez días para alegar, la parte demandante pidió al Juzgado Segundo Administrativo de Popayán una medida urgente. El secretario consultó verbalmente al juez, dejó constancia y pasó el expediente al despacho. El juez resolvió la petición cuatro días después. Fernando, sustanciador de la procuraduría judicial, debe actualizar el vencimiento en el sistema misional.',
   'De acuerdo con el artículo 118 del CGP, mientras el expediente estuvo al despacho para decidir esa petición urgente, el término',
   ('quedó suspendido y se reanuda el día siguiente al de la notificación de la providencia que se profirió sobre la petición urgente', 'Correcto. CGP, art. 118, incisos quinto y sexto.'),
   [('siguió corriendo, porque la petición la presentó otra parte y no guarda relación con el término que corría a favor del Ministerio Público', 'Mientras el expediente está al despacho no corren los términos.'),
    ('se reinicia desde cero, porque toda entrada del expediente al despacho obliga a contar de nuevo la totalidad de los días concedidos', 'La norma habla de suspensión y reanudación, no de reinicio.'),
    ('se amplía en cinco días más, porque el juez debe compensar a las partes por el tiempo en que no pudieron consultar el expediente', 'La ley no prevé ampliaciones compensatorias.')],
   'CGP, art. 118', lib='L1564', d=2, b=3, f='quepasa', r='Expediente al despacho por petición urgente: el término se suspende.'),
 MQ('M23q16', 'Un auto del Tribunal Administrativo de Risaralda concede a las dos partes y al Ministerio Público un término común de cinco días para pronunciarse sobre una solicitud de acumulación. El demandante quedó notificado el lunes y la Procuraduría 39 Judicial II el miércoles de la misma semana. Gloria, la sustanciadora, debe fijar el primer día del término.',
   'Según el artículo 118 del CGP, como se trata de un término común a varias partes, este empieza a correr',
   ('a partir del día siguiente al de la notificación a todas, de modo que se cuenta desde la última notificación surtida', 'Correcto. CGP, art. 118, inciso tercero.'),
   [('para cada parte desde el día siguiente a su propia notificación, porque cada sujeto procesal tiene un término independiente', 'Así ocurre con los términos individuales; el común corre desde la notificación a todas.'),
    ('desde el día siguiente a la primera notificación, porque el término común se fija con la fecha en que el tribunal empieza a notificar', 'La norma exige que todas las partes estén notificadas.'),
    ('desde la fecha del auto, porque el término común no depende de las notificaciones sino de la decisión que lo concede a las partes', 'Ningún término fuera de audiencia corre desde la fecha del auto.')],
   'CGP, art. 118', lib='L1564', d=1, b=2, f='comprension', r='Término común: desde el día siguiente a la notificación a todas.'),
 MQ('M23q17', 'El lunes, el buzón de la Procuraduría 6 Judicial I de Armenia recibe seis mensajes de juzgados administrativos: cuatro estados, un acta de audiencia y un auto admisorio con su demanda. Simón, el sustanciador, empieza a registrarlos en el sistema de información misional de la entidad. El procurador le pide que deje la notificación del auto admisorio registrada de modo que cualquier compañero pueda saber qué hacer si él falta.',
   'Conforme a las funciones 10 y 13 de la OPEC y al artículo 199 del CPACA, el registro más útil de esa notificación es el que',
   ('anota la fecha y hora del envío, el primer día del término y su vencimiento, y adjunta en el sistema misional el mensaje con la providencia', 'Correcto. Con la fecha de envío y el soporte cualquier persona puede verificar el cómputo.'),
   [('anota solo la fecha en que se abrió el correo, porque los términos del Ministerio Público corren desde que un servidor lee el mensaje', 'Los términos se cuentan desde el envío, con los dos días hábiles del art. 199.'),
    ('anota el número de radicado y deja el cálculo del vencimiento al procurador, porque contar términos es una tarea propia del abogado', 'Verificar el vencimiento de términos es una función del sustanciador (función 7).'),
    ('imprime el mensaje y lo guarda en la carpeta física, porque el registro en el sistema misional se hace al consolidar la estadística del mes en curso', 'El registro se hace cuando ocurre la actuación; la estadística sale de él.')],
   'Funciones 7, 10 y 13 de la OPEC; CPACA, art. 199', lib='CPAJ', d=2, b=4, f='mejor', r='Registro útil: envío, inicio, vencimiento y soporte adjunto.'),
 MQ('M23q18', 'El martes 9 de noviembre de 2027 llegan a la Procuraduría 33 Judicial I de Santa Marta dos notificaciones: al buzón, un auto que concede al Ministerio Público diez (10) días para un concepto; y, en el estado electrónico fijado ese mismo martes, un auto que le da cinco (5) días para pronunciarse sobre un documento. Lina, la sustanciadora, debe decirle al procurador cuál atender primero. El lunes 15 de noviembre es festivo.',
   'Aplicando los artículos 199 y 201 del CPACA y el artículo 118 del CGP, Lina debe advertir que vence primero',
   ('el término del auto notificado por estado, el miércoles 17 de noviembre, mientras que el del buzón vence el viernes 26 de noviembre de 2027', 'Correcto. Estado: corre desde el miércoles 10 → vence el 17. Buzón: corre desde el viernes 12 → vence el 26.'),
   [('el término del auto del buzón, el miércoles 24 de noviembre, porque sus diez días corren desde el miércoles 10, día siguiente al envío', 'El término del buzón empieza tras los dos días hábiles siguientes al envío: el viernes 12.'),
    ('el término del estado, el lunes 15 de noviembre, porque sus cinco días se cuentan desde el martes 9 y en esa fecha el despacho abre', 'Se cuenta desde el día siguiente al estado, y el lunes 15 es festivo.'),
    ('el término del estado, el viernes 19 de noviembre, porque al estado también se le suman los dos días hábiles del mensaje de datos enviado por el juzgado', 'La regla de los dos días no aplica al estado electrónico.')],
   'CPACA, arts. 199 y 201; CGP, art. 118; función 7 de la OPEC', lib='CPAJ', d=3, b=4, f='calculo', r='Estado: desde el día siguiente. Buzón: dos días hábiles y luego el término.'),
 MQ('M23q19', 'El jueves, al actualizar la agenda, Ricardo, sustanciador de la Procuraduría 52 Judicial II de Villavicencio, nota que el Tribunal Administrativo del Meta y el Juzgado Primero Administrativo fijaron audiencias virtuales para el martes siguiente a las 9:00 a. m., y en ambas debe intervenir el mismo procurador. El procurador está en comisión hasta el viernes, pero responde correos.',
   'Conforme a la función 11 de la OPEC, que asigna el control de audiencias, lo que corresponde a Ricardo es',
   ('informar de inmediato al procurador el cruce, con los datos de ambos procesos, para que él decida cómo atenderlo y qué pedir a los despachos', 'Correcto. Controlar la agenda incluye detectar y reportar el cruce; la decisión es del agente del Ministerio Público.'),
   [('escribir a uno de los despachos pidiendo aplazar la audiencia en nombre del procurador, para resolver el cruce antes de que sea tarde', 'Pedir un aplazamiento es una actuación procesal que decide el procurador.'),
    ('esperar al lunes para confirmar si los despachos mantienen las fechas, porque las audiencias virtuales suelen reprogramarse con frecuencia', 'Esperar reduce el margen del procurador para decidir.'),
    ('registrar ambas audiencias como atendidas en el sistema misional, porque la estadística mensual cuenta las audiencias que fueron programadas', 'El registro debe reflejar lo que realmente ocurra.')],
   'Función 11 de la OPEC', lib='', d=2, b=4, f='mejor', r='Cruce de audiencias: avisar ya al procurador, con los datos.'),
 MQ('M23q20', 'Dos días antes de una audiencia de pruebas, el escribiente del Juzgado Tercero Administrativo de Sincelejo escribe al buzón de la procuraduría judicial para informar que la audiencia será por una plataforma distinta de la usual y para preguntar si el Ministerio Público prefiere otra. El correo dice que lo envía por instrucción de la jueza. El procurador duda de que un empleado pueda hacer eso y consulta a Marcela, la sustanciadora.',
   'De acuerdo con el artículo 7 de la Ley 2213 de 2022, que regula las audiencias virtuales, la comunicación enviada por el escribiente del juzgado',
   ('es válida si cuenta con la autorización de la titular del despacho, porque un empleado puede informar o concertar la herramienta antes de la audiencia', 'Correcto. Ley 2213 de 2022, art. 7, inciso segundo.'),
   [('es irregular, porque solo el juez puede comunicarse con los sujetos procesales y debe hacerlo mediante un auto que se notifica por estado electrónico al día siguiente', 'La ley permite que un empleado autorizado se comunique para informar o concertar la herramienta.'),
    ('obliga al Ministerio Público a usar la plataforma propuesta, porque la herramienta tecnológica la escoge siempre el empleado del despacho', 'La norma permite concertar una distinta; el empleado no la impone.'),
    ('solo es válida si la parte demandante la acepta primero, porque la herramienta la deciden las partes del proceso y no el juzgado', 'No existe esa condición; se usan los medios del despacho o los que pongan las partes.')],
   'Ley 2213 de 2022, art. 7', lib='L2213', d=2, b=3, f='quien', r='Empleado autorizado por el titular puede concertar la herramienta.'),
 MQ('M23q21', 'Tras una reorganización interna, la Procuraduría 18 Judicial I de Florencia empezó a usar una nueva dirección de buzón, pero no informó el cambio al Juzgado Segundo Administrativo. El juzgado envió a la dirección anterior un auto que concedía cinco días al Ministerio Público, y nadie lo vio hasta la semana siguiente. Omar, el sustanciador, debe explicar al procurador qué efectos tiene esa notificación.',
   'Según el artículo 3 de la Ley 2213 de 2022, que impone a los sujetos procesales el deber de informar su canal digital, la notificación enviada',
   ('es válida, porque los sujetos procesales deben comunicar el cambio de canal y, si no lo hacen, las notificaciones siguen surtiéndose en el anterior', 'Correcto. Ley 2213 de 2022, art. 3, inciso segundo.'),
   [('es nula, porque el juzgado debía consultar el canal vigente en la página web de la Procuraduría antes de enviar el mensaje', 'La carga de informar el cambio es del sujeto procesal.'),
    ('es válida solo para los autos de trámite, porque el auto admisorio exige que el mensaje llegue al buzón que la entidad tenga activo en ese mismo momento', 'La norma no distingue entre clases de autos.'),
    ('no produce efectos hasta que el procurador la reenvíe al nuevo buzón, porque la notificación se entiende recibida con su lectura', 'La validez no depende de la lectura ni del reenvío interno.')],
   'Ley 2213 de 2022, art. 3', lib='L2213', d=2, b=3, f='quepasa', r='Cambio de canal no informado: vale la notificación en el anterior.'),
 MQ('M23q22', 'Al revisar el estado electrónico del Juzgado Primero Administrativo de Quibdó, Tatiana, sustanciadora de la procuraduría judicial, ve anotado un auto en un proceso de reparación directa por la muerte de un adulto que dejó dos hijos menores de edad, pero el estado no trae inserta la providencia. Tatiana piensa que el juzgado se equivocó y que la notificación no vale.',
   'De acuerdo con el artículo 9 de la Ley 2213 de 2022, que el estado no traiga inserta esa providencia',
   ('es correcto, porque no se insertan las providencias que decretan medidas cautelares o mencionan a menores, y su texto se consulta por otra vía', 'Correcto. Ley 2213 de 2022, art. 9, inciso segundo.'),
   [('es un error del juzgado que impide la notificación, porque todo estado electrónico debe llevar inserta la providencia que notifica', 'Es la regla general, pero la misma norma exceptúa estas providencias.'),
    ('significa que el auto se notificará en forma personal, porque las providencias excluidas del estado pasan a notificarse por el buzón de notificaciones judiciales', 'La exclusión es de la inserción del texto, no del medio de notificación.'),
    ('obliga a la sustanciadora a pedir la nulidad, porque sin la providencia inserta el Ministerio Público no queda notificado de ella', 'Pedir nulidades es decisión del procurador, y aquí la omisión está prevista en la ley.')],
   'Ley 2213 de 2022, art. 9', lib='L2213', d=2, b=3, f='quepasa', r='Estado sin texto: medidas cautelares, menores o reserva.'),
 MQ('M23q23', 'Un estudiante en práctica en la Procuraduría 3 Judicial II de Riohacha debe revisar cada mañana los estados electrónicos del Tribunal Administrativo de La Guajira y anotar en una planilla los datos que identifican cada auto. Rosa, la sustanciadora que lo orienta, le explica qué debe encontrar en cada anotación del estado para no confundir procesos con nombres parecidos.',
   'Según el artículo 201 del CPACA, modificado por la Ley 2080 de 2021, en cada anotación del estado electrónico del tribunal debe constar',
   ('la identificación del proceso, los nombres del demandante y del demandado, la fecha del auto y el cuaderno, y la fecha del estado', 'Correcto. CPACA, art. 201, numerales 1 a 4.'),
   [('el resumen de la decisión, el término que concede a cada parte y la fecha en que vence, para que los sujetos procesales lo calculen', 'El estado no trae resúmenes ni vencimientos.'),
    ('el número de cédula de las partes, el valor de las pretensiones y la firma manuscrita del secretario en cada anotación del día', 'La norma no pide esos datos, y la Ley 2080 eliminó la firma.'),
    ('solo el número de radicado del proceso, porque los demás datos se reservan para proteger la información personal de las partes', 'La norma exige también nombres y fechas.')],
   'CPACA, art. 201', lib='CPAJ', d=1, b=2, f='comprension', r='Estado: proceso, partes, fecha del auto y cuaderno, fecha del estado.'),
 MQ('M23q24', 'El jueves 14 de octubre de 2027, el apoderado de la entidad demandada envía por canal digital al Juzgado Séptimo Administrativo de Ibagué, con copia al buzón de la procuraduría judicial y a la contraparte, un escrito del que debe correrse traslado. El auto anterior fijó en tres (3) días el término para pronunciarse. La secretaría no fija traslado. El lunes 18 de octubre es festivo; Adriana, la sustanciadora, debe anotar el vencimiento.',
   'Según el artículo 201A del CPACA, adicionado por la Ley 2080 de 2021, el último día para que el Ministerio Público se pronuncie sobre el escrito es el',
   ('viernes 22 de octubre de 2027, porque el traslado se entiende hecho el martes 19, tras dos días hábiles, y los tres días corren desde el miércoles 20', 'Correcto. Envío jueves 14 → viernes 15 y martes 19 → término: 20, 21 y 22 de octubre.'),
   [('miércoles 20 de octubre de 2027, porque los tres días se cuentan desde el viernes 15, día siguiente al envío, sin contar el festivo del lunes 18 de octubre', 'Omite los dos días hábiles en que el traslado se entiende realizado.'),
    ('jueves 21 de octubre de 2027, porque los dos días hábiles se cuentan desde el envío, incluyendo en ellos el mismo jueves 14 del envío', 'Los dos días son los siguientes al del envío.'),
    ('lunes 25 de octubre de 2027, porque la secretaría debe fijar de todas formas el traslado en lista y solo desde allí corren los tres días', 'Si la parte acreditó el envío por canal digital, se prescinde del traslado por secretaría.')],
   'CPACA, art. 201A (Ley 2080 de 2021, art. 51); Ley 2213 de 2022, art. 9, par.', lib='CPAJ', d=3, b=3, f='calculo', r='Traslado por canal digital: 2 días hábiles y corre el término.'),
 MQ('M23q25', 'El apoderado de la parte demandante en un proceso en el que interviene la Procuraduría 41 Judicial I de Barranquilla se presenta en la oficina y pide a Juan, el sustanciador, que le preste la carpeta de trabajo del procurador para fotocopiarla en un local cercano y devolverla en una hora. Dice que tiene prisa porque viaja esa tarde. La carpeta incluye borradores del concepto y copias del expediente judicial.',
   'De acuerdo con la función 9 de la OPEC y el artículo 38, numeral 6, de la Ley 1952 de 2019, la respuesta adecuada de Juan es',
   ('no entregar la carpeta y consultar con el procurador qué puede mostrarse, porque los documentos se dan a conocer en la oficina a quien puede verlos', 'Correcto. La función 9 exige dar a conocer el expediente a quien legalmente pueda examinarlo, vigilando que no se extravíe ni altere.'),
   [('prestarle la carpeta por una hora, porque toda persona tiene derecho a consultar documentos públicos y a obtener copias de ellos', 'El derecho a consultar no autoriza a sacar la documentación del despacho ni cubre lo que tenga reserva.'),
    ('negarle cualquier acceso, porque los documentos de un procurador judicial son reservados mientras el proceso no tenga sentencia en firme y debidamente ejecutoriada', 'No toda la documentación es reservada; hay que verificar qué puede mostrarse.'),
    ('fotocopiar él mismo toda la carpeta y entregarle las copias, para que el apoderado no tenga que esperar ni salir con los originales', 'Incluiría borradores internos sin que el procurador valore qué puede darse.')],
   'Función 9 de la OPEC; Ley 1952 de 2019, art. 38, num. 6; Ley 594 de 2000, art. 27', lib='L1952', d=2, b=4, f='mejor', r='La carpeta no sale; se consulta en la oficina lo que puede verse.'),
 MQ('M23q26', 'El último día hábil de junio de 2027, al preparar la estadística mensual de la Procuraduría 25 Judicial II de Cúcuta, Mónica, la sustanciadora, descubre que cuatro audiencias a las que asistió el procurador durante el mes no quedaron registradas en el sistema de información misional de la entidad. Tiene las actas y los enlaces de las grabaciones.',
   'Conforme a las funciones 8 y 13 de la OPEC, lo que corresponde antes de consolidar la estadística del mes es',
   ('registrar las cuatro audiencias en el sistema misional con sus fechas reales y soportes, y luego generar la estadística con la información completa', 'Correcto. La estadística sale del registro; el registro tardío se hace con la fecha real de la actuación.'),
   [('incluir las audiencias en la estadística sin registrarlas en el sistema, porque lo importante es que el número reportado resulte correcto al final del mes', 'La estadística debe coincidir con los registros del sistema.'),
    ('omitir las audiencias en junio y reportarlas en julio, porque una actuación no registrada a tiempo ya no puede incluirse en su mes', 'Así la estadística de ambos meses sería inexacta.'),
    ('registrar las audiencias con la fecha de hoy, para que el sistema misional las acepte sin novedades y la estadística no se modifique', 'Registrar una fecha distinta de la real altera la información.')],
   'Funciones 8 y 13 de la OPEC', lib='', d=2, b=3, f='quesigue', r='Registro tardío: fecha real y soporte; después, la estadística.'),
 MQ('M23q27', 'El viernes 2 de julio de 2027, a las 4:50 p. m., el Juzgado Cuarto Administrativo de Neiva envía al buzón de la Procuraduría 89 Judicial I el auto admisorio de una demanda de nulidad y restablecimiento del derecho, con la demanda y sus anexos. El lunes 5 de julio es festivo. Hernán, el sustanciador, debe registrar el primer día del traslado en el sistema misional.',
   'De acuerdo con el artículo 199 del CPACA, modificado por la Ley 2080 de 2021, el traslado del auto admisorio empieza a contarse el',
   ('jueves 8 de julio de 2027, porque el lunes 5 es festivo y los dos días hábiles posteriores al envío son el martes 6 y el miércoles 7', 'Correcto. Envío viernes 2 → hábiles: martes 6 y miércoles 7 → el término corre desde el jueves 8.'),
   [('martes 6 de julio de 2027, porque los dos días siguientes al envío son el sábado 3 y el domingo 4, y el lunes festivo no se cuenta', 'Los dos días deben ser hábiles: no cuentan sábados, domingos ni festivos.'),
    ('miércoles 7 de julio de 2027, porque el término corre desde el día en que se cumplen los dos días hábiles posteriores al envío del mensaje', 'El término corre desde el día siguiente a esos dos días.'),
    ('lunes 5 de julio de 2027, porque el envío de un viernes en la tarde se entiende hecho el lunes y desde allí comienza el traslado', 'El lunes 5 es festivo; además la norma cuenta desde el envío.')],
   'CPACA, art. 199 (mod. Ley 2080 de 2021, art. 48)', lib='CPAJ', d=3, b=3, f='calculo', r='Viernes + festivo: los dos días hábiles saltan al martes y miércoles.'),
 MQ('M23q28', 'Un juzgado administrativo con jornada especial de descongestión envía el sábado 15 de mayo de 2027 al buzón de la Procuraduría 63 Judicial I de Pereira la notificación de un auto admisorio, con la demanda y sus anexos. El procurador sostiene que, por ser sábado, el envío debe entenderse hecho el lunes y el término debe empezar el jueves. Fabio, el sustanciador, revisa el calendario: no hay festivos esa semana.',
   'Según el artículo 199 del CPACA, modificado por la Ley 2080 de 2021, el término del traslado de ese auto admisorio empieza a correr el',
   ('miércoles 19 de mayo de 2027, porque los dos días hábiles siguientes al envío del sábado son el lunes 17 y el martes 18', 'Correcto. La norma cuenta los dos días hábiles siguientes al del envío, sea cual sea el día del envío.'),
   [('jueves 20 de mayo de 2027, porque un envío hecho en día inhábil se tiene como hecho el lunes y desde allí se cuentan los dos días', 'La norma no traslada el envío al día hábil siguiente; cuenta los dos días hábiles posteriores.'),
    ('lunes 17 de mayo de 2027, porque el sábado y el domingo cubren los dos días que exige la norma y el lunes es el primer día hábil', 'Los dos días deben ser hábiles.'),
    ('martes 18 de mayo de 2027, porque el término arranca el segundo día hábil siguiente al envío, que es cuando se entiende surtida la notificación', 'El término corre desde el día siguiente a los dos días hábiles.')],
   'CPACA, arts. 199 y 205 (mod. Ley 2080 de 2021)', lib='CPAJ', d=3, b=4, f='contrastado', r='Envío en sábado: lunes y martes hábiles → corre el miércoles.'),
 MQ('M23q29', 'El lunes 6 de septiembre de 2027 llega al buzón de la Procuraduría 12 Judicial II de Tunja el auto admisorio de una demanda, con sus anexos. El servidor encargado del buzón estaba de vacaciones y nadie abrió el mensaje hasta el viernes 10. El procurador sostiene que el traslado debe contarse desde ese viernes, cuando se conoció el auto, y le pide a Carolina, la sustanciadora, que así lo registre.',
   'De acuerdo con el artículo 199 del CPACA, modificado por la Ley 2080 de 2021, el término del traslado de ese auto admisorio',
   ('se cuenta desde el envío, con los dos días hábiles que fija la norma, sin que la apertura tardía del buzón lo posponga', 'Correcto. La norma toma como punto de partida el envío del mensaje, no su lectura.'),
   [('se cuenta desde el viernes en que se abrió el mensaje, porque la notificación electrónica se entiende hecha con la lectura del destinatario', 'La lectura no es el punto de partida del cómputo.'),
    ('no ha empezado a correr, porque el juzgado debe enviar una citación física cuando el destinatario no responde el correo en tres días', 'El CPACA no prevé esa citación para los mensajes enviados al buzón judicial.'),
    ('se cuenta desde el lunes mismo, porque la ausencia del encargado obliga a aplicar la regla más estricta, sin los dos días hábiles', 'Los dos días hábiles se aplican siempre que la notificación se hace por buzón.')],
   'CPACA, arts. 197 y 199 (mod. Ley 2080 de 2021, art. 48)', lib='CPAJ', d=2, b=3, f='quepasa', r='El término se cuenta desde el envío; la lectura tardía no lo mueve.'),
 MQ('M23q30', 'En una demanda de reparación directa contra un ministerio, el Juzgado Tercero Administrativo de Bogotá remite copia del auto admisorio, la demanda y sus anexos a la Agencia Nacional de Defensa Jurídica del Estado. Días después, el apoderado del demandante escribe a la procuraduría judicial diciendo que la Agencia «ya es parte» y que debe ser citada a todas las audiencias. El procurador consulta a Iván, el sustanciador.',
   'Según el artículo 199 del CPACA, la copia del auto admisorio remitida a la Agencia Nacional de Defensa Jurídica del Estado',
   ('no la vincula como sujeto procesal, sin perjuicio de su facultad de intervenir, y se envía cuando hay intereses litigiosos de la Nación', 'Correcto. CPACA, art. 199, inciso final.'),
   [('la convierte en parte demandada desde el envío, porque la Agencia representa a la Nación en todos los procesos contra sus entidades', 'La norma dice expresamente que la comunicación no genera su vinculación.'),
    ('la convierte en coadyuvante del Ministerio Público, de modo que el procurador debe coordinar con ella su concepto antes de radicarlo', 'No existe esa consecuencia en la norma.'),
    ('es un error del juzgado, porque la Agencia solo debe recibir la sentencia y no las providencias del inicio del proceso judicial', 'La norma ordena remitir el auto admisorio y también la providencia que termina el proceso.')],
   'CPACA, art. 199 (mod. Ley 2080 de 2021, art. 48)', lib='CPAJ', d=2, b=3, f='quepasa', r='Copia a la Agencia: no la vuelve sujeto procesal.'),
 ],
 [C('Buzón de notificaciones judiciales.', 'Exclusivo para notificaciones judiciales; lo que llega por él se entiende notificado personalmente (CPACA, art. 197).', 'CPACA, art. 197'),
  C('Auto admisorio al Ministerio Público.', 'Mensaje al buzón con la providencia, la demanda y sus anexos; los términos se cuentan a los dos días hábiles siguientes al envío y corren desde el día siguiente.', 'CPACA, art. 199'),
  C('Estado electrónico.', 'Se inserta el día siguiente a la fecha del auto, con la providencia; consta proceso, partes, fecha del auto y del estado.', 'CPACA, art. 201'),
  C('Estrados.', 'Lo decidido en audiencia queda notificado aunque la parte no haya asistido.', 'CPACA, art. 202'),
  C('Sentencia.', 'Se envía al buzón dentro de los tres días siguientes a su fecha.', 'CPACA, art. 203'),
  C('Término fuera de audiencia.', 'Corre desde el día siguiente al de la notificación; si es común, desde la notificación a todas.', 'CGP, art. 118'),
  C('Términos de meses.', 'Vencen el mismo número de día; si no existe, el último del mes; si es inhábil, el primer hábil siguiente.', 'CGP, art. 118; Ley 4 de 1913, art. 62'),
  C('Días que no cuentan.', 'Feriados, vacancia judicial y los días en que el juzgado permanezca cerrado por cualquier circunstancia.', 'CGP, art. 118'),
  C('Memorial oportuno.', 'El recibido, incluso por mensaje de datos, antes del cierre del despacho del día en que vence el término.', 'CGP, art. 109'),
  C('Estado sin texto inserto.', 'Providencias que decretan medidas cautelares, mencionan menores o tienen reserva legal.', 'Ley 2213 de 2022, art. 9')]
)

# ---------------------------------------------------------------- M24
M24 = MOD('M24', '13', 'El proceso disciplinario paso a paso',
 'De la queja a la ejecución de la sanción con la Ley 1952 de 2019 y la Ley 2094 de 2021: etapas, términos, notificaciones, recursos, nulidades, prescripción y reserva, vistos desde la mesa del sustanciador',
 '#F3E3D3', 'oficial', [1, 2, 4, 5, 7, 9, 10],
 'Conocimiento específico: trámite de la actuación disciplinaria en la Procuraduría', 3,
 [L('M24l1', 'Cómo empieza: queja, informe, oficio y las primeras decisiones', '''
La acción disciplinaria se inicia **de oficio**, por **información de un servidor público** u otro medio creíble, o por **queja** de cualquier persona (Ley 1952, art. 86). Al llegar el asunto, el despacho toma una de cuatro decisiones, y el sustanciador prepara el borrador de la que corresponda.

| Lo que muestra el expediente | Decisión | Norma |
|---|---|---|
| Queja manifiestamente temeraria, hechos irrelevantes o imposibles, o queja absolutamente inconcreta o difusa | Auto **inhibitorio**, de plano | Art. 209 |
| Hay falta posible, pero **no se sabe quién** la cometió | **Indagación previa**, por seis meses | Art. 208 |
| Hay falta posible y un **autor identificado** | **Investigación disciplinaria** | Art. 211 |
| Está demostrado que el hecho no existió, no es falta o la acción no podía iniciarse | **Archivo definitivo**, comunicado al quejoso | Art. 90 |

**Tres reglas que confunden:**
- **Anónimos:** no dan lugar a la acción, salvo que cumplan los requisitos mínimos que señalan la Ley 190 de 1995 y la Ley 24 de 1992 (art. 86).
- **Desistimiento:** si el quejoso se retracta, la acción **no se extingue** (art. 32, par.). Solo la extinguen la muerte del investigado, la caducidad y la prescripción.
- **Queja temeraria:** advertida en cualquier etapa, puede llevar a una **multa de hasta 180 salarios mínimos diarios**, previa citación del quejoso; la decisión admite reposición (art. 210).

**Quién es quién.** Son sujetos procesales el **investigado y su defensor** (y el Ministerio Público o las víctimas en los casos del art. 109). El **quejoso no es sujeto procesal**: amplía la queja, aporta pruebas y puede **recurrir el archivo y el fallo absolutorio** (art. 110, par. 1).

> Para recordarlo: **difusa → inhibitorio; sin autor → indagación; con autor → investigación; el quejoso que desiste no apaga la acción.**
''', rec='Inhibitorio para la queja difusa o temeraria; indagación si falta el autor; investigación si el autor está identificado. El desistimiento no extingue la acción.', trampa='Tratar al quejoso como parte con todos los recursos, o archivar porque se retractó.', fuentes=['DPROC', 'L2094']),
  L('M24l2', 'De la investigación al pliego de cargos', '''
Con el **auto de apertura** el investigado adquiere la calidad de **disciplinado** (art. 111). La investigación dura **seis meses** desde la apertura, prorrogables hasta otro tanto si hay varias faltas o dos o más investigados, y termina con el **archivo definitivo** o con la **notificación del pliego** (art. 213).

| Paso | Qué ocurre | Término | Norma |
|---|---|---|---|
| 1. Apertura | Se notifica **personalmente**; si no comparece tras la citación, **edicto** por tres días | 5 días desde el siguiente a la entrega de la citación | Arts. 111, 121 y 127 |
| 2. Pruebas | Se practican; el disciplinado puede rendir versión libre | Seis meses de investigación | Arts. 112 y 213 |
| 3. Cierre | Auto de sustanciación que cierra la investigación | — | Art. 220 |
| 4. Alegatos precalificatorios | Traslado a los sujetos procesales | **10 días** | Art. 220 |
| 5. Evaluación | **Pliego de cargos** o **archivo** | — | Arts. 221 y 222 |
| 6. Notificar el pliego | Personal; si no comparece, **defensor de oficio** | 5 días desde el siguiente a la entrega de la comunicación | Art. 225 |
| 7. Remitir a juzgamiento | Del instructor al funcionario de juzgamiento | **3 días improrrogables** | Art. 225 |

**Contra el pliego de cargos no procede recurso** (art. 222). El archivo, en cambio, se comunica al quejoso y admite apelación (arts. 129 y 134).

**Ejemplo de conteo.** Comunicación del pliego entregada el miércoles 2 de junio de 2027 → cinco días hábiles desde el jueves 3, sin contar el festivo del lunes 7 → vencen el jueves 10 → desde el viernes 11 procede el defensor de oficio.

> Para recordarlo: **apertura personal o por edicto · seis meses · cierre y diez días · pliego sin recurso · tres días para remitir.**
''', rec='Investigación: seis meses desde la apertura. Cierre: diez días de alegatos. Pliego: sin recurso, notificación personal o defensor de oficio, y tres días improrrogables para remitir.', trampa='Contar los cinco días desde la entrega misma o creer que el pliego es apelable.', fuentes=['DPROC', 'L2094']),
  L('M24l3', 'El juzgamiento: ordinario o verbal', '''
La Ley 2094 de 2021 separó la **instrucción** del **juzgamiento**: el disciplinable es investigado y luego juzgado por funcionarios diferentes (art. 12 de la Ley 1952, reformado). Al recibir el expediente, el funcionario de juzgamiento decide, por **auto de sustanciación motivado y sin recurso**, si sigue el juicio **ordinario** o el **verbal** (art. 225A).

| | Juicio ordinario | Juicio verbal |
|---|---|---|
| Descargos | Expediente **15 días** en secretaría (art. 225B) | En la audiencia, fijada **no antes de 10 ni después de 20 días** desde el auto (art. 225H) |
| Pruebas | Hasta **90 días** (art. 225C) | Hasta **20 días**, prorrogables una vez (art. 227) |
| Alegatos | Traslado común de **10 días** (art. 225E) | Audiencia suspendida **10 días**; luego alegan Ministerio Público, víctima, disciplinable y defensor (art. 230) |
| Fallo | Escrito, dentro de **30 días hábiles** (art. 225F) | En audiencia, notificado **en estrados** (art. 232) |
| Apelación | Por escrito, dentro de **10 días** (art. 225G) | Se interpone en la misma audiencia y se sustenta allí o por escrito en **5 días** (art. 233) |

**La audiencia** se graba en audio o video y se deja un **acta sucinta** (art. 226). Si el defensor no asiste sin justificación, se realiza con el disciplinado, salvo que este pida su presencia; si no asiste ninguno, se designa defensor de oficio (art. 228).

**Servidores de elección popular.** La Corte Constitucional, en la Sentencia C-030 de 2023, retiró la expresión «funciones jurisdiccionales» del art. 2: la función disciplinaria es administrativa, y la destitución, la suspensión y la inhabilidad de esos servidores quedan sujetas al juez de lo contencioso administrativo.

> Para recordarlo: **el auto que escoge el juicio no tiene recurso · ordinario por escrito, verbal en audiencia · 10 a 20 días para la audiencia verbal.**
''', rec='Juzgamiento escoge ordinario o verbal sin recurso. Ordinario: fallo escrito en 30 días hábiles y apelación escrita en 10. Verbal: audiencia entre 10 y 20 días, fallo en estrados, apelación en la audiencia.', trampa='Aplicar al juicio verbal los diez días de apelación escrita del ordinario.', fuentes=['DPROC', 'L2094']),
  L('M24l4', 'Notificaciones, recursos, nulidades, prescripción y reserva', '''
| Tema | Regla | Norma |
|---|---|---|
| Notificación personal | Apertura, vinculación, pliego y su variación, fallos | Art. 121 |
| Estado electrónico | Se inserta el día siguiente al auto, con la providencia; solo acceden disciplinable y defensor | Art. 125 |
| Recursos | Reposición, apelación y queja, **hasta cinco días** después de la notificación; en audiencia, allí mismo; sin sustentar, desiertos | Arts. 130 a 132 |
| Reposición o apelación | La negación de pruebas en la **investigación** se repone; en el **juicio** se apela | Arts. 133 y 134 |
| Apelante único | No puede agravarse su sanción | Art. 135 |
| Ejecutoria | **Cinco días** después de la última notificación si no hay recurso; lo de audiencia, al terminar; lo que resuelve la apelación, el día en que se notifica | Art. 138 |
| Nulidad | Se pide **hasta antes del traslado para alegatos de conclusión**; se resuelve en cinco días | Arts. 206 y 207 |
| Prescripción | Cinco años; se interrumpe con la notificación del fallo de primera instancia y, desde allí, **dos años** para notificar la segunda | Art. 33 |
| Renuncia a la prescripción | Decisión dentro de los dos años siguientes a la presentación personal de la renuncia | Art. 34 |
| Reserva | Hasta la citación a audiencia y el pliego, o el archivo definitivo | Art. 115 |
| Segunda instancia | Decide en **45 días**, solo sobre lo impugnado y lo inescindiblemente vinculado | Art. 234 |
| Ejecución | La hace el **nominador**, en tres días, para servidores de libre nombramiento o de carrera | Art. 236 |

**Ejemplo de ejecutoria.** Última notificación del fallo de primera instancia: jueves 4 de noviembre de 2027 → cinco días hábiles: 5, 8, 9, 10 y 11 → sin recurso, queda en firme vencido el jueves 11.

> Para recordarlo: **cinco días para recurrir y cinco para la ejecutoria · nulidad antes de los alegatos de conclusión · dos años tras el fallo de primera.**
''', rec='Recursos y ejecutoria: cinco días desde la última notificación. Nulidad: hasta antes del traslado de alegatos de conclusión. Prescripción interrumpida: dos años para notificar la segunda instancia.', trampa='Contar la prescripción interrumpida otra vez por cinco años, o creer que la nulidad se pide en cualquier momento.', fuentes=['DPROC', 'L1952']),
 ],
 T('Proceso disciplinario', T('!Inicio', 'Queja, informe u oficio', 'Inhibitorio: queja difusa', 'Indagación: sin autor', 'Investigación: con autor', 'Desistimiento no extingue'),
   T('!Instrucción', 'Apertura: personal o edicto', 'Seis meses', 'Cierre y diez días', 'Pliego sin recurso', 'Tres días para remitir'),
   T('!Juzgamiento', 'Ordinario o verbal: auto sin recurso', 'Verbal: 10 a 20 días', 'Fallo ordinario: 30 días hábiles', 'Apelación: escrita 10 días o en audiencia'),
   T('!Garantías y cierre', 'Recursos: 5 días', 'Ejecutoria: 5 días', 'Nulidad antes de alegatos de conclusión', 'Prescripción: 2 años tras el fallo', 'Reserva hasta pliego o archivo', 'Segunda instancia: 45 días')),
 [
 MQ('M24q01', 'A la Procuraduría Provincial de Instrucción de Girardot llega por correo una queja que dice: «En la alcaldía todos roban y nadie hace nada, investiguen». No menciona dependencias, servidores, contratos, fechas ni hechos concretos, y el remitente no deja forma de contactarlo. El procurador provincial pide a Sandra, la sustanciadora, que proyecte la decisión.',
   'De acuerdo con el artículo 209 de la Ley 1952 de 2019, la decisión que debe proyectarse frente a esa queja es',
   ('un auto inhibitorio, porque la queja es absolutamente inconcreta o difusa y en ese caso el funcionario se inhibe de plano de iniciar la actuación', 'Correcto. Ley 1952, art. 209.'),
   [('la apertura de indagación previa, porque la queja no identifica al autor y la indagación sirve para individualizar a los posibles responsables de los hechos', 'La indagación supone un hecho concreto; aquí no hay hecho que indagar.'),
    ('la apertura de investigación contra el alcalde, porque como jefe de la entidad responde por todas las conductas de sus subalternos', 'No hay hecho concreto ni conducta individual que permita abrir investigación.'),
    ('el archivo definitivo con efectos de cosa juzgada, porque está demostrado que los hechos no existieron y debe comunicarse al quejoso', 'No hay prueba de inexistencia de hechos; la queja es difusa, lo que lleva al inhibitorio.')],
   'Ley 1952 de 2019, art. 209', lib='DPROC', d=2, b=3, f='quesigue', r='Queja difusa: auto inhibitorio de plano.'),
 MQ('M24q02', 'Una veeduría ciudadana presenta en la Procuraduría Regional de Instrucción de Bolívar una queja contra el secretario de Infraestructura de un municipio, a quien identifica por su nombre y cargo, por haber firmado el acta de recibo de una obra inconclusa el 14 de marzo de 2026. Anexa el acta y fotografías. Martín, el sustanciador, propone abrir indagación previa «para empezar con calma».',
   'Según los artículos 208 y 211 de la Ley 1952 de 2019, que regulan la indagación previa y la investigación, frente a esa queja lo procedente es',
   ('abrir investigación disciplinaria, porque el posible autor está identificado y la indagación previa solo procede si hay duda sobre él', 'Correcto. La indagación previa es para la duda sobre la identificación o individualización del autor.'),
   [('abrir indagación previa por seis meses, porque toda queja debe pasar por esa etapa antes de que se ordene la investigación disciplinaria', 'La indagación no es obligatoria; procede solo cuando hay duda sobre el autor.'),
    ('dictar auto inhibitorio, porque la queja la presenta una veeduría y no la persona directamente afectada por el acta de recibo de la obra', 'Cualquier persona puede presentar queja.'),
    ('remitir la queja a la Contraloría, porque el recibo de una obra inconclusa es un asunto fiscal que excluye la acción disciplinaria', 'Las acciones fiscal y disciplinaria son independientes.')],
   'Ley 1952 de 2019, arts. 86, 208 y 211', lib='DPROC', d=2, b=3, f='contrastado', r='Autor identificado: investigación; sin autor: indagación.'),
 MQ('M24q03', 'En una investigación de la Procuraduría Provincial de Instrucción de Sogamoso, el quejoso, un contratista, pide a Elena, la sustanciadora, que le notifiquen el auto que decretó pruebas para apelarlo, que le permitan interrogar a los testigos y que le entreguen copia de todo el expediente. La investigación sigue en curso y no se ha formulado pliego. Elena debe informarle cuáles son sus facultades.',
   'Conforme al parágrafo 1 del artículo 110 de la Ley 1952 de 2019, que fija las facultades del quejoso, el contratista puede',
   ('ampliar la queja bajo juramento, aportar pruebas y recurrir el archivo y el fallo absolutorio, pero no actúa como sujeto procesal', 'Correcto. Ley 1952, art. 110, par. 1.'),
   [('ejercer las mismas facultades del disciplinado, porque quien presenta la queja se convierte en sujeto procesal desde el auto de apertura', 'El parágrafo dice que el quejoso no es sujeto procesal.'),
    ('apelar cualquier decisión que le sea desfavorable, porque la doble instancia protege a todos los que intervienen en la actuación', 'Su facultad de recurrir se limita al archivo y al fallo absolutorio.'),
    ('pedir copia de todo el expediente, porque la reserva de la actuación disciplinaria no se aplica a quien presentó la queja inicial', 'La reserva rige hasta el pliego o el archivo; él solo conoce el expediente para sus facultades.')],
   'Ley 1952 de 2019, arts. 109, 110 y 115', lib='DPROC', d=3, b=4, f='quien', r='El quejoso no es sujeto procesal: amplía, aporta y recurre archivo o absolución.'),
 MQ('M24q04', 'Dos meses después de presentar una queja contra un inspector de Policía, la quejosa radica en la Procuraduría Provincial de Instrucción de Zipaquirá un escrito en el que dice que «ya se arregló con el funcionario» y que desiste de la queja. El procurador le pide a Rubén, el sustanciador, que revise qué efecto tiene ese escrito sobre la investigación abierta.',
   'De acuerdo con el artículo 32 de la Ley 1952 de 2019, que señala las causales de extinción de la acción, el desistimiento de la quejosa',
   ('no extingue la acción disciplinaria, que solo se extingue por la muerte del investigado, la caducidad o la prescripción', 'Correcto. Ley 1952, art. 32 y parágrafo.'),
   [('extingue la acción disciplinaria, porque sin quejoso la Procuraduría pierde la competencia para continuar la investigación abierta', 'La acción también procede de oficio; el desistimiento no la extingue.'),
    ('obliga a dictar auto inhibitorio, porque la queja queda sin objeto cuando su autora manifiesta que las partes llegaron a un arreglo', 'El inhibitorio se dicta al inicio y por las causales del art. 209.'),
    ('suspende la investigación por seis meses, para verificar si el arreglo entre la quejosa y el inspector se cumple efectivamente', 'La ley no prevé esa suspensión.')],
   'Ley 1952 de 2019, art. 32', lib='DPROC', d=1, b=2, f='quepasa', r='El desistimiento del quejoso no extingue la acción.'),
 MQ('M24q05', 'En la Procuraduría Regional de Instrucción del Cesar se adelanta una indagación previa para identificar al funcionario que alteró un registro de inventario. Al terminar la indagación aparece identificada una almacenista, y el despacho abre investigación en su contra el 3 de mayo de 2027. Alejandro, el sustanciador, debe anotar en el expediente desde cuándo es disciplinada.',
   'Según el artículo 111 de la Ley 1952 de 2019, sobre la notificación del auto de apertura, la almacenista adquiere la calidad de disciplinada',
   ('a partir del auto de apertura de la investigación, que además se le debe notificar en forma personal o, si esta no es posible, por edicto', 'Correcto. Ley 1952, art. 111.'),
   [('desde la apertura de la indagación previa, porque desde entonces existía una actuación sobre los hechos en que luego fue identificada', 'En la indagación todavía no estaba identificada; la calidad nace con la apertura o la vinculación.'),
    ('desde la notificación del pliego de cargos, porque solo en ese momento se le imputan formalmente las faltas que se le atribuyen', 'El pliego es posterior; la calidad de disciplinada empieza con la apertura.'),
    ('desde que rinda versión libre, porque la calidad de disciplinada depende de que la servidora intervenga voluntariamente en la actuación disciplinaria abierta', 'La versión libre es un derecho, no el origen de la calidad de disciplinada.')],
   'Ley 1952 de 2019, art. 111', lib='DPROC', d=1, b=2, f='cuando', r='Disciplinado: desde el auto de apertura o la vinculación.'),
 MQ('M24q06', 'La Procuraduría Provincial de Instrucción de Duitama envió la citación para notificar personalmente el auto de apertura de una investigación a la dirección que figura en la hoja de vida del investigado. La empresa de mensajería certifica la entrega el lunes 6 de septiembre de 2027. El investigado no se presenta y no tiene defensor. Liliana, la sustanciadora, debe programar el edicto; esa semana no hay festivos.',
   'Aplicando el artículo 127 de la Ley 1952 de 2019, modificado por la Ley 2094 de 2021, el edicto para notificar el auto de apertura debe fijarse',
   ('del martes 14 al jueves 16 de septiembre de 2027, porque los cinco días para comparecer, contados desde el día siguiente a la entrega, vencen el lunes 13', 'Correcto. Cinco días: 7, 8, 9, 10 y 13 de septiembre; luego edicto por tres días: 14, 15 y 16.'),
   [('del lunes 13 al miércoles 15 de septiembre de 2027, porque los cinco días para comparecer se cuentan desde el mismo día de la entrega de la citación en la dirección', 'Se cuentan desde el día siguiente a la entrega.'),
    ('del sábado 11 al lunes 13 de septiembre de 2027, porque los cinco días son calendario y el edicto se fija al día siguiente de su vencimiento', 'Los términos se cuentan en días hábiles y el edicto se fija en la secretaría.'),
    ('del martes 14 al lunes 20 de septiembre de 2027, porque el edicto para notificar la apertura de la investigación permanece fijado cinco días', 'El edicto se fija por tres días.')],
   'Ley 1952 de 2019, arts. 111 y 127 (mod. Ley 2094 de 2021, art. 23)', lib='DPROC', d=3, b=3, f='calculo', r='Cinco días desde el siguiente a la entrega; luego edicto tres días.'),
 MQ('M24q07', 'La Procuraduría Regional de Instrucción de Caldas formuló pliego de cargos contra un tesorero. La comunicación para que comparezca a notificarse se entregó en su última dirección registrada y en su correo el miércoles 2 de junio de 2027. El tesorero no se presenta. El lunes 7 de junio es festivo. Gustavo, el sustanciador, debe saber desde qué día puede designarse defensor de oficio.',
   'De acuerdo con el artículo 225 de la Ley 1952 de 2019, la designación del defensor de oficio para notificarle el pliego procede a partir del',
   ('viernes 11 de junio de 2027, porque los cinco días se cuentan desde el jueves 3, sin el festivo del lunes 7, y vencen el jueves 10', 'Correcto. Días 3, 4, 8, 9 y 10 de junio; desde el viernes 11.'),
   [('miércoles 9 de junio de 2027, porque los cinco días se cuentan desde la entrega misma de la comunicación en la última dirección registrada', 'Se cuentan desde el día siguiente a la entrega.'),
    ('martes 8 de junio de 2027, porque los cinco días se cuentan en días calendario desde el jueves 3 y el festivo del lunes 7 queda incluido', 'Son días hábiles; el festivo no cuenta.'),
    ('jueves 10 de junio de 2027, porque el defensor de oficio puede designarse el mismo día en que se cumple el quinto día de la comunicación', 'El quinto día todavía es del disciplinado; la designación procede vencido.')],
   'Ley 1952 de 2019, art. 225 (mod. Ley 2094 de 2021, art. 39)', lib='DPROC', d=3, b=3, f='calculo', r='Pliego: vencidos cinco días hábiles, defensor de oficio.'),
 MQ('M24q08', 'El defensor de oficio designado en la Procuraduría Provincial de Instrucción de Tuluá se notificó personalmente del pliego de cargos el martes. El procurador provincial le pregunta a Carmen, la sustanciadora, qué sigue y en qué plazo, porque el expediente debe salir de la instrucción. El despacho de juzgamiento queda en otra sede de la misma ciudad.',
   'Según el artículo 225 de la Ley 1952 de 2019, una vez cumplidas las notificaciones del pliego, lo que sigue es',
   ('remitir el expediente al funcionario de juzgamiento dentro de los tres días siguientes, que son improrrogables según la ley', 'Correcto. Ley 1952, art. 225, inciso final.'),
   [('correr traslado al disciplinado por quince días para descargos en la misma instrucción, antes de enviar el expediente a juzgamiento', 'Los descargos se presentan ante el funcionario de juzgamiento.'),
    ('esperar la ejecutoria del pliego, que se produce cinco días después de la última notificación si no se interpone recurso contra él', 'Contra el pliego no procede recurso; se remite en tres días improrrogables.'),
    ('decidir en la instrucción si el juicio será ordinario o verbal, porque esa decisión corresponde a quien formuló el pliego de cargos', 'Esa decisión la toma el funcionario de juzgamiento (art. 225A).')],
   'Ley 1952 de 2019, arts. 225 y 225A (Ley 2094 de 2021, arts. 39 y 40)', lib='DPROC', d=2, b=3, f='quesigue', r='Pliego notificado: tres días improrrogables para remitir a juzgamiento.'),
 MQ('M24q09', 'Notificado el pliego de cargos formulado por la Procuraduría Regional de Instrucción del Huila, el apoderado del disciplinado radica, dentro de los cinco días siguientes, un escrito de «recurso de apelación contra el pliego», con el argumento de que la falta está mal calificada. Patricia, la sustanciadora, debe proyectar la respuesta para el procurador.',
   'Conforme al artículo 222 de la Ley 1952 de 2019, frente a ese escrito el despacho debe tener en cuenta que',
   ('contra la decisión de citación a audiencia y formulación de pliego de cargos no procede recurso, de modo que la apelación no puede tramitarse', 'Correcto. Ley 1952, art. 222. El error de calificación se discute en los descargos.'),
   [('procede la apelación en efecto suspensivo, porque el pliego de cargos es una decisión interlocutoria que afecta los derechos del disciplinado', 'El art. 222 dice que contra esa decisión no procede recurso.'),
    ('procede solo la reposición ante el mismo instructor, porque la apelación está reservada para las decisiones que ponen fin a la actuación', 'Tampoco procede reposición contra el pliego.'),
    ('el escrito debe tramitarse como solicitud de nulidad, que se resuelve en cinco días y suspende la remisión del expediente a juzgamiento', 'El despacho no puede cambiar la naturaleza de lo pedido; el error se discute en los descargos.')],
   'Ley 1952 de 2019, art. 222', lib='DPROC', d=2, b=3, f='quepasa', r='Contra el pliego no procede recurso.'),
 MQ('M24q10', 'Practicadas las pruebas, la Procuraduría Provincial de Instrucción de Cartago declaró cerrada una investigación mediante auto de sustanciación. Según la constancia del expediente, ese auto quedó notificado al disciplinado y a su defensor el martes 13 de julio de 2027. El martes 20 de julio es festivo. Alberto, el sustanciador, debe anotar hasta cuándo pueden presentarse los alegatos precalificatorios.',
   'De acuerdo con el artículo 220 de la Ley 1952 de 2019, el traslado para alegatos previos a la evaluación vence el',
   ('miércoles 28 de julio de 2027, porque los diez días corren desde el miércoles 14 y el festivo del martes 20 no se cuenta', 'Correcto. 14, 15, 16, 19, 21, 22, 23, 26, 27 y 28 de julio.'),
   [('martes 27 de julio de 2027, porque los diez días se cuentan desde el mismo martes 13 en que se notificó el auto que cerró la investigación', 'Se cuentan desde el día siguiente.'),
    ('jueves 29 de julio de 2027, porque al festivo del martes 20 se suma un día más de gracia para que el defensor prepare los alegatos', 'La ley no prevé días de gracia.'),
    ('viernes 23 de julio de 2027, porque los diez días del traslado se cuentan en días calendario desde el día siguiente a la notificación', 'Son días hábiles.')],
   'Ley 1952 de 2019, art. 220', lib='DPROC', d=3, b=3, f='calculo', r='Cierre: diez días hábiles de alegatos desde el día siguiente.'),
 MQ('M24q11', 'Concluida una investigación contra un rector de colegio público, la Procuraduría Provincial de Instrucción de Montería ordena el archivo definitivo porque se demostró que el hecho no constituye falta disciplinaria. La queja la había presentado una madre de familia. Dayana, la sustanciadora, prepara los oficios que deben salir con la decisión.',
   'Según los artículos 129 y 134 de la Ley 1952 de 2019, frente a la quejosa la sustanciadora debe tener en cuenta que el archivo',
   ('se le comunica, y ella puede apelarlo, pues el archivo es una de las decisiones que el quejoso puede recurrir según la ley', 'Correcto. Arts. 110, 129 y 134: comunicación al quejoso y apelación contra el archivo.'),
   [('no se le informa, porque el quejoso no es sujeto procesal y solo los sujetos procesales tienen derecho a conocer las decisiones', 'La ley ordena comunicar al quejoso el archivo y el fallo absolutorio.'),
    ('se le notifica personalmente, y ella solo puede interponer reposición ante el mismo despacho que dictó la decisión de archivo', 'El archivo se comunica al quejoso, y contra él procede apelación.'),
    ('se le comunica solo si lo pide por escrito, porque las decisiones de sustanciación se informan al quejoso a solicitud de parte', 'La comunicación al quejoso del archivo no depende de su solicitud.')],
   'Ley 1952 de 2019, arts. 110, 129 y 134', lib='DPROC', d=2, b=3, f='quesigue', r='Archivo: se comunica al quejoso y este puede apelarlo.'),
 MQ('M24q12', 'La Procuraduría Regional de Instrucción de Nariño abrió el viernes 16 de abril de 2027 una investigación contra una sola servidora por una sola falta. El procurador regional pide a Wilson, el sustanciador, que anote en la agenda el día en que vence el término de la investigación. En octubre de 2027, el lunes 18 es festivo.',
   'Aplicando el artículo 213 de la Ley 1952 de 2019 y las reglas para los términos de meses, el término de la investigación vence el',
   ('martes 19 de octubre de 2027, porque los seis meses llegan al sábado 16 y, al no ser hábiles ese día, el domingo ni el lunes festivo, pasa al martes', 'Correcto. Seis meses desde la apertura; si el último día es inhábil, se corre al primer hábil (Ley 4 de 1913, art. 62).'),
   [('sábado 16 de octubre de 2027, porque los términos de meses vencen el mismo número de día y no se desplazan cuando caen en día inhábil', 'Si el vencimiento cae en día inhábil, se extiende al primer día hábil siguiente.'),
    ('viernes 15 de octubre de 2027, porque cuando el último día del término de meses es inhábil el vencimiento se anticipa al hábil anterior', 'La regla extiende el término, no lo anticipa.'),
    ('martes 18 de abril de 2028, porque una sola falta y una sola investigada dan lugar a la prórroga automática del término hasta por otro tanto de seis meses', 'La prórroga procede por varias faltas o dos o más investigados, y no es automática.')],
   'Ley 1952 de 2019, art. 213 (mod. Ley 2094 de 2021, art. 36); Ley 4 de 1913, art. 62', lib='DPROC', d=3, b=4, f='calculo', r='Investigación: seis meses desde la apertura; inhábil → primer hábil.'),
 MQ('M24q13', 'Llega a la Procuraduría Provincial de Juzgamiento de Ibagué el expediente con el pliego de cargos contra una auxiliar administrativa por una falta leve. La procuradora de juzgamiento pide a Francisco, el sustanciador, que proyecte la primera decisión. El defensor envía un correo para anunciar que apelará la decisión que se tome sobre el tipo de juicio.',
   'De acuerdo con el artículo 225A de la Ley 1952 de 2019, adicionado por la Ley 2094 de 2021, la primera decisión del funcionario de juzgamiento es',
   ('el auto de sustanciación motivado que define si se sigue el juicio ordinario o el verbal, contra el cual no procede recurso', 'Correcto. Art. 225A; las faltas leves están entre los casos del juicio verbal.'),
   [('el auto que fija fecha para la audiencia de descargos en el juicio verbal, contra el cual procede la apelación que anuncia el defensor', 'El auto que fija la audiencia tampoco tiene recurso (art. 225H) y va después de la escogencia.'),
    ('el auto que corre traslado de quince días para descargos, porque todo juzgamiento empieza por el juicio ordinario salvo pedido del disciplinado', 'Antes debe escogerse el tipo de juicio; el verbal no depende de petición.'),
    ('el auto que confirma o revoca el pliego, porque el funcionario de juzgamiento revisa en segunda instancia la decisión del instructor', 'El juzgamiento no es segunda instancia del pliego.')],
   'Ley 1952 de 2019, arts. 225A y 225H (Ley 2094 de 2021, arts. 40 y 47)', lib='DPROC', d=2, b=3, f='quien', r='Juzgamiento escoge ordinario o verbal por auto sin recurso.'),
 MQ('M24q14', 'El lunes 2 de agosto de 2027, la Procuraduría Regional de Juzgamiento de Risaralda decide seguir el juicio verbal y debe fijar en ese mismo auto la fecha de la audiencia de descargos y pruebas. El sábado 7 y el lunes 16 de agosto son festivos. La procuradora pide a Nelson, el sustanciador, el rango de fechas en que puede fijarse la audiencia.',
   'Según el artículo 225H de la Ley 1952 de 2019, adicionado por la Ley 2094 de 2021, la audiencia de descargos y pruebas del juicio verbal puede fijarse',
   ('entre el martes 17 y el martes 31 de agosto de 2027, porque no puede ser antes del décimo ni después del vigésimo día hábil desde el auto', 'Correcto. 10.º día hábil: martes 17; 20.º día hábil: martes 31 de agosto.'),
   [('entre el lunes 16 y el lunes 30 de agosto de 2027, porque los diez y los veinte días se cuentan sin descontar el festivo del lunes 16', 'El festivo no se cuenta: el décimo día es el martes 17.'),
    ('entre el jueves 12 y el domingo 22 de agosto de 2027, porque los diez y los veinte días se cuentan en días calendario desde la fecha del auto', 'Los términos de días se cuentan en días hábiles.'),
    ('entre el martes 3 y el martes 17 de agosto de 2027, porque la audiencia debe celebrarse dentro de los diez días hábiles siguientes al auto', 'La norma fija un mínimo de diez y un máximo de veinte días.')],
   'Ley 1952 de 2019, art. 225H (Ley 2094 de 2021, art. 47)', lib='DPROC', d=3, b=4, f='calculo', r='Audiencia verbal: no antes del 10.º ni después del 20.º día.'),
 MQ('M24q15', 'En un juicio ordinario que adelanta la Procuraduría Delegada de Juzgamiento, venció el traslado común de diez días para alegatos de conclusión. La procuradora delegada pide a Olga, la sustanciadora, que anote en el tablero de control el plazo para proferir el fallo de primera instancia, que será escrito.',
   'De acuerdo con el artículo 225F de la Ley 1952 de 2019, adicionado por la Ley 2094 de 2021, el fallo de primera instancia debe proferirse',
   ('dentro de los treinta días hábiles siguientes a la fecha del vencimiento del traslado para presentar alegatos de conclusión', 'Correcto. Ley 1952, art. 225F.'),
   [('dentro de los cuarenta y cinco días siguientes a la recepción del expediente, que es el plazo fijado para decidir en cualquier instancia', 'Los 45 días son el plazo de la segunda instancia (art. 234).'),
    ('dentro de los quince días siguientes al vencimiento del traslado, porque es el mismo término que se concede al disciplinado para descargos', 'Los quince días son de descargos, no del fallo.'),
    ('dentro de los diez días siguientes a la última actuación, porque las decisiones motivadas se adoptan en ese plazo en la actuación disciplinaria', 'Los diez días del art. 117 son para la indagación e investigación.')],
   'Ley 1952 de 2019, art. 225F (Ley 2094 de 2021, art. 45)', lib='DPROC', d=1, b=2, f='cuando', r='Fallo ordinario: 30 días hábiles tras los alegatos de conclusión.'),
 MQ('M24q16', 'En la misma semana, la Procuraduría Provincial de Juzgamiento de Pasto dicta dos fallos sancionatorios: uno en un juicio ordinario, notificado personalmente por escrito, y otro en un juicio verbal, leído en audiencia. Los defensores llaman a Héctor, el sustanciador, para saber cómo y cuándo apelar cada uno.',
   'Conforme a los artículos 225G y 233 de la Ley 1952 de 2019, que regulan la apelación del fallo en cada juicio, Héctor debe informarles que',
   ('en el ordinario la apelación se interpone y sustenta por escrito dentro de diez días; en el verbal se interpone en la misma audiencia', 'Correcto. Art. 225G para el ordinario; art. 233 para el verbal, con sustentación allí o por escrito en cinco días.'),
   [('en ambos juicios la apelación se interpone dentro de los cinco días siguientes a la notificación, que es el término general de los recursos', 'Para el fallo ordinario la regla especial es de diez días; en el verbal se interpone en la audiencia.'),
    ('en ambos juicios la apelación se interpone por escrito dentro de los diez días siguientes, porque los fallos de instancia tienen la misma regla', 'En el verbal la apelación se interpone en la misma diligencia.'),
    ('en el verbal se dispone de diez días para interponer el recurso por escrito, y en el ordinario debe hacerse en la diligencia de notificación', 'Invierte las reglas de los dos juicios.')],
   'Ley 1952 de 2019, arts. 225G y 233 (Ley 2094 de 2021, art. 46)', lib='DPROC', d=3, b=4, f='contrastado', r='Ordinario: escrita en 10 días. Verbal: en la audiencia; se sustenta allí o en 5 días.'),
 MQ('M24q17', 'En un juicio verbal de la Procuraduría Regional de Juzgamiento de Córdoba, la procuradora lee el fallo sancionatorio en la sesión citada para darlo a conocer. El disciplinado no asistió, aunque fue citado, y su defensor sí estuvo conectado. Al día siguiente, el disciplinado pide que se le notifique personalmente el fallo para empezar a contar los términos.',
   'De acuerdo con los artículos 126 y 232 de la Ley 1952 de 2019, sobre la notificación de lo decidido en audiencia, ese fallo',
   ('quedó notificado en estrados en la audiencia, a todos los sujetos procesales, estuvieran o no presentes en ella', 'Correcto. Arts. 126 y 232.'),
   [('debe notificarse personalmente al disciplinado, porque los fallos de instancia siempre exigen esa forma de notificación en el proceso', 'En el juicio verbal la decisión final se notifica en estrados.'),
    ('debe notificarse por edicto, porque el disciplinado no asistió a la audiencia y no fue posible notificarlo en forma personal', 'El edicto es para el fallo del juicio ordinario que no se notifica personalmente.'),
    ('quedó notificado solo al defensor, y al disciplinado se le notificará por estado electrónico al día siguiente de la audiencia', 'Las decisiones en audiencia quedan notificadas a todos, presentes o no.')],
   'Ley 1952 de 2019, arts. 126, 232 y 233', lib='DPROC', d=2, b=3, f='quepasa', r='Fallo verbal: notificado en estrados, aunque no asista.'),
 MQ('M24q18', 'A la audiencia de descargos de un juicio verbal en la Procuraduría Provincial de Juzgamiento de Valledupar llega el disciplinado, pero su defensor de confianza no se conecta ni justifica la ausencia. El disciplinado dice que puede seguir sin él. Rocío, la sustanciadora, debe preparar el acta y le pregunta a la procuradora qué dejar consignado.',
   'Según el artículo 228 de la Ley 1952 de 2019, modificado por la Ley 2094 de 2021, ante la inasistencia injustificada del defensor la audiencia',
   ('se realiza con el disciplinado, porque así lo permite la ley salvo que él pida la presencia de su defensor en la diligencia', 'Correcto. Ley 1952, art. 228 (mod. Ley 2094, art. 49).'),
   [('debe suspenderse y fijarse nueva fecha, porque sin defensor técnico no puede adelantarse ninguna diligencia del juicio verbal', 'La ley permite realizarla con el disciplinado si este no pide la presencia de su defensor.'),
    ('se realiza con un defensor de oficio designado en el acto, aunque el disciplinado esté presente y no pida la presencia de su defensor', 'El defensor de oficio procede cuando no asisten ni el disciplinado ni el defensor.'),
    ('se declara desierta y el expediente vuelve a la instrucción, porque la renuencia del defensor impide continuar con el juzgamiento', 'La ley no prevé esa consecuencia.')],
   'Ley 1952 de 2019, art. 228 (mod. Ley 2094 de 2021, art. 49)', lib='DPROC', d=2, b=3, f='quepasa', r='Defensor ausente: se sigue con el disciplinado, salvo que pida su presencia.'),
 MQ('M24q19', 'Ramiro empieza como sustanciador en la Procuraduría Regional de Juzgamiento del Quindío y le asignan apoyar las audiencias del juicio verbal. La procuradora le pide que prepare una lista de lo que debe quedar de cada sesión para que el expediente esté completo y nadie discuta después lo ocurrido en la audiencia.',
   'De acuerdo con el artículo 226 de la Ley 1952 de 2019, que fija las formalidades de las audiencias, de cada sesión debe quedar',
   ('la grabación en medio de audio o video, un acta sucinta firmada y la fecha, hora y lugar de continuación notificados en estrados', 'Correcto. Ley 1952, art. 226.'),
   [('una transcripción literal de todas las intervenciones, firmada por los asistentes, que reemplaza la grabación de la diligencia', 'La ley exige grabación y acta sucinta, no transcripción literal.'),
    ('solo la grabación en video, porque desde la Ley 2094 de 2021 las actas de las audiencias disciplinarias dejaron de ser obligatorias', 'La norma exige también el acta sucinta.'),
    ('un informe del sustanciador con las decisiones adoptadas, enviado por correo a los sujetos procesales al día siguiente de cada sesión', 'No es la exigencia legal; lo decidido se notifica en estrados.')],
   'Ley 1952 de 2019, art. 226', lib='DPROC', d=1, b=2, f='comprension', r='Audiencia: grabación, acta sucinta y próxima sesión en estrados.'),
 MQ('M24q20', 'El disciplinado apeló el fallo sancionatorio de primera instancia de una procuraduría provincial y solo cuestionó la graduación de la sanción. La Procuraduría Regional, como segunda instancia, recibe el expediente. Mientras tanto, el sustanciador que proyecta la decisión advierte que podría discutirse también la tipicidad de la conducta, que nadie impugnó.',
   'Según el artículo 234 de la Ley 1952 de 2019, que regula la decisión de segunda instancia, la Procuraduría Regional debe decidir',
   ('por escrito en cuarenta y cinco días desde que recibe el expediente, y solo sobre lo impugnado y lo que esté inescindiblemente vinculado', 'Correcto. Ley 1952, art. 234.'),
   [('por escrito en treinta días hábiles, y puede revisar todos los aspectos del fallo, porque la apelación le devuelve la competencia completa', 'El plazo es de 45 días y la competencia se limita a lo impugnado y lo vinculado.'),
    ('en audiencia pública dentro de veinte días, porque la segunda instancia debe oír nuevamente al disciplinado antes de resolver el recurso', 'La segunda instancia decide por escrito.'),
    ('por escrito en cuarenta y cinco días, y debe estudiar de oficio la tipicidad aunque no se haya impugnado, porque es un asunto de legalidad', 'Su competencia se limita a lo impugnado y lo inescindiblemente vinculado.')],
   'Ley 1952 de 2019, art. 234', lib='DPROC', d=2, b=3, f='cuando', r='Segunda instancia: 45 días, solo lo impugnado y lo vinculado.'),
 MQ('M24q21', 'Un profesional universitario fue sancionado en primera instancia con suspensión de tres meses. Solo él apeló el fallo; el quejoso no recurrió y no hay víctimas. Al estudiar el expediente, la segunda instancia concluye que la falta era más grave y que la sanción debió ser mayor. El sustanciador debe advertir el límite que tiene la decisión.',
   'De acuerdo con el artículo 135 de la Ley 1952 de 2019, como el disciplinado es apelante único, la segunda instancia',
   ('no puede agravar la sanción impuesta, aunque considere que la falta era más grave que la calificada en el fallo de primera instancia', 'Correcto. Prohibición de reforma en perjuicio del apelante único.'),
   [('puede aumentar la sanción, porque la apelación le permite revisar toda la decisión y corregir los errores de la primera instancia', 'Con apelante único, la sanción no puede agravarse.'),
    ('debe anular el fallo y devolver el expediente para que la primera instancia imponga la sanción que corresponde a la falta más grave', 'Sería una forma indirecta de agravar la situación del apelante único.'),
    ('puede agravar la sanción solo si el Ministerio Público lo pide en su concepto, aunque no haya interpuesto recurso contra el fallo', 'La regla protege al apelante único frente a quien no recurrió.')],
   'Ley 1952 de 2019, art. 135', lib='DPROC', d=2, b=3, f='quepasa', r='Apelante único: no se agrava la sanción.'),
 MQ('M24q22', 'El fallo sancionatorio de primera instancia de una procuraduría regional se notificó el lunes 10 de marzo de 2025 y fue apelado. Por congestión, la decisión de segunda instancia se profirió en abril de 2027 y se notificó el jueves 15 de abril de 2027. La conducta se cometió en 2024. El defensor alega prescripción y Natalia, la sustanciadora, revisa los términos.',
   'Aplicando el artículo 33 de la Ley 1952 de 2019, modificado por la Ley 2094 de 2021, la acción disciplinaria',
   ('prescribió el miércoles 10 de marzo de 2027, porque la notificación de la segunda instancia debía hacerse dentro de los dos años siguientes a la del fallo', 'Correcto. La notificación del fallo de primera interrumpe la prescripción, y desde allí corren dos años.'),
   [('no ha prescrito, porque la notificación del fallo de primera instancia reinicia el término completo de cinco años de prescripción', 'Interrumpida, la prescripción se produce en dos años, no en cinco.'),
    ('no ha prescrito, porque los dos años se cuentan en días hábiles y los periodos de congestión del despacho no se tienen en cuenta', 'Los años se cuentan según el calendario; la congestión no suspende el término.'),
    ('prescribió el lunes 10 de marzo de 2025, porque la acción prescribe en cinco años y el fallo de primera instancia se notificó en esa fecha a los sujetos procesales', 'Mezcla las fechas: la notificación del fallo interrumpió la prescripción.')],
   'Ley 1952 de 2019, art. 33 (mod. Ley 2094 de 2021, art. 7)', lib='DPROC', d=3, b=4, f='calculo', r='Interrumpida con el fallo de primera: dos años para notificar la segunda.'),
 MQ('M24q23', 'Faltando pocos meses para que se cumpla la prescripción, una exalcaldesa investigada presenta personalmente un escrito en la Procuraduría Delegada de Instrucción en el que renuncia a la prescripción, porque quiere que el proceso termine con una decisión de fondo que la absuelva. Simón, el sustanciador, debe anotar el efecto de esa renuncia.',
   'De acuerdo con el artículo 34 de la Ley 1952 de 2019, que regula la renuncia a la prescripción, una vez presentada la renuncia',
   ('la actuación continúa y la decisión debe adoptarse dentro de los dos años siguientes a la presentación personal de la solicitud', 'Correcto. Ley 1952, art. 34.'),
   [('la acción se vuelve imprescriptible y el despacho puede decidir sin límite de tiempo, porque la investigada aceptó continuar', 'La ley fija un máximo de dos años desde la presentación personal.'),
    ('la renuncia no produce efectos, porque la prescripción es de orden público y opera de pleno derecho aunque la investigada no la quiera', 'La ley sí permite renunciar a la prescripción.'),
    ('la actuación debe terminarse con archivo, porque la renuncia equivale a una confesión que obliga a decidir de inmediato el asunto', 'La renuncia no es confesión; el proceso continúa.')],
   'Ley 1952 de 2019, art. 34', lib='DPROC', d=2, b=3, f='quepasa', r='Renuncia a la prescripción: decisión en dos años desde la presentación personal.'),
 MQ('M24q24', 'Una periodista llama a la Procuraduría Provincial de Instrucción de Barrancabermeja para pedir copia de las declaraciones recibidas en una investigación contra un concejal; todavía no hay pliego ni archivo. El mismo día, el defensor del concejal pide copia de esas declaraciones. Teresa, la sustanciadora, debe dar a cada uno la respuesta que corresponde.',
   'Según los artículos 110 y 115 de la Ley 1952 de 2019, sobre las facultades de los sujetos procesales y la reserva, Teresa debe tener en cuenta que',
   ('el defensor puede obtener las copias como sujeto procesal, mientras que a la periodista no, porque la actuación sigue reservada', 'Correcto. La reserva no afecta los derechos de los sujetos procesales (arts. 110 y 115).'),
   [('ninguno puede obtener copias, porque la reserva de la actuación se aplica a todas las personas mientras no exista pliego de cargos', 'La reserva es sin perjuicio de los derechos de los sujetos procesales.'),
    ('ambos pueden obtener copias, porque las declaraciones recibidas por una autoridad pública son documentos públicos sin reserva', 'La actuación disciplinaria es reservada hasta el pliego o el archivo.'),
    ('la periodista puede obtenerlas si invoca la libertad de prensa, mientras que el defensor debe esperar a que se le notifique el pliego', 'Invierte la regla: el defensor tiene acceso; la periodista no, por la reserva.')],
   'Ley 1952 de 2019, arts. 110 y 115', lib='DPROC', d=2, b=3, f='quien', r='Reserva: el defensor accede; terceros no, hasta pliego o archivo.'),
 MQ('M24q25', 'En una semana, la sustanciadora de una procuraduría regional proyecta dos decisiones que niegan pruebas: una del instructor, dentro de una investigación, que niega dos testimonios pedidos por el investigado; otra del funcionario de juzgamiento, en un juicio ordinario, que niega un peritaje pedido en los descargos. El defensor pregunta qué recurso procede contra cada una.',
   'De acuerdo con los artículos 133 y 134 de la Ley 1952 de 2019, que fijan la procedencia de cada recurso, contra esas decisiones proceden',
   ('la reposición contra la que niega pruebas en la investigación y la apelación contra la que las niega en el juicio', 'Correcto. Art. 133 (reposición) y art. 134 (apelación).'),
   [('la apelación contra ambas, porque toda decisión que niega pruebas afecta el derecho de defensa y debe revisarla el superior', 'En la investigación, la negación de pruebas solo admite reposición.'),
    ('la reposición contra ambas, porque las decisiones sobre pruebas son de trámite y las revisa el mismo funcionario que las dicta', 'En el juicio, la negación de pruebas es apelable.'),
    ('la apelación contra la de la investigación y la reposición contra la del juicio, porque la etapa de instrucción tiene doble instancia', 'Invierte las reglas de los arts. 133 y 134.')],
   'Ley 1952 de 2019, arts. 133 y 134 (art. 133 mod. Ley 2094 de 2021, art. 27)', lib='DPROC', d=3, b=4, f='contrastado', r='Pruebas negadas: en la investigación, reposición; en el juicio, apelación.'),
 MQ('M24q26', 'El auto que decretó la nulidad de una actuación en una procuraduría provincial se notificó personalmente al disciplinado el viernes 3 de septiembre de 2027, que fue la última notificación. El defensor quiere interponer reposición y le pregunta a Germán, el sustanciador, cuál es el último día. Esa semana y la siguiente no hay festivos.',
   'Según el artículo 131 de la Ley 1952 de 2019, el último día para interponer el recurso de reposición es el',
   ('viernes 10 de septiembre de 2027, porque el recurso puede interponerse hasta el quinto día hábil siguiente al de la notificación', 'Correcto. Días 6, 7, 8, 9 y 10 de septiembre.'),
   [('jueves 9 de septiembre de 2027, porque los cinco días del recurso se cuentan desde el mismo viernes en que se surtió la notificación', 'Se cuentan desde el día siguiente a la notificación.'),
    ('miércoles 8 de septiembre de 2027, porque los cinco días se cuentan en días calendario e incluyen el sábado y el domingo siguientes', 'Los términos se cuentan en días hábiles.'),
    ('viernes 17 de septiembre de 2027, porque los recursos contra decisiones sobre nulidades tienen diez días por su complejidad', 'La ley no prevé un término especial de diez días para esta reposición.')],
   'Ley 1952 de 2019, arts. 131 y 133 (mod. Ley 2094 de 2021, arts. 25 y 27)', lib='DPROC', d=2, b=3, f='calculo', r='Recursos: hasta cinco días hábiles después de la notificación.'),
 MQ('M24q27', 'La última notificación de un fallo sancionatorio de segunda instancia de la Procuraduría Regional de Santander se surtió el jueves 4 de noviembre de 2027. La sustanciadora, Ángela, debe indicar al despacho cuándo queda en firme para comunicarlo al nominador, que debe ejecutarlo. El lunes 15 de noviembre es festivo.',
   'De acuerdo con el artículo 138 de la Ley 1952 de 2019, que regula la ejecutoria de las decisiones, ese fallo de segunda instancia queda en firme',
   ('el jueves 4 de noviembre de 2027, porque las decisiones que resuelven la apelación quedan en firme el día en que se notifican', 'Correcto. Art. 138: las que resuelven apelación, queja o consulta, y las que no tienen recurso, quedan en firme el día de su notificación.'),
   [('vencido el jueves 11 de noviembre de 2027, porque toda decisión queda ejecutoriada cinco días después de la última notificación', 'Esa regla es para las decisiones que admiten recurso; la de segunda instancia queda en firme al notificarse.'),
    ('vencido el martes 16 de noviembre de 2027, porque al término de cinco días se suma el festivo del lunes 15 y un día de gracia para la comunicación', 'No hay días de gracia y la regla de los cinco días no aplica.'),
    ('cuando el nominador lo ejecute, porque el fallo sancionatorio solo adquiere firmeza cuando se cumple la sanción impuesta al servidor', 'La ejecución sigue a la firmeza, no la determina.')],
   'Ley 1952 de 2019, arts. 138 y 236', lib='DPROC', d=2, b=4, f='cuando', r='Decisión que resuelve la apelación: en firme el día de su notificación.'),
 MQ('M24q28', 'En un juicio ordinario de la Procuraduría Provincial de Juzgamiento de Neiva ya venció el traslado para alegatos de conclusión y el expediente está para fallo. El defensor radica una solicitud de nulidad por una supuesta irregularidad en la práctica de un testimonio. La procuradora pide a Andrés, el sustanciador, que revise si la solicitud es oportuna.',
   'Según el artículo 206 de la Ley 1952 de 2019, modificado por la Ley 2094 de 2021, la solicitud de nulidad',
   ('es extemporánea, porque solo podía formularse hasta antes del traslado para alegatos de conclusión, sin perjuicio de la nulidad de oficio', 'Correcto. Arts. 204 y 206.'),
   [('es oportuna, porque las nulidades pueden pedirse en cualquier momento antes de que se profiera el fallo de primera instancia', 'El límite es el traslado para alegatos de conclusión.'),
    ('es oportuna, porque las nulidades pueden alegarse hasta la ejecutoria del fallo, incluso en el recurso de apelación contra este', 'La norma fija un momento anterior al fallo.'),
    ('debe tramitarse como recurso de reposición, porque toda irregularidad en la práctica de pruebas se corrige por esa vía en el juicio ordinario disciplinario', 'La nulidad y la reposición son figuras distintas.')],
   'Ley 1952 de 2019, arts. 204, 206 y 207 (art. 206 mod. Ley 2094 de 2021, art. 32)', lib='DPROC', d=2, b=3, f='cuando', r='Nulidad a petición: hasta antes del traslado de alegatos de conclusión.'),
 MQ('M24q29', 'En la Procuraduría Provincial de Instrucción de Florencia, el nuevo auxiliar le pregunta a Mónica, la sustanciadora, cuáles decisiones exigen notificación personal y cuáles pueden notificarse por estado, porque quiere organizar las plantillas de citaciones. Mónica le prepara una lista con las decisiones que la ley obliga a notificar personalmente.',
   'De acuerdo con el artículo 121 de la Ley 1952 de 2019, modificado por la Ley 2094 de 2021, se notifican personalmente',
   ('el auto de apertura de investigación, el de vinculación, el pliego de cargos y su variación, y los fallos de instancia', 'Correcto. Ley 1952, art. 121.'),
   [('todas las decisiones interlocutorias y los autos de sustanciación que se profieran durante la indagación y la investigación', 'Los autos de sustanciación se comunican por el medio más eficaz (art. 129).'),
    ('solo los fallos de primera y segunda instancia, porque las demás decisiones se notifican por estado electrónico en la página de la entidad', 'La lista incluye la apertura, la vinculación y el pliego.'),
    ('el auto de cierre de la investigación, el que niega pruebas y el que resuelve nulidades, porque afectan el derecho de defensa', 'Esos autos tienen otras formas de notificación.')],
   'Ley 1952 de 2019, arts. 121 y 129 (mod. Ley 2094 de 2021, arts. 20 y 24)', lib='DPROC', d=1, b=2, f='comprension', r='Personal: apertura, vinculación, pliego y su variación, fallos.'),
 MQ('M24q30', 'En una investigación de la Procuraduría Regional de Instrucción del Meta se demuestra que el quejoso inventó los hechos para perjudicar a un funcionario con quien tenía un litigio personal. El procurador regional quiere sancionar al quejoso en la misma actuación y le pide a Liliana, la sustanciadora, que proyecte lo necesario.',
   'Conforme al artículo 210 de la Ley 1952 de 2019, modificado por la Ley 2094 de 2021, para imponer la multa al quejoso temerario el despacho debe',
   ('citarlo para que dé explicaciones y aporte pruebas, decidir en cinco días y admitir reposición contra la multa de hasta 180 salarios diarios', 'Correcto. Ley 1952, art. 210.'),
   [('imponer de plano la multa en el auto de archivo, porque la temeridad quedó demostrada y no es necesario oír al quejoso antes de sancionarlo con la multa', 'La norma exige citarlo para que explique y aporte pruebas.'),
    ('compulsar copias a un juez penal, que es el único competente para multar al quejoso que presentó una queja falsa o temeraria', 'La Procuraduría puede imponer la multa dentro de la actuación.'),
    ('abrir una investigación disciplinaria contra el quejoso, porque la queja temeraria es una falta gravísima que se tramita en juicio verbal', 'El quejoso particular no es disciplinable por esto; se le impone multa.')],
   'Ley 1952 de 2019, art. 210 (mod. Ley 2094 de 2021, art. 35)', lib='DPROC', d=2, b=3, f='quesigue', r='Queja temeraria: citar, oír, decidir en cinco días; reposición.'),
 ],
 [C('¿Qué decisión procede ante una queja absolutamente inconcreta o difusa?', 'Auto inhibitorio, de plano.', 'Ley 1952, art. 209'),
  C('¿Cuándo procede la indagación previa?', 'Cuando hay duda sobre la identificación o individualización del autor; dura seis meses.', 'Ley 1952, art. 208'),
  C('¿Desde cuándo se es disciplinado?', 'Desde el auto de apertura de investigación o la orden de vinculación.', 'Ley 1952, art. 111'),
  C('¿Qué puede hacer el quejoso?', 'Ampliar la queja, aportar pruebas y recurrir el archivo y el fallo absolutorio; no es sujeto procesal.', 'Ley 1952, art. 110, par. 1'),
  C('¿Cuánto dura la investigación?', 'Seis meses desde la apertura, prorrogables hasta otro tanto por varias faltas o dos o más investigados.', 'Ley 1952, art. 213'),
  C('Pliego de cargos: recurso y remisión.', 'No admite recurso; notificado, se remite al juzgamiento en tres días improrrogables.', 'Ley 1952, arts. 222 y 225'),
  C('¿Quién decide si el juicio es ordinario o verbal?', 'El funcionario de juzgamiento, por auto de sustanciación motivado sin recurso.', 'Ley 1952, art. 225A'),
  C('Audiencia del juicio verbal.', 'No antes de diez ni después de veinte días desde el auto que la fija.', 'Ley 1952, art. 225H'),
  C('Prescripción interrumpida.', 'Con la notificación del fallo de primera instancia; se produce si en dos años no se notifica la segunda.', 'Ley 1952, art. 33'),
  C('¿Hasta cuándo se pide la nulidad?', 'Hasta antes del traslado para alegatos de conclusión.', 'Ley 1952, art. 206')]
)

MODS = [M23, M24]
