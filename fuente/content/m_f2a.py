# -*- coding: utf-8 -*-
"""Fase 2 · Núcleo del cargo (parte A): M05 gestión documental I, M06 gestión documental II, M07 atención al usuario y petición."""
from _h import MOD, MQ, L, C, T

# ---------------------------------------------------------------- M05
M05 = MOD('M05', '5', 'Gestión documental I: organizar el archivo', 'Ciclo vital, TRD, series, expedientes, clasificación, ordenación, foliación y FUID', '#FFE9A8', 'oficial', [3, 5],
 'Conocimiento esencial común: gestión documental · Funciones 3 y 5', 4,
 [L('M05l1', 'Las piezas del archivo', '''
| Concepto | Qué es | Ejemplo en la PGN |
|---|---|---|
| **Fondo** | Todos los documentos de una entidad | Procuraduría General de la Nación |
| **Sección / subsección** | Dependencia productora | Procuraduría Regional de Instrucción de Santander |
| **Serie** | Documentos de una misma función o asunto | Procesos disciplinarios |
| **Subserie** | División de una serie | Procesos disciplinarios ordinarios |
| **Expediente** | Todos los documentos de **un mismo trámite** (Acuerdo 001 de 2024, art. 4.3.1.7) | El proceso contra el inspector X |
| **Tipo documental** | Cada documento | Queja, auto de apertura, oficio de citación |
| **Folio** | Cada hoja | — |

**Instrumentos que debe conocer:**
- **Cuadro de Clasificación Documental (CCD):** la lista jerárquica de series y subseries de cada dependencia. Es la base de la clasificación.
- **Tabla de Retención Documental (TRD):** dice, para cada serie y subserie, **cuánto tiempo** permanece en el archivo de gestión y en el central, y su **disposición final** (conservación total, selección, eliminación, digitalización). Es **obligatoria** (Ley 594, art. 24).
- **Tabla de Valoración Documental (TVD):** se aplica a fondos acumulados (documentos antiguos sin TRD).
- **Inventario documental (FUID):** el formato único de inventario que describe las unidades (Acuerdo 001 de 2024, art. 4.3.1.6).

> Los tiempos de retención se aplican a series y subseries, no a cada tipo documental.
''', rec='Fondo > sección > serie > subserie > expediente > tipo documental > folio. TRD: tiempos y disposición final; es obligatoria.', trampa='La TRD no se aplica documento por documento, sino por series y subseries.', fuentes=['L594', 'A001']),
  L('M05l2', 'El ciclo vital y los principios', '''
**Ciclo vital** (Ley 594, art. 23):

| Fase | Qué guarda | Quién lo maneja |
|---|---|---|
| **Archivo de gestión** | Documentos en trámite o de consulta frecuente | La oficina que los produce (el auxiliar) |
| **Archivo central** | Documentos transferidos, de consulta menos frecuente pero aún vigentes | El área de archivo de la entidad |
| **Archivo histórico** | Documentos de **conservación permanente** | Archivo histórico (AGN o institucional) |

El paso de gestión a central es la **transferencia primaria**; de central a histórico, la **secundaria**.

**Principios** (Ley 594, art. 11; Acuerdo 001 de 2024, arts. 4.3.1.2 y 4.3.1.3):
- **Procedencia:** los documentos de una dependencia no se mezclan con los de otra.
- **Orden original:** se respeta el orden en que se produjeron dentro del trámite (por regla, cronológico: el más antiguo primero).

**Organizar** = **clasificar** (según el CCD) + **ordenar** (por series y subseries, y dentro del expediente, en orden cronológico) + **describir** (inventario, metadatos).
''', rec='Gestión → central (transferencia primaria) → histórico (secundaria). Procedencia: no mezclar dependencias. Orden original: como se produjo.', trampa='Ordenar alfabéticamente los documentos de un expediente rompe el orden original.', fuentes=['L594', 'A001']),
  L('M05l3', 'Foliar y armar la carpeta', '''
La foliación es obligatoria (Acuerdo 001 de 2024, art. 4.3.1.8, num. 4). Las reglas prácticas que repiten los instructivos de foliación de las entidades, siguiendo al AGN:

1. Se folia **después de ordenar** el expediente, empezando por el **documento más antiguo** (folio 1).
2. Número **consecutivo**, sin omitir ni repetir, y sin agregar letras como 1A o 1-bis.
3. En la **esquina superior derecha** de la **cara recta** del folio, en el mismo sentido del texto.
4. Con **lápiz de mina negra y blanda** (HB o B). No se usa lápiz rojo.
5. Un error se anula con una **línea oblicua** y se escribe el número correcto, sin tachones.
6. Si el expediente tiene más de una carpeta (cada una con **unos 200 folios**), la segunda **continúa** la numeración de la primera.

**Hoja de control:** en expedientes complejos se diligencia una hoja que registra cada documento; **no se folia** y se firma al cierre (art. 4.3.1.8, num. 5).

**Lo que no se hace:** quitar documentos ya foliados, reemplazar originales por copias, usar ganchos metálicos que dañen el papel si el procedimiento indica ganchos plásticos.
''', rec='Foliar: ordenado, del más antiguo, consecutivo, esquina superior derecha, lápiz negro. Error: línea oblicua. Carpeta de unos 200 folios; la siguiente continúa la numeración.', trampa='No se reinicia la foliación en la segunda carpeta del mismo expediente.', fuentes=['A001'], v=True, tipo='mixto'),
 ],
 T('Organizar el archivo', T('!Instrumentos', 'CCD: series y subseries', 'TRD: tiempos y disposición final (obligatoria)', 'TVD: fondos acumulados', 'FUID: inventario'),
   T('!Ciclo vital', 'Gestión (oficina)', 'Central', 'Histórico'),
   T('!Principios', 'Procedencia', 'Orden original'),
   T('Organización', 'Clasificar', 'Ordenar', 'Describir'),
   T('Foliación', 'Del más antiguo', 'Consecutiva', 'Esquina superior derecha, lápiz negro', 'Error: línea oblicua')),
 [
 MQ('M05q01', 'En la Procuraduría Regional de Instrucción de Atlántico, el auxiliar encuentra que en la carpeta del proceso disciplinario contra un inspector alguien guardó también los oficios de pedido de papelería de la oficina, «para no abrir otra carpeta».', 'Para cumplir el principio de organización, el auxiliar debe',
   ('separar los oficios de papelería y archivarlos en la serie que les corresponde según el cuadro de clasificación', 'Correcto. El expediente reúne los documentos de un mismo trámite (Acuerdo 001, art. 4.3.1.7) y se clasifica según el CCD.'),
   [('dejarlos en la carpeta, porque todos los documentos son de la misma dependencia', 'Misma dependencia no significa mismo expediente ni misma serie.'),
    ('destruir los oficios de papelería, porque no tienen relación con el proceso', 'Eliminar sin TRD ni procedimiento está prohibido.'),
    ('foliarlos al final del expediente, para que no se pierdan', 'Mezcla trámites distintos en un expediente.')],
   'Acuerdo 001 de 2024, arts. 4.3.1.4 y 4.3.1.7', lib='A001', d=1, b=3, f='mejor', r='Un expediente = un trámite. Lo demás va a su serie.'),
 MQ('M05q02', 'Al organizar el archivo de gestión de la División Gestión Humana, una compañera propone ordenar los documentos de cada historia laboral por orden alfabético del título del documento, «para encontrarlos más rápido».', 'Usted le explica que esa propuesta',
   ('rompe el principio de orden original, porque los documentos deben conservar el orden en que se produjeron', 'Correcto. Acuerdo 001 de 2024, art. 4.3.1.3; Ley 594, art. 11.'),
   [('es adecuada, porque la ordenación queda a criterio de cada dependencia', 'La ordenación sigue los principios archivísticos.'),
    ('es adecuada solo si se hace también con la foliación ya puesta', 'Reordenar lo foliado agrava el problema.'),
    ('rompe el principio de procedencia, porque los documentos son de otra dependencia', 'Confunde los principios: aquí el problema es el orden.')],
   'Ley 594 de 2000, art. 11; Acuerdo 001 de 2024, art. 4.3.1.3', lib='A001', d=2, b=4, f='mejor', r='Orden original: como se produjeron (cronológico).'),
 MQ('M05q03', 'Una compañera de la Secretaría General quiere saber cuántos años debe guardar en el archivo de gestión las actas del comité de la dependencia antes de enviarlas al archivo central.', 'El instrumento que debe consultar es',
   ('la tabla de retención documental de la dependencia', 'Correcto. La TRD fija, por serie y subserie, los tiempos en cada archivo y la disposición final (Ley 594, art. 24).'),
   [('el cuadro de clasificación documental, porque ahí están todas las series', 'El CCD clasifica, pero no fija tiempos.'),
    ('el inventario documental FUID de la dependencia', 'El FUID describe lo que hay, no cuánto tiempo se guarda.'),
    ('el manual de funciones del cargo', 'No trata tiempos de retención.')],
   'Ley 594 de 2000, art. 24', lib='L594', d=1, b=2, f='quien', r='¿Cuánto tiempo? → TRD.'),
 MQ('M05q04', 'Al foliar un expediente, el auxiliar de la Procuraduría Provincial de Cali escribió el número 45 en dos folios seguidos. Se da cuenta al llegar al folio 60.', 'Lo correcto es',
   ('anular los números errados con una línea oblicua y volver a foliar correctamente desde el error', 'Correcto. Práctica de foliación: el error se anula con línea oblicua, sin tachones, y la numeración queda consecutiva.'),
   [('dejar el error y escribir 45A en el segundo folio repetido', 'No se usan números con letras.'),
    ('borrar con corrector todos los números y foliar con esfero rojo para que se note la corrección', 'El corrector y el color rojo están desaconsejados.'),
    ('arrancar el folio repetido y pegarlo al final del expediente', 'Altera el orden original y la integridad.')],
   'Acuerdo 001 de 2024, art. 4.3.1.8; instructivos de foliación', lib='A001', d=2, b=3, f='quesigue', r='Error de foliación: línea oblicua y refoliar desde el error.'),
 MQ('M05q05', 'Un expediente disciplinario de la Procuraduría Regional del Cauca llegó a 380 folios. El auxiliar abre una segunda carpeta para el mismo expediente.', 'La foliación de la segunda carpeta debe',
   ('continuar la numeración de la primera, a partir del folio siguiente', 'Correcto. Es un mismo expediente: la foliación es continua.'),
   [('iniciar de nuevo en el folio 1, porque es una unidad de conservación diferente', 'Rompe la integridad del expediente.'),
    ('iniciar en el folio 1 y anteponer el número de la carpeta, por ejemplo 2-1', 'Numeración inventada.'),
    ('dejarse sin foliar hasta que el expediente se cierre', 'La foliación acompaña la organización.')],
   'Acuerdo 001 de 2024, art. 4.3.1.8', lib='A001', d=2, b=3, f='quesigue', r='Segunda carpeta: sigue la numeración.'),
 MQ('M05q06', 'Por falta de espacio, el jefe de la Procuraduría Regional de Sucre propone eliminar las cajas de expedientes de 2015 que están en la oficina, «porque ya nadie los consulta».', 'El auxiliar debe advertir que',
   ('ningún documento puede eliminarse sin aplicar la tabla de retención y el procedimiento de eliminación aprobado', 'Correcto. La disposición final la define la TRD (Ley 594, art. 24; Acuerdo 001 de 2024, art. 4.5).'),
   [('se pueden eliminar si se escanean antes, porque la copia digital reemplaza siempre al original', 'Los originales con valor histórico no se destruyen aunque se reproduzcan (Ley 594, art. 19).'),
    ('se pueden eliminar si el jefe firma un acta, porque es la autoridad de la oficina', 'Atajo sin TRD.'),
    ('deben guardarse en la casa de algún servidor mientras se consigue espacio', 'Sacarlos de la entidad viola la custodia.')],
   'Ley 594 de 2000, arts. 19 y 24; Acuerdo 001 de 2024, art. 4.5', lib='L594', d=2, b=4, f='quepasa', r='Eliminar = solo según TRD y procedimiento.'),
 MQ('M05q07', 'Llega el momento de hacer la transferencia de los expedientes cerrados de la División Financiera al archivo central. La auxiliar pregunta qué documentos deben acompañar las cajas.', 'Según el Acuerdo 001 de 2024, la transferencia primaria se hace',
   ('según el plan anual y la TRD, con hoja de control o índice y acta de entrega', 'Correcto. Acuerdo 001 de 2024, art. 4.4.3.'),
   [('en cualquier momento, cuando la oficina se quede sin espacio, sin ningún soporte', 'Sin plan ni TRD.'),
    ('solo con el oficio remisorio del jefe, sin inventario', 'Falta la hoja de control o índice y el acta.'),
    ('al archivo histórico directamente, para ahorrar un paso', 'La primaria va al archivo central.')],
   'Acuerdo 001 de 2024, art. 4.4.3', lib='A001', d=2, b=2, f='quesigue', r='Transferencia primaria: plan + TRD + hoja de control o índice + acta.'),
 MQ('M05q08', 'Un auxiliar nuevo de la Oficina de Prensa pregunta para qué sirve el formato único de inventario documental que le pidieron diligenciar.', 'Usted le explica que el FUID sirve para',
   ('describir y controlar las unidades documentales que tiene la oficina', 'Correcto. Es un instrumento de descripción (Acuerdo 001 de 2024, art. 4.3.1.6) y de control (Ley 594, art. 26).'),
   [('fijar los tiempos de retención de cada serie documental', 'Eso lo hace la TRD.'),
    ('clasificar los documentos por series y subseries', 'Eso lo hace el CCD.'),
    ('autorizar la eliminación de documentos sin valor', 'No es su función.')],
   'Acuerdo 001 de 2024, art. 4.3.1.6; Ley 594 de 2000, art. 26', lib='A001', d=1, b=2, f='quien', r='FUID: describe y controla lo que hay.'),
 MQ('M05q09', 'Un expediente de la Delegada de Instrucción tiene 15 documentos de distintas fechas. Al foliarlo, el auxiliar duda por cuál empezar.', 'El folio número 1 debe corresponder a',
   ('el documento más antiguo del expediente', 'Correcto. Se folia después de ordenar, en orden cronológico desde el documento más antiguo.'),
   [('el documento más reciente, porque es el que más se consulta', 'Invierte el orden original.'),
    ('el auto de apertura, aunque haya documentos anteriores', 'La queja u otros documentos previos van antes.'),
    ('el documento de mayor importancia, a criterio del abogado', 'Criterio subjetivo.')],
   'Acuerdo 001 de 2024, arts. 4.3.1.3 y 4.3.1.8', lib='A001', d=1, b=1, f='quesigue', r='Folio 1 = documento más antiguo.'),
 MQ('M05q10', 'Una compañera de la División Administrativa quiere guardar en la misma carpeta, por comodidad, los documentos de la División Financiera que le prestaron para un informe.', 'Lo correcto es',
   ('devolver los documentos a la dependencia que los produjo, sin mezclarlos con los propios', 'Correcto. Principio de procedencia (Ley 594, art. 11).'),
   [('guardarlos en la carpeta, porque ahora los está usando la División Administrativa', 'El uso no cambia la procedencia.'),
    ('fotocopiarlos y destruir los originales para devolver solo las copias', 'Destruye originales.'),
    ('foliarlos con la serie de la División Administrativa', 'Mezcla fondos documentales de dependencias distintas.')],
   'Ley 594 de 2000, art. 11; Acuerdo 001 de 2024, art. 4.3.1.2', lib='L594', d=1, b=3, f='mejor', r='Procedencia: cada documento con su dependencia productora.'),
 MQ('M05q11', 'En la Procuraduría Provincial de Juzgamiento de Cúcuta se va a cerrar un expediente complejo, con muchos tipos documentales. El jefe pregunta si la hoja de control también se folia.', 'La respuesta correcta es que la hoja de control',
   ('no se folia y se firma al cierre del expediente', 'Correcto. Acuerdo 001 de 2024, art. 4.3.1.8, num. 5.'),
   [('se folia con el número 1, porque es el primer documento de la carpeta', 'No se folia.'),
    ('se folia con el último número, porque se diligencia al final', 'No se folia.'),
    ('solo es obligatoria en los expedientes electrónicos', 'Aplica a unidades complejas.')],
   'Acuerdo 001 de 2024, art. 4.3.1.8, num. 5', lib='A001', d=2, b=1, f='quesigue', r='Hoja de control: no se folia; se firma al cierre.'),
 MQ('M05q12', 'La Oficina de Prensa tiene unas cajas antiguas, de antes de que existieran las tablas de retención, sin ningún orden. Le piden al auxiliar que averigüe con qué instrumento se valoran esos documentos.', 'El instrumento aplicable es',
   ('la tabla de valoración documental, porque se trata de un fondo acumulado', 'Correcto. La TVD valora documentos en etapas semiactiva o inactiva acumulados sin TRD (Acuerdo 001 de 2024, art. 5.1.1.1).'),
   [('la tabla de retención documental vigente de la oficina', 'La TRD se aplica a lo que se produce con ella.'),
    ('el plan anual de adquisiciones', 'No es un instrumento archivístico.'),
    ('el FUID, que define qué se conserva y qué se elimina', 'El FUID describe; no valora.')],
   'Acuerdo 001 de 2024, art. 5.1.1.1', lib='A001', d=3, b=2, f='quien', r='Fondo acumulado (sin TRD) → TVD.'),
 ],
 [C('¿Qué instrumento dice cuánto tiempo se guarda una serie?', 'La TRD (Ley 594, art. 24), por series y subseries.'),
  C('¿Qué es un expediente?', 'Todos los documentos de un mismo trámite (Acuerdo 001 de 2024, art. 4.3.1.7).'),
  C('Ciclo vital del documento.', 'Gestión → central → histórico (Ley 594, art. 23).'),
  C('Principio de procedencia.', 'No mezclar documentos de dependencias distintas.'),
  C('Principio de orden original.', 'Respetar el orden en que se produjeron (cronológico).'),
  C('Folio 1.', 'El documento más antiguo, una vez ordenado el expediente.'),
  C('¿Dónde va el número de folio?', 'Esquina superior derecha de la cara recta, con lápiz de mina negra.'),
  C('Error de foliación.', 'Línea oblicua sobre el número errado y refoliar; sin tachones ni letras.'),
  C('¿La hoja de control se folia?', 'No; se firma al cierre (art. 4.3.1.8, num. 5).'),
  C('Documentos viejos sin TRD.', 'Fondo acumulado: se valora con la TVD.'),
 ])

