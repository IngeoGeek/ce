# -*- coding: utf-8 -*-
"""Banco v1.5 · M03 Estado y función pública. Casos propios en estilo calibrado (q46-q49).
Constitución Política, arts. 125 y 130 (texto leído en una compilación secundaria; contrastar con la Secretaría del Senado)."""
from _h import MQ

QS = [
MQ('M03q46', 'Tras el cambio de gobierno en un municipio de Boyacá, el nuevo secretario de gobierno anuncia que retirará a una técnica de carrera con calificación sobresaliente, porque «apoyó públicamente al candidato contrario» en la campaña. La técnica presenta una queja ante la Procuraduría Provincial, y el auxiliar debe orientar el análisis inicial del expediente.',
   'De acuerdo con lo que dispone la Constitución Política sobre la carrera administrativa, el auxiliar debe tener presente que',
  ('en ningún caso la filiación política de los ciudadanos puede determinar la remoción de un empleo de carrera, ni su nombramiento o ascenso', 'CP, art. 125, inc. 4.'),
  [('el retiro procede, porque el cambio de gobierno permite reorganizar todos los cargos del municipio según la confianza del nuevo alcalde', 'El cambio de gobierno no es causal de retiro de un empleado de carrera.'),
   ('el retiro procede solo si el acto se motiva en la falta de confianza, porque la confianza política es una causal reconocida para toda la planta', 'La confianza es criterio de los cargos de libre nombramiento, no de los de carrera.'),
   ('la queja no procede, porque la participación de un servidor en política es asunto electoral y la Procuraduría no puede intervenir en él', 'La Procuraduría sí puede intervenir; la filiación no puede fundar el retiro.')],
  'CP, art. 125', lib='CP', d=2, b=3, f='quepasa',
  r='Filiación política: nunca determina nombramiento, ascenso ni remoción en carrera.'),

MQ('M03q47', 'La jefe de una oficina de una gobernación quiere retirar a un auxiliar de carrera porque, según ella, «no encaja con el estilo del equipo», aunque su última evaluación del desempeño fue satisfactoria y no tiene ningún proceso disciplinario. Consulta a la Procuraduría Regional si puede proyectar el acto de retiro con ese motivo.',
   'De acuerdo con las causales de retiro que señala la Constitución Política para los empleos de carrera, la respuesta debe indicar que',
  ('el retiro no procede con ese motivo, porque solo cabe por calificación no satisfactoria, por falta disciplinaria o por otra causal constitucional o legal', 'CP, art. 125, inc. 3.'),
  [('el retiro procede, porque el jefe inmediato puede declarar insubsistente a cualquier empleado cuando lo considera conveniente para el equipo', 'La insubsistencia discrecional es propia del libre nombramiento.'),
   ('el retiro procede si antes se le ofrece al auxiliar el traslado a otra dependencia y este se niega a aceptarlo, porque eso demuestra su falta de adaptación', 'Negarse a un traslado no es causal constitucional de retiro.'),
   ('el retiro no procede todavía, porque primero debe esperar a que el auxiliar cumpla cinco años en el cargo, momento en el que pierde la protección especial de la carrera', 'La carrera no se pierde con el tiempo; es una invención.')],
  'CP, art. 125', lib='CP', d=2, b=3, f='mejor',
  r='Retiro de carrera: calificación no satisfactoria, falta disciplinaria u otra causal legal.'),

MQ('M03q48', 'En una capacitación de inducción en la Procuraduría Provincial de Duitama, un compañero afirma: «En las gobernaciones y alcaldías, la regla general es que todos los empleos son de libre nombramiento y remoción, y solo algunos, por excepción, son de carrera». El auxiliar administrativo, que estudió el tema para el concurso, quiere aclararlo.',
   'De acuerdo con lo que dispone la Constitución Política sobre los empleos en los órganos y entidades del Estado, usted le responde que su compañero',
  ('no tiene razón, porque la regla general es la carrera, con excepciones como los de elección popular, los de libre nombramiento y los trabajadores oficiales', 'CP, art. 125, inc. 1.'),
  [('tiene razón, porque cada gobernador y cada alcalde decide al iniciar su periodo cuáles empleos serán de carrera y cuáles de libre nombramiento', 'La naturaleza del empleo la fijan la Constitución y la ley.'),
   ('no tiene razón, porque en las entidades territoriales todos los empleos, sin ninguna excepción, son de carrera y se proveen solo por concurso', 'Hay excepciones: elección popular, libre nombramiento y otras.'),
   ('tiene razón, porque la carrera solo existe en las entidades del orden nacional, y en el orden territorial todos los cargos se proveen por libre nombramiento y remoción', 'La carrera rige en todos los órdenes.')],
  'CP, art. 125', lib='CP', d=1, b=3, f='contrastado',
  r='Regla general: carrera. Excepciones: elección popular, libre nombramiento, trabajadores oficiales y las de ley.'),

MQ('M03q49', 'Un ciudadano llama a la Procuraduría Provincial de Sogamoso porque quiere presentarse a un concurso para un empleo de carrera administrativa de la alcaldía de su municipio. Pregunta qué entidad administra y vigila esa carrera, porque un vecino le dijo que el propio alcalde organiza el concurso con su equipo. El auxiliar debe orientarlo.',
   'De acuerdo con lo que dispone la Constitución Política sobre la administración de las carreras, el auxiliar debe informarle que',
  ('la responsable es la Comisión Nacional del Servicio Civil, que administra y vigila las carreras de los servidores públicos, salvo las de carácter especial', 'CP, art. 130.'),
  [('la responsable es la propia alcaldía, porque cada entidad territorial administra y vigila directamente su carrera en virtud de su autonomía administrativa', 'La autonomía territorial no le da la administración de la carrera.'),
   ('la responsable es la Procuraduría General de la Nación, porque como órgano de control administra y vigila todas las carreras del Estado', 'La Procuraduría vigila la conducta de los servidores, no administra esa carrera.'),
   ('la responsable es el Departamento Administrativo de la Función Pública, que organiza los concursos de todas las entidades territoriales', 'Función Pública formula políticas; no administra la carrera.')],
  'CP, art. 130', lib='CP', d=1, b=3, f='quien',
  r='Carreras de los servidores públicos: las administra y vigila la CNSC, salvo las especiales.'),
]

