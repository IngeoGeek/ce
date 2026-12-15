# -*- coding: utf-8 -*-
"""Banco v1.7 · M08 Transparencia y acceso a la información. Casos de dificultad 3 (q50-q54).
Ley 1712 de 2014, arts. 3, 4 par., 5 par., 6 lit. k, 19, 21 y 28, leídos en el normograma de la Procuraduría,
con el condicionamiento de la Sentencia C-274 de 2013 sobre el documento en construcción."""
from _h import MQ

QS = [
MQ('M08q50', "Un líder comunal de un municipio de Cesar quiere conocer los contratos de mantenimiento de vías que firmó la alcaldía con un consorcio. Le cuenta al auxiliar de la Procuraduría Provincial que teme por su seguridad y la de su familia si en la alcaldía se enteran de que él hizo la pregunta, porque ya recibió amenazas por denuncias anteriores. Pregunta si de todos modos debe radicar la solicitud con su nombre en la alcaldía.",
   "Frente al temor del líder comunal y lo que prevé la Ley 1712 de 2014 para quien pide información en riesgo, la orientación correcta es que",
  ("puede pedir ante el Ministerio Público el trámite especial con identificación reservada, para que su nombre no llegue a la alcaldía", "Art. 4, par.: identificación reservada ante el Ministerio Público."),
  [("debe radicarla con su nombre completo, porque la ley exige identificar al peticionario para que la alcaldía pueda notificarle la respuesta", "La ley prevé justo la excepción a esa identificación cuando hay riesgo."),
   ("puede radicarla en la alcaldía como anónima, y la alcaldía decide si la tramita, porque las peticiones sin firma se archivan", "La vía es el Ministerio Público, y la ley no deja al arbitrio de la alcaldía tramitarla."),
   ("debe primero denunciar las amenazas ante la Fiscalía, porque solo con la denuncia radicada se abre la reserva de su identidad", "El parágrafo no exige denuncia previa: basta que el usuario considere el riesgo.")],
  'Ley 1712 de 2014, art. 4, par.; art. 23, lit. k', lib='L1712', d=3, b=4, f='mejor',
  r='Riesgo para su integridad o la de su familia: identificación reservada, pedida ante el Ministerio Público.'),

MQ('M08q51', "Una veedora ciudadana pide por correo a una empresa social del Estado la relación de los contratos de prestación de servicios del último año. La oficina jurídica le contesta que, antes de dar trámite, debe explicar para qué quiere la información y acreditar su calidad de veedora con el acto de inscripción, y que mientras no lo haga la solicitud queda suspendida. La veedora pregunta al auxiliar de la Procuraduría si esa exigencia es válida.",
   "Según los principios y reglas de la Ley 1712 de 2014 sobre quién pide y para qué, la respuesta correcta a la veedora es que la exigencia",
  ("no es válida, porque la información se entrega sin pedir causa ni motivación y la solicitud no se rechaza por falta de fundamentación", "Arts. 3 (no discriminación) y 25, par."),
  [("es válida en parte, porque puede pedir el motivo, pero no la calidad de veedora, ya que cualquier persona puede solicitarla", "No se puede exigir expresión de causa o motivación."),
   ("es válida, porque la ley de transparencia reserva la información contractual de las ESE a los veedores inscritos y a los órganos de control", "La información contractual es pública para toda persona."),
   ("es válida si la oficina la pide dentro de los diez días, porque así se interrumpe el término para responder la solicitud", "Ninguna exigencia de motivación es válida, se pida cuando se pida.")],
  'Ley 1712 de 2014, art. 3 (no discriminación); art. 25, par.', lib='L1712', d=3, b=4, f='contrastado',
  r='Sin expresión de causa ni motivación; ninguna solicitud se rechaza por fundamentación inadecuada o incompleta.'),

MQ('M08q52', "Una gobernación prepara el borrador de un plan de reubicación de familias en zona de riesgo. El documento aún está en discusión entre las secretarías y no ha sido aprobado. En la misma semana llegan dos solicitudes de copia del borrador: una de un ciudadano interesado y otra de la Contraloría Departamental, que adelanta una auditoría al programa. El jefe de la oficina quiere contestar igual a las dos.",
   "Aplicando la definición de documento en construcción de la Ley 1712 de 2014, con el alcance que le fijó la Corte Constitucional, la gobernación",
  ("puede negar el borrador al ciudadano por no ser información pública, pero no puede oponer esa razón a la Contraloría en su auditoría", "Art. 6, lit. k, condicionado: no es oponible a los organismos de control."),
  [("debe entregar el borrador a los dos, porque todo documento que reposa en los archivos de la entidad es información pública desde que se crea", "La ley excluye la información preliminar y no definitiva del proceso deliberatorio."),
   ("puede negarlo a los dos, porque un documento en construcción no es información pública para nadie mientras no se apruebe", "La Corte condicionó la norma: no es oponible a los organismos de control."),
   ("debe entregarlo al ciudadano con la marca de borrador y negarlo a la Contraloría hasta que termine la discusión entre secretarías", "Es al revés: la Contraloría no puede ser excluida, el ciudadano sí.")],
  'Ley 1712 de 2014, art. 6, lit. k; Sentencia C-274 de 2013', lib='L1712', d=3, b=4, f='contrastado',
  r='Documento en construcción: no es información pública, pero no se opone a los organismos de control ni a los jueces.'),

MQ('M08q53', "Una fundación privada sin ánimo de lucro ejecuta un convenio con el departamento para entregar alimentos a adultos mayores, con recursos públicos. Un periodista le pide a la fundación tres cosas: los informes de ejecución del convenio, la lista de proveedores pagados con esos recursos y la nómina completa de su personal administrativo, que se paga con donaciones privadas. La fundación consulta qué debe entregar.",
   "Teniendo en cuenta la regla especial de la Ley 1712 de 2014 para quienes reciben o intermedian fondos públicos, la fundación está obligada a",
  ("entregar los informes del convenio y los proveedores pagados con esos recursos, pero no la nómina pagada con donaciones privadas", "Art. 5, par.: solo la información relacionada con los fondos públicos."),
  [("entregar todo lo pedido, porque al recibir recursos públicos queda sujeta a la ley de transparencia en todas sus actividades y gastos", "La sujeción es parcial: solo respecto de los fondos públicos."),
   ("no entregar nada, porque es una persona jurídica privada y la ley de transparencia solo obliga a las entidades públicas", "La ley sí obliga a quien recibe o intermedia fondos públicos."),
   ("remitir la solicitud al departamento, porque es este, y no la fundación, quien responde por la información del convenio", "La fundación misma es sujeto obligado respecto de esos fondos.")],
  'Ley 1712 de 2014, art. 5, par.', lib='L1712', d=3, b=4, f='quien',
  r='Particular con fondos públicos: transparencia solo sobre la información de esos fondos.'),

MQ('M08q54', "Un ciudadano pide a un establecimiento penitenciario copia del contrato de vigilancia electrónica y de sus anexos técnicos. El establecimiento contesta en una línea que todo el expediente es reservado por razones de seguridad y no entrega nada. El ciudadano acude a la Procuraduría. Al revisar, el auxiliar advierte que solo uno de los anexos describe la ubicación de cámaras y puntos ciegos, y que el resto son pólizas, pagos y actas.",
   "De acuerdo con las reglas de la Ley 1712 de 2014 sobre la negativa por reserva y quién debe probarla, la actuación del establecimiento",
  ("no se ajusta a la ley, porque debía probar el daño y entregar una versión pública que reservara solo el anexo de cámaras", "Arts. 19, 21 y 28: carga de la prueba y divulgación parcial."),
  [("se ajusta a la ley, porque basta invocar la seguridad pública para que todo el expediente contractual quede bajo reserva", "La reserva debe probarse y limitarse a lo indispensable."),
   ("se ajusta a la ley si el ciudadano no demuestra para qué necesita los anexos técnicos y las pólizas del contrato", "La carga de la prueba es del sujeto obligado, no del ciudadano."),
   ("no se ajusta a la ley, porque la seguridad pública no es causal de reserva y el contrato debe entregarse completo con todos sus anexos", "La seguridad pública sí es causal, pero solo cubre lo que la justifica.")],
  'Ley 1712 de 2014, arts. 19, lit. b; 21 y 28', lib='L1712', d=3, b=4, f='quepasa',
  r='La reserva se prueba (daño presente, probable y específico) y cubre solo lo indispensable: versión pública del resto.'),
]

