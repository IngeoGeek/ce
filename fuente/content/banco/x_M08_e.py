# -*- coding: utf-8 -*-
"""Banco v1.4 · M08 Expedir copias y proteger la información. Casos propios en estilo calibrado (q29-q30)."""
from _h import MQ

QS = [
MQ('M08q29', 'En la Procuraduría Regional del Quindío llegan cada mes varias solicitudes de copias de documentos que contienen datos reservados o clasificados, y cada abogado decide de forma distinta qué se entrega y qué no. Un ciudadano reclama que a él le negaron un informe que a su vecino sí le entregaron completo.',
   'Considerando los instrumentos de gestión de información pública que exige la Ley 1712 de 2014, la medida más adecuada para dar coherencia a estas decisiones es',
  ('mantener actualizado el índice de información clasificada y reservada, que identifica qué documentos tienen esa calidad y con qué fundamento', 'Ley 1712 de 2014, art. 20: índice de información clasificada y reservada.'),
  [('dejar que cada abogado decida según su criterio, porque la calificación de la reserva depende de la experiencia de quien tramita la solicitud', 'Sin un instrumento común las decisiones resultan contradictorias.'),
   ('negar todas las copias de documentos con datos personales, porque así se evita que se entreguen informaciones distintas a cada ciudadano', 'Negarlo todo vulnera el acceso a la información pública.'),
   ('publicar en la página web todos los informes completos, porque la publicación total elimina la necesidad de decidir sobre cada solicitud', 'Publicar información clasificada o reservada viola la ley.')],
  'Ley 1712 de 2014, arts. 13 y 20', lib='L1712', d=2, b=3, f='mejor', v=True,
  r='Para decidir igual cada vez: índice de información clasificada y reservada.'),

MQ('M08q30', 'Un ciudadano pide a la Procuraduría Provincial de Duitama copia de un informe de 60 páginas y aclara que la quiere en formato digital, enviada a su correo electrónico. El auxiliar tiene el informe escaneado, pero le responde que debe consignar el valor de 60 fotocopias antes de enviarle el archivo.',
   'De acuerdo con el principio de gratuidad del acceso a la información pública y el cobro de las copias, la respuesta del auxiliar es improcedente, porque',
  ('solo puede cobrarse el costo de reproducción, y enviar por correo un archivo que ya está digitalizado no genera costo de fotocopias', 'Ley 1712, art. 3 (gratuidad) y Ley 1755, art. 29 (costo de reproducción).'),
  [('la información pública nunca puede cobrarse, ni siquiera cuando el ciudadano pide fotocopias en papel de documentos de cientos de páginas', 'Las copias físicas pueden cobrarse al costo de reproducción.'),
   ('el ciudadano debió pedir la copia mediante derecho de petición escrito y en papel, porque las copias digitales no tienen ningún valor probatorio', 'La solicitud y la entrega pueden ser digitales.'),
   ('la Procuraduría debe cobrar el doble del valor de las fotocopias por el envío digital, porque el escaneo genera un costo adicional para la entidad', 'Ya está escaneado; no puede cobrarse más del costo real.')],
  'Ley 1712 de 2014, arts. 3 y 26; Ley 1755 de 2015, art. 29', lib='L1712', d=1, b=3, f='mejor',
  r='Copia digital de algo ya escaneado: sin costo de fotocopias.'),
]

EX = {
'M08q29': "**La regla.** La Ley 1712 de 2014 exige a los sujetos obligados adoptar instrumentos de gestión de la información pública, entre ellos el registro de activos de información (art. 13) y el índice de información clasificada y reservada (art. 20), que identifica los documentos e informaciones calificados como clasificados o reservados, con su fundamento legal, y debe mantenerse actualizado. **Interpretación.** El índice no reemplaza el análisis de cada solicitud, pero da un criterio común y verificable: si un tipo de informe es público, se entrega; si contiene datos protegidos, se entrega la parte pública con el fundamento de lo que se reserva. **En este caso.** La Procuraduría Regional debe actualizar y aplicar el índice para que todos los abogados decidan con el mismo criterio. **Las trampas.** Dejar la decisión al criterio individual; negarlo todo; publicarlo todo.",
'M08q30': "**La regla.** La Ley 1712 de 2014 consagra el principio de gratuidad (art. 3): el acceso a la información pública es gratuito y no se pueden cobrar valores adicionales al costo de reproducción. La Ley 1755 de 2015 (art. 29) dispone que el valor de la reproducción de los documentos estará a cargo del interesado y no podrá ser superior al costo de la reproducción. El artículo 26 de la Ley 1712 permite responder por medio electrónico cuando así lo pide el solicitante. **Interpretación.** Si el informe ya está escaneado y el ciudadano lo pide por correo, no hay fotocopias que pagar: cobrarlas sería un cobro sin causa. **En este caso.** El auxiliar debe enviar el archivo al correo del ciudadano sin exigirle el pago de fotocopias. **Las trampas.** Creer que nunca se cobra nada; exigir petición en papel; cobrar el doble por el envío digital.",
}
