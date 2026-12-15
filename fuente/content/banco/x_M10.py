# -*- coding: utf-8 -*-
"""Banco ampliado v1.3 · M10 Herramientas ofimáticas (q13-q34)."""
from _h import MQ

QS = [
MQ('M10q13', 'En la Procuraduría Provincial de Tunja, el auxiliar tiene en Excel una lista de 48 expedientes, con el número de folios de cada uno en la columna C, de C2 a C49. El jefe le pide el total de folios para el informe de transferencia.', 'La fórmula adecuada es',
  ('=SUMA(C2:C49)', 'Correcto.'),
  [('=CONTAR(C2:C49)', 'Cuenta cuántas celdas tienen números (48), no suma los folios.'),
   ('=PROMEDIO(C2:C49)', 'Da el promedio de folios por expediente.'),
   ('=CONTAR.SI(C2:C49;">0")', 'Cuenta expedientes con folios, no los suma.')],
  'Excel: funciones de suma y conteo', lib='', d=1, b=3, f='calculo', r='Total: SUMA. Cuántos: CONTAR.'),
MQ('M10q14', 'La auxiliar de la División Administrativa registra en Excel las compras del año: en la columna B el tipo de gasto («Papelería», «Aseo», «Cafetería») y en la columna D el valor, de la fila 2 a la 300. Necesita saber cuánto se gastó en aseo.', 'La fórmula correcta es',
  ('=SUMAR.SI(B2:B300;"Aseo";D2:D300)', 'Correcto.'),
  [('=CONTAR.SI(B2:B300;"Aseo")', 'Cuenta compras de aseo, no suma su valor.'),
   ('=SUMA(D2:D300;"Aseo")', 'SUMA no aplica condiciones.'),
   ('=SUMAR.SI(D2:D300;"Aseo";B2:B300)', 'Los rangos están invertidos.')],
  'Excel: SUMAR.SI', lib='', d=2, b=3, f='calculo', r='SUMAR.SI(rango del criterio; criterio; rango a sumar).'),
MQ('M10q15', 'En la hoja de control de peticiones de la Procuraduría Regional de Córdoba, la columna F tiene la fecha de vencimiento. El auxiliar quiere que la columna G diga automáticamente «Vencida» si la fecha ya pasó y «En término» si no.', 'La fórmula para G2 es',
  ('=SI(F2<HOY();"Vencida";"En término")', 'Correcto.'),
  [('=SI(F2>HOY();"Vencida";"En término")', 'La condición está invertida.'),
   ('=SI(HOY();"Vencida";"En término")', 'Falta comparar la fecha.'),
   ('=CONTAR.SI(F2;"Vencida")', 'No evalúa la fecha.')],
  'Excel: SI y HOY', lib='', d=2, b=3, f='calculo', r='=SI(condición; si es verdad; si es falso).'),
MQ('M10q16', 'El auxiliar de la Delegada de Instrucción quiere saber cuántos días hábiles tardó la dependencia en responder cada petición. En B está la fecha de radicación, en C la de respuesta y en un rango llamado Festivos están los festivos del año.', 'La fórmula adecuada es',
  ('=DIAS.LAB(B2;C2;Festivos)', 'Correcto.'),
  [('=C2-B2', 'Da días calendario, incluidos fines de semana y festivos.'),
   ('=DIA.LAB(B2;C2;Festivos)', 'DIA.LAB devuelve una fecha a partir de un número de días.'),
   ('=DIAS(C2;B2)', 'Da días calendario y en orden invertido.')],
  'Excel: DIAS.LAB', lib='', d=2, b=4, f='calculo', r='Días hábiles entre fechas: DIAS.LAB. Fecha final: DIA.LAB.'),
MQ('M10q17', 'En la hoja de peticiones de la Secretaría General, la columna B tiene la dependencia y la columna E el estado. El jefe pregunta cuántas peticiones de la División Financiera están «Vencida».', 'La fórmula que responde la pregunta es',
  ('=CONTAR.SI.CONJUNTO(B2:B500;"División Financiera";E2:E500;"Vencida")', 'Correcto. Dos condiciones a la vez.'),
  [('=CONTAR.SI(B2:B500;"División Financiera")', 'Cuenta todas las de Financiera, vencidas o no.'),
   ('=CONTAR.SI(E2:E500;"Vencida")', 'Cuenta las vencidas de todas las dependencias.'),
   ('=SUMAR.SI(B2:B500;"División Financiera";E2:E500)', 'No se puede sumar un texto.')],
  'Excel: CONTAR.SI.CONJUNTO', lib='', d=2, b=4, f='calculo', r='Varias condiciones: CONTAR.SI.CONJUNTO.'),
MQ('M10q18', 'En la hoja compartida de control de la Procuraduría Provincial de Cali, cada abogado escribe el estado de su petición como quiere: «respondida», «Rta enviada», «OK», «lista». Así, los conteos salen mal.', 'Para evitarlo, el auxiliar debe',
  ('aplicar validación de datos con una lista desplegable de estados permitidos', 'Correcto. Datos → Validación de datos → Lista.'),
  [('aplicar formato condicional para que los estados distintos se pongan en rojo', 'Señala, pero no evita los errores.'),
   ('proteger toda la hoja para que nadie pueda escribir en la columna de estado', 'Nadie podría actualizar el estado.'),
   ('crear una tabla dinámica que agrupe todas las formas de escribir el estado', 'No corrige la captura.')],
  'Excel: validación de datos', lib='', d=1, b=3, f='mejor', r='Datos uniformes: validación con lista.'),
MQ('M10q19', 'El inventario de la División Administrativa tiene 900 filas. Al bajar con el mouse, el auxiliar pierde de vista la fila 1, donde están los títulos de las columnas (placa, descripción, responsable, ubicación).', 'La herramienta adecuada es',
  ('Vista → Inmovilizar paneles → Inmovilizar fila superior', 'Correcto.'),
  [('Datos → Ordenar de la A a la Z', 'Ordena, pero no fija los títulos.'),
   ('Inicio → Combinar y centrar en la fila de títulos', 'Solo cambia el formato.'),
   ('Revisar → Proteger hoja', 'Protege, no fija.')],
  'Excel: inmovilizar paneles', lib='', d=1, b=2, f='mejor', r='Ver los títulos al bajar: inmovilizar paneles.'),
MQ('M10q20', 'En una hoja de 600 peticiones de la Procuraduría Regional de Atlántico, el jefe quiere ver en pantalla solo las que tienen estado «Vencida», sin borrar las demás.', 'Lo más rápido es',
  ('aplicar un filtro (Datos → Filtro) y seleccionar «Vencida» en la columna de estado', 'Correcto.'),
  [('borrar las filas que no estén vencidas y guardar el archivo con otro nombre', 'Se pierde información.'),
   ('ordenar la hoja por fecha de radicación de la más antigua a la más reciente', 'Ordena, no oculta las demás.'),
   ('usar =CONTAR.SI para que solo aparezcan las vencidas', 'Cuenta; no filtra.')],
  'Excel: filtros', lib='', d=1, b=2, f='mejor', r='Ver solo algunas filas: filtro.'),
MQ('M10q21', 'Al unir los listados de tres regionales, el auxiliar nota que hay peticiones repetidas con el mismo número de radicado en la columna A.', 'Para eliminar las filas repetidas, debe usar',
  ('Datos → Quitar duplicados, marcando la columna del radicado', 'Correcto.'),
  [('Inicio → Buscar y reemplazar el número repetido por una celda vacía', 'Deja filas incompletas.'),
   ('Formato condicional → Reglas para resaltar celdas → Valores duplicados, y nada más', 'Solo resalta; no elimina.'),
   ('ordenar de menor a mayor por radicado, porque así desaparecen los repetidos', 'Ordenar no elimina.')],
  'Excel: quitar duplicados', lib='', d=2, b=3, f='mejor', r='Eliminar repetidos: Quitar duplicados.'),
MQ('M10q22', 'En una hoja de Gestión Humana, la columna B tiene los nombres y la columna C los apellidos de los servidores. El auxiliar necesita en la columna D el nombre completo, con un espacio entre nombre y apellido.', 'La fórmula correcta para D2 es',
  ('=B2&" "&C2', 'Correcto. Une el nombre, un espacio y el apellido.'),
  [('=B2+C2', 'La suma no une textos.'),
   ('=B2&C2', 'Une sin espacio: «AnaGómez».'),
   ('=SUMA(B2;" ";C2)', 'SUMA no une textos.')],
  'Excel: concatenar con &', lib='', d=2, b=3, f='calculo', r='Unir textos: & (o CONCATENAR), con " " para el espacio.'),
MQ('M10q23', 'La auxiliar usa =BUSCARV(A2;Inventario!A:D;3;FALSO) para traer el responsable de cada placa. En la fila 15 aparece #N/A, aunque ella está segura de que la placa existe en la hoja Inventario.', 'La causa más probable que debe revisar es',
  ('que la placa tenga espacios de más o esté guardada como texto en una hoja y como número en la otra', 'Correcto. Coincidencia exacta.'),
  [('que el último argumento debería ser VERDADERO para encontrar la placa exacta', 'VERDADERO es coincidencia aproximada.'),
   ('que la columna 3 no existe y debe cambiarse por la columna 5', 'El rango A:D tiene 4 columnas.'),
   ('que BUSCARV no funciona con hojas diferentes del mismo libro', 'Sí funciona.')],
  'Excel: BUSCARV y error #N/A', lib='', d=3, b=4, f='calculo', r='#N/A con FALSO: el valor no coincide exactamente.'),
MQ('M10q24', 'Para el informe trimestral de la Procuraduría Regional de Boyacá, el jefe quiere mostrar de forma visual cuántas quejas recibió cada mes (enero, febrero, marzo), y compararlas.', 'La herramienta más adecuada es',
  ('un gráfico de columnas (Insertar → Gráficos) con los meses y las cantidades', 'Correcto.'),
  [('un formato condicional con barras de datos en una sola celda', 'No compara meses en un gráfico.'),
   ('una validación de datos con la lista de meses', 'No muestra cantidades.'),
   ('combinar las celdas de los tres meses para destacarlas', 'Es formato, no visualización.')],
  'Excel: gráficos', lib='', d=1, b=2, f='mejor', r='Comparar cantidades por categoría: gráfico de columnas.'),
MQ('M10q25', 'La hoja de control de la Procuraduría Provincial de Armenia tiene fórmulas que varios compañeros han borrado por error al escribir encima. El auxiliar quiere que solo se pueda escribir en las columnas de datos.', 'Lo adecuado es',
  ('desbloquear las celdas de datos (Formato de celdas → Proteger) y luego Revisar → Proteger hoja', 'Correcto.'),
  [('ocultar las columnas que tienen fórmulas para que nadie las vea', 'Ocultar no impide modificarlas.'),
   ('guardar el archivo como PDF para que nadie pueda modificarlo', 'Nadie podría actualizar los datos.'),
   ('poner las fórmulas en rojo para que los compañeros no las toquen', 'El color no protege.')],
  'Excel: proteger hoja', lib='', d=2, b=3, f='mejor', r='Proteger fórmulas: desbloquear datos y proteger hoja.'),
MQ('M10q26', 'El jefe de la Secretaría General revisa en Word un proyecto de circular elaborado por el auxiliar y quiere que este vea exactamente qué palabras cambió y por qué.', 'El jefe debe usar',
  ('Revisar → Control de cambios, y agregar comentarios donde explique las razones', 'Correcto.'),
  [('Inicio → Resaltar en amarillo lo que cambie', 'No registra lo borrado.'),
   ('Insertar → Encabezado, con la lista de cambios', 'No muestra cambios en el texto.'),
   ('Archivo → Guardar como, con un nombre distinto, para comparar a ojo', 'Es lento e impreciso.')],
  'Word: control de cambios', lib='', d=1, b=2, f='mejor', r='Ver cambios de un revisor: control de cambios y comentarios.'),
MQ('M10q27', 'El auxiliar insertó una tabla de contenido automática en un informe de Word. Después agregó dos capítulos nuevos, pero la tabla no los muestra.', 'Para que aparezcan, debe',
  ('hacer clic derecho en la tabla y elegir Actualizar campo → Actualizar toda la tabla', 'Correcto. Los nuevos títulos deben tener estilo de título.'),
  [('borrar la tabla y escribirla a mano con los nuevos capítulos', 'Pierde la automatización.'),
   ('cambiar los capítulos nuevos a negrita y tamaño 14', 'Debe aplicar estilos, no formato manual.'),
   ('guardar como PDF, porque así la tabla se actualiza sola', 'El PDF no actualiza.')],
  'Word: tabla de contenido', lib='', d=2, b=3, f='quesigue', r='Tabla de contenido: estilos de título + actualizar campo.'),
MQ('M10q28', 'El informe de 60 páginas de la División Financiera debe llevar en todas las hojas el logo de la entidad arriba y el número de página abajo.', 'La herramienta adecuada es',
  ('Insertar → Encabezado y Pie de página, con el número de página automático', 'Correcto.'),
  [('copiar y pegar el logo y escribir el número a mano en cada página', 'Se desordena al editar.'),
   ('poner el logo como marca de agua y numerar con viñetas', 'Las viñetas no numeran páginas.'),
   ('insertar un salto de página después de cada hoja', 'No agrega logo ni número.')],
  'Word: encabezado y pie de página', lib='', d=1, b=2, f='mejor', r='Repetir en todas las hojas: encabezado y pie.'),
MQ('M10q29', 'Un oficio elaborado en Word se va a enviar por correo a un ciudadano. El auxiliar quiere asegurarse de que el formato no cambie al abrirlo en otro equipo y de que el texto no se modifique fácilmente.', 'Lo adecuado es',
  ('guardarlo como PDF (Archivo → Exportar → PDF) y enviar ese archivo', 'Correcto.'),
  [('enviarlo en .docx con la fuente en negrita para que no cambie', 'El formato puede cambiar.'),
   ('pegar el texto del oficio en el cuerpo del correo', 'Pierde el formato oficial.'),
   ('tomarle una foto con el celular a la pantalla', 'No es adecuado.')],
  'Word: exportar a PDF', lib='', d=1, b=2, f='mejor', r='Que no cambie: PDF.'),
MQ('M10q30', 'En un acta en Word, la lista de compromisos empieza en el número 4, porque Word continuó la numeración de una lista anterior del orden del día.', 'Para que empiece en 1, el auxiliar debe',
  ('hacer clic derecho sobre el número y elegir «Reiniciar en 1»', 'Correcto.'),
  [('borrar la numeración y escribir los números a mano', 'Pierde la numeración automática.'),
   ('insertar un salto de sección antes de la lista', 'No reinicia la numeración.'),
   ('cambiar la lista a viñetas y luego otra vez a números', 'Puede seguir continuando.')],
  'Word: numeración', lib='', d=1, b=2, f='quesigue', r='Lista que debe empezar en 1: Reiniciar en 1.'),
MQ('M10q31', 'En un documento de 40 páginas, el nombre de una dependencia cambió de «División de Personal» a «División de Gestión Humana». Aparece 87 veces.', 'Lo más eficiente es',
  ('usar Buscar y reemplazar (Ctrl+H) y reemplazar todas las apariciones', 'Correcto.'),
  [('buscar cada aparición con Ctrl+F y corregirla a mano', 'Funciona, pero es lento.'),
   ('usar el control de cambios para que el jefe lo corrija', 'No reemplaza automáticamente.'),
   ('usar Ctrl+Z para deshacer el nombre anterior', 'Ctrl+Z deshace acciones.')],
  'Word: buscar y reemplazar', lib='', d=1, b=1, f='mejor', r='Cambiar una palabra en todo el documento: Ctrl+H.'),
MQ('M10q32', 'El auxiliar de la Procuraduría Regional de Santander envía un correo a un ciudadano con la respuesta a su petición. El jefe quiere recibir el mismo correo para saber que se respondió, y el ciudadano debe saber que el jefe lo recibió.', 'El correo del jefe debe ir en',
  ('CC, porque recibe una copia visible para el destinatario', 'Correcto.'),
  [('CCO, porque así el ciudadano no ve que el jefe recibió el mensaje', 'El caso pide que el ciudadano lo sepa.'),
   ('Para, junto con el ciudadano, como destinatario principal', 'El jefe no es el destinatario principal.'),
   ('el asunto del mensaje, para que quede registrado', 'El asunto no envía copias.')],
  'Correo electrónico: CC y CCO', lib='', d=1, b=2, f='contrastado', r='CC: copia visible. CCO: copia oculta.'),
MQ('M10q33', 'El auxiliar de la División Gestión Humana tiene abierto en su pantalla un archivo con datos personales de los servidores. Debe ir a otra oficina por diez minutos.', 'Antes de levantarse, debe',
  ('bloquear el equipo con la tecla Windows + L', 'Correcto. Seguridad de la información.'),
  [('minimizar el archivo para que no se vea en pantalla', 'Cualquiera puede abrirlo.'),
   ('apagar la pantalla con el botón del monitor', 'El equipo queda accesible.'),
   ('pedirle al compañero de al lado que vigile el equipo', 'No es una medida de seguridad.')],
  'Seguridad de la información', lib='', d=1, b=1, f='mejor', r='Al levantarse: bloquear (Windows + L).'),
MQ('M10q34', 'Un compañero de la Procuraduría Provincial de Ibagué guarda los informes de la dependencia en una memoria USB personal y en su correo de Gmail, «para trabajar desde la casa».', 'Lo adecuado es',
  ('guardar los documentos en los repositorios y carpetas institucionales, no en medios ni cuentas personales', 'Correcto. Seguridad de la información.'),
  [('seguir así, siempre que la memoria USB tenga una contraseña', 'Sigue siendo un medio personal.'),
   ('enviar los informes a su correo personal solo cuando no tengan datos reservados', 'Los documentos de trabajo van en canales institucionales.'),
   ('guardar una copia en la USB y otra en el escritorio del computador de la oficina', 'No es un repositorio institucional.')],
  'Seguridad de la información', lib='', d=1, b=3, f='mejor', r='Documentos de trabajo: repositorios institucionales.'),
]

