# -*- coding: utf-8 -*-
"""Banco v1.5 · M10 Herramientas ofimáticas. Casos propios en estilo calibrado (q58-q61).
Comportamiento de funciones y menús de Microsoft 365 en español; cálculos comprobados con Python."""
from _h import MQ

QS = [
MQ('M10q58', 'La auxiliar de la Procuraduría Provincial de Cáqueza recibe de tres dependencias una lista de 300 peticionarios en Excel. Los nombres vienen escritos de formas distintas: «ANA MARÍA PÉREZ», «ana maría pérez» y «Ana maría PÉREZ». Para el informe necesita que todos queden con la primera letra de cada palabra en mayúscula y las demás en minúscula.',
   'Atendiendo a las funciones de texto que ofrece Microsoft Excel 365, la fórmula más adecuada para la celda auxiliar es',
  ('=NOMPROPIO(A2), que pone en mayúscula la primera letra de cada palabra y deja las demás letras en minúscula', 'NOMPROPIO normaliza nombres propios.'),
  [('=MAYUSC(A2), que deja en mayúscula solo la primera letra de cada palabra del nombre y pasa las demás a minúscula', 'MAYUSC convierte todo el texto a mayúsculas.'),
   ('=MINUSC(A2), que corrige automáticamente las letras iniciales de los nombres y apellidos según las reglas de ortografía', 'MINUSC convierte todo a minúsculas.'),
   ('=ESPACIOS(A2), que además de quitar los espacios sobrantes ajusta las mayúsculas y minúsculas de cada palabra', 'ESPACIOS solo quita espacios; no cambia mayúsculas.')],
  'Microsoft Excel 365: función NOMPROPIO', d=1, b=3, f='mejor',
  r='Nombres con la inicial en mayúscula: NOMPROPIO. Todo en mayúscula: MAYUSC.'),

MQ('M10q59', 'Los radicados de la Procuraduría Regional del Quindío tienen el formato «E-2027-004512»: una letra, un guion, el año de cuatro cifras, otro guion y un consecutivo de seis cifras. El auxiliar tiene los radicados en la columna A y necesita, en la columna B, solo el año de cada uno para hacer un conteo por vigencia.',
   'Atendiendo al funcionamiento de las funciones de texto de Microsoft Excel 365, la fórmula que devuelve el año en la celda B2 es',
  ('=EXTRAE(A2;3;4), porque toma cuatro caracteres a partir del tercero, que son los del año', 'Posiciones 3 a 6 de «E-2027-004512»: 2027.'),
  [('=IZQUIERDA(A2;4), porque toma los cuatro primeros caracteres del radicado, que corresponden al año', 'Devuelve «E-20».'),
   ('=DERECHA(A2;4), porque toma los cuatro últimos caracteres del radicado, que corresponden al año', 'Devuelve «4512», parte del consecutivo.'),
   ('=EXTRAE(A2;4;3), porque toma tres caracteres a partir del cuarto, que son los que identifican el año', 'Devuelve «027»: le falta el primer dígito.')],
  'Microsoft Excel 365: funciones EXTRAE, IZQUIERDA y DERECHA', d=2, b=3, f='calculo',
  r='EXTRAE(texto; posición inicial; número de caracteres).'),

MQ('M10q60', 'Un informe en Word de la Procuraduría Provincial de La Dorada pasó por tres revisores, que dejaron comentarios internos y marcas de control de cambios. El jefe aprobó el texto final y pide enviarlo por correo a una alcaldía, pero sin que viajen los comentarios, las revisiones ni los datos personales del archivo.',
   'Atendiendo a las herramientas de Microsoft Word 365, el procedimiento más adecuado antes de enviar el archivo es',
  ('aceptar o rechazar los cambios y usar Archivo > Información > Comprobar si hay problemas > Inspeccionar documento para quitar lo oculto', 'El inspector busca y quita comentarios, revisiones y propiedades del documento.'),
  [('cambiar a la vista Sin marcas y guardar, porque esa vista elimina del archivo los comentarios y las revisiones de todos los revisores', 'La vista solo oculta las marcas en pantalla; siguen en el archivo.'),
   ('poner los comentarios en letra blanca para que no se vean, porque así el archivo conserva el formato sin mostrar el texto interno', 'El texto sigue en el archivo y cualquiera puede verlo.'),
   ('proteger el documento con una contraseña de apertura, porque así la alcaldía no podrá ver los comentarios internos ni las revisiones', 'Con la contraseña, quien abre el archivo ve todo su contenido.')],
  'Microsoft Word 365: control de cambios e Inspeccionar documento', d=2, b=3, f='mejor',
  r='Antes de enviar fuera: resolver cambios e inspeccionar el documento.'),

MQ('M10q61', 'En la hoja de control de peticiones de la Procuraduría Provincial de Puerto Berrío, la columna C (C2:C200) tiene la fecha de radicación de las peticiones que siguen pendientes. El jefe pregunta cuál es la petición pendiente más antigua, para revisarla primero. El auxiliar quiere obtener esa fecha con una sola fórmula.',
   'Atendiendo a la forma en que Microsoft Excel 365 maneja las fechas, la fórmula que devuelve la fecha de la petición pendiente más antigua es',
  ('=MIN(C2:C200), porque Excel guarda las fechas como números y la fecha más antigua es la de menor valor', 'Fecha más antigua = número de serie menor.'),
  [('=MAX(C2:C200), porque Excel guarda las fechas como números y la fecha más antigua es la de mayor valor', 'MAX devuelve la fecha más reciente.'),
   ('=CONTAR(C2:C200), porque cuenta los días transcurridos desde la primera fecha registrada en la columna', 'CONTAR cuenta celdas con números, no días.'),
   ('=HOY()-C2, porque resta la fecha de hoy menos la primera fila, que siempre es la más antigua', 'La primera fila no es necesariamente la más antigua.')],
  'Microsoft Excel 365: funciones MIN y MAX con fechas', d=1, b=3, f='calculo',
  r='Fecha más antigua: MIN. Más reciente: MAX.'),
]

