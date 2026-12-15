# -*- coding: utf-8 -*-
"""Banco v1.4 · M09 Elaboración de documentos de oficina. Casos propios en estilo calibrado (q27-q31)."""
from _h import MQ

QS = [
MQ('M09q27', 'Un auxiliar redacta un oficio para un ciudadano en el que menciona tres veces el «SIRI», dos veces el «SGC» y una vez la «OCI», sin explicar qué significan. Su jefe le dice que el ciudadano probablemente no conoce esas siglas y le pide revisar el texto antes de enviarlo por correo certificado.',
   'Considerando las pautas de lenguaje claro para comunicaciones dirigidas a la ciudadanía, la corrección más adecuada es',
  ('escribir el nombre completo la primera vez que aparece cada sigla, con la sigla entre paréntesis, y usarla después', 'Lenguaje claro: explicar las siglas en su primera mención.'),
  [('dejar las siglas como están, porque las siglas oficiales de la entidad son de conocimiento público y no requieren explicación en ningún documento', 'El ciudadano no tiene por qué conocerlas.'),
   ('reemplazar todas las siglas por sus nombres completos cada vez que aparezcan, aunque el texto quede largo y repetitivo', 'Basta con explicarlas la primera vez; repetir alarga sin aportar.'),
   ('agregar al final del oficio un glosario con las siglas de toda la entidad, para que el ciudadano consulte las que necesite', 'Un glosario general aleja la explicación de donde se necesita.')],
  'Guía de lenguaje claro para servidores públicos (DNP); GTC 185 de 2009', lib='GTC185', d=1, b=3, f='mejor',
  r='Siglas: nombre completo y sigla entre paréntesis la primera vez.'),

MQ('M09q28', 'La Procuraduría Provincial de Socorro responde por oficio una petición radicada por un ciudadano con el número 2027-ER-004512. El auxiliar redacta una respuesta completa, pero no menciona en ninguna parte a qué solicitud corresponde. El ciudadano ha presentado otras dos peticiones en el mismo mes sobre temas parecidos.',
   'De acuerdo con las pautas para elaborar comunicaciones oficiales de respuesta, lo que debe agregar el auxiliar es',
  ('una referencia o asunto que identifique la petición que se responde, con el número de radicado y la fecha de esa solicitud', 'GTC 185: asunto o referencia que vincula la respuesta con la solicitud.'),
  [('una copia completa de la petición original al final del oficio, porque es la única forma de demostrar a qué solicitud se está dando respuesta', 'Basta con referenciar el radicado; no hace falta copiar la petición.'),
   ('el número de cédula del ciudadano en el asunto, porque con ese dato basta para que él identifique cuál de sus peticiones se responde', 'La cédula no distingue entre tres peticiones del mismo ciudadano.'),
   ('nada adicional, porque el ciudadano conoce sus peticiones y podrá deducir por el contenido de la respuesta a cuál de ellas corresponde', 'La referencia evita confusiones y facilita el control.')],
  'GTC 185 de 2009', lib='GTC185', d=1, b=3, f='mejor',
  r='Respuesta: citar el radicado y la fecha de la petición que se responde.'),

MQ('M09q29', 'Una auxiliar elabora un oficio dirigido al alcalde de un municipio y le adjunta un informe de 12 folios y un CD con fotografías. En el cuerpo del oficio dice «adjunto lo solicitado», pero no deja ninguna otra indicación. Al recibir el sobre, la alcaldía dice que solo llegó el informe y que el CD no venía.',
   'Considerando las pautas para elaborar comunicaciones oficiales con documentos adjuntos, lo que debió hacer la auxiliar es',
  ('relacionar los anexos al final del oficio, indicando qué son y cuántos son, por ejemplo el informe en 12 folios y un CD', 'GTC 185: línea de anexos con su descripción y cantidad.'),
  [('escribir «adjunto lo solicitado» con letra en negrita, porque destacar la frase en el cuerpo del oficio es suficiente para dejar constancia de los anexos', 'La negrita no identifica qué se anexa ni cuánto.'),
   ('enviar los anexos en un sobre aparte y sin oficio remisorio, porque mezclar el oficio con los anexos genera confusión en la entidad que los recibe', 'Los anexos van con el oficio y relacionados en él.'),
   ('no relacionar los anexos, porque la entidad que recibe tiene la obligación de revisar el sobre y dejar constancia de lo que encontró dentro', 'Quien envía debe relacionar lo que remite.')],
  'GTC 185 de 2009', lib='GTC185', d=1, b=3, f='mejor',
  r='Anexos: relacionarlos al final, con descripción y cantidad.'),

MQ('M09q30', 'En el acta de una reunión del Comité de Archivo, el auxiliar escribió en los compromisos: «revisar las tablas de retención y avanzar con las transferencias». Un mes después nadie ha hecho nada, y cada asistente dice que pensaba que la tarea le correspondía a otro. El presidente del comité pide mejorar la redacción de las próximas actas.',
   'De acuerdo con las pautas para la elaboración de actas de reuniones y comités, los compromisos acordados en la reunión deben redactarse',
  ('de forma concreta, indicando para cada tarea quién es el responsable de cumplirla y la fecha límite en que debe hacerlo', 'GTC 185: compromisos con responsable y fecha.'),
  [('de forma general y sin nombres, para que todos los asistentes se sientan igualmente responsables de cumplir las tareas acordadas en la reunión', 'Sin responsable concreto, nadie responde.'),
   ('solo en la grabación de la reunión, porque el acta es un resumen y no debe extenderse con el detalle de quién hace cada una de las tareas', 'Los compromisos son parte esencial del acta.'),
   ('en un documento aparte que solo conozca el presidente del comité, para que él haga el seguimiento de manera reservada', 'Los compromisos deben constar en el acta que firman los asistentes.')],
  'GTC 185 de 2009', lib='GTC185', d=1, b=3, f='mejor',
  r='Compromisos del acta: qué, quién y para cuándo.'),

MQ('M09q31', 'Un auxiliar de la Procuraduría Regional de Santander prepara un oficio para la secretaria de Hacienda del departamento. En el encabezado escribe solo «Señora Secretaria, Gobernación». El área de correspondencia le devuelve el oficio porque no podrá entregarse ni dejar constancia de recibo con esos datos.',
   'Considerando los datos del destinatario que exigen las pautas para elaborar comunicaciones oficiales, el auxiliar debe completar',
  ('el tratamiento, el nombre completo, el cargo, el nombre de la entidad, la dirección y la ciudad de la persona destinataria', 'GTC 185: datos completos del destinatario.'),
  [('solo el número de teléfono de la Gobernación, porque con ese dato el mensajero puede llamar y averiguar a quién debe entregar el oficio', 'El teléfono no reemplaza los datos del destinatario.'),
   ('únicamente el nombre del gobernador, porque toda comunicación dirigida a una dependencia departamental debe ir a nombre del jefe de la entidad', 'Debe dirigirse a quien corresponde, con sus datos.'),
   ('el correo personal de la secretaria, porque los oficios dirigidos a otras entidades deben enviarse a los correos personales de los funcionarios', 'Se usan los canales institucionales.')],
  'GTC 185 de 2009', lib='GTC185', d=1, b=3, f='mejor',
  r='Destinatario: tratamiento, nombre, cargo, entidad, dirección y ciudad.'),
]

