# -*- coding: utf-8 -*-
"""Banco v1.5 · M04 Régimen disciplinario. Casos propios en estilo calibrado (q49-q51).
Ley 1952 de 2019, art. 39, nums. 13, 14 y 15, verificados en el normograma de la Procuraduría (apps.procuraduria.gov.co)."""
from _h import MQ

QS = [
MQ('M04q49', 'El auxiliar administrativo que reporta las novedades de nómina de la Procuraduría Provincial de Girardot advierte que un compañero faltó cinco días hábiles sin permiso, licencia ni excusa. El coordinador le pide que no reporte esas ausencias, «para que no le descuenten el sueldo en diciembre», y le asegura que él asume cualquier reclamo.',
   'De acuerdo con las prohibiciones que establece la Ley 1952 de 2019 para los servidores públicos, el auxiliar debe',
  ('reportar las ausencias como novedad, porque está prohibido ordenar el pago o percibir remuneración oficial por servicios no prestados', 'Ley 1952 de 2019, art. 39, num. 14.'),
  [('omitir el reporte, porque la orden del coordinador lo exime de responsabilidad y el descuento de nómina es asunto exclusivo de talento humano', 'Una orden contraria a la ley no se cumple ni exime.'),
   ('omitir el reporte de este mes y descontar los días en el siguiente, porque lo que la ley prohíbe es perder el dinero, no aplazar el descuento', 'Pagar días no trabajados ya es la conducta prohibida.'),
   ('reportar solo dos de los cinco días, porque la ley permite tolerar las ausencias menores sin descuento cuando el servidor tiene buen desempeño', 'La ley no tolera pagos por servicios no prestados.')],
  'Ley 1952 de 2019, art. 39, num. 14', lib='L1952', d=2, b=3, f='mejor',
  r='Pagar o recibir sueldo por servicios no prestados: prohibido.'),

MQ('M04q50', 'Un auxiliar administrativo de carrera de la Procuraduría Regional del Tolima recibe una oferta de la personería de su municipio para trabajar como auxiliar en jornada de tarde, con salario mensual, en un empleo de la planta. Él cree que puede aceptar «porque los horarios no se cruzan» y consulta a la oficina de talento humano antes de responder.',
   'De acuerdo con las prohibiciones que establece la Ley 1952 de 2019 para los servidores públicos, talento humano debe responderle que',
  ('no puede aceptar, porque está prohibido desempeñar más de un empleo público o recibir más de una asignación del tesoro, salvo excepción legal', 'Ley 1952 de 2019, art. 39, num. 13.'),
  [('puede aceptar, porque la prohibición de tener dos empleos públicos solo se aplica cuando las jornadas laborales de los dos cargos se cruzan entre sí', 'La prohibición no depende del horario.'),
   ('puede aceptar, porque la personería es una entidad del orden municipal y su salario no proviene del tesoro público de la Nación', 'El tesoro público incluye el de las entidades territoriales.'),
   ('puede aceptar si renuncia a la mitad de su salario en la Procuraduría, porque así no recibe una doble asignación completa del tesoro público', 'Repartir el salario no elimina el doble empleo.')],
  'Ley 1952 de 2019, art. 39, num. 13', lib='L1952', d=2, b=3, f='mejor',
  r='Un solo empleo público y una sola asignación del tesoro (nacional o territorial), salvo ley.'),

MQ('M04q51', 'La auxiliar de talento humano de una entidad territorial prepara el acta de posesión de una persona nombrada como técnico. Al revisar los documentos, advierte que el manual de funciones exige un título que la persona no presenta. El jefe de la oficina le dice: «Hágale firmar el acta; el título lo trae después».',
   'De acuerdo con las prohibiciones que establece la Ley 1952 de 2019 para los servidores públicos, la auxiliar debe',
  ('advertir por escrito la falta del requisito y no tramitar la posesión, porque está prohibido darla a sabiendas de que faltan requisitos', 'Ley 1952 de 2019, art. 39, num. 15.'),
  [('tramitar la posesión, porque la persona ya fue nombrada y la falta del título puede subsanarse en cualquier momento después de posesionarse', 'Dar posesión a sabiendas de la falta del requisito está prohibido.'),
   ('tramitar la posesión y dejar una nota en la hoja de vida, porque la constancia interna demuestra la buena fe de la oficina de talento humano', 'La nota no corrige la posesión irregular.'),
   ('negarse a tramitar la posesión e informar al nombrado que su nombramiento quedó revocado, porque la auxiliar puede revocar actos de su jefe', 'Revocar el nombramiento no le corresponde a la auxiliar.')],
  'Ley 1952 de 2019, art. 39, num. 15', lib='L1952', d=2, b=3, f='mejor',
  r='Sin requisitos no hay posesión: está prohibido darla a sabiendas.'),
]

EX = {
'M04q49': "**La regla.** La Ley 1952 de 2019, art. 39, num. 14, prohíbe a todo servidor público ordenar el pago o percibir remuneración oficial por servicios no prestados, o por cuantía superior a la legal. El art. 38 le impone cumplir las órdenes del superior que no sean contrarias a la Constitución y la ley. **Interpretación.** Ocultar una novedad de nómina para que se paguen días no trabajados contribuye directamente a la conducta prohibida; la orden del coordinador no exime de responsabilidad porque es contraria a la ley. **En este caso.** El auxiliar debe reportar las ausencias y, si la presión continúa, dejar constancia escrita. **Las trampas.** Escudarse en la orden; aplazar el descuento; tolerar «parcialmente» la ausencia.",
'M04q50': "**La regla.** La Ley 1952 de 2019, art. 39, num. 13, prohíbe desempeñar simultáneamente más de un empleo público o recibir más de una asignación que provenga del tesoro público, o de empresas o instituciones en las que tenga parte mayoritaria el Estado, salvo los casos expresamente determinados por la ley. Aclara que por tesoro público se entiende el de la Nación, las entidades territoriales y las descentralizadas. La Constitución, art. 128, consagra la misma regla. **Interpretación.** La prohibición no depende del horario ni del orden de la entidad; solo la ley puede crear excepciones. **En este caso.** El empleo en la personería es un segundo empleo público con salario del tesoro municipal. **Las trampas.** Creer que basta con que no se crucen los horarios; excluir el tesoro territorial; repartir el salario.",
'M04q51': "**La regla.** La Ley 1952 de 2019, art. 39, num. 15, prohíbe nombrar o elegir para el desempeño de cargos públicos a personas que no reúnan los requisitos constitucionales, legales o reglamentarios, o darles posesión a sabiendas de tal situación. **Interpretación.** La verificación de requisitos se hace antes de la posesión; quien tramita la posesión conociendo la falta incurre en la conducta prohibida. Advertir por escrito protege a la auxiliar y permite que la autoridad competente decida. **En este caso.** La auxiliar debe advertir la falta del título y no tramitar el acta. **Las trampas.** Pensar que el requisito se subsana después; creer que una nota interna basta; atribuirse la facultad de revocar el nombramiento.",
}