EX = {
'M10q58': "**La regla.** En Excel, NOMPROPIO convierte en mayúscula la primera letra de cada palabra y en minúscula las demás; MAYUSC pasa todo a mayúsculas, MINUSC todo a minúsculas y ESPACIOS quita los espacios sobrantes sin tocar las letras. **Interpretación.** Para normalizar nombres de personas se usa NOMPROPIO en una columna auxiliar y luego se copian los resultados como valores. **Paso a paso.** En B2 escriba =NOMPROPIO(A2), arrastre hasta la fila 301, copie la columna B y use Pegado especial > Valores. Si además hay espacios dobles, combine: =NOMPROPIO(ESPACIOS(A2)). **En este caso.** «ANA MARÍA PÉREZ» queda «Ana María Pérez». **Las trampas.** Atribuir a MAYUSC o MINUSC lo que hace NOMPROPIO; creer que ESPACIOS cambia mayúsculas.",
'M10q59': "**La regla.** EXTRAE(texto; posición inicial; número de caracteres) devuelve una parte del texto; IZQUIERDA y DERECHA toman caracteres desde el inicio o desde el final. **Interpretación.** Para sacar el año hay que contar posiciones: en «E-2027-004512», la E es la 1, el guion la 2, y el año ocupa las posiciones 3 a 6. **Paso a paso.** En B2 escriba =EXTRAE(A2;3;4) y arrastre. Si necesita el año como número para operar, use =VALOR(EXTRAE(A2;3;4)). **En este caso.** El resultado es 2027. **Las trampas.** IZQUIERDA(A2;4) devuelve «E-20»; DERECHA(A2;4), «4512»; EXTRAE(A2;4;3), «027».",
'M10q60': "**La regla.** En Word, las vistas de marcas (Todas las marcas, Sin marcas) solo cambian lo que se ve en pantalla; los comentarios y las revisiones siguen en el archivo hasta que se aceptan, rechazan o eliminan. El inspector de documentos (Archivo > Información > Comprobar si hay problemas > Inspeccionar documento) busca y quita comentarios, revisiones, propiedades y datos personales. **Interpretación.** Antes de enviar fuera de la entidad, primero se resuelven los cambios y luego se inspecciona el archivo. **Paso a paso.** Revisar > Aceptar todos los cambios (o rechazar los que no van), eliminar los comentarios, y después ejecutar el inspector. **En este caso.** Así el archivo viaja limpio. **Las trampas.** Confiar en la vista Sin marcas; ocultar con letra blanca; creer que la contraseña oculta lo interno.",
'M10q61': "**La regla.** Excel guarda cada fecha como un número de serie: cuanto más antigua la fecha, menor el número. Por eso MIN devuelve la fecha más antigua de un rango y MAX la más reciente. **Interpretación.** Para encontrar lo pendiente más antiguo no hace falta ordenar: basta con MIN sobre la columna de fechas; si la celda muestra un número, se le da formato de fecha. **Paso a paso.** En una celda libre escriba =MIN(C2:C200) y aplique Inicio > Formato de número > Fecha corta. Para ubicar la fila puede usar BUSCARX con ese valor. **En este caso.** El auxiliar obtiene la fecha de la petición más antigua. **Las trampas.** Usar MAX; confundir CONTAR con un cálculo de días; suponer que la primera fila es la más antigua.",
}