EX = {
'M09q27': "**La regla.** Las pautas de lenguaje claro que promueve el Gobierno nacional (Guía de lenguaje claro para servidores públicos) piden escribir pensando en el lector: frases cortas, palabras conocidas y siglas explicadas. La práctica recomendada, también en las normas técnicas de documentación como la GTC 185, es escribir el nombre completo la primera vez, seguido de la sigla entre paréntesis, y usar la sigla en las menciones siguientes. **Interpretación.** El ciudadano no tiene por qué conocer el lenguaje interno de la entidad; una sigla sin explicar es una barrera de comprensión. **En este caso.** «Sistema de Información de Registro de Sanciones y Causas de Inhabilidad (SIRI)», «Sistema de Gestión de Calidad (SGC)» y «Oficina de Control Interno (OCI)» la primera vez. **Las trampas.** Suponer que las siglas son conocidas; repetir el nombre completo siempre; mandar al lector a un glosario lejano.",
'M09q28': "**La regla.** Las pautas de documentación organizacional (GTC 185) incluyen en las comunicaciones un asunto o referencia que sintetiza el tema y permite identificar el documento al que se responde, con su número de radicado y fecha cuando existe. **Interpretación.** La referencia vincula la respuesta con la solicitud en el expediente y en el sistema de radicación; evita confusiones cuando el ciudadano tiene varias peticiones y facilita el control de los términos. **En este caso.** El auxiliar agrega, por ejemplo: «Asunto: respuesta a su petición radicada con el número 2027-ER-004512 del [fecha]». **Las trampas.** Copiar toda la petición; usar la cédula, que no distingue entre peticiones; confiar en que el ciudadano deduzca a cuál se responde.",
'M09q29': "**La regla.** Las pautas de documentación organizacional (GTC 185) prevén que, cuando una comunicación lleva documentos adjuntos, se relacionen al final, después de la firma, en la línea de anexos, indicando qué se anexa y en qué cantidad (número de folios, unidades o medios). **Interpretación.** La relación de anexos permite verificar en el envío y en el recibo que llegó lo que se remitió, y deja constancia en caso de reclamo. «Adjunto lo solicitado» no dice qué ni cuánto. **En este caso.** La auxiliar debió escribir, por ejemplo: «Anexos: informe técnico (12 folios) y un CD con fotografías»; así se habría advertido la falta del CD al alistar el sobre. **Las trampas.** Confiar en la negrita; enviar los anexos sin oficio; trasladar al destinatario la carga de verificar.",
'M09q30': "**La regla.** Las pautas para elaborar actas (GTC 185) indican que el acta debe registrar lo tratado y decidido, y los compromisos con el nombre del responsable y la fecha de cumplimiento. **Interpretación.** Un compromiso sin responsable ni fecha no se puede exigir ni hacer seguimiento; diluir la responsabilidad entre todos equivale, en la práctica, a que nadie la asuma. **En este caso.** El acta debió decir, por ejemplo: «Revisar las tablas de retención de la Secretaría General: responsable, [nombre], fecha, 15 de abril». En la siguiente reunión se revisa el cumplimiento de cada compromiso. **Las trampas.** Redactar en general «para que todos se sientan responsables»; dejarlos solo en una grabación; llevarlos en un documento aparte.",
'M09q31': "**La regla.** Las pautas de documentación organizacional (GTC 185) indican que los datos del destinatario incluyen el tratamiento (por ejemplo, «Doctora»), el nombre completo, el cargo, el nombre de la entidad, la dirección y la ciudad. **Interpretación.** Con datos completos la correspondencia se entrega a la persona correcta, se obtiene constancia de recibo y el documento cumple su finalidad. **En este caso.** El auxiliar debe escribir, por ejemplo: «Doctora [nombre completo], Secretaria de Hacienda, Gobernación de Santander, [dirección], Bucaramanga». **Las trampas.** Sustituir los datos por un teléfono; dirigir todo al gobernador; usar correos personales en lugar de los canales institucionales.",
}
