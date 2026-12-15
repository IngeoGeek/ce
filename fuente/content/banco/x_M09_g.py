# -*- coding: utf-8 -*-
"""Banco v1.5 · M09 Elaboración de documentos de oficina. Casos propios en estilo calibrado (q32-q36).
Buenas prácticas de redacción y trazabilidad; Ley 1755 de 2015, art. 30 (peticiones entre autoridades)."""
from _h import MQ

QS = [
MQ('M09q32', 'El auxiliar de la Procuraduría Provincial de Honda termina el oficio de respuesta a una petición y el jefe, que está fuera de la sede, le dice: «Mándamelo a mi Gmail personal, lo firmo escaneado y desde ahí se lo envío al ciudadano, que es más rápido». El sistema de gestión documental de la entidad funciona con normalidad.',
   'Para que la respuesta quede como comunicación oficial de la entidad, el auxiliar debe proponerle al jefe que',
  ('el oficio se firme y se envíe por los medios institucionales, con su radicado de salida, para que quede registrado en el sistema de la entidad', 'Las comunicaciones oficiales se tramitan por los canales institucionales, con trazabilidad.'),
  [('se envíe desde el correo personal del jefe, porque lo que importa es que el ciudadano reciba la respuesta a tiempo y no el medio por el que se envía', 'Sin canal institucional ni radicado no hay trazabilidad.'),
   ('se envíe desde el correo personal y luego se imprima una copia para el archivo, porque así la entidad conserva el soporte en papel', 'La copia impresa no sustituye el registro de salida.'),
   ('se espere a que el jefe regrese a la sede, aunque se venza el término de la petición, porque solo una firma en tinta tiene valor', 'Se puede firmar y enviar por medios institucionales sin dejar vencer el término.')],
  'Procedimiento de gestión documental de la entidad; trazabilidad de las comunicaciones oficiales', lib='', d=1, b=3, f='mejor', v=True,
  r='Comunicación oficial: canal institucional y radicado de salida.'),

MQ('M09q33', 'Una niña de once años escribe a mano a la Procuraduría Regional de Arauca para contar que el puente que usa para ir a la escuela está roto y pregunta qué puede hacer la Procuraduría. El auxiliar recibe un borrador de respuesta lleno de citas legales y términos como «competencia preventiva» y «vigilancia superior».',
   'Considerando las pautas de lenguaje claro para comunicaciones dirigidas a la ciudadanía, la corrección más adecuada es',
  ('reescribir la respuesta con palabras sencillas que la niña entienda, diciéndole qué hará la entidad y qué puede hacer ella o su familia', 'Lenguaje claro: escribir para el lector real.'),
  [('dejar la respuesta como está, porque una comunicación oficial debe usar siempre los términos técnicos aunque el lector sea un menor de edad', 'Formal no es incomprensible; el lector define el lenguaje.'),
   ('dirigir la respuesta solo a los padres, porque los menores de edad no pueden presentar peticiones directamente ante las autoridades', 'Los menores sí pueden presentar peticiones.'),
   ('responder solo con un enlace a la página web de la entidad, porque allí está explicada en detalle toda la función preventiva de la Procuraduría', 'Un enlace no responde lo que la niña preguntó.')],
  'Buenas prácticas de lenguaje claro; Ley 1755 de 2015 (respuesta de fondo)', lib='', d=1, b=3, f='mejor', v=True,
  r='Escribir para el lector real: si es un niño, con palabras que entienda.'),

MQ('M09q34', 'Para un informe de la Procuraduría Regional de Caldas, el auxiliar debe pedir a la Secretaría de Educación departamental el número de sedes rurales sin agua potable. Prepara un oficio que solo dice: «Solicito información sobre las sedes educativas». El jefe le pide mejorarlo antes de firmar.',
   'Para que el oficio a la otra autoridad permita obtener a tiempo la información que se necesita, el auxiliar debe incluir',
  ('qué dato se pide exactamente, con su fecha de corte y formato, para qué se necesita y el plazo de diez días que tiene la autoridad para responder', 'Ley 1755 de 2015, art. 30; función 2 de la OPEC.'),
  [('solo la cita de la norma que obliga a la secretaría a responder, porque con esa cita la autoridad entenderá qué información se le está pidiendo', 'La cita no reemplaza la descripción precisa del dato.'),
   ('una lista de todos los datos que la secretaría pueda tener sobre las sedes, para que envíe la mayor cantidad posible de información disponible', 'Pedir todo dificulta la respuesta y el análisis.'),
   ('el plazo de quince días hábiles que se aplica a cualquier petición, porque la secretaría responde como si se tratara de un ciudadano particular cualquiera', 'Entre autoridades el término es de diez días.')],
  'Ley 1755 de 2015, art. 30', lib='L1755', d=2, b=3, f='mejor',
  r='Pedir información a otra entidad: dato preciso, corte, formato, para qué y plazo de 10 días.'),

MQ('M09q35', 'El jefe de la Procuraduría Provincial de Chiquinquirá revisó y aprobó la «versión 3» de un oficio, pero en la carpeta compartida hay cinco archivos con nombres parecidos («oficio final», «oficio final bueno», «oficio v3 corregido»). Al día siguiente, el auxiliar debe imprimir el documento para la firma.',
   'Para asegurar que se imprima y se firme el documento que el jefe realmente revisó y aprobó, el auxiliar debe',
  ('identificar la versión que el jefe aprobó, dejarla con un nombre claro y retirar o marcar como borradores las demás antes de imprimir', 'Control de versiones: se firma lo que se revisó.'),
  [('imprimir el archivo modificado más recientemente, porque el último que se guardó en la carpeta siempre es la versión que el jefe aprobó', 'La fecha de modificación no prueba la aprobación.'),
   ('imprimir el archivo que se llama «oficio final bueno», porque el nombre indica que es la versión definitiva que aprobó el jefe', 'Un nombre ambiguo no garantiza cuál fue revisado.'),
   ('imprimir todas las versiones y dejar que el jefe escoja cuál firma, para no tener que revisar el contenido de los archivos antes', 'Traslada al jefe un control que corresponde al auxiliar.')],
  'Buenas prácticas de control de documentos (versión vigente y aprobada)', lib='', d=1, b=3, f='quesigue', v=True,
  r='Se imprime y se firma la versión aprobada, con nombre claro; las demás, como borradores.'),

MQ('M09q36', 'La Procuraduría Provincial de Cartago debe responder a un ciudadano que pidió una certificación que la entidad no expide porque le corresponde a la alcaldía. El borrador dice solo: «No es posible acceder a su solicitud». El auxiliar debe revisarlo con criterios de lenguaje claro antes de pasarlo a firma.',
   'Considerando las pautas de lenguaje claro y el deber de orientar al ciudadano, la corrección más adecuada es',
  ('explicar por qué la Procuraduría no expide la certificación, indicar qué entidad lo hace y cómo puede pedirla, e informar el traslado si se hizo', 'Respuesta clara: el porqué, a dónde acudir y qué sigue.'),
  [('dejar el texto como está, porque una respuesta negativa debe ser breve y no conviene dar explicaciones que generen nuevas preguntas del ciudadano', 'Una negativa sin razones ni orientación no es clara.'),
   ('agregar la transcripción completa de las normas de competencia de la Procuraduría, para que el ciudadano entienda la negativa por sí mismo', 'Transcribir normas no orienta al ciudadano.'),
   ('cambiar el texto por «su solicitud está en trámite», para no darle una respuesta negativa al ciudadano y evitar que presente una queja', 'Sería una respuesta falsa.')],
  'Buenas prácticas de lenguaje claro; Ley 1755 de 2015, art. 21 (remisión por falta de competencia)', lib='L1755', d=2, b=3, f='mejor',
  r='Respuesta negativa: por qué, a quién acudir y qué sigue.'),
]

