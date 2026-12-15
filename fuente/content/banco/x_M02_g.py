# -*- coding: utf-8 -*-
"""Banco v1.5 · M02 Estructura y organización de la PGN. Casos propios en estilo calibrado (q36-q38).
Decreto Ley 262 de 2000, art. 24 (funciones preventivas y de control de gestión de las procuradurías delegadas),
verificado en el normograma de la Procuraduría (apps.procuraduria.gov.co)."""
from _h import MQ

QS = [
MQ('M02q36', 'Una procuraduría delegada recibe información de que un ministerio está por adjudicar un contrato de gran cuantía con pliegos que, según los proponentes, favorecen a un solo oferente. El auxiliar que apoya la dependencia debe preparar el reparto interno del asunto, y un compañero sostiene que «la Procuraduría solo puede actuar cuando el contrato ya esté firmado».',
   'De acuerdo con las funciones preventivas y de control de gestión que el Decreto Ley 262 de 2000 asigna a las procuradurías delegadas, usted le responde que su compañero',
  ('no tiene razón, porque la delegada puede ejercer control preventivo selectivo de la contratación, antes de que se firme el contrato', 'Decreto Ley 262 de 2000, art. 24, num. 3.'),
  [('tiene razón, porque la Procuraduría solo ejerce la función disciplinaria, que exige esperar a que la conducta irregular ya se haya consumado', 'La Procuraduría también tiene funciones preventivas.'),
   ('no tiene razón, porque la delegada puede adjudicar el contrato al oferente que considere mejor, para corregir el sesgo de los pliegos', 'La función preventiva no reemplaza a la entidad en sus decisiones.'),
   ('tiene razón, porque el control previo de los contratos estatales le corresponde solo a la Contraloría General, y nunca a la Procuraduría', 'El control fiscal es posterior; la PGN tiene control preventivo.')],
  'Decreto Ley 262 de 2000, art. 24, num. 3', lib='D262', d=2, b=3, f='contrastado',
  r='Contratación: la delegada puede hacer control preventivo selectivo, sin reemplazar a la entidad.'),

MQ('M02q37', 'Una persona es detenida en un retén por una orden de captura que, según los documentos que muestra, fue revocada por el juez hace un año, pero sigue apareciendo en las bases de datos. Su familia acude a la Procuraduría. La procuraduría delegada que vigila el tema le pide al auxiliar ubicar la función que le permite actuar.',
   'De acuerdo con las funciones preventivas y de control de gestión que el Decreto Ley 262 de 2000 asigna a las procuradurías delegadas, el auxiliar debe ubicar la de',
  ('vigilar el cumplimiento y la cancelación oportuna de las órdenes de captura, para promover que las autoridades corrijan el registro', 'Decreto Ley 262 de 2000, art. 24, num. 14.'),
  [('revocar directamente la orden de captura y ordenar la libertad inmediata de la persona, porque la Procuraduría es la autoridad que la expidió', 'La orden la expide y la revoca un juez, no la Procuraduría.'),
   ('abrir de inmediato un proceso disciplinario contra el juez que expidió la orden, porque la única función de la delegada es sancionar a los servidores', 'La delegada tiene también funciones preventivas.'),
   ('remitir el caso a la Defensoría del Pueblo, porque la Procuraduría no tiene ninguna función relacionada con las órdenes de captura de los jueces', 'La norma le asigna esa vigilancia expresamente.')],
  'Decreto Ley 262 de 2000, art. 24, num. 14', lib='D262', d=2, b=3, f='quien',
  r='Órdenes de captura: la delegada vigila su cumplimiento y su cancelación oportuna.'),

MQ('M02q38', 'Cientos de usuarios de un barrio reclaman porque una empresa de energía les facturó consumos muy superiores a los habituales durante tres meses. Una líder comunal radica un escrito en la Procuraduría pidiendo «que la Procuraduría corrija las facturas». El auxiliar debe orientar el trámite según las funciones de la entidad.',
   'De acuerdo con las funciones preventivas y de control de gestión que el Decreto Ley 262 de 2000 asigna a las procuradurías delegadas, la orientación adecuada es que la Procuraduría',
  ('puede velar por los derechos de los usuarios de servicios públicos domiciliarios, sin reemplazar a la empresa en la revisión de las facturas', 'Decreto Ley 262 de 2000, art. 24, num. 13.'),
  [('puede corregir directamente las facturas y ordenar a la empresa que devuelva lo cobrado de más a cada uno de los usuarios del barrio', 'La Procuraduría no factura ni liquida consumos.'),
   ('no puede intervenir de ninguna forma, porque las empresas de servicios públicos son privadas y están fuera de la vigilancia del Estado', 'La norma le asigna velar por los derechos de los usuarios.'),
   ('debe esperar a que cada usuario presente una tutela, porque la defensa de los usuarios de servicios públicos solo procede por vía judicial', 'Existe una función preventiva, además de las vías judiciales.')],
  'Decreto Ley 262 de 2000, art. 24, num. 13', lib='D262', d=2, b=3, f='mejor',
  r='Usuarios de servicios públicos: la delegada vela por sus derechos; no corrige facturas.'),
]

EX = {
'M02q36': "**La regla.** El Decreto Ley 262 de 2000, art. 24, enumera las funciones preventivas y de control de gestión de las procuradurías delegadas. Su num. 3 les asigna ejercer, de manera selectiva, control preventivo de la gestión administrativa y de la contratación estatal. **Interpretación.** La función preventiva actúa antes de que el daño ocurra: la delegada puede pedir información, hacer observaciones y advertir riesgos. No por eso administra: la decisión de adjudicar sigue siendo de la entidad. El control fiscal de la Contraloría es posterior. **En este caso.** La delegada puede actuar antes de la adjudicación. **Las trampas.** Reducir la Procuraduría a lo disciplinario; creer que puede adjudicar; atribuir el control previo a la Contraloría.",
'M02q37': "**La regla.** El Decreto Ley 262 de 2000, art. 24, num. 14, asigna a las procuradurías delegadas vigilar el cumplimiento y la cancelación oportuna de las órdenes de captura. **Interpretación.** Una orden revocada que sigue en las bases de datos afecta la libertad de las personas; la delegada vigila que las autoridades responsables la cancelen a tiempo. La orden la expide y la revoca un juez; la Procuraduría vigila y promueve la corrección, y si encuentra una falta, la investiga por la vía disciplinaria. **En este caso.** El auxiliar ubica la función del num. 14. **Las trampas.** Atribuir a la Procuraduría la expedición o revocatoria de la orden; reducirla a lo disciplinario; negarle toda función en el tema.",
'M02q38': "**La regla.** El Decreto Ley 262 de 2000, art. 24, num. 13, asigna a las procuradurías delegadas velar por la defensa de los derechos del consumidor y de los usuarios de los servicios públicos domiciliarios; el num. 12, velar por la eficiente prestación de los servicios públicos. **Interpretación.** La Procuraduría vigila y promueve que las autoridades y las empresas cumplan; no sustituye el trámite de cada reclamo ni liquida consumos. Los reclamos individuales siguen su propio procedimiento ante la empresa y la autoridad de vigilancia del sector. **En este caso.** El auxiliar orienta el escrito hacia la función preventiva y explica a la líder los reclamos individuales. **Las trampas.** Creer que la Procuraduría corrige facturas; dejar a las empresas por fuera de toda vigilancia; exigir tutelas.",
}
