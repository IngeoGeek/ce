# -*- coding: utf-8 -*-
"""Banco v1.4 · M02 Estructura y organización de la PGN. Casos propios en estilo calibrado (q25)."""
from _h import MQ

QS = [
MQ('M02q25', 'Un auxiliar administrativo de la Procuraduría Provincial de Sogamoso quiere fortalecer sus conocimientos en gestión documental y servicio al ciudadano. Su jefe le recomienda consultar la oferta de formación de la propia entidad, que organiza cursos y diplomados para los servidores del Ministerio Público.',
   'Considerando la estructura de la Procuraduría General de la Nación, la dependencia que tiene a su cargo la capacitación de los servidores del Ministerio Público es',
  ('el Instituto de Estudios del Ministerio Público, que tiene a su cargo formar y capacitar a los servidores y adelantar investigaciones', 'Decreto 262 de 2000: IEMP.'),
  [('la Sala Disciplinaria de Juzgamiento, porque la formación de los servidores de la entidad hace parte de sus funciones de prevención de faltas disciplinarias', 'La Sala juzga; no capacita.'),
   ('la División Financiera, porque toda actividad de capacitación implica pagos y por eso corresponde a la dependencia que maneja el presupuesto', 'La División Financiera gestiona pagos, no la formación.'),
   ('la Procuraduría Delegada para la Vigilancia Preventiva, porque la capacitación es una forma de vigilancia preventiva sobre los servidores', 'La formación institucional está a cargo del IEMP.')],
  'Decreto 262 de 2000', lib='D262', d=1, b=3, f='mejor',
  r='Capacitación de los servidores del Ministerio Público: IEMP.'),

]

EX = {
'M02q25': "**La regla.** El Decreto 262 de 2000, que establece la estructura y organización de la Procuraduría General de la Nación, incluye el Instituto de Estudios del Ministerio Público (IEMP), encargado de la formación, capacitación y actualización de los servidores del Ministerio Público y de adelantar investigaciones y estudios sobre los temas a su cargo. **Interpretación.** Cada dependencia tiene un ámbito: las salas y procuradurías ejercen funciones misionales, las divisiones de la Secretaría General apoyan, y el IEMP forma a los servidores. **En este caso.** El auxiliar debe consultar la oferta de cursos y diplomados del IEMP, en coordinación con su jefe y con Gestión Humana para los permisos. **Las trampas.** Confundir capacitación con juzgamiento; asignarla a la División Financiera; confundirla con la vigilancia preventiva.",
}
