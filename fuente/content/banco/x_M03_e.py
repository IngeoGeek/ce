# -*- coding: utf-8 -*-
"""Banco v1.4 · M03 Estado, función pública e integridad. Casos propios en estilo calibrado (q31-q33)."""
from _h import MQ

QS = [
MQ('M03q31', 'Se acercan las elecciones de alcaldes. Un auxiliar administrativo de la Procuraduría Provincial de Ocaña quiere publicar en sus redes sociales mensajes de apoyo a un candidato, asistir como orador a una reunión de su campaña y pedir a sus compañeros que voten por él. Dice que lo hará fuera del horario laboral y que, como ciudadano, tiene derecho a hacerlo.',
   'Considerando las restricciones constitucionales a la participación política de los empleados del Estado, usted le advierte al auxiliar que',
  ('le está prohibido participar en esas actividades, porque trabaja en un órgano de control, aunque conserva el derecho al voto', 'CP, art. 127: prohibición en órganos de control.'),
  [('puede hacerlo sin restricción, porque la prohibición de participar en política solo rige dentro del horario laboral y en las instalaciones de la entidad', 'En los órganos de control la prohibición no depende del horario.'),
   ('puede hacerlo, siempre que no use el correo institucional, porque la Constitución solo prohíbe usar los recursos del Estado en las campañas', 'La prohibición abarca la participación misma.'),
   ('le está prohibido votar en las elecciones, porque los servidores de los órganos de control pierden el derecho al sufragio mientras ocupan el cargo', 'Conserva el derecho al voto.')],
  'Constitución Política, art. 127', lib='CP', d=2, b=3, f='mejor',
  r='Servidores de órganos de control: prohibido participar en política; solo pueden votar.'),

MQ('M03q32', 'Una auxiliar nombrada en provisionalidad en la PGN lleva cuatro años en el cargo y tiene excelentes evaluaciones. Afirma que, por ese tiempo y su buen desempeño, ya adquirió los derechos de carrera y no necesita presentarse al concurso de méritos que se acaba de convocar para su empleo.',
   'De acuerdo con las reglas constitucionales sobre la carrera administrativa y el ingreso a los empleos públicos, usted le responde que',
  ('se equivoca, porque los derechos de carrera solo se adquieren al superar el concurso de méritos y el periodo de prueba', 'CP, art. 125: ingreso por méritos.'),
  [('tiene razón, porque después de tres años en provisionalidad con buenas evaluaciones el servidor queda inscrito de forma automática en la carrera', 'No existe inscripción automática por antigüedad.'),
   ('tiene razón, porque la provisionalidad es una de las formas de ingreso a la carrera que la Constitución prevé como alternativa al concurso', 'La provisionalidad es transitoria; no da derechos de carrera.'),
   ('se equivoca, porque los empleos de la Procuraduría son todos de libre nombramiento y remoción, por lo que ningún servidor tiene carrera', 'La regla general son los empleos de carrera.')],
  'Constitución Política, art. 125', lib='CP', d=1, b=3, f='mejor',
  r='Carrera: solo por concurso y periodo de prueba; la provisionalidad no la da.'),
MQ('M03q33', 'Una aspirante que ganó un concurso fue nombrada como auxiliar administrativa en la Procuraduría Regional del Meta. Al preparar los documentos para la posesión, Gestión Humana le pide diligenciar la declaración juramentada de bienes y rentas. Ella responde que eso solo se exige a los directivos y a quienes manejan dinero, y que su cargo es asistencial.',
   'Considerando las normas sobre los requisitos para posesionarse y desempeñar un empleo público, usted le explica a la aspirante que',
  ('debe presentarla, porque la declaración de bienes y rentas es requisito para la posesión de todo servidor público, sin importar su nivel', 'Ley 190 de 1995, art. 13.'),
  [('no debe presentarla, porque la declaración de bienes y rentas solo es obligatoria para los servidores del nivel directivo y para los ordenadores del gasto', 'Es exigible a todo servidor público.'),
   ('puede presentarla cuando quiera dentro del primer año, porque la declaración no tiene relación con la posesión y solo se revisa en las auditorías', 'Es requisito para la posesión.'),
   ('debe presentarla solo si tiene bienes inmuebles a su nombre, porque quien no tiene propiedades está exento de declarar sus bienes y rentas', 'La obligación no depende de tener inmuebles.')],
  'Ley 190 de 1995, art. 13', lib='', d=1, b=3, f='mejor',
  r='Declaración de bienes y rentas: requisito para posesionarse, en todos los niveles.'),
]

EX = {
'M03q31': "**La regla.** El artículo 127 de la Constitución dispone que a los empleados del Estado que se desempeñen en la Rama Judicial, en los órganos electorales, de control y de seguridad les está prohibido tomar parte en las actividades de los partidos y movimientos y en las controversias políticas, sin perjuicio de ejercer libremente el derecho al sufragio. Para los demás empleados, la participación se rige por la ley estatutaria. **Interpretación.** La PGN es un órgano de control: sus servidores deben ser imparciales y no pueden hacer proselitismo, ni dentro ni fuera del horario. El uso de su posición para pedir votos agrava la situación. **En este caso.** El auxiliar no puede publicar apoyo, actuar en la campaña ni pedir votos; puede votar. **Las trampas.** Creer que basta con hacerlo fuera del horario; limitarlo al uso de recursos; creer que pierde el voto.",
'M03q32': "**La regla.** El artículo 125 de la Constitución dispone que los empleos en los órganos y entidades del Estado son de carrera, salvo los de elección popular, los de libre nombramiento y remoción, los de trabajadores oficiales y los demás que determine la ley, y que el ingreso a los cargos de carrera y el ascenso se harán previo cumplimiento de los requisitos y condiciones que fije la ley para determinar los méritos y calidades de los aspirantes. **Interpretación.** La provisionalidad es una forma transitoria de proveer un empleo mientras se hace el concurso; el tiempo y las buenas evaluaciones no sustituyen el mérito demostrado en el concurso y el periodo de prueba. **En este caso.** La auxiliar debe presentarse al concurso si quiere obtener los derechos de carrera. **Las trampas.** Inventar una inscripción automática; tratar la provisionalidad como vía de ingreso; negar la carrera en la PGN.",
'M03q33': "**La regla.** El artículo 13 de la Ley 190 de 1995 dispone que será requisito para la posesión y para el desempeño del cargo la declaración bajo juramento del nombrado, donde conste la identificación de sus bienes, y que tal información deberá ser actualizada cada año y, en todo caso, al momento de su retiro. La Ley 2013 de 2019 añadió deberes de publicidad para algunos servidores. **Interpretación.** La obligación de declarar bienes y rentas cobija a todo servidor público, sin distinción de nivel: es un instrumento de transparencia que permite detectar incrementos patrimoniales injustificados. No depende de tener inmuebles: se declaran también cuentas, vehículos, deudas e ingresos. **En este caso.** La aspirante debe diligenciar la declaración antes de la posesión y actualizarla cada año. **Las trampas.** Limitarla a directivos y ordenadores del gasto; desligarla de la posesión; exigirla solo a quien tiene propiedades.",
}