EX = {
'M08q50': """**La regla.** El parágrafo del artículo 4 de la Ley 1712 de 2014 dice que cuando el usuario considere que la solicitud de la información pone en riesgo su integridad o la de su familia, podrá solicitar ante el Ministerio Público el procedimiento especial de solicitud con identificación reservada. El artículo 23, literal k, asigna al Ministerio Público la función de entregar en debida forma las respuestas a esas peticiones.

**Interpretación.** La reserva protege al peticionario, no a la información. La información sigue siendo pública; lo que se oculta es quién la pide. Por eso la vía no es la alcaldía sino el Ministerio Público (Procuraduría, Defensoría o personería), que hace de intermediario. La Corte Constitucional (C-274 de 2013) señaló que basta que el ciudadano exponga ante el Ministerio Público las razones de su temor.

**En este caso.** El líder ya recibió amenazas y teme por su familia. El auxiliar le explica que puede pedir el trámite con identificación reservada ante el Ministerio Público, para que la alcaldía responda sin conocer su nombre.

**Las trampas.** Exigir que se identifique ante la alcaldía desconoce la excepción. El anónimo radicado en la alcaldía no es el procedimiento de la ley. Pedir una denuncia previa agrega un requisito que la norma no trae.""",
'M08q51': """**La regla.** El artículo 3 de la Ley 1712 de 2014 define el principio de no discriminación: los sujetos obligados deben entregar información a todas las personas que la soliciten, en igualdad de condiciones, sin hacer distinciones arbitrarias y sin exigir expresión de causa o motivación para la solicitud. El parágrafo del artículo 25 agrega que en ningún caso podrá ser rechazada la petición por motivos de fundamentación inadecuada o incompleta.

**Interpretación.** El acceso a la información pública no depende de quién pide ni de para qué. Una entidad no puede condicionar el trámite a que se explique el uso de la información ni a que se acredite una calidad especial, porque toda persona es titular del derecho (art. 24).

**En este caso.** La ESE exige el motivo y la inscripción como veedora, y suspende la solicitud mientras tanto. Las dos exigencias son contrarias a la ley; la relación de contratos es información pública y debe entregarse en el término legal.

**Las trampas.** La opción que acepta pedir el motivo y rechaza solo la calidad de veedora llega a una conclusión a medias. La que limita la información contractual a veedores inventa una restricción. La que habla de interrumpir el término confunde una solicitud de aclaración con una exigencia ilegal.""",
'M08q52': """**La regla.** El literal k del artículo 6 de la Ley 1712 de 2014 dice que no será considerada información pública aquella información preliminar y no definitiva, propia del proceso deliberatorio de un sujeto obligado en su calidad de tal. La Corte Constitucional, en la Sentencia C-274 de 2013, declaró exequible el artículo 6 bajo el entendido de que la definición de documento en construcción no le es oponible a los organismos de control, incluido el control político, ni a quienes imparten justicia, en ejercicio de sus funciones constitucionales.

**Interpretación.** La regla tiene dos caras. Frente al público, el borrador en discusión todavía no es información pública. Frente a los organismos de control y los jueces, esa razón no sirve para negar el documento.

**En este caso.** El plan de reubicación está en discusión y no se ha aprobado. Al ciudadano se le puede negar, de forma motivada, por ser documento en construcción. A la Contraloría, que audita el programa, no se le puede oponer esa razón.

**Las trampas.** Entregarlo a los dos olvida que la información preliminar no es pública. Negarlo a los dos desconoce el condicionamiento de la Corte. Entregarlo al ciudadano y negarlo a la Contraloría invierte la regla.""",
'M08q53': """**La regla.** El parágrafo del artículo 5 de la Ley 1712 de 2014 dice que las personas naturales o jurídicas que reciban o intermedien fondos o beneficios públicos territoriales y nacionales y no cumplan ninguno de los otros requisitos para ser sujetos obligados, solo deberán cumplir la ley respecto de aquella información que se produzca en relación con fondos públicos que reciban o intermedien.

**Interpretación.** Es una sujeción parcial. El particular no se vuelve entidad pública por ejecutar un convenio: queda obligado a dar acceso solo a la información ligada a los recursos públicos. Lo que maneja con recursos propios o donaciones privadas sigue fuera de la ley de transparencia.

**En este caso.** Los informes de ejecución del convenio y la lista de proveedores pagados con esos recursos se relacionan con fondos públicos, y la fundación debe entregarlos. La nómina administrativa pagada con donaciones privadas no está cubierta.

**Las trampas.** Entregar todo convierte la sujeción parcial en total. No entregar nada ignora que el parágrafo sí obliga a los particulares. Remitir al departamento traslada a otro una obligación que la ley pone en cabeza de quien recibe los fondos.""",
'M08q54': """**La regla.** El artículo 19 de la Ley 1712 de 2014 permite rechazar o denegar el acceso, de manera motivada y por escrito, a información reservada por razones como la seguridad pública (lit. b), siempre que el acceso esté expresamente prohibido por una norma legal o constitucional. El artículo 21 ordena hacer una versión pública que mantenga la reserva únicamente de la parte indispensable. El artículo 28 pone en el sujeto obligado la carga de aportar las razones y pruebas de que la información debe permanecer reservada y de demostrar que su revelación causaría un daño presente, probable y específico que excede el interés público del acceso.

**Interpretación.** La reserva no se presume ni se extiende a todo el expediente. Quien niega debe motivar, citar la norma que prohíbe el acceso, probar el daño y separar lo reservado de lo público.

**En este caso.** El anexo con la ubicación de cámaras y puntos ciegos puede afectar la seguridad. Las pólizas, los pagos y las actas no. Una respuesta de una línea que niega todo no cumple la carga de la prueba ni la divulgación parcial.

**Las trampas.** Basta invocar la seguridad: falso, hay que probar. Exigirle al ciudadano que demuestre para qué la quiere invierte la carga. Decir que la seguridad pública no es causal de reserva desconoce el artículo 19.""",
}