# ---------------------------------------------------------------- M06
M06 = MOD('M06', '6', 'Gestión documental II: radicar, distribuir y custodiar', 'Ventanilla única, radicación, comunicaciones oficiales, préstamo, entrega del puesto y expediente electrónico', '#FFD9C2', 'oficial', [4, 5, 9],
 'Conocimiento esencial común: gestión documental · Funciones 4 y 5', 4,
 [L('M06l1', 'Radicar bien: las reglas del Acuerdo 001 de 2024', '''
El **Acuerdo 001 de 2024** del Archivo General de la Nación (Acuerdo Único de la Función Archivística) **derogó el Acuerdo 060 de 2001** e incorporó sus reglas sobre comunicaciones oficiales.

| Regla | Qué dice | Artículo |
|---|---|---|
| **Ventanilla única** | Centraliza la recepción, la radicación y la distribución | 4.2.2 |
| **Consecutivo** | Número único y consecutivo, que **se reinicia el 1 de enero** | 4.2.3 |
| **Prohibido** | **Reservar, repetir, enmendar, corregir o tachar** números | 4.2.3 |
| **Constancia** | Fecha y hora de recibo o de envío | 4.2.3 |
| **Peticiones verbales o electrónicas** | También reciben número de radicado | 4.2.3, par. 3 |
| **Número anulado** | Se anula con **acta** justificada y firmada por el jefe de la unidad | 4.2.3, par. 4 |
| **Correos institucionales** | Lo que llega al correo de un servidor se remite a la ventanilla para radicarlo | 4.2.6 |
| **Petición anónima** | Sin firma ni nombre se considera anónima, pero **se radica y se atiende** según la Ley 1755 | 4.2.6, par. 2 |
| **Salida** | Lo enviado lleva radicado consecutivo de salida | 4.2.7 |

**Comunicación oficial vs. correspondencia:** la oficial se produce o recibe en ejercicio de las funciones y genera trámite; la **correspondencia personal** que llega a nombre de un servidor sin relación con sus funciones no genera trámite institucional.

**Paso a paso en la ventanilla:** recibir → revisar anexos (sin rechazar por anexos incompletos) → radicar → registrar en el sistema → **distribuir** a la dependencia competente → controlar el término de respuesta.
''', rec='Radicado: consecutivo, se reinicia el 1 de enero; no se reserva, repite, enmienda ni tacha. Anular = acta firmada por el jefe.', trampa='Guardar «números de reserva» para comunicaciones urgentes está prohibido.', fuentes=['A001']),
  L('M06l2', 'Custodia, préstamo y entrega del puesto', '''
**Custodia:** el servidor debe custodiar y cuidar la documentación e impedir su sustracción, destrucción, ocultamiento o uso indebido (Ley 1952, art. 38, num. 6). Los documentos públicos son **propiedad del Estado** (Acuerdo 001 de 2024, art. 1.3.3, par.).

**Préstamo y consulta:**
- Se registra quién se lleva el expediente, la fecha y la devolución (planilla o sistema de préstamo).
- Se presta a quien tiene derecho a consultarlo (servidor que lo necesita para su función o sujeto procesal); los expedientes **reservados** no se prestan a terceros.
- Al devolverlo, se verifica que esté **completo** y con la misma foliación.

**Entrega del puesto** (Ley 594, art. 15; Acuerdo 001 de 2024, arts. 1.3.2 y 1.3.3):
- Al **retirarse, trasladarse o vincularse**, el servidor **entrega o recibe** los documentos con **inventario**.
- La omisión genera responsabilidad disciplinaria, fiscal, penal o administrativa.
- La entrega no lo exonera de responder por irregularidades anteriores.

**Expediente electrónico e híbrido:** el electrónico se conforma con documentos electrónicos y su índice; el **híbrido** tiene una parte en papel y otra electrónica, y ambas forman **un solo expediente** (Acuerdo 001 de 2024, secciones 2 y 3 del capítulo de organización).
''', rec='Custodia: art. 38-6. Retiro o traslado: entrega con inventario (Ley 594, art. 15). Préstamo: se registra y se verifica al devolver.', trampa='«Lo dejé todo en el escritorio» no es entrega del puesto.', fuentes=['L594', 'A001', 'L1952']),
 ],
 T('Comunicaciones y custodia', T('!Ventanilla única', 'Recibir', 'Radicar (consecutivo, fecha y hora)', 'Distribuir', 'Controlar término'),
   T('!Prohibido', 'Reservar números', 'Repetir', 'Enmendar o tachar'),
   T('Casos especiales', 'Verbal o correo: se radica', 'Anónima: se radica y se atiende', 'Número anulado: acta'),
   T('!Custodia', 'Préstamo registrado', 'Entrega del puesto con inventario', 'Documentos: propiedad del Estado')),
 [
 MQ('M06q01', 'El coordinador de la ventanilla de la Procuraduría Regional de Santander pide al auxiliar que deje sin usar los radicados 100 a 110 «para las comunicaciones urgentes del procurador regional».', 'Frente a esta instrucción, el auxiliar debe',
   ('advertir que no se pueden reservar números de radicado, porque la numeración es consecutiva', 'Correcto. Acuerdo 001 de 2024, art. 4.2.3.'),
   [('reservar los números, porque el procurador regional tiene prelación sobre las demás comunicaciones', 'Atajo prohibido: la prelación no autoriza reservar números.'),
    ('reservarlos y anotar a lápiz para quién quedó cada número', 'Sigue siendo reserva de números.'),
    ('reservarlos solo durante el mes en curso', 'La prohibición no depende del tiempo.')],
   'Acuerdo 001 de 2024, art. 4.2.3', lib='A001', d=1, b=3, f='mejor', r='No se reservan números de radicado.'),
 MQ('M06q02', 'Al radicar una comunicación en la División Financiera, el auxiliar se equivocó y le asignó un número a un sobre vacío. El sistema no permite borrar el número.', 'Lo correcto es',
   ('anular el número con un acta que explique la razón, firmada por el jefe de la unidad de correspondencia', 'Correcto. Acuerdo 001 de 2024, art. 4.2.3, par. 4.'),
   [('asignar ese mismo número a la siguiente comunicación que llegue', 'No se repiten números.'),
    ('tachar el número en el libro de radicación y seguir', 'No se tachan números.'),
    ('no hacer nada, porque un número sin documento no afecta a nadie', 'Rompe la trazabilidad.')],
   'Acuerdo 001 de 2024, art. 4.2.3, par. 4', lib='A001', d=2, b=3, f='quesigue', r='Número errado: acta de anulación firmada por el jefe.'),
 MQ('M06q03', 'Un abogado envía una petición directamente al correo institucional del auxiliar de la Procuraduría Provincial de Ibagué, en lugar del correo de la ventanilla.', 'El auxiliar debe',
   ('remitirla a la ventanilla única para que sea radicada y tramitada', 'Correcto. Acuerdo 001 de 2024, art. 4.2.6.'),
   [('responder él mismo desde su correo personal de la entidad, sin radicarla', 'Atajo: sin radicado no hay trazabilidad ni control del término.'),
    ('decirle al abogado que la envíe de nuevo al correo correcto y no hacer nada más', 'Traslada la carga al peticionario y pone en riesgo el término.'),
    ('borrarla, porque llegó a un canal no oficial', 'Destruye una petición.')],
   'Acuerdo 001 de 2024, art. 4.2.6', lib='A001', d=1, b=3, f='quesigue', r='Petición al correo personal institucional → ventanilla para radicar.'),
 MQ('M06q04', 'Llega a la ventanilla de la Procuraduría Regional de Córdoba un escrito sin firma ni nombre que denuncia irregularidades en un hospital. El compañero de turno quiere echarlo a la basura.', 'Lo correcto es',
   ('radicarlo y darle trámite, porque una petición anónima también se radica y se atiende', 'Correcto. Acuerdo 001 de 2024, art. 4.2.6, par. 2.'),
   [('desecharlo, porque sin nombre no hay a quién responder', 'Está prohibido no radicar.'),
    ('guardarlo sin radicar por si alguien pregunta después', 'Sin radicado no hay control.'),
    ('radicarlo solo si alguien de la oficina reconoce la letra', 'Requisito inventado.')],
   'Acuerdo 001 de 2024, art. 4.2.6, par. 2; Ley 1755 de 2015', lib='A001', d=1, b=3, f='quesigue', r='Anónimo: se radica y se atiende.'),
 MQ('M06q05', 'El 2 de enero, el auxiliar de la ventanilla de la Secretaría General nota que el último radicado del año anterior fue el 18.430 y pregunta con qué número debe empezar.', 'La numeración de radicación',
   ('se reinicia el 1 de enero de cada año', 'Correcto. Acuerdo 001 de 2024, art. 4.2.3.'),
   [('continúa desde 18.431, porque es consecutiva sin interrupción', 'La consecución se reinicia cada año.'),
    ('se reinicia cuando el jefe lo decida mediante circular', 'Lo fija la norma.'),
    ('empieza en el número que tenga el último radicado de salida', 'Mezcla entrada y salida.')],
   'Acuerdo 001 de 2024, art. 4.2.3', lib='A001', d=1, b=1, f='cuando', r='Radicación: se reinicia el 1 de enero.'),
 MQ('M06q06', 'Un auxiliar de la División Gestión Humana fue trasladado a otra dependencia. Antes de irse, deja las carpetas organizadas en su escritorio y le avisa por chat a su jefe.', 'Para cumplir sus obligaciones, el auxiliar debió',
   ('entregar los documentos a su cargo mediante inventario', 'Correcto. Ley 594, art. 15; Acuerdo 001 de 2024, art. 1.3.2.'),
   [('nada más, porque avisar al jefe es suficiente', 'No hay entrega formal con inventario.'),
    ('llevarse las carpetas que él mismo elaboró, porque son producto de su trabajo', 'Los documentos públicos son del Estado.'),
    ('esperar a que llegue su reemplazo para hablarle de las carpetas', 'No suple el inventario.')],
   'Ley 594 de 2000, art. 15; Acuerdo 001 de 2024, arts. 1.3.2 y 1.3.3', lib='L594', d=1, b=3, f='quesigue', r='Traslado o retiro: entrega con inventario.'),
 MQ('M06q07', 'Un abogado sustanciador de la Delegada de Instrucción pide prestado un expediente para estudiarlo. Dos días después lo devuelve.', 'Al recibir el expediente devuelto, el auxiliar debe',
   ('verificar que esté completo y con la misma foliación, y registrar la devolución', 'Correcto. Control de préstamo y deber de custodia (Ley 1952, art. 38, num. 6).'),
   [('guardarlo de inmediato sin revisarlo, porque el abogado es de confianza', 'Sin control.'),
    ('volver a foliarlo, porque pudo haberse desordenado', 'Refoliar sin causa altera el control.'),
    ('pedirle al abogado una carta que diga que no sacó nada', 'Traslada el control al usuario.')],
   'Ley 1952 de 2019, art. 38, num. 6', lib='L1952', d=1, b=3, f='quesigue', r='Devolución: verificar integridad y foliación, registrar.'),
 MQ('M06q08', 'Llega a la ventanilla de la Oficina de Prensa una petición con la mención «anexo: copia de cédula», pero el sobre no trae la copia. El peticionario ya se fue.', 'El auxiliar debe',
   ('radicar la petición dejando constancia de que el anexo anunciado no llegó', 'Correcto. No se niega la radicación por anexos faltantes; se deja constancia (Decreto 1166, art. 2.2.3.12.3; CPACA, art. 9).'),
   [('devolver el sobre sin radicarlo hasta que el peticionario traiga el anexo', 'Negarse a radicar está prohibido.'),
    ('radicarlo y anotar que el anexo sí llegó, para no generar inconvenientes', 'Falsea la constancia.'),
    ('guardarlo en un cajón hasta que el ciudadano regrese', 'Retiene sin radicar.')],
   'Ley 1437 de 2011, art. 9; Decreto 1166 de 2016, art. 2.2.3.12.3', lib='L1437', d=2, b=3, f='quesigue', r='Anexo faltante: se radica con constancia.'),
 MQ('M06q09', 'Una comunicación radicada en la ventanilla de la Secretaría General está dirigida a la División Financiera, pero por error se entregó a la División Administrativa. El auxiliar de la Administrativa la recibe.', 'Lo correcto es',
   ('reenviarla de inmediato a la División Financiera y dejar el registro del traslado interno', 'Correcto. La distribución debe llegar al competente, con trazabilidad.'),
   [('responderla desde la División Administrativa para no perder tiempo', 'Responde quien no es competente.'),
    ('archivarla en la serie de la Administrativa, porque ya llegó allí', 'Rompe la procedencia y el trámite.'),
    ('devolverla al remitente para que la envíe otra vez', 'Traslada el error al ciudadano.')],
   'Acuerdo 001 de 2024, arts. 4.2.2 y 4.2.5', lib='A001', d=1, b=3, f='quesigue', r='Mal distribuida: reenviar al competente con registro.'),
 MQ('M06q10', 'La Procuraduría Provincial de Tunja maneja algunos procesos con parte de los documentos en papel y parte en el sistema electrónico. Un compañero propone archivarlos como dos expedientes distintos.', 'Usted le explica que',
   ('se trata de un expediente híbrido, que es uno solo aunque tenga partes en papel y electrónicas', 'Correcto. Acuerdo 001 de 2024: el expediente híbrido conforma una unidad.'),
   [('deben ser dos expedientes, porque los soportes son diferentes', 'Fragmenta el trámite.'),
    ('debe imprimirse lo electrónico y destruir los archivos digitales', 'Elimina documentos.'),
    ('debe escanearse lo físico y destruir el papel de inmediato', 'Sin TRD ni procedimiento.')],
   'Acuerdo 001 de 2024, art. 4.3.3.1', lib='A001', d=2, b=3, f='comprension', r='Expediente híbrido: una sola unidad.'),
 MQ('M06q11', 'En la Procuraduría Regional de Arauca, el auxiliar recibe una carta personal dirigida a un procurador judicial, enviada por su familia, sin relación con sus funciones.', 'Esa carta se considera',
   ('correspondencia personal, que no genera trámite institucional', 'Correcto. Las comunicaciones oficiales son las que se producen o reciben en ejercicio de las funciones.'),
   [('comunicación oficial, porque llegó a la sede de la entidad', 'El lugar no la vuelve oficial.'),
    ('petición, porque toda comunicación escrita es un derecho de petición', 'No contiene una solicitud a la entidad.'),
    ('documento reservado, que debe abrirse para revisar su contenido', 'No se abre correspondencia personal.')],
   'Acuerdo 001 de 2024 (comunicaciones oficiales)', lib='A001', d=2, b=2, f='comprension', r='Comunicación oficial: genera trámite. Correspondencia personal: no.'),
 MQ('M06q12', 'Un ciudadano dice en la ventanilla que necesita que «le pongan fecha de ayer» al recibido de su escrito, porque ayer vencía un plazo que le dieron.', 'El auxiliar debe',
   ('radicarlo con la fecha y hora reales de recibo y explicarle con respeto por qué no puede hacer otra cosa', 'Correcto. La constancia de fecha y hora no se altera (Acuerdo 001 de 2024, art. 4.2.3).'),
   [('poner la fecha de ayer, porque el ciudadano tiene derecho a que no se le cause perjuicio', 'Silla equivocada y falsedad.'),
    ('no radicarlo, porque ya se le venció el plazo', 'Negar la radicación está prohibido.'),
    ('radicarlo sin fecha para que él decida después', 'Rompe el control.')],
   'Acuerdo 001 de 2024, art. 4.2.3', lib='A001', d=1, b=3, f='mejor', r='Fecha y hora reales, siempre.'),
 ],
 [C('¿Se pueden reservar números de radicado?', 'No (Acuerdo 001 de 2024, art. 4.2.3).'),
  C('¿Cuándo se reinicia la numeración de radicados?', 'El 1 de enero de cada año.'),
  C('Se asignó un radicado por error.', 'Se anula con acta justificada y firmada por el jefe de la unidad.'),
  C('Llega una petición al correo institucional de un servidor.', 'Se remite a la ventanilla para radicarla (art. 4.2.6).'),
  C('Escrito sin firma ni nombre.', 'Se considera anónimo, pero se radica y se atiende.'),
  C('Servidor trasladado o retirado.', 'Entrega los documentos con inventario (Ley 594, art. 15).'),
  C('Devolución de un expediente prestado.', 'Se verifica integridad y foliación y se registra.'),
  C('Expediente con partes en papel y electrónicas.', 'Expediente híbrido: uno solo.'),
  C('¿Qué norma derogó el Acuerdo 060 de 2001?', 'El Acuerdo 001 de 2024 del AGN (art. 10.1).'),
 ])