EX = {
'M03q46': "**La regla.** La Constitución Política, art. 125, dispone en su último inciso que en ningún caso la filiación política de los ciudadanos podrá determinar su nombramiento para un empleo de carrera, su ascenso o remoción. El mismo artículo fija las causales de retiro: calificación no satisfactoria, violación del régimen disciplinario y las demás previstas en la Constitución o la ley. **Interpretación.** La carrera protege al servidor frente a los cambios de gobierno; la confianza política solo pesa en los cargos de libre nombramiento. Si la técnica participó indebidamente en política, eso se investiga por la vía disciplinaria, no con un retiro por afinidad. **En este caso.** El retiro anunciado se funda en la filiación política, y eso está prohibido. **Las trampas.** Creer que el cambio de gobierno permite reorganizar la carrera; usar la «falta de confianza» como motivo; pensar que la Procuraduría no puede intervenir.",
'M03q47': "**La regla.** La Constitución Política, art. 125, dispone que el retiro se hará por calificación no satisfactoria en el desempeño del empleo, por violación del régimen disciplinario y por las demás causales previstas en la Constitución o la ley. **Interpretación.** El empleado de carrera tiene estabilidad: no puede ser retirado por una apreciación subjetiva de su jefe. La insubsistencia discrecional es propia de los cargos de libre nombramiento y remoción. **En este caso.** El auxiliar tiene una evaluación satisfactoria y ningún proceso disciplinario; el motivo de «no encajar» no es causal y el acto sería contrario a la Constitución. **Las trampas.** Aplicar a la carrera la insubsistencia discrecional; convertir la negativa a un traslado en causal; inventar un plazo después del cual se pierde la protección.",
'M03q48': "**La regla.** La Constitución Política, art. 125, inc. 1, dispone que los empleos en los órganos y entidades del Estado son de carrera, y exceptúa los de elección popular, los de libre nombramiento y remoción, los de trabajadores oficiales y los demás que determine la ley. Los funcionarios cuyo sistema de nombramiento no haya sido determinado por la Constitución o la ley se nombran por concurso público. **Interpretación.** La carrera es la regla en todos los órdenes, nacional y territorial; las excepciones son las que la Constitución y la ley señalan, no las que decida el mandatario. **En este caso.** El compañero invierte la regla. **Las trampas.** Dejar al alcalde o al gobernador la decisión; afirmar que no hay excepciones; limitar la carrera al orden nacional.",
'M03q49': "**La regla.** La Constitución Política, art. 130, dispone que habrá una Comisión Nacional del Servicio Civil responsable de la administración y vigilancia de las carreras de los servidores públicos, excepción hecha de las que tengan carácter especial. **Interpretación.** La carrera administrativa de una alcaldía es la general, de modo que la administra y vigila la CNSC, que adelanta los concursos. Las carreras especiales de origen constitucional, como la de la Procuraduría, tienen su propio régimen. El Departamento Administrativo de la Función Pública formula las políticas de empleo público, pero no administra la carrera. **En este caso.** El auxiliar orienta al ciudadano hacia la CNSC. **Las trampas.** Atribuir la carrera a la autonomía territorial; confundir la función disciplinaria de la Procuraduría con la administración de la carrera; confundir a Función Pública con la CNSC.",
}
