# -*- coding: utf-8 -*-
"""Lecturas con casos resueltos paso a paso (pestaña Leer)."""

GRUPOS = [
 ('metodo', 'Método y examen', []),
 ('b1', 'Bloque 1 · La PGN, el Estado y el Ministerio Público', ['M01', 'M02', 'M03', 'M18', 'M15', 'M30']),
 ('b2', 'Bloque 2 · Herramientas del agente: interpretación, prueba y oralidad', ['M31', 'M32', 'M51']),
 ('b3', 'Bloque 3 · Acciones constitucionales, lo contencioso y la conciliación', ['M33', 'M34', 'M16', 'M21', 'M35', 'M37', 'M19', 'M20', 'M36', 'M50']),
 ('b4', 'Bloque 4 · Áreas de intervención judicial', ['M38', 'M39', 'M40', 'M41', 'M42', 'M43', 'M44', 'M45', 'M46', 'M47']),
 ('b5', 'Bloque 5 · Función preventiva, disciplinario y dirección del despacho', ['M49', 'M04', 'M24', 'M48']),
 ('b6', 'Bloque 6 · Conocimientos comunes', ['M07', 'M17', 'M08', 'M05', 'M06', 'M09', 'M10', 'M13']),
 ('b7', 'Bloque 7 · Competencias comportamentales', ['M52']),
]

def E(id, g, t, mods, min_, md):
    return {'id': id, 'g': g, 't': t, 'mods': mods, 'min': min_, 'md': md.strip()}

