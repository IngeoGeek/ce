# -*- coding: utf-8 -*-
"""Lecturas del paquete A (M19 y M20): un caso resuelto por módulo."""
from ensayos import E

ENSAYOS = [
E('S19', 'f2', 'Una mañana de solicitudes de conciliación: qué se admite, qué no y por qué', ['M19'], 6, '''
En la procuraduría judicial para asuntos administrativos la conciliación entra por la sede electrónica. Antes de fijar audiencias, alguien tiene que leer cada solicitud y responder tres preguntas: **¿es conciliable?, ¿está completa?, ¿qué pasa con la caducidad?** Esta lectura resuelve tres solicitudes de una misma mañana con el orden **hechos → norma → decisión**.

## Los hechos

Usted es sustanciador. El lunes 8 de marzo de 2027 el procurador le pide un informe de las tres solicitudes que le repartieron:

1. **La de la clínica.** Una clínica privada pide conciliar con el departamento el pago de servicios prestados y facturados que se discuten en un contrato. Viene por abogado con poder enviado como mensaje de datos, con facultad expresa para conciliar; el correo que aparece en el poder es el mismo del Registro Nacional de Abogados.
2. **La del predial.** Un ciudadano, por medio de abogado, pide conciliar con el municipio una rebaja del impuesto predial que le liquidaron.
3. **La del motociclista.** Un motociclista cayó en un hueco de una vía municipal el 2 de marzo de 2025. Su abogado radicó la solicitud el 1 de marzo de 2027. El poder lo envió la hermana del motociclista, que no tiene poder de él, y el abogado dice actuar como agente oficioso.

## Paso 1: ¿es conciliable?

La Ley 2220 de 2022 define la conciliación contencioso administrativa como la que se adelanta, por medio de apoderado, ante un agente del Ministerio Público, sobre conflictos que conocería esa jurisdicción (art. 88). El art. 90 enumera lo que **no** se concilia: los conflictos tributarios, los procesos ejecutivos de contratos estatales, lo que ya caducó, la nulidad y restablecimiento con recursos pendientes o sin agotar la vía administrativa, y los actos que la administración considera obtenidos con fraude.

- **Clínica:** se discuten servicios dentro de un contrato y no hay acta de liquidación que los reconozca. Es una **controversia contractual**, conciliable y, además, con conciliación obligatoria antes de demandar (art. 92). Si existiera un título reconocido, iría por proceso ejecutivo y no se conciliaría.
- **Predial:** es un conflicto **tributario**. No es conciliable, sin importar lo bien hecho que esté el poder.
- **Motociclista:** es una reparación directa. Hay que mirar la caducidad.

## Paso 2: la caducidad

La reparación directa caduca en dos años desde el día siguiente al hecho (CPACA, art. 164). Desde el 2 de marzo de 2025, el término vence el **2 de marzo de 2027**. La solicitud se radicó el **1 de marzo**, un día antes. El asunto no había caducado y la solicitud **suspendió** el término (Ley 2220, art. 96).

La suspensión dura hasta lo primero que ocurra: la ejecutoria del auto que imprueba el acuerdo, la expedición de las constancias o el vencimiento de tres meses. Como solo faltaba un día, el sustanciador debe dejar una alerta: cuando termine la suspensión, al convocante le quedará muy poco tiempo para demandar.

## Paso 3: ¿está completa?

La actuación inicia con la solicitud de un abogado inscrito con facultad expresa para conciliar (art. 100). El poder electrónico se presume auténtico y no requiere presentación personal, pero el correo del apoderado debe coincidir con el del Registro Nacional de Abogados.

- **Clínica:** cumple. Se proyecta el auto de admisión, que fija fecha y hora y ordena comunicar a la Agencia Nacional de Defensa Jurídica del Estado.
- **Motociclista:** el art. 100 permite que un abogado actúe por quien no le ha dado poder, como agente oficioso, sin caución; pero el interesado debe **ratificar** dentro de los **diez días** siguientes a la admisión. Si no lo hace, la solicitud se entiende **desistida** y, por tanto, **no presentada** (art. 98, num. 1). Eso tiene una consecuencia seria: si se tiene por no presentada, tampoco suspendió la caducidad. El auto debe advertirlo.

## La decisión

El informe del sustanciador queda así:

| Solicitud | Conciliable | Proyecto |
|---|---|---|
| Clínica | Sí, controversia contractual | Admisión; comunicar a la ANDJE |
| Predial | No, conflicto tributario (art. 90, num. 1) | Constancia de asunto no conciliable, enviada por correo institucional |
| Motociclista | Sí, no caducado | Admisión con advertencia de ratificación en diez días y alerta de caducidad |

## Lo que enseña el caso

1. **El primer filtro es material:** antes de revisar anexos, mire si el asunto está en el art. 90.
2. **La caducidad se cuenta siempre:** decide si el asunto es conciliable y cuánto margen queda.
3. **La solicitud desistida no existe:** no sirve como requisito ni como suspensión.
4. **La norma vigente es la Ley 2220 de 2022.** La Ley 640 de 2001 fue derogada; un auto que la cite usa un modelo viejo.
'''),
E('S20', 'f2', 'Una audiencia de conciliación de principio a fin: comité, inasistencia, acta y juez', ['M20'], 6, '''
Admitida la solicitud empieza la parte que más trabajo da al despacho: citar, coordinar con el comité de la entidad, celebrar la audiencia, documentarla y mandar el acuerdo al juez. Esta lectura sigue un solo expediente de principio a fin con el orden **hechos → norma → decisión**.

## Los hechos

Un contratista pide conciliar con un instituto descentralizado del orden departamental el pago de obras adicionales. La solicitud se radicó el **3 de mayo de 2027** y se admitió con audiencia virtual para el **8 de junio**. Ese día:

- El apoderado del instituto se conecta, pero dice que el comité de conciliación no ha sesionado.
- En la segunda sesión, el instituto ofrece pagar el 100 % de lo pedido, con intereses, pero el expediente no tiene actas de recibo de las obras ni informe de interventoría.
- En la tercera sesión, el **jueves 12 de agosto de 2027**, las partes firman un acuerdo por el 70 %, con soporte en el informe de interventoría.

## Paso 1: la citación y la modalidad

Las comunicaciones a las entidades públicas se envían al buzón de notificaciones judiciales del art. 197 del CPACA y se entienden recibidas con el acuse o cuando se constate el acceso (Ley 2220, art. 99). La regla general de la Procuraduría es la audiencia **virtual sincrónica, grabada**, con la grabación incorporada al expediente electrónico (Res. PGN 035 de 2023, art. 4). La presencial es excepcional y se pide con cinco días de antelación y justificación (art. 5).

## Paso 2: el comité que no ha decidido

El apoderado asistió, así que no hay inasistencia. El agente puede **suspender** la audiencia (art. 98, num. 10) y citar al **ordenador del gasto** (num. 5). Pero hay un límite que el sustanciador debe vigilar: la solicitud suspende la caducidad hasta un máximo de **tres meses** (art. 96). Desde el 3 de mayo, eso vence el **3 de agosto de 2027**. Si la audiencia debe seguir después, las partes pueden prorrogar de común acuerdo, pero **durante la prórroga no hay suspensión** (art. 96, par.). El sustanciador lo deja anotado en el control de audiencias y el procurador se lo advierte al convocante, que asume el riesgo de su término.

## Paso 3: la oferta sin soporte

Un pago completo, con intereses y sin prueba de la obra, no es motivo de alegría para el agente. La ley le ordena velar porque el acuerdo no lesione el patrimonio público y tenga **respaldo probatorio** (art. 95). Puede pedir nuevas pruebas (art. 98, num. 6) o apoyo técnico de la Dirección Nacional de Investigaciones Especiales (num. 7). Si la entidad persiste en una fórmula que compromete la legalidad, el agente puede pedir al comité que la **reconsidere** y este debe dar sus razones (num. 8). En el caso, el procurador pidió el informe de interventoría, y la nueva fórmula del 70 % quedó soportada.

## Paso 4: el acta y la remisión

El acta deja constancia de la voluntad de las partes, manifestada por quienes tienen **facultad expresa** para conciliar, y el procurador la remite con el expediente al juez dentro de los **tres días hábiles** siguientes (Res. 035, art. 9, modificado por la Res. 333 de 2024):

- Audiencia: jueves 12 de agosto de 2027.
- Viernes 13: día 1. Sábado y domingo no cuentan. El **lunes 16 de agosto es festivo**.
- Martes 17: día 2. **Miércoles 18 de agosto: día 3, último día.**

El acta va solo al juez. La sentencia **C-071 de 2024** retiró del art. 113 de la Ley 2220 la remisión a la Contraloría para concepto y su legitimación para apelar.

## Paso 5: lo que hace el juez

El juez aprueba o imprueba dentro de **dos meses**, prorrogables por una sola vez para pruebas. Si aprueba, el acta y el auto ejecutoriado prestan **mérito ejecutivo** y hacen **tránsito a cosa juzgada**. Si imprueba, no hay cosa juzgada, el requisito de procedibilidad se entiende cumplido (art. 94, num. 4) y la caducidad vuelve a correr desde la ejecutoria de ese auto (art. 96). No hay aprobación parcial sin aceptación expresa de las partes. Las partes y el Ministerio Público pueden apelar.

## La decisión

| Momento | Qué hace el despacho |
|---|---|
| Comité sin decisión | Suspender, citar al ordenador del gasto y vigilar el 3 de agosto |
| Oferta sin soporte | Pedir pruebas; no avalar sin respaldo |
| Acuerdo firmado | Acta con facultad expresa; remitir al juez a más tardar el 18 de agosto |

## Lo que enseña el caso

1. **La audiencia la dirige el procurador**, de forma personal e indelegable. El sustanciador agenda, cita, proyecta y registra.
2. **Tres meses es un tope**, no un plazo que se reinicia al suspender.
3. **Un acuerdo generoso puede ser un problema:** sin prueba, el agente no lo avala.
4. **Los días hábiles se cuentan con el calendario a la vista:** el lunes festivo cambia el último día.
'''),
]
