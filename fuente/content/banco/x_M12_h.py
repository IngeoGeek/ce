# -*- coding: utf-8 -*-
"""Banco v1.7 · M12 Control de asuntos, términos y soportes. Casos de dificultad 3 (q41-q44).
CPACA arts. 12, 14 y 30 (Ley 1437 de 2011 y Ley 1755 de 2015), leídos en el normograma de la Procuraduría;
Ley 4 de 1913, art. 62 (Gestor Normativo de Función Pública). Fechas de 2027 con festivos, calculadas con Python."""
from _h import MQ

QS = [
MQ('M12q41', "El martes 3 de agosto de 2027 un ciudadano pide en la Procuraduría Provincial de Girardot copia de un expediente de vigilancia ya archivado. Por un error de reparto, nadie le responde dentro del término. El auxiliar lo detecta en su tablero y el jefe le pide calcular hasta qué día tiene la dependencia para entregar las copias. El sábado 7 y el lunes 16 de agosto de 2027 son festivos.",
   "Si la petición no se respondió en su término y se entiende aceptada, el último día que tiene la dependencia para entregar las copias es el",
  ("lunes 23 de agosto de 2027, tres días hábiles después del vencimiento del miércoles 18, en que la solicitud se entendió aceptada", "10 hábiles hasta el 18 (sin el 16) y 3 hábiles más: 19, 20 y 23."),
  [("viernes 20 de agosto de 2027, porque el término de diez días venció el martes 17 y a partir de allí corren los tres días hábiles", "Olvida el festivo del lunes 16, que corre el vencimiento al miércoles 18."),
   ("sábado 21 de agosto de 2027, porque los tres días para entregar las copias se cuentan en calendario, desde el día del vencimiento", "Los plazos de días en la ley son hábiles: Ley 4 de 1913, art. 62."),
   ("miércoles 18 de agosto de 2027, porque ese día vence el término y, aceptada la solicitud, ya no queda ningún plazo adicional", "Confunde el vencimiento con la entrega: la ley da tres días más.")],
  'CPACA, art. 14, num. 1 (Ley 1755 de 2015); Ley 4 de 1913, art. 62', lib='L1755', d=3, b=4, f='calculo',
  r='Documentos: 10 días hábiles; sin respuesta, se entiende aceptada y las copias se entregan en los 3 días siguientes.'),

MQ('M12q42', "El jueves 4 de noviembre de 2027, la profesional que adelanta una actuación administrativa en una procuraduría regional advierte que su primo hermano es el apoderado de una de las partes. El lunes 8 de noviembre envía la actuación, con escrito motivado, a su superior, que la recibe ese mismo día. El auxiliar debe registrar en el tablero la fecha límite para que el superior decida. El lunes 15 de noviembre de 2027 es festivo.",
   "Según los plazos del artículo 12 del CPACA para tramitar un impedimento, la fecha límite que el auxiliar debe registrar es el",
  ("martes 23 de noviembre de 2027, diez días hábiles contados desde el día siguiente al recibo, sin el festivo del lunes 15", "Del 9 al 23: diez hábiles, saltando el 15."),
  [("viernes 19 de noviembre de 2027, porque los diez días para decidir se cuentan desde que la servidora conoció el impedimento", "Se cuentan desde el recibo por el superior, no desde el conocimiento."),
   ("lunes 22 de noviembre de 2027, porque son diez días hábiles contados desde el recibo, de martes a lunes, y no hay festivos en ese lapso", "El lunes 15 de noviembre es festivo y no se cuenta."),
   ("jueves 18 de noviembre de 2027, porque el superior tiene diez días calendario desde que recibe la actuación para decidir de plano", "Los plazos de días son hábiles (Ley 4 de 1913, art. 62).")],
  'Ley 1437 de 2011, art. 12; Ley 4 de 1913, art. 62', lib='L1437', d=3, b=4, f='calculo',
  r='Impedimento: 3 días para enviarlo al superior y 10 días desde su recibo para decidir de plano.'),

MQ('M12q43', "Es miércoles 13 de octubre de 2027. En el tablero de la Procuraduría Provincial de Honda hay tres asuntos sin responder: una petición de información que hizo una alcaldía el lunes 4 de octubre, una petición de copias de un ciudadano del martes 5 de octubre y una consulta de un concejal sobre las funciones del personero, radicada el miércoles 8 de septiembre. El lunes 18 de octubre de 2027 es festivo.",
   "Para que no se venza ningún término, el orden correcto de atención según la fecha de vencimiento de cada asunto es",
  ("alcaldía (martes 19), copias (miércoles 20) y consulta (jueves 21 de octubre), porque cada asunto tiene su propio término legal", "Alcaldía: 10 días (art. 30). Copias: 10. Consulta: 30."),
  [("copias (miércoles 20), consulta (jueves 21) y alcaldía (martes 26 de octubre), porque la petición de una autoridad tiene 15 días", "La petición de información entre autoridades se resuelve en 10 días."),
   ("consulta, alcaldía y copias, porque los asuntos se atienden en estricto orden de radicación y la consulta es la más antigua", "El orden de radicación no muestra cuál vence primero."),
   ("alcaldía (lunes 18), copias (martes 19) y consulta (miércoles 20 de octubre), contando diez y treinta días hábiles desde la radicación", "Olvida el festivo del lunes 18 de octubre.")],
  'CPACA, arts. 14, nums. 1 y 2, y 30 (Ley 1755 de 2015)', lib='L1755', d=3, b=4, f='calculo',
  r='Entre autoridades: 10 días. Documentos e información: 10. Consultas: 30. General: 15.'),

MQ('M12q44', "El auxiliar de la Procuraduría Regional del Meta lleva el tablero de control en Excel. Los datos van de A2 a H60, una fila por asunto, y en la columna G calcula los días hábiles que le quedan a cada petición. Quiere que toda la fila de un asunto se pinte de rojo cuando en su columna G queden dos días o menos, sin hacer una regla por cada fila. Un compañero le sugiere varias formas de hacerlo.",
   "En Formato condicional, con la opción de usar una fórmula para dar formato, la manera correcta de lograrlo es",
  ("seleccionar A2:H60 y crear una sola regla con la fórmula =$G2<=2, que fija la columna G y deja libre la fila de cada asunto", "La columna fija y la fila relativa evalúan cada fila contra su propia G."),
  [("seleccionar A2:H60 y crear una regla con la fórmula =$G$2<=2, para que la referencia no se mueva al aplicarla a todas las filas", "Con la fila fija, todas las filas miran solo G2."),
   ("seleccionar A2:H60 y crear una regla con la fórmula =G2<=2, porque Excel ajusta solo la referencia a la columna de días", "Sin $ la columna también se desplaza: en la columna A miraría G, en la B miraría H."),
   ("seleccionar G2:G60 y usar Resaltar reglas de celdas, Menor que 3, porque así la regla se aplica a toda la fila del asunto", "Esa regla solo pinta la celda de la columna G, no la fila.")],
  'Excel: formato condicional con fórmula y referencias mixtas', lib='', d=3, b=4, f='calculo',
  r='Fila completa: seleccionar el rango y usar =$G2 (columna fija, fila libre).'),
]