EX = {
'M09q32': "**La regla.** Las comunicaciones oficiales de una entidad se producen, firman, registran y envían por los canales institucionales, de modo que tengan radicado de salida y queden en el sistema de gestión documental. La Ley 1952 de 2019, art. 38, num. 5, ordena usar la información solo para los fines de la función. **Interpretación.** Un envío desde un correo personal no deja trazabilidad, expone los datos del ciudadano y dificulta probar que se respondió a tiempo. **En este caso.** Si el sistema funciona, el jefe puede firmar y la respuesta salir por el canal institucional sin demora. **Las trampas.** Creer que solo importa que llegue; pensar que una copia impresa basta; esperar la firma en tinta aunque venza el término.",
'M09q33': "**La regla.** Las pautas de lenguaje claro piden escribir para el lector real: palabras comunes, frases cortas y decirle qué hacer. Los menores de edad pueden presentar peticiones directamente, y la respuesta debe ser de fondo. **Interpretación.** Una respuesta técnica que la peticionaria no entiende no cumple su finalidad. Explicar con sencillez lo que hará la entidad y lo que puede hacer la niña o su familia es responder de verdad. **En este caso.** El auxiliar reescribe el borrador para una lectora de once años. **Las trampas.** Confundir formalidad con tecnicismo; negar a los menores la calidad de peticionarios; reemplazar la respuesta por un enlace.",
'M09q34': "**La regla.** La Ley 1755 de 2015, art. 30, dispone que cuando una autoridad formule una petición de información o de documentos a otra, esta deberá resolverla en un término no mayor de diez días. La función 2 del cargo pide obtener la información con trazabilidad. **Interpretación.** Una solicitud útil dice exactamente qué dato se necesita, con qué corte y en qué formato, para qué se usará y en qué plazo debe llegar; así la otra entidad responde bien a la primera vez. **En este caso.** El oficio debe precisar el número de sedes rurales sin agua potable, su fecha de corte y el plazo de diez días. **Las trampas.** Creer que la cita legal basta; pedir todo; aplicar el término general de quince días.",
'M09q35': "**La regla.** El control de documentos exige trabajar con la versión vigente y aprobada, identificada sin ambigüedad. **Interpretación.** La fecha de modificación o un nombre como «final bueno» no prueban cuál fue la versión revisada; firmar otra versión puede introducir errores que el jefe ya había corregido. Lo práctico es dejar un nombre claro para la aprobada y marcar las demás como borradores. **En este caso.** El auxiliar identifica la versión 3, la nombra claramente y la imprime. **Las trampas.** Confiar en la fecha del archivo; confiar en un nombre ambiguo; trasladar al jefe la verificación.",
'M09q36': "**La regla.** Las pautas de lenguaje claro piden explicar la decisión y decirle al lector qué debe hacer. La Ley 1755 de 2015, art. 21, dispone que si la autoridad no es competente lo informa al interesado y, si la petición es escrita, la remite al competente dentro de los cinco días siguientes, con copia al peticionario. **Interpretación.** Una negativa sin razones ni orientación deja al ciudadano sin saber a dónde ir. **En este caso.** La respuesta debe decir por qué la Procuraduría no expide la certificación, que corresponde a la alcaldía y cómo pedirla, e informar la remisión. **Las trampas.** Responder con una frase seca; transcribir normas; disfrazar la respuesta como «en trámite».",
}