EX = {
'M10q13': '''**La regla.** `SUMA` suma los valores de un rango; `CONTAR` cuenta cuántas celdas tienen números; `PROMEDIO` calcula la media.

**Paso a paso.**
1. Haga clic en la celda donde quiere el total (por ejemplo, C50).
2. Escriba `=SUMA(C2:C49)` y presione Enter.
3. Atajo: seleccione C50 y presione **Alt + =** (Autosuma); Excel propone el rango.

**Interpretación.** El jefe pregunta «cuántos folios en total», no «cuántos expedientes»: por eso se suma.

**Las trampas.** `CONTAR` daría 48 (expedientes). `PROMEDIO` daría folios por expediente. `CONTAR.SI(...;">0")` cuenta expedientes con folios.''',
'M10q14': '''**La regla.** `SUMAR.SI(rango_criterio; criterio; rango_suma)` suma solo los valores que cumplen una condición.

**Paso a paso.**
1. En una celda vacía escriba `=SUMAR.SI(B2:B300;"Aseo";D2:D300)`.
2. B2:B300 es donde se busca el criterio («Aseo»); D2:D300 es lo que se suma.
3. Mejor práctica: escriba «Aseo» en una celda (por ejemplo, G1) y use `=SUMAR.SI(B2:B300;G1;D2:D300)`, para cambiar de categoría sin tocar la fórmula.

**Las trampas.** `CONTAR.SI` cuenta cuántas compras; `SUMA` no acepta condiciones; invertir los rangos suma la columna de textos y da 0.''',
'M10q15': '''**La regla.** `=SI(prueba_lógica; valor_si_verdadero; valor_si_falso)`. `HOY()` devuelve la fecha actual y se actualiza cada día.

**Paso a paso.**
1. En G2: `=SI(F2<HOY();"Vencida";"En término")`.
2. Si la fecha de vencimiento es **menor** que hoy, ya pasó: «Vencida».
3. Copie la fórmula hacia abajo (doble clic en el cuadro de la esquina inferior derecha de G2).
4. Si quiere marcar también lo que vence hoy: `=SI(F2<HOY();"Vencida";SI(F2=HOY();"Vence hoy";"En término"))`.

**Las trampas.** Invertir el signo; usar `HOY()` sin comparar; `CONTAR.SI` no evalúa fechas fila por fila.''',
'M10q16': '''**La regla.** `DIAS.LAB(fecha_inicial; fecha_final; festivos)` cuenta los **días hábiles** entre dos fechas, sin sábados, domingos ni los festivos indicados. `DIA.LAB(fecha; días; festivos)` hace lo contrario: devuelve la fecha que resulta de sumar días hábiles.

**Paso a paso.**
1. Cree en otra hoja la lista de festivos y nómbrela «Festivos» (seleccione el rango y escriba el nombre en el cuadro de nombres).
2. En D2: `=DIAS.LAB(B2;C2;Festivos)`.
3. Ojo: DIAS.LAB cuenta el día inicial; si el término se cuenta desde el día siguiente a la radicación, reste 1: `=DIAS.LAB(B2;C2;Festivos)-1`.

**Las trampas.** `C2-B2` da días calendario; `DIA.LAB` devuelve una fecha; `DIAS` da días calendario.''',
'M10q17': '''**La regla.** `CONTAR.SI.CONJUNTO(rango1; criterio1; rango2; criterio2; …)` cuenta las filas que cumplen **todas** las condiciones.

**Paso a paso.**
1. Escriba `=CONTAR.SI.CONJUNTO(B2:B500;"División Financiera";E2:E500;"Vencida")`.
2. Los rangos deben tener el mismo tamaño (2 a 500 en ambos).
3. Para una tabla por dependencia: ponga los nombres en una columna (H2:H6) y use `=CONTAR.SI.CONJUNTO($B$2:$B$500;H2;$E$2:$E$500;"Vencida")`, copiándola hacia abajo con los rangos fijos ($).

**Las trampas.** `CONTAR.SI` con una sola condición da un número que no responde la pregunta. No se puede sumar texto.''',
'M10q18': '''**La regla.** La **validación de datos** restringe lo que se puede escribir en una celda; con una **lista**, el usuario elige de un menú desplegable.

**Paso a paso.**
1. Seleccione la columna de estado (por ejemplo, E2:E500).
2. Datos → **Validación de datos** → Permitir: **Lista**.
3. En Origen escriba: `Recibida;En trámite;Respondida;Vencida` (o señale un rango con esos valores).
4. En «Mensaje de error» explique qué valores se aceptan.

**Interpretación.** Si los datos se escriben igual, `CONTAR.SI` y las tablas dinámicas funcionan bien.

**Las trampas.** El formato condicional solo marca; proteger la columna impide actualizarla; la tabla dinámica no corrige la captura.''',
'M10q19': '''**La regla.** **Inmovilizar paneles** mantiene visibles filas o columnas mientras se desplaza por la hoja.

**Paso a paso.**
1. Vista → **Inmovilizar** → **Inmovilizar fila superior**.
2. Si además quiere fijar la columna A (placas): seleccione la celda B2 y elija **Inmovilizar paneles**: quedan fijas la fila 1 y la columna A.
3. Para quitarlo: Vista → Inmovilizar → Movilizar paneles.

**Las trampas.** Ordenar cambia el orden de las filas; combinar y centrar es formato; proteger hoja impide cambios, pero no fija los títulos.''',
'M10q20': '''**La regla.** El **filtro** muestra solo las filas que cumplen un criterio y oculta temporalmente las demás, sin borrarlas.

**Paso a paso.**
1. Haga clic en cualquier celda de la tabla.
2. Datos → **Filtro** (o Ctrl + Shift + L). Aparecen flechas en los títulos.
3. En la flecha de «Estado», desmarque todo y marque «Vencida».
4. Para ver todo otra vez: Datos → Borrar.

**Interpretación.** El filtro sirve para revisar, imprimir o copiar solo una parte de los datos.

**Las trampas.** Borrar filas pierde información; ordenar no oculta; `CONTAR.SI` da un número, no una vista.''',
'M10q21': '''**La regla.** **Quitar duplicados** elimina las filas que repiten los valores de las columnas elegidas.

**Paso a paso.**
1. Haga una copia de la hoja antes (por seguridad).
2. Seleccione la tabla. Datos → **Quitar duplicados**.
3. Marque solo la columna del **radicado** (si marca todas, solo quita filas idénticas en todo).
4. Excel informa cuántos duplicados quitó.
5. Para revisar antes de eliminar: Inicio → Formato condicional → Reglas para resaltar celdas → **Valores duplicados**.

**Las trampas.** Reemplazar con vacío deja filas rotas; resaltar no elimina; ordenar no elimina.''',
'M10q22': '''**La regla.** El operador `&` une textos (también sirve `CONCATENAR` o `CONCAT`). Un espacio se escribe como texto entre comillas: `" "`.

**Paso a paso.**
1. En D2: `=B2&" "&C2` → «Ana Gómez».
2. Equivalente: `=CONCATENAR(B2;" ";C2)`.
3. Si hay espacios sobrantes en los datos: `=ESPACIOS(B2)&" "&ESPACIOS(C2)`.
4. Copie hacia abajo.

**Las trampas.** `+` intenta sumar y da error con textos; `B2&C2` pega sin espacio; `SUMA` no une textos.''',
'M10q23': '''**La regla.** Con el último argumento en **FALSO**, `BUSCARV` busca la **coincidencia exacta**; si no la encuentra, devuelve **#N/A**.

**Cómo revisarlo.**
1. Compare las dos celdas con `=A15=Inventario!A20` (la fila donde está la placa): si da FALSO, no son iguales.
2. Espacios de más: use `=ESPACIOS(A15)` o Buscar y reemplazar el espacio.
3. Texto contra número: una placa «00123» guardada como texto no coincide con 123 como número. Uniforme con `=TEXTO(A15;"00000")` o Datos → Texto en columnas.
4. Para mostrar un mensaje: `=SI.ERROR(BUSCARV(A2;Inventario!A:D;3;FALSO);"No encontrada")`.

**Las trampas.** VERDADERO es coincidencia aproximada y puede traer el responsable equivocado.''',
'M10q24': '''**La regla.** Para **comparar cantidades entre categorías** (meses, dependencias), el gráfico más claro es el de **columnas**.

**Paso a paso.**
1. Prepare una tabla: meses en A2:A4 y cantidades en B2:B4 (puede calcularlas con `=CONTAR.SI.CONJUNTO`).
2. Seleccione A1:B4.
3. Insertar → **Gráficos** → Columna agrupada.
4. Agregue título («Quejas por mes, primer trimestre 2026») y etiquetas de datos (signo + del gráfico).
5. Cópielo al informe de Word con Pegar → Imagen o vinculado.

**Las trampas.** Las barras de datos del formato condicional son útiles dentro de la tabla, pero no reemplazan el gráfico del informe.''',
'M10q25': '''**La regla.** Por defecto todas las celdas están «bloqueadas», pero el bloqueo solo actúa cuando se **protege la hoja**.

**Paso a paso.**
1. Seleccione las columnas donde sí se debe escribir (datos).
2. Clic derecho → Formato de celdas → pestaña **Proteger** → desmarque **Bloqueada**.
3. Revisar → **Proteger hoja** → (opcional) contraseña → Aceptar.
4. Resultado: se puede escribir en los datos, pero no se pueden borrar ni cambiar las fórmulas.

**Las trampas.** Ocultar columnas no las protege; el PDF impide toda edición; el color no protege nada.''',
'M10q26': '''**La regla.** **Control de cambios** registra lo que se agrega, borra o modifica, con el nombre de quien lo hizo; los **comentarios** permiten explicar por qué.

**Paso a paso.**
1. Revisar → **Control de cambios** (Ctrl + Shift + E).
2. Edite el texto: lo borrado aparece tachado y lo nuevo subrayado o en color.
3. Seleccione un fragmento → Revisar → **Nuevo comentario** para explicar.
4. El auxiliar luego usa **Aceptar** o **Rechazar** en cada cambio.

**Las trampas.** Resaltar no muestra lo borrado; el encabezado no sirve para esto; comparar a ojo es impreciso (si ya hay dos versiones, existe Revisar → Comparar).''',
'M10q27': '''**La regla.** La **tabla de contenido** automática se construye con los títulos que tienen **estilos de título** (Título 1, Título 2…), y no se actualiza sola al agregar contenido.

**Paso a paso.**
1. Verifique que los capítulos nuevos tengan el estilo **Título 1** (Inicio → Estilos).
2. Haga clic en la tabla de contenido → clic derecho → **Actualizar campo** → **Actualizar toda la tabla**.
3. También: Referencias → Actualizar tabla.

**Las trampas.** Escribirla a mano pierde la actualización; la negrita no es un estilo de título; el PDF no actualiza nada (actualice antes de exportar).''',
'M10q28': '''**La regla.** El **encabezado** y el **pie de página** se repiten en todas las páginas de la sección.

**Paso a paso.**
1. Insertar → **Encabezado** → En blanco. Inserte el logo (Insertar → Imágenes).
2. Insertar → **Número de página** → Final de página → elija un formato.
3. Doble clic en el cuerpo del documento para salir.
4. Si una portada no debe llevar número: en Encabezado y pie, marque «Primera página diferente».

**Las trampas.** Copiar y numerar a mano se desordena al editar; las viñetas no numeran páginas; los saltos de página no agregan nada.''',
'M10q29': '''**La regla.** El **PDF** conserva el formato en cualquier equipo y dificulta la modificación del texto.

**Paso a paso.**
1. Archivo → **Exportar** → Crear documento PDF (o Archivo → Guardar como → tipo PDF).
2. Revise el PDF antes de enviarlo (márgenes, firma, anexos).
3. Adjunte el PDF al correo institucional, con un asunto claro.

**Interpretación.** El .docx puede verse distinto según la versión de Word o las fuentes instaladas.

**Las trampas.** La negrita no fija el formato; pegar el texto en el correo pierde el formato oficial; una foto no es un documento.''',
'M10q30': '''**La regla.** Word continúa la numeración de una lista anterior si las considera parte de la misma lista. Se corrige desde el propio número.

**Paso a paso.**
1. Haga clic derecho sobre el número **4**.
2. Elija **Reiniciar en 1**.
3. Si pasa lo contrario (quiere que siga), elija **Continuar numeración**.
4. Otra vía: Inicio → Numeración → Establecer valor de numeración.

**Las trampas.** Numerar a mano pierde el ajuste automático; el salto de sección no reinicia listas; alternar viñetas y números no siempre funciona.''',
'M10q31': '''**La regla.** **Buscar y reemplazar** (Ctrl + H) cambia todas las apariciones de un texto por otro.

**Paso a paso.**
1. Ctrl + H.
2. Buscar: `División de Personal`. Reemplazar con: `División de Gestión Humana`.
3. Pulse **Reemplazar todos**; Word informa cuántos cambios hizo (87).
4. Revise un par de apariciones: en «Más >>» puede marcar «Coincidir mayúsculas y minúsculas».

**Las trampas.** Ctrl + F solo busca; el control de cambios registra, no reemplaza; Ctrl + Z deshace la última acción.''',
'M10q32': '''**La regla.** En el correo, **CC** (con copia) envía una copia **visible**: todos ven quién la recibió. **CCO** (copia oculta) envía una copia que los demás **no ven**.

**Interpretación.** Es el caso contrastado de M10q05: allí se usaba CCO para que muchos ciudadanos no vieran los correos de los demás (protección de datos). Aquí se quiere que el ciudadano sepa que el jefe recibió el mensaje.

**Paso a paso.** En el campo **CC** escriba el correo del jefe; en **Para**, el del ciudadano.

**Las trampas.** CCO oculta; poner al jefe en «Para» lo vuelve destinatario principal; el asunto no envía copias.''',
'M10q33': '''**La regla.** Al dejar el puesto, el equipo se **bloquea** para que nadie pueda ver ni usar la sesión. Atajo: **Windows + L**. Para volver se requiere la contraseña.

**Interpretación.** Los datos personales de los servidores son información protegida (Ley 1581 de 2012). Diez minutos bastan para que alguien vea, copie o envíe información.

**En este caso.** Bloquea el equipo antes de levantarse.

**Las trampas.** Minimizar o apagar el monitor deja la sesión abierta; pedir a un compañero que vigile no es un control de seguridad.''',
'M10q34': '''**La regla.** Los documentos de trabajo se guardan en los **repositorios y carpetas institucionales**, no en memorias USB personales ni en correos personales. Son documentos públicos, propiedad del Estado, y pueden contener información protegida.

**Interpretación.** Una USB se pierde con facilidad y una cuenta personal está fuera del control de la entidad. Si se necesita trabajo remoto, se usan las herramientas institucionales autorizadas.

**En este caso.** El compañero debe pasar los informes a la carpeta institucional y borrar las copias personales.

**Las trampas.** Una contraseña en la USB no la vuelve institucional; «sin datos reservados» no autoriza el correo personal; el escritorio del computador no es un repositorio.''',
}