# ---------------------------------------------------------------- M07
M07 = MOD('M07', '7', 'Atención al usuario y derecho de petición', 'Términos, peticiones verbales, incompletas, sin competencia, atención preferente y trato digno', '#C9EBD9', 'oficial', [4, 9],
 'Conocimiento esencial específico: atención al usuario · Competencia: orientación al usuario', 4,
 [L('M07l1', 'Los términos del derecho de petición', '''
**Ley 1755 de 2015** (sustituyó los arts. 13 a 33 del CPACA). Los términos se cuentan en **días hábiles**, desde el día siguiente a la radicación.

| Tipo | Término | Artículo |
|---|---|---|
| **General** (interés general o particular, quejas, reclamos) | **15 días** | 14 |
| **Documentos e información** | **10 días**. Si no responde, ya no puede negarse y entrega las copias en **3 días** | 14, num. 1 |
| **Consultas** (concepto sobre materias a cargo de la entidad) | **30 días** | 14, num. 2 |
| **Entre autoridades** | **10 días** | 30 |
| **No alcanza el plazo** | Avisar **antes de vencer**, con motivos y nueva fecha, que **no puede pasar del doble** del término inicial | 14, par. |

**Ejemplo de conteo:** una petición general radicada el **lunes 1 de febrero** (sin festivos esa semana) empieza a contar el martes 2; los 15 días hábiles vencen el **lunes 22 de febrero**.

**Respuesta válida:** de fondo, clara, precisa, congruente con lo pedido y **notificada**. Decir «estamos revisando» no resuelve.

> Para recordarlo: 15 · 10 · 30 · y el doble como máximo si se avisa antes.
''', rec='15 general, 10 documentos (si no, entrega en 3), 30 consultas, 10 entre autoridades. Ampliación: avisar antes, máximo el doble.', trampa='La ampliación avisada después del vencimiento no sirve.', fuentes=['L1755']),
  L('M07l2', 'Recibir sin poner obstáculos', '''
| Situación | Qué hacer | Norma |
|---|---|---|
| **Petición verbal** | Se recibe y se deja **constancia** con radicado, fecha y hora, identificación, objeto y anexos | Ley 1755, art. 15; Decreto 1166, art. 2.2.3.12.3 |
| **Solo pide orientación** («¿a dónde voy?») | Se orienta; no se exige constancia | Decreto 1166, art. 2.2.3.12.4 |
| **Exigir que sea por escrito** | Prohibido, salvo que la petición lo requiera; se ofrecen formularios sin costo | Decreto 1166, art. 2.2.3.12.12 |
| **Anexos faltantes** | Se radica y se deja constancia; no se rechaza | CPACA, art. 9 |
| **Pedir documentos que ya tiene la entidad** | Prohibido | CPACA, art. 9 |
| **Petición incompleta** | Se requiere **dentro de 10 días**; el peticionario tiene **1 mes** (prorrogable por otro igual si lo pide); el término se suspende. Si no completa: **desistimiento tácito** por acto motivado, solo con **reposición** | Ley 1755, art. 17 |
| **No es competente** | Si es **verbal**, se informa de inmediato; si es **escrita**, se remite al competente **dentro de 5 días** con copia al peticionario | Ley 1755, art. 21 |
| **Petición oscura** | Se devuelve para que se aclare en **10 días** | Ley 1755, art. 19 |
| **Más de 10 peticiones iguales** | Respuesta única publicada en diario de amplia circulación y en la web | Ley 1755, art. 22 |
| **Reiterativa ya resuelta** | Puede remitirse a la respuesta anterior | Ley 1755, art. 19 |
''', rec='Nunca se niega la radicación. Incompleta: requerir en 10 días. Sin competencia: remitir en 5 días.', trampa='«Tráigala por escrito» es un obstáculo prohibido para una petición verbal.', fuentes=['L1755', 'D1166', 'L1437']),
  L('M07l3', 'Trato digno y atención preferente', '''
**Derechos de las personas** (CPACA, art. 5): presentar peticiones por cualquier medio, conocer el estado de su trámite, obtener copias, **ser tratadas con respeto y consideración**, y **recibir atención especial y preferente** si son personas con **discapacidad**, niños, niñas y adolescentes, **mujeres gestantes**, **adultos mayores** y, en general, personas en estado de **indefensión o debilidad manifiesta** (num. 6).

**Deberes de la autoridad** (CPACA, art. 7):
- Trato **respetuoso, considerado y diligente**.
- Atención personal mínimo **40 horas a la semana**.
- Atender a **todas las personas que ingresaron dentro del horario**.
- **Sistema de turnos**, sin perjuicio de la atención preferente.
- Expedir y hacer visible la **carta de trato digno**, actualizada cada año.
- Contar con dependencias para quejas, reclamos y orientación (Ley 1474, art. 76).

**Orientación al usuario (competencia del cargo, nivel B):** anticiparse a la necesidad y mantener la relación hasta lograr su satisfacción. En la práctica: escuchar, confirmar lo que pide, explicar el paso siguiente con lenguaje sencillo y dejar trazabilidad.

**Usuario alterado:** se mantiene la calma, se escucha, no se responde con agresión; si hay irrespeto grave, se informa al jefe. Una petición **irrespetuosa** se puede rechazar (Ley 1755, art. 19), pero el mal genio no la vuelve irrespetuosa.
''', rec='Preferente: discapacidad, niños, gestantes, adultos mayores, indefensión. Atención mínimo 40 horas semanales; turnos; carta de trato digno.', trampa='La atención preferente no se pide con certificado: basta la condición visible o informada.', fuentes=['L1437', 'L1755']),
 ],
 T('Petición y atención', T('!Términos', '15 general', '10 documentos (3 para entregar si vence)', '30 consultas', '10 entre autoridades', 'Ampliar: antes de vencer, máximo el doble'),
   T('!Recibir', 'Verbal: constancia', 'Anexos faltantes: radicar con constancia', 'No exigir escrito'),
   T('!Casos', 'Incompleta: requerir en 10 días → 1 mes', 'Sin competencia: remitir en 5 días', 'Más de 10 iguales: respuesta única'),
   T('Trato digno', 'Atención preferente', '40 horas', 'Turnos', 'Carta de trato digno')),
 [
 MQ('M07q01', 'El lunes 1 de febrero un ciudadano radica en la Procuraduría Provincial de Armenia una petición en la que pide información sobre cómo presentar una queja. En esa semana y la siguiente no hay festivos.', 'Por tratarse de una petición de información, el plazo para responder vence',
   ('el lunes 15 de febrero, porque son 10 días hábiles', 'Correcto. Ley 1755, art. 14, num. 1: 10 días; se cuenta desde el día siguiente.'),
   [('el lunes 22 de febrero, porque toda petición tiene 15 días hábiles', 'Aplica la regla general a una petición con término especial.'),
    ('el 3 de marzo, porque se cuentan 30 días calendario', 'Mezcla consulta con días calendario.'),
    ('el viernes 5 de febrero, porque la información se debe dar en 3 días', 'Los 3 días son para entregar copias si venció el término.')],
   'Ley 1755 de 2015, art. 14, num. 1', lib='L1755', d=2, b=3, f='cuando', r='Información o documentos: 10 días hábiles.'),
 MQ('M07q02', 'Una señora llega a la ventanilla de la Procuraduría Regional de Boyacá y explica en voz alta que quiere quejarse porque el rector de un colegio público le cobra matrícula a su hija. Dice que no sabe escribir bien y pide que le reciban la queja así.', 'Lo correcto es',
   ('recibir la petición verbal, dejar la constancia con los datos mínimos y radicarla de inmediato', 'Correcto. Ley 1755, art. 15; Decreto 1166, arts. 2.2.3.12.3 y 2.2.3.12.12.'),
   [('pedirle que regrese con la queja por escrito y firmada, porque así queda prueba', 'Obstáculo prohibido.'),
    ('entregarle un formulario y decirle que lo llene en casa con ayuda de alguien', 'No se puede condicionar la recepción.'),
    ('escuchar su queja y decirle que la Procuraduría la tendrá en cuenta, sin dejar constancia', 'Sin constancia no hay trámite.')],
   'Ley 1755 de 2015, art. 15; Decreto 1166 de 2016', lib='D1166', d=1, b=3, f='quesigue', r='Petición verbal: constancia y radicación inmediata.'),
 MQ('M07q03', 'En la División Financiera llega una petición de un contratista que pide «el pago de lo que le deben», pero no indica a qué contrato se refiere ni anexa la cuenta. La petición se radicó hace 4 días hábiles.', 'Para cumplir la ley, la dependencia debe',
   ('requerir al peticionario para que complete la información dentro de los 10 días siguientes a la radicación', 'Correcto. Ley 1755, art. 17; el término de respuesta se suspende hasta que complete.'),
   [('archivar la petición por estar incompleta, sin informarle nada', 'Archivar sin requerir vulnera el art. 17.'),
    ('declarar de inmediato el desistimiento tácito', 'El desistimiento solo procede si no completa en 1 mes.'),
    ('responderle que no hay deuda, sin revisar a qué contrato se refiere', 'No es una respuesta de fondo.')],
   'Ley 1755 de 2015, art. 17', lib='L1755', d=2, b=3, f='quesigue', r='Incompleta: requerir en 10 días; 1 mes para completar; se suspende el término.'),
 MQ('M07q04', 'Llega por escrito a la Procuraduría Regional de Sucre una solicitud dirigida a la PGN en la que un ciudadano pide que le arreglen el alumbrado público de su barrio. La PGN no es competente.', 'Lo que corresponde es',
   ('remitirla a la autoridad competente dentro de los 5 días siguientes, con copia al peticionario', 'Correcto. Ley 1755, art. 21.'),
   [('responderle que la PGN no es competente y archivarla', 'Falta la remisión al competente.'),
    ('remitirla dentro de los 15 días, que es el término general', 'El término de remisión es de 5 días.'),
    ('pedirle al ciudadano que la presente él mismo en la alcaldía', 'Traslada la carga.')],
   'Ley 1755 de 2015, art. 21', lib='L1755', d=1, b=2, f='cuando', r='Sin competencia (escrita): remitir en 5 días, copia al peticionario.'),
 MQ('M07q05', 'En la Procuraduría Provincial de Cali hay una fila con turnos. Llega una mujer embarazada con un bebé en brazos y un señor de la fila reclama que ella debe tomar turno como todos.', 'El auxiliar debe',
   ('atenderla de manera preferente y explicar con respeto al señor la razón', 'Correcto. CPACA, art. 5, num. 6, y art. 7: los turnos no excluyen la atención preferente.'),
   [('pedirle que tome turno para evitar conflictos con los demás usuarios', 'Desconoce la atención preferente.'),
    ('atenderla primero solo si presenta un certificado médico de embarazo', 'Requisito inventado.'),
    ('pedirle al señor que decida si le cede el turno', 'Traslada una decisión que es de la entidad.')],
   'Ley 1437 de 2011, arts. 5, num. 6, y 7', lib='L1437', d=1, b=3, f='mejor', r='Gestantes, discapacidad, niños, adultos mayores: atención preferente.'),
 MQ('M07q06', 'Una petición general radicada en la Oficina de Prensa tiene un plazo de 15 días hábiles. El día 14 el auxiliar se da cuenta de que la información depende de otra dependencia que no ha respondido.', 'Lo correcto es',
   ('informar al peticionario antes del vencimiento los motivos y el plazo en que responderá, que no puede exceder el doble del inicial', 'Correcto. Ley 1755, art. 14, par.'),
   [('esperar a tener la información y responder cuando llegue, aunque pase el término', 'Deja vencer el término sin aviso.'),
    ('responder que la petición fue negada por falta de información', 'No es respuesta de fondo.'),
    ('ampliar el plazo por 30 días más, porque la información es de otra dependencia', 'El máximo es el doble del inicial, y se avisa antes.')],
   'Ley 1755 de 2015, art. 14, par.', lib='L1755', d=2, b=3, f='cuando', r='No alcanza: avisar antes de vencer; máximo el doble.'),
 MQ('M07q07', 'Un usuario llega a la ventanilla de la Secretaría General y pregunta únicamente en qué piso queda la División Gestión Humana, porque va a entregar una hoja de vida.', 'En este caso, el auxiliar',
   ('lo orienta sin necesidad de dejar constancia de petición verbal', 'Correcto. Decreto 1166, art. 2.2.3.12.4: no se exige constancia cuando solo se orienta.'),
   [('debe radicar su pregunta como petición verbal y darle número', 'No es necesario cuando solo se orienta.'),
    ('debe pedirle que envíe la pregunta por correo electrónico', 'Obstáculo innecesario.'),
    ('debe pedirle la cédula antes de darle la información', 'Requisito innecesario.')],
   'Decreto 1166 de 2016, art. 2.2.3.12.4', lib='D1166', d=1, b=2, f='quesigue', r='Solo orientación: no requiere constancia.'),
 MQ('M07q08', 'Llegan a la Procuraduría Regional de Atlántico 35 peticiones casi idénticas de vecinos que piden información sobre la misma investigación preventiva a un acueducto.', 'La dependencia puede',
   ('dar una respuesta única, publicada en un diario de amplia circulación y en la página web, con copia a quien la pida', 'Correcto. Ley 1755, art. 22: más de diez peticiones análogas.'),
   [('responder solo la primera y archivar las demás', 'Deja sin respuesta a los demás.'),
    ('exigir que los vecinos nombren un representante para responderle solo a él', 'Requisito inventado.'),
    ('duplicar el término de respuesta por el número de peticiones', 'Regla inventada.')],
   'Ley 1755 de 2015, art. 22', lib='L1755', d=2, b=3, f='quesigue', r='Más de 10 análogas: respuesta única publicada.'),
 MQ('M07q09', 'Una persona presenta en la Procuraduría Provincial de Ibagué una petición de consulta: quiere un concepto sobre si un servidor puede ejercer la docencia fuera del horario. La consulta es sobre materias a cargo de la PGN.', 'El término para responder es de',
   ('30 días hábiles', 'Correcto. Ley 1755, art. 14, num. 2.'),
   [('15 días hábiles, porque es la regla general', 'La consulta tiene término especial.'),
    ('10 días hábiles, porque se trata de información', 'Confunde consulta con información.'),
    ('3 meses, término del silencio administrativo negativo', 'El silencio no fija el término de respuesta.')],
   'Ley 1755 de 2015, art. 14, num. 2', lib='L1755', d=1, b=1, f='cuando', r='Consulta: 30 días hábiles.'),
 MQ('M07q10', 'Una alcaldía pide por escrito a la Procuraduría Regional de Santander copia de un informe preventivo para un asunto de su competencia.', 'Como se trata de una petición entre autoridades, debe resolverse en',
   ('10 días', 'Correcto. Ley 1755, art. 30.'),
   [('15 días, porque las autoridades no tienen trato especial', 'La ley les da 10 días.'),
    ('30 días, porque la alcaldía hace una consulta', 'No es consulta, es información.'),
    ('5 días, porque las autoridades tienen prioridad absoluta', 'Término inventado.')],
   'Ley 1755 de 2015, art. 30', lib='L1755', d=2, b=1, f='cuando', r='Entre autoridades: 10 días.'),
 MQ('M07q11', 'Un ciudadano muy molesto grita en la ventanilla de la Procuraduría Regional del Cauca porque su queja no ha tenido respuesta. No insulta a nadie, pero levanta la voz.', 'La actuación más adecuada del auxiliar es',
   ('mantener la calma, escucharlo, consultar el estado del trámite e informarle el paso siguiente', 'Correcto. Trato respetuoso (CPACA, art. 7) y orientación al usuario: resolver su necesidad.'),
   [('pedirle que se retire y vuelva cuando esté calmado', 'No resuelve y escala el conflicto.'),
    ('rechazar su petición por irrespetuosa', 'Levantar la voz no la vuelve irrespetuosa.'),
    ('llamar a la policía de inmediato', 'Desproporcionado sin amenaza.')],
   'Ley 1437 de 2011, art. 7; Diccionario de competencias PGN (orientación al usuario)', lib='L1437', d=2, b=5, f='mejor', r='Usuario alterado: calma, escucha, información y paso siguiente.'),
 MQ('M07q12', 'Un peticionario al que se le requirió completar su petición no aportó nada en el mes que tenía ni pidió prórroga.', 'Lo que procede es',
   ('declarar el desistimiento tácito mediante acto motivado, que se notifica y contra el cual solo procede reposición', 'Correcto. Ley 1755, art. 17. La persona puede volver a presentar la petición.'),
   [('archivar sin ningún acto, porque el silencio del peticionario equivale a renuncia', 'Exige acto motivado.'),
    ('responderle de fondo con lo que se tenga', 'Puede no haber elementos; la ley prevé el desistimiento.'),
    ('esperar indefinidamente a que complete', 'Inacción.')],
   'Ley 1755 de 2015, art. 17', lib='L1755', d=2, b=3, f='quepasa', r='No completa en 1 mes: desistimiento tácito motivado (solo reposición).'),
 MQ('M07q13', 'Un usuario pide en la Procuraduría Provincial de Tunja que le certifiquen la radicación de una queja que presentó la semana pasada. El auxiliar está muy ocupado.', 'Frente a esta solicitud, el auxiliar',
   ('debe expedir la constancia, porque negarse a expedir constancias sobre las peticiones está prohibido', 'Correcto. CPACA, art. 9.'),
   [('puede negarla, porque la queja ya tiene número y el usuario lo puede consultar', 'Negarse está prohibido.'),
    ('debe cobrarle la constancia como si fuera una copia', 'No es una copia de documento.'),
    ('debe pedirle que la solicite mediante un derecho de petición de 15 días', 'Obstáculo innecesario.')],
   'Ley 1437 de 2011, art. 9', lib='L1437', d=2, b=2, f='quesigue', r='Prohibido negarse a expedir constancias de las peticiones.'),
 MQ('M07q14', 'Para tramitar una solicitud en la División Gestión Humana, un auxiliar le pide a una exservidora copia de su resolución de nombramiento, que reposa en la historia laboral de la propia PGN.', 'Esta exigencia',
   ('está prohibida, porque no se pueden exigir documentos que reposan en la misma entidad', 'Correcto. CPACA, art. 9.'),
   [('es válida, porque la carga de aportar los documentos es del peticionario', 'No cuando la entidad ya los tiene.'),
    ('es válida si la resolución tiene más de cinco años', 'Regla inventada.'),
    ('es válida solo si la exservidora no presenta la petición por escrito', 'Irrelevante.')],
   'Ley 1437 de 2011, art. 9', lib='L1437', d=2, b=3, f='quepasa', r='No se piden documentos que ya tiene la entidad.'),
 ],
 [C('Petición general.', '15 días hábiles (Ley 1755, art. 14).'),
  C('Petición de documentos o información.', '10 días; si vence, ya no se puede negar y se entregan en 3 días.'),
  C('Consulta.', '30 días hábiles.'),
  C('Petición entre autoridades.', '10 días (art. 30).'),
  C('No alcanza el plazo.', 'Avisar antes de vencer, con motivo y fecha; máximo el doble.'),
  C('Petición incompleta.', 'Requerir en 10 días; 1 mes para completar (+1 si lo pide); si no, desistimiento tácito motivado.'),
  C('Petición escrita sin competencia.', 'Remitir en 5 días con copia al peticionario (art. 21).'),
  C('Petición verbal.', 'Constancia con radicado, fecha y hora, identificación, objeto y anexos (Decreto 1166).'),
  C('Más de 10 peticiones iguales.', 'Respuesta única publicada (art. 22).'),
  C('¿Quiénes tienen atención preferente?', 'Discapacidad, niños, gestantes, adultos mayores, indefensión (CPACA, art. 5-6).'),
  C('Usuarios en fila al cierre.', 'Se atiende a todos los que ingresaron dentro del horario (CPACA, art. 7).'),
 ])

MODS = [M05, M06, M07]
