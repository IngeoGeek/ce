# -*- coding: utf-8 -*-
"""Banco v1.4 · M01 ¿Qué hace la Procuraduría? Casos propios en estilo calibrado (q23-q25)."""
from _h import MQ

QS = [
MQ('M01q23', 'En un proceso judicial que se tramita ante un juzgado administrativo se discute la devolución de un predio público ocupado de forma irregular por un particular. Un procurador judicial de la PGN presenta un concepto y pide pruebas en el proceso. El apoderado del particular afirma que la Procuraduría no puede actuar en procesos judiciales.',
   'Considerando las funciones que la Constitución asigna al Procurador General y a sus agentes, la actuación del procurador judicial corresponde a',
  ('la función de intervención, que permite actuar en los procesos judiciales en defensa del orden jurídico y del patrimonio público', 'CP, art. 277, num. 7.'),
  [('una extralimitación, porque la Procuraduría solo ejerce funciones disciplinarias y no puede participar en procesos que deciden los jueces', 'La Constitución prevé expresamente la intervención.'),
   ('la función disciplinaria, porque al pedir pruebas en un proceso el procurador investiga la conducta del juez que tramita el caso', 'Intervenir no es disciplinar al juez.'),
   ('una actuación como apoderado del municipio, porque los procuradores judiciales representan a las entidades públicas en los litigios', 'El Ministerio Público no es apoderado de las entidades.')],
  'Constitución Política, art. 277, num. 7', lib='CP', d=2, b=3, f='mejor',
  r='Procurador en un proceso judicial: función de intervención.'),

MQ('M01q24', 'Una comunidad denuncia ante la Procuraduría Provincial de Honda que una obra pública está contaminando una quebrada. La procuradora provincial programa una visita, requiere información a la autoridad ambiental y a la alcaldía, y hace seguimiento a las medidas que deben tomar. Un servidor pregunta con qué fundamento constitucional actúa en ese tema.',
   'De acuerdo con las funciones constitucionales del Procurador General y sus delegados, la actuación de la procuradora se fundamenta en',
  ('el deber de defender los intereses colectivos, en especial el ambiente, que la Constitución asigna a la Procuraduría', 'CP, art. 277, num. 4.'),
  [('la facultad de otorgar y revocar licencias ambientales, que la Constitución asigna a la Procuraduría en todas las obras públicas del país', 'La PGN no otorga ni revoca licencias.'),
   ('la función de juzgar los delitos ambientales, porque la Procuraduría es la autoridad judicial competente para sancionar la contaminación de fuentes de agua', 'Los delitos los juzgan los jueces penales.'),
   ('ningún fundamento, porque los asuntos ambientales corresponden de forma exclusiva a las autoridades ambientales y la Procuraduría debe abstenerse', 'La Constitución le asigna la defensa del ambiente.')],
  'Constitución Política, art. 277, num. 4', lib='CP', d=1, b=3, f='mejor',
  r='Intereses colectivos y ambiente: la PGN los defiende (art. 277, num. 4).'),

MQ('M01q25', 'Un ciudadano recibe una citación firmada por un procurador regional, quien le solicita información en ejercicio de la función preventiva. El ciudadano llama a la sede y dice que no piensa responder, porque, según él, las funciones de la Procuraduría solo puede ejercerlas personalmente el Procurador General de la Nación.',
   'Considerando la forma en que la Constitución dispone que se ejercen las funciones del Procurador General, usted le responde al ciudadano que',
  ('se equivoca, porque el Procurador General ejerce sus funciones por sí o por medio de sus delegados y agentes', 'CP, art. 277: por sí o por medio de delegados y agentes.'),
  [('tiene razón, porque la Constitución exige que todas las funciones de la Procuraduría las ejerza de manera personal el Procurador General', 'La Constitución permite ejercerlas por delegados y agentes.'),
   ('tiene razón, porque los procuradores regionales solo pueden actuar en asuntos disciplinarios y no en ejercicio de la función preventiva', 'Los agentes ejercen las distintas funciones.'),
   ('se equivoca, pero solo si el Procurador General firma también la citación, porque los agentes únicamente pueden actuar con su firma conjunta', 'No se exige la firma conjunta.')],
  'Constitución Política, arts. 275 y 277', lib='CP', d=1, b=3, f='mejor',
  r='La PGN actúa por medio del Procurador y de sus delegados y agentes.'),
]

EX = {
'M01q23': "**La regla.** El artículo 277 de la Constitución dispone que el Procurador General, por sí o por medio de sus delegados y agentes, tiene, entre otras, la función de intervenir en los procesos y ante las autoridades judiciales o administrativas cuando sea necesario en defensa del orden jurídico, del patrimonio público o de los derechos y garantías fundamentales (num. 7). **Interpretación.** La intervención es una de las funciones misionales de la PGN, junto con la preventiva y la disciplinaria. Los procuradores judiciales intervienen como Ministerio Público, no como apoderados de una parte. **En este caso.** En un proceso sobre un predio público, el procurador judicial interviene en defensa del patrimonio público y puede rendir concepto y pedir pruebas. **Las trampas.** Reducir la PGN a lo disciplinario; confundir intervención con disciplina sobre el juez; creerlo apoderado de la entidad.",
'M01q24': "**La regla.** El artículo 277 de la Constitución asigna al Procurador General, por sí o por medio de sus delegados y agentes, la función de defender los intereses colectivos, en especial el ambiente (num. 4), y la de vigilar el cumplimiento de la Constitución, las leyes, las decisiones judiciales y los actos administrativos (num. 1). **Interpretación.** La PGN no reemplaza a las autoridades ambientales: no otorga licencias ni impone sanciones ambientales. Vigila que esas autoridades actúen, requiere información, hace seguimiento y, si es del caso, interviene o inicia actuaciones disciplinarias. **En este caso.** La procuradora actúa con base en la defensa de los intereses colectivos y del ambiente. **Las trampas.** Atribuirle licencias; atribuirle la función de juzgar delitos; negar su competencia.",
'M01q25': "**La regla.** El artículo 275 de la Constitución dispone que el Procurador General es el supremo director del Ministerio Público, y el artículo 277 señala que el Procurador General, por sí o por medio de sus delegados y agentes, tendrá las funciones que allí se enumeran. **Interpretación.** Las procuradurías delegadas, regionales, provinciales y judiciales ejercen las funciones de la PGN en su ámbito, sin necesidad de que el Procurador General firme cada actuación. **En este caso.** El procurador regional actúa válidamente en ejercicio de la función preventiva; el ciudadano debe atender el requerimiento. **Las trampas.** Exigir actuación personal del Procurador; limitar a los regionales a lo disciplinario; inventar una firma conjunta.",
}
