# -*- coding: utf-8 -*-
"""Lecturas del paquete D: un caso resuelto paso a paso por módulo (M18 y M25)."""
from ensayos import E

ENSAYOS = [
E('S18', 'f1', 'Una mañana en la ventanilla de la procuraduría judicial: tres usuarios, tres mecanismos', ['M18'], 7, '''
El sustanciador de una procuraduría judicial no presenta demandas por nadie, pero casi todos los días le toca decir a un ciudadano **qué camino tiene**. Si se equivoca de mecanismo, el usuario pierde tiempo o pierde el derecho. Esta lectura sigue una mañana en la Procuraduría Judicial para Asuntos Ambientales y Agrarios de Bucaramanga y resuelve cada caso con el mismo orden: **hechos → norma → decisión**.

## Primer usuario: el presidente de la junta

**Hechos.** Una porcícola vierte residuos a la quebrada que surte a toda una vereda de Lebrija. El presidente de la junta de acción comunal trae fotos y un listado de firmas. Pregunta si puede «poner una tutela» y si necesita abogado.

**Norma.**
- El ambiente sano es un derecho **colectivo** (Constitución, art. 79; Ley 472 de 1998, art. 4).
- La tutela **no procede** para proteger derechos colectivos (Decreto 2591 de 1991, art. 6, num. 3).
- Para ellos está la **acción popular** (Constitución, art. 88), que puede promoverse mientras subsista la amenaza (Ley 472, art. 11) y que cualquier persona puede presentar por sí misma, sin abogado (arts. 12 y 13).

**Decisión.** Se le orienta hacia la acción popular. Se le explica que no necesita apoderado y que, si la presenta sin él, la Defensoría del Pueblo puede intervenir. Se le advierte que, una vez admitida la demanda, al Ministerio Público se le comunica el auto admisorio (art. 21) y que su intervención en la audiencia de pacto de cumplimiento es obligatoria (art. 27). Por eso el sustanciador anota en el control de audiencias del despacho que debe vigilar esa fecha.

## Segunda usuaria: la madre del niño hospitalizado

**Hechos.** Media hora después llega una madre de la misma vereda. Su hijo de cuatro años está hospitalizado por una infección que el médico atribuye al agua. Trae la historia clínica.

**Norma.** El mismo art. 6, num. 3, del Decreto 2591 tiene una salvedad: la improcedencia frente a derechos colectivos **no impide que el titular pida la tutela** de sus propios derechos cuando se trate de impedir un **perjuicio irremediable**. La salud y la vida de un niño son derechos fundamentales, y sus derechos prevalecen sobre los de los demás (Constitución, art. 44).

**Decisión.** A ella se le orienta hacia la tutela para proteger a su hijo, sin perjuicio de la acción popular de la comunidad. Se le explica que la tutela no exige formalidades (Decreto 2591, art. 14), que el juez debe decidir en un máximo de diez días (Constitución, art. 86) y que puede pedir medidas provisionales si la situación es urgente (Decreto 2591, art. 7).

**Lo que enseña el contraste.** El mismo hecho, la quebrada contaminada, da lugar a dos mecanismos según **quién** pide y **qué** pide. El dato decisivo no es la quebrada; es el niño hospitalizado.

## Tercer usuario: el veedor y la ordenanza del coliseo

**Hechos.** Antes del mediodía llega un veedor. Una ordenanza dispone construir un coliseo con recursos del presupuesto departamental y la gobernación no lo ha hecho. Ya pidió por escrito el cumplimiento, pasaron más de diez días sin respuesta y quiere presentar una acción de cumplimiento.

**Norma.**
- La acción de cumplimiento sirve para exigir el cumplimiento de leyes y actos administrativos (Constitución, art. 87; Ley 393 de 1997, art. 1).
- Exige **renuencia**: pedir el cumplimiento y esperar diez días (Ley 393, art. 8). El veedor ya la cumplió.
- Pero el parágrafo del art. 9 dice que la acción **no procede** para exigir el cumplimiento de normas que establezcan **gastos**.

**Decisión.** Se le explica que, aunque constituyó en renuencia a la gobernación, la acción de cumplimiento no es el medio para obligar a ejecutar esa inversión. Si considera que hay una omisión que afecta derechos colectivos o una irregularidad en la gestión, se le indica que puede acudir a los mecanismos que correspondan, incluida una queja ante la autoridad competente (Constitución, art. 92).

## Lo que el sustanciador deja registrado

Las tres orientaciones son atención al usuario (función 15), pero dejan huella: cada una se registra en el sistema de información con su fecha y el sentido de la orientación (función 13), y la acción popular queda en el control de audiencias del despacho para cuando el juez convoque el pacto de cumplimiento (función 11).

## Las tres preguntas que ordenan cualquier caso

1. **¿El derecho es individual o colectivo?** Individual fundamental: tutela. Colectivo: acción popular. Colectivo con un perjuicio irremediable a un derecho propio: tutela del titular.
2. **¿Se pide cumplir una norma o un acto?** Acción de cumplimiento, con renuencia, siempre que no quepa la tutela ni se trate de gastos.
3. **¿Se pide una indemnización para muchos?** Acción de grupo, con al menos veinte afectados (Ley 472, art. 46).

> Para recordarlo: **el mismo hecho puede tener varios caminos; decide quién pide, qué derecho y qué quiere obtener.**
'''),
E('S25', 'f3', 'La estadística mensual de la procuraduría judicial, de la hoja desordenada al informe', ['M25'], 8, '''
El primer día hábil de cada mes, el procurador judicial pide la estadística de la actividad del despacho (función 8). Si la hoja de control está bien construida, el informe sale en diez minutos. Si no, sale mal o no sale. Esta lectura sigue a una sustanciadora de la Procuraduría Judicial II para Asuntos Administrativos de Ibagué que recibe una hoja heredada y la convierte en una base útil.

## Los hechos

La hoja tiene 1.300 filas de audiencias de conciliación. Al revisarla, la sustanciadora encuentra cuatro problemas:

- La columna **Resultado** tiene 19 variantes escritas a mano («acuerdo», «AC. TOTAL», «sin acuerdo», «fallida»…).
- Algunas **fechas** están como texto («15 marzo»).
- Hay **filas copiadas** dos veces al pegar, pero también radicados que se repiten legítimamente porque tuvieron audiencia de continuación.
- La hoja tiene **nombres, cédulas y teléfonos** de los convocantes, y el procurador quiere enviar el resumen a otra dependencia.

## Paso 1: proteger antes de tocar

**Norma de práctica.** Antes de un cambio masivo se hace un respaldo en el repositorio institucional.

**Decisión.** Archivo → Guardar una copia → carpeta institucional → «Audiencias_2027-06-01_original». Nada en la USB ni en el correo personal.

## Paso 2: convertir el rango en tabla

**Herramienta.** Insertar → Tabla → «La tabla tiene encabezados». Nombre de la tabla: Audiencias.

**Por qué.** La tabla crece sola con los registros nuevos y la tabla dinámica la seguirá sin cambiar rangos. Además, al ordenar, mueve siempre las filas completas.

## Paso 3: limpiar la calidad del dato

**Resultado.** Con un filtro sobre la columna, la sustanciadora reemplaza las 19 variantes por los cuatro valores que definió el procurador: Acuerdo total, Acuerdo parcial, No acuerdo y Fallida. Luego impide que el problema vuelva: Datos → Validación de datos → Permitir: Lista → Origen con los cuatro valores.

**Fechas.** Corrige las que están como texto y aplica a la columna una validación de tipo Fecha entre el 1 de enero y el 31 de diciembre de 2027.

**Espacios sobrantes.** Si en la columna de entidades hay «Alcaldía de Ibagué » con un espacio al final, una columna auxiliar con `=ESPACIOS(D2)` lo corrige antes de agrupar.

## Paso 4: duplicados, con cuidado

**Primero ver.** Inicio → Formato condicional → Reglas para resaltar celdas → Valores duplicados, sobre el radicado. Aparecen 140 radicados resaltados.

**Luego decidir.** Muchos son continuaciones legítimas. Lo que identifica una audiencia no es el radicado solo, sino el radicado **con** la fecha y el tipo de audiencia.

**Después quitar.** Datos → Quitar duplicados → marcar Radicado, Fecha de audiencia y Tipo. Excel informa que eliminó 23 filas: las copias. Las continuaciones se conservan.

## Paso 5: la tabla dinámica

**Herramienta.** Insertar → Tabla dinámica → origen: la tabla Audiencias.

- **Filas:** Fecha de audiencia, agrupada por meses (clic derecho → Agrupar → Meses).
- **Columnas:** Resultado.
- **Valores:** Radicado, configurado como **Cuenta** y no como Suma (los radicados son números y Excel los suma por defecto).

Para un dato puntual, como las audiencias de marzo con acuerdo total, sirve también `=CONTAR.SI.CONJUNTO(Audiencias[Resultado];"Acuerdo total";Audiencias[Mes];"Marzo")`.

Cada mes, después de registrar las audiencias nuevas, basta clic derecho → **Actualizar**.

## Paso 6: compartir sin exponer datos personales

**Hechos.** El procurador quiere enviar el resumen a otra dependencia.

**Norma.** La Ley Estatutaria 1581 de 2012 exige que los datos personales se usen para la finalidad informada y que su circulación se restrinja a las personas autorizadas (art. 4). Si el pedido viene de un ciudadano, la Ley 1712 de 2014 califica esos datos como información clasificada (art. 18) y ordena entregar la parte no protegida (art. 21).

**Decisión.** Se envía la tabla dinámica, que solo tiene cifras por mes y resultado. La hoja con nombres, cédulas y teléfonos se queda en el repositorio del despacho.

## Lo que queda

Una base con llave clara (radicado más fecha), valores cerrados, fechas reales, sin copias, con respaldo y con un informe que se actualiza en un clic. La estadística deja de depender de la memoria de quien la hace.

> Para recordarlo: **respaldar, convertir en tabla, cerrar los valores, ver antes de quitar duplicados, contar con Cuenta y compartir solo cifras.**
'''),
]
