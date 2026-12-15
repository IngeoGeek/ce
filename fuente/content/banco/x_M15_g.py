# -*- coding: utf-8 -*-
"""Banco v1.5 · M15 Estructura del Estado. Casos propios en estilo calibrado (q47-q48).
Ley 489 de 1998, art. 38, verificado en el normograma de la Procuraduría (apps.procuraduria.gov.co)."""
from _h import MQ

QS = [
MQ('M15q47', 'La Procuraduría Regional del Meta recibe una queja contra el gerente de una sociedad de economía mixta del orden nacional, creada con autorización legal, en la que la Nación tiene el 60 % de las acciones y socios particulares el 40 %. El quejoso no sabe si esa sociedad hace parte del Estado. El auxiliar debe ubicar la entidad en la estructura de la Rama Ejecutiva.',
   'De acuerdo con la integración de la Rama Ejecutiva del orden nacional que fija la Ley 489 de 1998, el auxiliar debe anotar que la sociedad',
  ('integra el sector descentralizado por servicios, en el que la ley incluye a las sociedades públicas y a las de economía mixta', 'Ley 489 de 1998, art. 38, num. 2, lit. f.'),
  [('es una empresa privada, porque tiene socios particulares, y por eso no hace parte de la Rama Ejecutiva del poder público', 'La ley la incluye en la Rama Ejecutiva aunque tenga capital privado.'),
   ('integra el sector central, porque la Nación tiene la mayoría de las acciones y por eso la sociedad depende de un ministerio', 'Tiene personería propia: no es sector central.'),
   ('integra el sector descentralizado territorialmente, porque su capital mezcla recursos públicos de la Nación con aportes de particulares', 'Es del orden nacional y se descentraliza por servicios, no por territorio.')],
  'Ley 489 de 1998, art. 38', lib='L489', d=2, b=3, f='quien',
  r='Sociedades públicas y de economía mixta: sector descentralizado por servicios.'),

MQ('M15q48', 'En una sesión de estudio, una compañera del auxiliar afirma que los departamentos administrativos del orden nacional, como el que produce las estadísticas oficiales, hacen parte del sector descentralizado, «porque son técnicos y no son ministerios». El auxiliar revisa la Ley 489 de 1998 para contestarle con precisión.',
   'De acuerdo con la integración de la Rama Ejecutiva del orden nacional que fija la Ley 489 de 1998, usted le responde que su compañera',
  ('no tiene razón, porque los departamentos administrativos integran el sector central de la Rama Ejecutiva, junto con los ministerios', 'Ley 489 de 1998, art. 38, num. 1, lit. d.'),
  [('tiene razón, porque todo organismo técnico del orden nacional que no sea ministerio pertenece al sector descentralizado por servicios', 'Lo técnico no define el sector; lo define la ley.'),
   ('no tiene razón, porque los departamentos administrativos pertenecen a la Rama Legislativa, ya que el Congreso los crea por medio de una ley', 'Que los cree una ley no los vuelve parte de la Rama Legislativa.'),
   ('tiene razón, porque los departamentos administrativos tienen personería jurídica propia y autonomía financiera, como los establecimientos públicos', 'Esa descripción es de los establecimientos públicos, no de los departamentos.')],
  'Ley 489 de 1998, art. 38', lib='L489', d=2, b=3, f='contrastado',
  r='Ministerios y departamentos administrativos: sector central.'),
]

EX = {
'M15q47': "**La regla.** La Ley 489 de 1998, art. 38, num. 2, dispone que el sector descentralizado por servicios de la Rama Ejecutiva del orden nacional está integrado por los establecimientos públicos, las empresas industriales y comerciales del Estado, las superintendencias y unidades administrativas especiales con personería jurídica, las empresas sociales del Estado y las empresas oficiales de servicios públicos domiciliarios, los institutos científicos y tecnológicos, las sociedades públicas y las sociedades de economía mixta (lit. f), y las demás entidades que cree la ley. **Interpretación.** El capital privado no saca a la sociedad del Estado; por eso sus servidores pueden ser sujetos de control. **En este caso.** La sociedad integra el sector descentralizado por servicios. **Las trampas.** Tratarla como empresa privada; ubicarla en el sector central por la mayoría accionaria; confundir la descentralización por servicios con la territorial.",
'M15q48': "**La regla.** La Ley 489 de 1998, art. 38, num. 1, dispone que el sector central de la Rama Ejecutiva del orden nacional está integrado por la Presidencia de la República, la Vicepresidencia, los consejos superiores de la administración, los ministerios y departamentos administrativos (lit. d), y las superintendencias y unidades administrativas especiales sin personería jurídica. **Interpretación.** Lo que separa al sector central del descentralizado es, ante todo, la personería jurídica propia: los departamentos administrativos no la tienen y están al mismo nivel de los ministerios. Ser técnico no los cambia de sector. **En este caso.** La compañera no tiene razón. **Las trampas.** Usar lo técnico como criterio; confundir la ley de creación con la pertenencia a la Rama Legislativa; atribuirles los rasgos de los establecimientos públicos.",
}
