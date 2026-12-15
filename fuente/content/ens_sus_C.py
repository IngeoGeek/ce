# -*- coding: utf-8 -*-
"""Lecturas del paquete C (M23 y M24): un caso resuelto paso a paso por módulo."""
from ensayos import E

ENSAYOS = [
E('S23', 'f2', 'Una semana de notificaciones en una procuraduría judicial, resuelta paso a paso', ['M23'], 6, '''
En una procuraduría judicial los errores casi nunca son jurídicos: son de fechas. Un término mal contado obliga al procurador a actuar tarde o le hace perder una oportunidad. Esta lectura sigue un caso con tres notificaciones y lo resuelve en tres pasos: **hechos → norma → decisión**.

## Los hechos

Usted es el sustanciador de una procuraduría judicial I para asuntos administrativos. El martes 9 de noviembre de 2027 encuentra:

1. En el buzón de notificaciones judiciales, un mensaje del juzgado enviado ese martes a las 3:10 p. m. con un auto que concede al Ministerio Público **diez días** para rendir concepto.
2. En el estado electrónico fijado ese mismo martes, un auto que le da **cinco días** para pronunciarse sobre un documento.
3. En el acta de una audiencia del lunes 8, a la que el procurador no pudo conectarse, la fijación de la audiencia de pruebas para el jueves 2 de diciembre.

El lunes 15 de noviembre es festivo. El procurador regresa de una diligencia el miércoles.

## Paso 1: identificar la forma de cada notificación

| Asunto | Forma | Norma |
|---|---|---|
| Auto del buzón | Personal electrónica | CPACA, arts. 197 y 199 |
| Auto del estado | Estado electrónico | CPACA, art. 201 |
| Decisión en audiencia | Estrados | CPACA, art. 202 |

La forma define el punto de partida. Lo que llega al buzón se entiende notificado personalmente, pero los términos se cuentan **a los dos días hábiles siguientes al del envío** y corren desde el día siguiente. El estado notifica el día de su fijación y el término corre desde el día siguiente (CGP, art. 118). Lo decidido en audiencia queda notificado allí, **aunque el procurador no haya asistido**.

## Paso 2: contar

**El auto del estado.** Fijado el martes 9 → corre desde el miércoles 10 → días 10, 11, 12, 16 y 17 (el lunes 15 no cuenta). **Vence el miércoles 17 de noviembre.**

**El auto del buzón.** Envío el martes 9 → hábiles siguientes: miércoles 10 y jueves 11 → el término corre desde el viernes 12 → días 12, 16, 17, 18, 19, 22, 23, 24, 25 y 26. **Vence el viernes 26 de noviembre.**

**La audiencia.** La fecha del jueves 2 de diciembre quedó notificada el lunes 8, en estrados. No hay término que contar, pero sí una fecha que agendar.

Tres errores frecuentes en este paso:

- Contar el auto del buzón desde el miércoles 10, como si fuera un estado. Daría el miércoles 24: dos días menos de los que la ley concede.
- Sumar al estado los dos días del buzón porque el juzgado envió también un mensaje de datos. El art. 201 prevé ese mensaje como acompañamiento del estado, y la regla de los dos días está escrita para la notificación personal electrónica y para el traslado por canal digital.
- Contar el festivo del lunes 15. En los términos de días solo cuentan los hábiles (CGP, art. 118; Ley 4 de 1913, art. 62).

## Paso 3: registrar y avisar

Con las fechas claras, la tarea del sustanciador es dejarlas donde cualquiera las encuentre:

1. **Registrar** en el sistema de información misional de la entidad cada actuación con su fecha real: envío del mensaje, fecha del estado, fecha de la audiencia. Adjuntar el mensaje, el estado y el acta.
2. **Agendar** la audiencia de pruebas del 2 de diciembre y revisar si cruza con otra audiencia del procurador. Si cruza, avisarle de inmediato con los datos de ambos procesos; la decisión es suya.
3. **Avisar** al procurador, en cuanto llegue el miércoles, que lo primero que vence es el pronunciamiento del estado, el miércoles 17, y luego el concepto, el viernes 26.

Dos cosas que el sustanciador no hace: decidir por su cuenta que un término «no corre» y pedir aplazamientos a nombre del procurador.

## Lo que deja el caso

- La forma de notificación define el punto de partida del cómputo.
- Buzón: envío + dos días hábiles; el término corre al día siguiente.
- Estado: corre desde el día siguiente a su fijación.
- Audiencia: notificado en estrados, aunque no se asista.
- Los festivos y los días de cierre del juzgado no cuentan.
- El último día, el memorial debe llegar **antes del cierre del despacho** (CGP, art. 109).

Si en el examen aparece una fecha, haga siempre la misma secuencia en el borrador: forma de notificación → primer día → días hábiles uno por uno → vencimiento. Escribir los días evita el error de contar el festivo o de empezar un día antes.
'''),
E('S24', 'f2', 'De la queja al fallo: un expediente disciplinario seguido desde la mesa del sustanciador', ['M24'], 7, '''
El proceso disciplinario tiene muchas etapas, pero en cada una la pregunta del sustanciador es la misma: **qué decisión sigue, quién la toma y en qué plazo**. Esta lectura sigue un expediente desde la queja hasta la ejecución y lo resuelve en tres pasos: **hechos → norma → decisión**.

## Los hechos

Una ciudadana presenta en una procuraduría provincial de instrucción una queja contra la tesorera de un municipio, identificada por nombre y cargo, por haber pagado una cuenta sin los soportes exigidos. Anexa copia del comprobante de egreso. Tres meses después, la quejosa escribe para desistir: dice que «ya no quiere problemas».

## Paso 1: cómo empieza

**¿Inhibitorio, indagación o investigación?** La queja describe un hecho concreto y trae un soporte, así que no es difusa ni temeraria (art. 209). El posible autor está identificado, así que no hay razón para una indagación previa, que procede solo cuando hay duda sobre quién cometió la falta (art. 208). Lo que corresponde es **abrir investigación** (art. 211).

**¿Y el desistimiento?** No extingue la acción (art. 32, par.). El sustanciador lo registra y la investigación sigue.

**¿Desde cuándo es disciplinada la tesorera?** Desde el auto de apertura (art. 111), que se le notifica personalmente. Si no comparece en los cinco días siguientes al de la entrega de la citación, se notifica por edicto fijado tres días (art. 127).

## Paso 2: de la investigación al pliego

La investigación dura **seis meses** desde la apertura (art. 213). Si se abrió el viernes 16 de abril de 2027, el término llega al sábado 16 de octubre; como el domingo no es hábil y el lunes 18 es festivo, vence el **martes 19 de octubre**.

Practicadas las pruebas, el instructor cierra la investigación por auto de sustanciación y corre **traslado de diez días** para alegatos precalificatorios (art. 220). Luego evalúa: formula **pliego de cargos** o **archiva** (art. 221).

Supongamos que formula pliego. El sustanciador debe tener presentes tres reglas:

1. **Contra el pliego no procede recurso** (art. 222). Si el defensor lo «apela», se le responde que sus argumentos van en los descargos.
2. **Se notifica personalmente.** Si cinco días después del siguiente a la entrega de la comunicación la disciplinada no comparece, se le designa **defensor de oficio**, con quien se surte la notificación (art. 225).
3. Notificado el pliego, el expediente se remite al funcionario de juzgamiento en **tres días improrrogables** (art. 225).

Si en lugar del pliego hubiera archivo, se comunica a la quejosa, a quien la ley permite apelarlo (arts. 110, 129 y 134).

## Paso 3: juzgamiento, recursos y cierre

El funcionario de juzgamiento decide primero, por **auto motivado sin recurso**, si sigue el juicio **ordinario** o el **verbal** (art. 225A).

- En el **ordinario**: quince días de descargos, pruebas, alegatos de conclusión por diez días y fallo escrito dentro de los **treinta días hábiles** siguientes (arts. 225B, 225E y 225F). La apelación se interpone y sustenta por escrito en **diez días** (art. 225G).
- En el **verbal**: audiencia fijada entre el **décimo y el vigésimo día** desde el auto (art. 225H), grabada y con acta (art. 226); el fallo se notifica **en estrados** y la apelación se interpone en la misma audiencia (arts. 232 y 233).

Si el expediente sigue el ordinario y el fallo sanciona, el sustanciador vigila:

| Punto | Regla |
|---|---|
| Nulidades | Solo pudieron pedirse hasta antes del traslado de alegatos de conclusión (art. 206) |
| Apelante único | La segunda instancia no puede agravar la sanción (art. 135) |
| Segunda instancia | Decide en 45 días, solo sobre lo impugnado y lo vinculado (art. 234) |
| Prescripción | Interrumpida con la notificación del fallo de primera; dos años para notificar la segunda (art. 33) |
| Firmeza | La decisión que resuelve la apelación queda en firme el día de su notificación (art. 138) |
| Ejecución | El nominador la ejecuta en tres días (art. 236) |

Durante todo el trámite rige la **reserva** hasta el pliego o el archivo (art. 115): el defensor accede al expediente; un tercero, no.

## Lo que deja el caso

- Queja concreta con autor identificado: investigación, no indagación.
- El desistimiento no apaga la acción.
- Pliego: sin recurso, notificación personal o defensor de oficio, tres días para remitir.
- El juzgamiento escoge el juicio; el ordinario se escribe, el verbal se habla en audiencia.
- Cinco días para recurrir y para la ejecutoria de lo recurrible; dos años de prescripción tras el fallo de primera.

En el examen, ubique primero la etapa del expediente. Casi todas las opciones falsas aplican una regla verdadera, pero de otra etapa.
'''),
]