EX = {
'M12q41': """**La regla.** El artículo 14, numeral 1, del CPACA (sustituido por la Ley 1755 de 2015) dispone que las peticiones de documentos y de información se resuelven dentro de los diez días siguientes a su recepción. Si en ese lapso no hay respuesta, la solicitud se entiende aceptada para todos los efectos legales, la administración ya no puede negar la entrega y las copias se entregan dentro de los tres días siguientes. El artículo 62 de la Ley 4 de 1913 dice que en los plazos de días que señalan las leyes se suprimen los feriados.

**Interpretación.** Hay dos plazos encadenados: diez días hábiles para responder y, vencidos sin respuesta, tres días hábiles más para entregar.

**Paso a paso.**
1. Radicación: martes 3 de agosto. Se cuenta desde el miércoles 4.
2. Diez hábiles: 4, 5, 6, 9, 10, 11, 12, 13, 17 y 18 de agosto (el sábado 7 y el lunes 16 son festivos). Vence el miércoles 18.
3. Tres hábiles más: jueves 19, viernes 20 y lunes 23.

**En este caso.** La dependencia debe entregar las copias a más tardar el lunes 23 de agosto de 2027, sin poder negarlas.

**Las trampas.** Olvidar el festivo del 16 adelanta todo un día (viernes 20). Contar los tres días en calendario da el sábado 21. Creer que la aceptación no deja plazo confunde el vencimiento con la entrega.""",
'M12q42': """**La regla.** El artículo 12 del CPACA ordena que, en caso de impedimento, el servidor envíe la actuación con escrito motivado al superior dentro de los tres días siguientes a su conocimiento, y que la autoridad competente decida de plano dentro de los diez días siguientes a la fecha de su recibo. La actuación se suspende desde la manifestación del impedimento hasta que se decida. Por el artículo 62 de la Ley 4 de 1913, los plazos de días excluyen los feriados.

**Interpretación.** Son dos plazos distintos, con puntos de partida distintos: el del servidor corre desde que conoce la causal; el del superior, desde que recibe la actuación.

**Paso a paso.**
1. Conocimiento: jueves 4 de noviembre. El envío del lunes 8 está dentro de los tres días (viernes 5, lunes 8 y martes 9).
2. Recibo del superior: lunes 8. Se cuenta desde el martes 9.
3. Diez hábiles: 9, 10, 11, 12, 16, 17, 18, 19, 22 y 23 (el lunes 15 es festivo).

**En este caso.** El auxiliar registra como fecha límite el martes 23 de noviembre de 2027. El parentesco en cuarto grado de consanguinidad es causal (art. 11, num. 1).

**Las trampas.** Contar desde el conocimiento da el viernes 19. Olvidar el festivo da el lunes 22. Contar en calendario da el jueves 18.""",
'M12q43': """**La regla.** El artículo 14 del CPACA fija diez días para las peticiones de documentos y de información (num. 1) y treinta días para las consultas (num. 2). El artículo 30 dice que cuando una autoridad formula a otra una petición de información o de documentos, esta debe resolverla en un término no mayor de diez días. Los días son hábiles (Ley 4 de 1913, art. 62).

**Interpretación.** Un tablero bien llevado no ordena por fecha de radicación sino por fecha de vencimiento, y para eso cada asunto debe tener bien clasificado su término.

**Paso a paso.**
1. Alcaldía, lunes 4 de octubre, 10 días: del 5 al 19, sin el festivo del lunes 18. Vence el martes 19.
2. Copias, martes 5 de octubre, 10 días: vence el miércoles 20.
3. Consulta, miércoles 8 de septiembre, 30 días: vence el jueves 21 de octubre.

**En este caso.** El orden es alcaldía, copias y consulta, aunque la consulta sea la más antigua.

**Las trampas.** Darle a la alcaldía el término general de 15 días la manda al martes 26 y deja vencer su término. Atender por orden de radicación pone primero lo que vence de último. Olvidar el festivo del 18 de octubre adelanta todas las fechas.""",
'M12q44': """**La regla.** En Excel, el formato condicional con la opción «Utilice una fórmula que determine las celdas para aplicar formato» evalúa la fórmula escrita para la celda activa (la primera del rango, A2) y la copia a las demás celdas del rango, ajustando las referencias relativas. El signo $ fija la columna o la fila que lo lleva.

**Interpretación.** Para pintar filas completas según una columna, la referencia debe ser mixta: columna fija ($G) y fila libre (2). Así, cada celda de la fila 10, sea A10 o H10, evalúa G10.

**Paso a paso.**
1. Seleccionar A2:H60, con A2 como celda activa.
2. Inicio → Formato condicional → Nueva regla → Utilice una fórmula…
3. Escribir =$G2<=2 y elegir el relleno rojo.
4. Aceptar y revisar una fila con G igual a 1 y otra con G igual a 5.

**En este caso.** Con =$G2<=2 el auxiliar crea una sola regla y cada fila se pinta según sus propios días restantes.

**Las trampas.** =$G$2<=2 fija también la fila: todo el tablero se pinta o no según el primer asunto. =G2<=2 deja libre la columna: en la columna B la regla mira H, en la C mira I. Resaltar reglas de celdas sobre G2:G60 solo colorea la celda de los días, no la fila.""",
}