ENSAYOS = [
E('E00', 'metodo', 'Cómo resolver un caso del examen (V-N-C-D)', ['M26', 'M07'], 6, '''
El examen no pregunta definiciones sueltas: lo pone en la silla del sustanciador y le pide decidir. Cada caso termina en una frase incompleta y cuatro opciones la completan. Tres suenan razonables; solo una aplica la regla a los hechos.

## El método V-N-C-D («Ve, Nota el Caso y Descarta»)

1. **Verbo.** Lea primero la frase final: «lo que corresponde es…», «el término vence…», «el documento indicado es…». Le dice si le piden un paso, un plazo, una competencia o un juicio.
2. **Norma.** ¿Qué regla gobierna? Petición (Ley 1755), archivo (Ley 594 y Acuerdo 001 de 2024), deberes (Ley 1952), MIPG, procedimiento de almacén.
3. **Caso.** Subraye los hechos que deciden: tipo de petición, fecha, si es verbal o escrita, si hay reserva, quién es competente. El municipio o la profesión del usuario casi nunca deciden.
4. **Descarte.** Elimine las trampas.

## Las siete trampas

- **El atajo:** resuelve rápido saltándose un paso («archivarla de una vez», «firmar por el supervisor»).
- **La competencia ajena:** la actuación es buena, pero le toca a otro (Fiscalía, Contraloría, el abogado sustanciador).
- **Cierta pero no responde:** dice algo verdadero que no contesta lo preguntado.
- **La razón legal falsa:** inventa una regla con apariencia jurídica.
- **La norma vieja:** aplica una regla que cambió (por ejemplo, el Acuerdo 060 de 2001, hoy derogado).
- **La extralimitación o la inacción:** decide lo que no le toca o espera sin hacer nada.
- **La silla equivocada:** le resuelve el problema al usuario a costa del procedimiento (poner «fecha de ayer» al radicado).

## Caso resuelto

*Un ciudadano pide en la ventanilla que le reciban verbalmente una queja contra un rector. El servidor debe…*

- **Verbo:** qué debe hacer.
- **Norma:** Ley 1755, art. 15, y Decreto 1166 de 2016: las peticiones verbales se reciben con constancia.
- **Caso:** es verbal, el ciudadano no sabe escribir bien, la PGN es competente.
- **Descarte:** «tráigala por escrito» es un obstáculo prohibido; «la tendremos en cuenta» sin constancia es inacción. Correcta: recibir, dejar constancia y radicar.

> Para recordarlo: lea la frase final primero, busque la regla, subraye los hechos que la activan y elija desde la silla de la Procuraduría.
'''),
E('E01', 'f1', 'La Procuraduría contada en siete minutos', ['M01', 'M02'], 7, '''
Imagine que el Estado es un edificio con tres pisos: el **Congreso** hace las reglas, el **Gobierno** las ejecuta y los **jueces** resuelven los conflictos. Al lado del edificio hay unas oficinas que no pertenecen a ningún piso y que vigilan a todos: son los **órganos de control**. Una de ellas es la **Procuraduría General de la Nación**.

## Qué es

La PGN es el máximo organismo del **Ministerio Público**. La dirige el **Procurador General**, a quien elige el **Senado** de una terna (Presidente, Corte Suprema y Consejo de Estado) para **cuatro años**. Hoy es **Gregorio Eljach Pacheco** (2025-2029). Tiene autonomía administrativa, financiera y presupuestal.

## Qué hace, en tres verbos

- **Previene.** Vigila la gestión pública y advierte antes de que algo salga mal: un municipio sin transporte escolar contratado, un hospital sin medicamentos.
- **Interviene.** Actúa dentro de procesos judiciales y administrativos para defender el orden jurídico, el patrimonio público y los derechos fundamentales: un procurador judicial en un proceso de familia o penal.
- **Disciplina.** Investiga y sanciona a los servidores públicos que faltan a sus deberes, incluidos los de elección popular.

## Cómo está organizada

En **Bogotá** está el nivel central: el Despacho, la Viceprocuraduría, la Sala Disciplinaria, las procuradurías delegadas (preventivas, de instrucción, de juzgamiento y de intervención) y la **Secretaría General** con sus divisiones de apoyo: Administrativa, Financiera, Gestión Humana y Registro de Sanciones, entre otras. En las regiones hay procuradurías **regionales, distritales y provinciales**.

Desde la Ley 2094 de 2021, **quien instruye no juzga**: una procuraduría de instrucción investiga y, si hay mérito, formula cargos; otra, de juzgamiento, decide.

## Dónde estaría usted

Su OPEC tiene 28 cargos: en divisiones de la Secretaría General, la Oficina de Prensa, dos delegadas de instrucción en Bogotá y muchas procuradurías regionales y provinciales de instrucción (Santander incluida). En casi todas, su trabajo diario será **radicar, organizar expedientes, controlar términos, atender usuarios, expedir copias y llevar el inventario**.

## Lo que no hace

No investiga delitos (Fiscalía), no hace control fiscal (Contraloría) y no es juez. Si le llega algo de otra entidad, se **radica y se remite**.

> Para recordarlo: PGN = órgano de control que previene, interviene y disciplina. Senado elige, de terna, por cuatro años.
'''),
E('E02', 'f3', 'Un día en la ventanilla: cinco escritos, cinco decisiones', ['M06', 'M07', 'M08'], 8, '''
Lunes, 8:00 a. m., Procuraduría Provincial de Tunja. Llegan cinco escritos. Así se resuelven.

## 1. La queja contra un concejal, por escrito y con anexos incompletos

Anuncia «tres fotografías» pero trae dos. **Se radica** con número consecutivo, fecha y hora, y se deja **constancia** de que llegaron dos (CPACA, art. 9: no se rechaza por anexos). Se distribuye a la dependencia de instrucción y se anota en el tablero.

## 2. Un correo que llegó al buzón personal institucional de un abogado

El abogado lo reenvía a la ventanilla. **Se radica** como cualquier comunicación (Acuerdo 001 de 2024, art. 4.2.6). La fecha es la de recibo en la entidad, no la del reenvío interno, para no perjudicar al ciudadano.

## 3. Una petición para que arreglen un hueco en la vía

No es competencia de la PGN. **Se radica** y se **remite** a la alcaldía **dentro de 5 días**, con copia al peticionario (Ley 1755, art. 21).

## 4. Un escrito sin firma ni nombre que denuncia a un hospital

Es **anónimo**, pero **se radica y se atiende** (Acuerdo 001 de 2024, art. 4.2.6, par. 2). Si trae medios de prueba, sigue el trámite de la queja.

## 5. Un periodista que pide «todo el expediente» de un alcalde

El proceso no tiene pliego de cargos: la actuación es **reservada** (Ley 1952, art. 115). Se radica la petición y se responde **por escrito y motivada**, citando la norma de la reserva (Ley 1755, art. 25), en el término de 10 días para documentos.

## El hilo común

En los cinco casos hubo **radicación**. Nunca se niega recibir: lo que cambia es el **trámite** (distribuir, remitir, reservar). Esa es la idea que más se pregunta.

> Para recordarlo: primero se radica; después se decide si se tramita, se remite o se reserva.
'''),
E('E03', 'f3', 'Organizar un expediente disciplinario paso a paso', ['M05', 'M06'], 6, '''
La Procuraduría Regional de Instrucción de Santander le entrega una pila de 230 hojas sueltas del proceso contra un inspector de policía. Así se organiza.

1. **Clasificar.** Separe lo que no es del proceso (oficios de papelería, una circular general). Cada cosa va a su serie según el Cuadro de Clasificación Documental. Lo del proceso forma **un solo expediente** (Acuerdo 001 de 2024, art. 4.3.1.7).
2. **Ordenar.** Ponga los documentos en el **orden en que se produjeron**: queja, auto de indagación, oficios, declaraciones, informes… El más antiguo, primero (orden original).
3. **Depurar.** Retire duplicados exactos, hojas en blanco y ganchos metálicos según el procedimiento. No retire originales ni documentos firmados.
4. **Foliar.** Del 1 al 230, consecutivo, en la esquina superior derecha de la cara recta, con lápiz de mina negra. Si se equivoca, línea oblicua y refolia desde el error.
5. **Dividir en carpetas.** Con unos 200 folios por carpeta: la carpeta 1 va del 1 al 200 y la carpeta 2 del 201 al 230. La segunda **continúa** la numeración.
6. **Hoja de control.** Si el expediente es complejo, diligénciela: no se folia y se firma al cierre.
7. **Rotular e inventariar.** Identifique las carpetas (dependencia, serie, número del proceso, fechas extremas, carpeta 1 de 2) y regístrelas en el **FUID**.
8. **Custodiar.** El expediente es **reservado** hasta el pliego de cargos o el archivo. Se presta solo con registro y se revisa al devolver.

> Para recordarlo: clasificar, ordenar, foliar, rotular, inventariar y custodiar.
'''),
E('E04', 'f4', 'MIPG para quien nunca lo entendió', ['M13'], 8, '''
Si MIPG le parece un enredo, piense en una **empresa de buses**.

- Antes de salir, la empresa decide **a dónde va y con qué recursos** → eso es **direccionamiento estratégico y planeación**.
- Necesita **conductores** capacitados y honestos → **talento humano** (y el código de integridad).
- Hace el recorrido, vende tiquetes, atiende pasajeros → **gestión con valores para resultados** (incluye el **servicio al ciudadano**).
- Al final del día revisa si llegó a tiempo y cuántos pasajeros llevó → **evaluación de resultados**.
- Lleva los **papeles** del bus, las planillas y la información que da a los pasajeros → **información y comunicación** (aquí van la **gestión documental** y la **transparencia**).
- Aprende de los recorridos para hacerlo mejor → **gestión del conocimiento y la innovación**.
- Y alguien verifica que todo lo anterior funcione → **control interno**.

Esas son las **siete dimensiones** del MIPG. Dentro de ellas hay **19 políticas** (planeación, presupuesto, talento humano, integridad, transparencia, procesos, servicio al ciudadano, participación, trámites, gestión documental, gobierno digital, seguridad digital, defensa jurídica, conocimiento, control interno, seguimiento y evaluación, mejora normativa, información estadística y compras públicas).

## Tres ideas que bastan para el examen

1. **MIPG no es un certificado.** Es un **marco de referencia** para gestionar (Decreto 1499 de 2017). Se mide con el **FURAG**. La PGN tiene su versión: el **MIPGN** (Resolución 124 de 2020).
2. **Ubique la tarea en su dimensión.** Archivar → dimensión 5. Atender en ventanilla → dimensión 3. Código de integridad → dimensión 1.
3. **El control lo hacen todos.** Usted, al firmar la planilla de préstamo o al radicar con fecha y hora, es la **primera línea de defensa**. La Oficina de Control Interno es la **tercera**: evalúa, no ejecuta.

## Caso resuelto

*En una auditoría se encuentra que varias peticiones se radicaron sin hora. Además de completar los registros, la dependencia debe…*

- Completar los registros es la **corrección**.
- Lo que falta es la **acción correctiva**: averiguar por qué pasó (¿el sistema permite dejar la hora en blanco?) y eliminar esa causa.
- La trampa sería «inventar la hora aproximada»: es falsear información.

> Para recordarlo: siete dimensiones como una empresa de buses; usted es primera línea; MIPG se mide, no se certifica.
'''),
E('E06', 'f2', 'La vida de una resolución: de la petición a la firmeza', ['M16', 'M15'], 8, '''
Siga un caso completo. Un exservidor pide a la División Gestión Humana que le reconozcan unas vacaciones no disfrutadas.

1. **La petición.** Se radica el 2 de febrero. Es una petición general: 15 días hábiles para responder (Ley 1755, art. 14). Como la decisión **reconoce o niega un derecho**, se tramita como actuación administrativa y termina con una **resolución**.
2. **Terceros.** Si la decisión pudiera afectar a otra persona (por ejemplo, a quien le pagaron por error esas vacaciones), se le **comunica** la actuación para que intervenga (CPACA, art. 37).
3. **La decisión.** La resolución niega el pago. Debe ser motivada (art. 42) y decir qué recursos proceden, ante quién y en qué plazo (art. 67).
4. **La notificación.**
   - Si el exservidor **aceptó** la vía electrónica, queda notificado cuando **accede** al acto, y la entidad lo certifica (art. 56).
   - Si no, se le **cita** dentro de 5 días (art. 68); si no viene en 5 días, se le notifica **por aviso**, que queda surtido al finalizar el día siguiente a su entrega (art. 69).
5. **Los recursos.** Tiene **10 días** para presentar reposición, apelación o ambas (art. 76). Si quiere demandar después, la **apelación es obligatoria**. Mientras se deciden, la resolución no se ejecuta (efecto suspensivo, art. 79).
6. **El silencio.** Si en **2 meses** no le deciden el recurso, se entiende negado y puede ir al juez (art. 86).
7. **La firmeza.** Cuando se deciden los recursos, o vence el término sin que los presente, la resolución queda **en firme** (art. 87).
8. **El juez.** Como el daño viene de un **acto**, el medio es la **nulidad y restablecimiento del derecho**, dentro de **4 meses** (arts. 138 y 164).
9. **La revocatoria.** Puede pedirla, pero no revive los términos para demandar (art. 96), y no procede si ya se notificó el auto admisorio de la demanda (art. 95).

## El papel del sustanciador en cada paso
- Radicar con fecha y hora: de ahí se cuentan los términos.
- Armar el expediente en orden cronológico, con la constancia de cada comunicación y notificación.
- Llevar en el tablero de control las fechas: vencimiento de la respuesta, de los 10 días de recursos y de los 2 meses del silencio.
- Expedir la constancia de ejecutoria cuando el jefe la pida, verificando que el acto ya está en firme.

## Tres trampas que el examen repite
1. «El correo se envió, entonces ya está notificado» → falso: cuenta el **acceso**.
2. «No le contestaron el recurso, entonces ganó» → falso: el silencio es **negativo**.
3. «Con la revocatoria le vuelven a correr los términos» → falso (art. 96).

> Para recordarlo: radicar, comunicar, decidir, notificar, recurrir (10 días), esperar (2 meses), firmeza, juez (4 meses).
'''),
]
