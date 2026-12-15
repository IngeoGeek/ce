# -*- coding: utf-8 -*-
"""Banco v1.5 · M16 Procedimiento administrativo. Casos propios en estilo calibrado (q63-q64).
Ley 1437 de 2011 (CPACA), arts. 9, 76 y 87, verificados en el normograma de la Procuraduría (apps.procuraduria.gov.co).
Fechas de 2027 calculadas con el calendario de festivos (1 de mayo y 10 de mayo)."""
from _h import MQ

QS = [
MQ('M16q63', 'Una alcaldía notifica personalmente el martes 20 de abril de 2027 una resolución que impone una multa a un comerciante y le indica que contra ella proceden los recursos de reposición y apelación. El comerciante no interpone ningún recurso ni renuncia a ellos. El tesorero quiere iniciar el cobro el jueves 29 de abril, y la Procuraduría Provincial revisa la fecha.',
   'De acuerdo con las reglas del CPACA sobre la firmeza de los actos y teniendo en cuenta los festivos, la resolución queda en firme',
  ('el miércoles 5 de mayo, el día siguiente al vencimiento de los diez días hábiles para recurrir, que terminan el martes 4 de mayo', 'Ley 1437 de 2011, arts. 76 y 87, num. 3.'),
  [('el miércoles 21 de abril, el día siguiente a la notificación personal, porque el comerciante no manifestó que fuera a recurrir', 'Esa regla es para los actos contra los que no procede recurso.'),
   ('el viernes 30 de abril, porque los diez días para recurrir se cuentan de forma calendario desde el día de la notificación personal', 'Se cuentan días hábiles, desde el día siguiente.'),
   ('el martes 4 de mayo, porque el acto queda en firme el mismo último día del término que la ley concede para interponer los recursos', 'La firmeza llega el día siguiente al vencimiento.')],
  'Ley 1437 de 2011, arts. 9, num. 11; 76 y 87', lib='L1437', d=3, b=3, f='cuando',
  r='Sin recursos interpuestos: firme desde el día siguiente al vencimiento de los 10 días hábiles.'),

MQ('M16q64', 'Contra una resolución de un establecimiento público solo procedía el recurso de reposición, y el interesado lo interpuso a tiempo. La entidad lo resolvió y notificó la decisión personalmente el lunes 17 de mayo de 2027. Un compañero del auxiliar afirma que el acto «queda en firme diez días hábiles después, cuando venza el término para recurrir otra vez».',
   'De acuerdo con las reglas del CPACA sobre la firmeza de los actos administrativos, usted le responde que su compañero',
  ('no tiene razón, porque decidido el recurso el acto queda en firme desde el día siguiente a la notificación, es decir, el martes 18 de mayo', 'Ley 1437 de 2011, art. 87, num. 2.'),
  [('tiene razón, porque toda decisión que resuelve un recurso abre un nuevo término de diez días hábiles para volver a recurrirla', 'Contra la decisión del recurso no corre un nuevo término.'),
   ('no tiene razón, porque el acto quedó en firme desde que se notificó la resolución inicial, sin importar el recurso de reposición que se interpuso a tiempo', 'El recurso impide la firmeza hasta que se decide.'),
   ('tiene razón, pero el término es de cinco días hábiles, porque el plazo para recurrir se reduce a la mitad después del primer recurso', 'No existe esa reducción.')],
  'Ley 1437 de 2011, art. 87, num. 2', lib='L1437', d=3, b=3, f='contrastado',
  r='Recurso decidido y notificado: firme desde el día siguiente.'),
]

EX = {
'M16q63': "**La regla.** La Ley 1437 de 2011, art. 76, dispone que los recursos de reposición y apelación se interponen en la diligencia de notificación personal o dentro de los diez días siguientes a ella. El art. 87, num. 3, dispone que los actos quedan en firme desde el día siguiente al del vencimiento del término para interponer los recursos, si estos no fueron interpuestos. El art. 9, num. 11, prohíbe ejecutar un acto que no se encuentre en firme. **Interpretación.** Los diez días son hábiles y se cuentan desde el día siguiente a la notificación; mientras corren, el acto no puede ejecutarse. **Paso a paso.** Notificación: martes 20 de abril. Se cuenta desde el 21: 21, 22, 23, 26, 27, 28, 29, 30 de abril, 3 y 4 de mayo (el 1 de mayo es sábado y festivo). Vence el martes 4; firme desde el miércoles 5. **En este caso.** Iniciar el cobro el 29 de abril sería ejecutar un acto que aún no está en firme. **Las trampas.** Aplicar la regla de los actos sin recurso; contar días calendario; poner la firmeza el último día del término.",
'M16q64': "**La regla.** La Ley 1437 de 2011, art. 87, num. 2, dispone que los actos administrativos quedan en firme desde el día siguiente a la publicación, comunicación o notificación de la decisión sobre los recursos interpuestos. **Interpretación.** Cuando solo procede reposición y se resuelve, la vía administrativa termina con esa decisión: no se abre un nuevo término para recurrir. Mientras el recurso estaba pendiente, el acto no estaba en firme. **En este caso.** La decisión se notificó el lunes 17 de mayo de 2027; el acto queda en firme el martes 18 de mayo. **Las trampas.** Abrir un nuevo término de diez días; dar firmeza al acto inicial pese al recurso; inventar un término reducido.",
}
