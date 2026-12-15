# -*- coding: utf-8 -*-
"""Banco ampliado v1.3 · M02 Estructura y organización de la PGN (q11-q24)."""
from _h import MQ

QS = [
MQ('M02q11', 'En la Procuraduría Provincial de Instrucción de Tunja terminó la investigación disciplinaria contra un secretario de hacienda municipal. Las pruebas muestran que pudo cometer una falta grave. El procurador provincial le pide al auxiliar que organice el expediente para la siguiente actuación.', 'De acuerdo con la separación de funciones de la Ley 2094 de 2021, la siguiente actuación de la procuraduría de instrucción es',
  ('formular el pliego de cargos o archivar, y luego remitir a juzgamiento, porque el juicio lo adelanta otro funcionario', 'Correcto. Ley 1952, art. 12 (mod. Ley 2094): quien instruye no juzga.'),
  [('dictar el fallo sancionatorio, porque fue la misma procuraduría la que recaudó todas las pruebas', 'Es justamente lo que prohíbe la separación entre instrucción y juzgamiento.'),
   ('enviar el expediente a la Fiscalía para que decida si sanciona, porque la falta es grave', 'La Fiscalía no decide faltas disciplinarias.'),
   ('citar a audiencia de juzgamiento y decidir en ella, porque así se garantiza el debido proceso', 'El juicio lo dirige la procuraduría de juzgamiento.')],
  'Ley 1952 de 2019, art. 12 (mod. Ley 2094 de 2021)', lib='L2094', d=2, b=3, f='quien', r='Instrucción: investiga y formula cargos o archiva. Juzgamiento: decide.'),
MQ('M02q12', 'La Procuraduría Provincial de Juzgamiento de Cúcuta sancionó con suspensión a un funcionario municipal. El abogado del sancionado radica un recurso de apelación y pregunta al auxiliar quién lo va a resolver.', 'El auxiliar le explica que la apelación la resuelve',
  ('el superior funcional de la procuraduría que dictó el fallo, porque el proceso disciplinario tiene doble instancia', 'Correcto. Ley 1952, art. 12 (mod. Ley 2094).'),
  [('la misma procuraduría provincial de juzgamiento, porque conoce mejor el expediente', 'Eso sería reposición, no apelación.'),
   ('la procuraduría de instrucción que formuló los cargos, porque ella conoce las pruebas', 'Quien instruyó no puede decidir el recurso.'),
   ('el juez administrativo de Cúcuta, porque toda sanción disciplinaria se apela ante un juez', 'La segunda instancia disciplinaria es administrativa.')],
  'Ley 1952 de 2019, art. 12 (mod. Ley 2094 de 2021)', lib='L2094', d=2, b=2, f='quien', r='Doble instancia: la apelación la decide el superior funcional.'),
MQ('M02q13', 'En la Delegada Disciplinaria de Instrucción 3 para Vigilancia Administrativa, el abogado defensor de un investigado solicita copia completa del expediente. La investigación todavía está en etapa reservada, porque no se han formulado cargos. Una compañera le dice al auxiliar que no le entregue nada «porque todo es reservado».', 'Frente a esta solicitud, el auxiliar debe tener en cuenta que',
  ('la reserva no se opone a los sujetos procesales, de modo que el defensor puede conocer y obtener copia del expediente', 'Correcto. Ley 1952, art. 115: reserva «sin perjuicio de los derechos de los sujetos procesales».'),
  [('la reserva impide entregar copias a cualquier persona hasta que se formulen cargos, incluido el defensor', 'La reserva es frente a terceros, no frente a los sujetos procesales.'),
   ('el defensor solo puede ver el expediente en presencia del procurador, sin derecho a copias', 'Restricción no prevista.'),
   ('debe pedir autorización a la Oficina de Prensa, que decide qué información se entrega', 'Prensa no decide el acceso de los sujetos procesales.')],
  'Ley 1952 de 2019, art. 115', lib='L1952', d=2, b=4, f='quepasa', r='La reserva no aplica a los sujetos procesales.'),
MQ('M02q14', 'La persona que presentó una queja contra un funcionario de la Procuraduría Regional de Sucre llama para pedir copia de las declaraciones de los testigos y del informe de la investigación, que todavía está en etapa reservada. Insiste en que, como quejosa, tiene los mismos derechos que el investigado.', 'El auxiliar le debe explicar que',
  ('el quejoso no es sujeto procesal, por lo que no accede a la actuación reservada, aunque puede ampliar su queja y aportar pruebas', 'Correcto. Código General Disciplinario: facultades limitadas del quejoso; reserva del art. 115.'),
  [('el quejoso es sujeto procesal y por eso puede recibir copias de todo lo que obra en el expediente', 'El quejoso no tiene la calidad de sujeto procesal.'),
   ('puede recibir las copias si presenta un derecho de petición, que prevalece sobre la reserva', 'La petición no levanta una reserva legal.'),
   ('el quejoso pierde todo derecho una vez presentada la queja y no puede volver a intervenir', 'Puede ampliar la queja, aportar pruebas y recurrir ciertas decisiones.')],
  'Ley 1952 de 2019, art. 115', lib='L1952', d=3, b=4, f='quien', r='Quejoso: no es sujeto procesal; amplía la queja y aporta pruebas.'),
MQ('M02q15', 'Una empresa de vigilancia privada pide a un aspirante el certificado de antecedentes disciplinarios para contratarlo como guarda. El aspirante pregunta en la ventanilla de la Secretaría General cuál certificado debe descargar.', 'El auxiliar le indica que el certificado adecuado es el',
  ('ordinario, que muestra solo las sanciones e inhabilidades vigentes y sirve para uso general', 'Correcto. Ley 1952, art. 238; SIRI.'),
  [('especial, porque todas las empresas privadas exigen conocer cualquier anotación histórica', 'El especial es para posesión en cargos que exigen ausencia de antecedentes.'),
   ('especial, porque el ordinario no tiene validez para contratos de trabajo con particulares', 'El ordinario es el de uso general.'),
   ('judicial de la Policía, porque las empresas privadas no pueden pedir certificados a la PGN', 'Son certificados distintos; la PGN expide el disciplinario.')],
  'Ley 1952 de 2019, art. 238', lib='SIRI', d=1, b=2, f='mejor', r='Ordinario: sanciones vigentes, uso general.'),
MQ('M02q16', 'Un contratista entrega en la División Administrativa un certificado de antecedentes de tres hojas. Al revisarlo, el auxiliar nota que la primera hoja tiene un número de certificado y las otras dos tienen otro número diferente, aunque todas tienen el nombre del contratista.', 'Ante esta situación, el auxiliar debe',
  ('advertir que el certificado no es válido y pedir uno completo, porque todas sus hojas deben tener el mismo número', 'Correcto. Condición de validez del certificado SIRI.'),
  [('aceptarlo, porque lo importante es que todas las hojas tengan el nombre y la cédula del contratista', 'El número único es lo que identifica el certificado.'),
   ('aceptar solo la primera hoja y descartar las demás, porque esa es la que tiene la firma', 'Un certificado incompleto no es válido.'),
   ('corregir a mano los números de las hojas para que coincidan y archivarlo en la carpeta', 'Alterar un documento oficial es una falta grave.')],
  'Ley 1952 de 2019, art. 238; SIRI', lib='SIRI', d=1, b=3, f='quesigue', r='Certificado SIRI: completo y con el mismo número en todas sus hojas.'),
MQ('M02q17', 'Un procurador judicial de la Procuraduría Regional de Boyacá necesita una certificación de su tiempo de servicio para tramitar su pensión. Llama al auxiliar de la regional para preguntarle a qué dependencia del nivel central debe dirigir la solicitud.', 'La solicitud debe dirigirse a la',
  ('División de Gestión Humana, porque es la dependencia de la Secretaría General que administra las situaciones de los servidores', 'Correcto. Estructura de la Secretaría General (Decreto Ley 262 de 2000).'),
  [('División Financiera, porque la pensión implica el pago de dinero al servidor', 'La Financiera paga, pero no certifica el tiempo de servicio.'),
   ('Oficina de Selección y Carrera, porque el servidor ingresó a la entidad por concurso', 'Esa oficina adelanta los concursos, no expide certificaciones laborales.'),
   ('División de Registro de Sanciones, porque allí reposa la información histórica de cada servidor', 'Registro de Sanciones administra el SIRI, no las hojas de vida.')],
  'Decreto Ley 262 de 2000, art. 2 (estructura)', lib='D262', d=1, b=2, f='quien', r='Certificación laboral: Gestión Humana.'),
MQ('M02q18', 'En la Procuraduría Regional de Instrucción de Atlántico se dañaron dos impresoras y se acabaron las resmas de papel. El auxiliar debe tramitar el pedido para reponer los elementos de consumo y reportar los bienes dañados.', 'Estos trámites se adelantan ante la',
  ('División Administrativa, porque maneja el almacén, los inventarios y los recursos físicos de la entidad', 'Correcto. Estructura de la Secretaría General.'),
  [('División Financiera, porque la reposición de elementos implica una compra que debe pagarse', 'El pago es posterior; el pedido y el inventario son de la Administrativa.'),
   ('Oficina de Control Interno, porque los bienes dañados deben reportarse como un hallazgo de auditoría', 'La OCI evalúa; no gestiona el almacén.'),
   ('División de Gestión Humana, porque los elementos son para el trabajo de los servidores', 'Gestión Humana administra personal, no bienes.')],
  'Decreto Ley 262 de 2000, art. 2 (estructura)', lib='D262', d=1, b=2, f='quien', r='Almacén e inventarios: División Administrativa.'),
MQ('M02q19', 'Un proveedor de papelería llama a la Procuraduría Provincial de Ibagué porque no le han pagado una factura que la entidad ya recibió a satisfacción hace dos meses. El auxiliar verifica que el supervisor firmó el recibido y que la cuenta fue radicada.', 'Para hacer seguimiento al pago, el auxiliar debe consultar con la',
  ('División Financiera, que es la dependencia encargada de tramitar los pagos de las obligaciones de la entidad', 'Correcto. Estructura de la Secretaría General.'),
  [('División Administrativa, porque fue la que recibió la papelería en el almacén y conoce el contrato', 'El recibo ya se hizo; el pago es de la Financiera.'),
   ('Oficina de Prensa, para que publique un comunicado sobre los pagos pendientes a proveedores', 'Prensa no gestiona pagos.'),
   ('Procuraduría Delegada Preventiva, para que vigile el cumplimiento del contrato de papelería', 'Las delegadas preventivas vigilan a otras entidades, no los pagos internos.')],
  'Decreto Ley 262 de 2000, art. 2 (estructura)', lib='D262', d=1, b=2, f='quien', r='Pagos: División Financiera.'),
MQ('M02q20', 'Un periodista de un canal regional llega a la Procuraduría Regional del Cauca pidiendo una entrevista sobre un informe preventivo que la entidad publicó sobre el plan de alimentación escolar. El auxiliar de la ventanilla no conoce el informe en detalle.', 'Lo más adecuado es',
  ('remitir la solicitud a la Oficina de Prensa, que maneja las comunicaciones de la entidad con los medios', 'Correcto. La Oficina de Prensa es la vocera institucional.'),
  [('darle una entrevista con lo que sabe del informe, porque la información es pública', 'El auxiliar no es vocero institucional.'),
   ('negarle cualquier información, porque todos los informes de la Procuraduría son reservados', 'El informe preventivo publicado es público.'),
   ('pedirle que presente un derecho de petición y esperar 15 días para responder la entrevista', 'Una entrevista se canaliza con Prensa.')],
  'Decreto Ley 262 de 2000 (Oficina de Prensa)', lib='D262', d=1, b=3, f='quien', r='Medios de comunicación: Oficina de Prensa.'),
MQ('M02q21', 'La Procuraduría Provincial de Instrucción de Cúcuta formuló pliego de cargos a un inspector de policía de un municipio de Norte de Santander. El auxiliar debe enviar el expediente a la dependencia que adelantará el juicio.', 'En el nivel territorial, el juicio lo adelanta',
  ('una procuraduría de juzgamiento, porque las procuradurías territoriales se dividen en de instrucción y de juzgamiento', 'Correcto. Decreto Ley 262 de 2000 mod. Decreto Ley 1851 de 2021.'),
  [('la misma procuraduría provincial de instrucción, porque los procesos territoriales no tienen etapa de juzgamiento', 'Todos los procesos separan instrucción y juzgamiento.'),
   ('la Sala Disciplinaria del nivel central, porque todos los juicios se adelantan en Bogotá', 'Hay procuradurías de juzgamiento en el territorio.'),
   ('la personería del municipio, porque el inspector de policía es un servidor municipal', 'Una vez la PGN actúa, la personería no juzga el caso.')],
  'Decreto Ley 262 de 2000, art. 2 (mod. Decreto Ley 1851 de 2021)', lib='D262', d=2, b=3, f='quien', r='Territorio: procuradurías de instrucción y de juzgamiento.'),
MQ('M02q22', 'La PGN sancionó con destitución e inhabilidad general a un secretario de gobierno departamental, que no es de elección popular, y en otro proceso pidió sancionar a un alcalde por hechos parecidos. Un estudiante de práctica le pregunta al auxiliar por qué los dos casos se tramitan distinto.', 'La diferencia se explica porque',
  ('las sanciones de destitución, suspensión e inhabilidad a servidores de elección popular las decide el juez contencioso administrativo', 'Correcto. Ley 2094 de 2021 y sentencia C-030 de 2023.'),
  [('la PGN no tiene ninguna competencia disciplinaria sobre los alcaldes, que solo responden ante el Congreso', 'La PGN sí vigila la conducta de los elegidos popularmente.'),
   ('los secretarios departamentales solo pueden ser sancionados por la gobernación, no por la PGN', 'La PGN tiene poder preferente sobre todos los servidores.'),
   ('la sanción al secretario es jurisdiccional y la del alcalde es administrativa', 'La función disciplinaria de la PGN es administrativa en ambos casos.')],
  'Ley 2094 de 2021; Corte Constitucional, C-030 de 2023', lib='L2094', d=3, b=4, f='contrastado', r='Elección popular: destitución, suspensión e inhabilidad las decide el juez.'),
MQ('M02q23', 'En la inducción de nuevos auxiliares, un compañero afirma que la Sala Disciplinaria de la PGN es una sola sala que decide todos los casos importantes del país.', 'Usted le corrige diciendo que la Sala Disciplinaria',
  ('está organizada en tres salas, de instrucción, ordinaria de juzgamiento y de juzgamiento de servidores de elección popular', 'Correcto. Decreto Ley 262 de 2000 mod. Decreto Ley 1851 de 2021.'),
  [('se divide en dos salas, una para servidores del orden nacional y otra para los del orden territorial', 'La división es por instrucción y juzgamiento.'),
   ('es la Oficina de Control Interno Disciplinario, que decide los casos de los propios servidores de la PGN', 'Son dependencias distintas.'),
   ('fue suprimida por la Ley 2094 de 2021, que trasladó sus funciones a las procuradurías territoriales', 'La Sala se mantiene, reorganizada en tres salas.')],
  'Decreto Ley 262 de 2000 (mod. Decreto Ley 1851 de 2021)', lib='D262', d=2, b=1, f='comprension', r='Sala Disciplinaria: tres salas.'),
MQ('M02q24', 'Hace un mes, la Procuraduría Provincial de Armenia ordenó el archivo definitivo de una investigación contra un funcionario de la alcaldía, y la decisión quedó en firme. Un periodista pide conocer la decisión. Otro compañero dice que no se puede informar nada porque las investigaciones disciplinarias son reservadas.', 'Frente al compañero, el auxiliar debe precisar que',
  ('la reserva se levanta con el archivo definitivo, de modo que la decisión puede darse a conocer por los canales institucionales', 'Correcto. Ley 1952, art. 115.'),
  [('la reserva es permanente y cubre la actuación incluso después del archivo definitivo', 'La reserva tiene límite temporal.'),
   ('la reserva solo se levanta cuando hay fallo sancionatorio, nunca con un archivo', 'El archivo definitivo también levanta la reserva.'),
   ('la decisión solo puede conocerse si el funcionario investigado autoriza por escrito su divulgación', 'No depende del investigado.')],
  'Ley 1952 de 2019, art. 115', lib='L1952', d=2, b=3, f='contrastado', r='Reserva hasta cargos y citación a audiencia, o archivo definitivo.'),
]

EX = {
'M02q11': '''**La regla.** Desde la Ley 2094 de 2021, el disciplinable «será investigado y luego juzgado por funcionario diferente, independiente entre sí» (Ley 1952, art. 12, modificado). La procuraduría **de instrucción** investiga y, al cerrar, **formula pliego de cargos o archiva**. El juicio lo adelanta una procuraduría **de juzgamiento**.

**Interpretación.** Separar las etapas protege la imparcialidad: quien recogió las pruebas tiende a confirmar su propia hipótesis; otro funcionario las valora con distancia.

**En este caso.** La provincial de instrucción de Tunja formula cargos (o archiva) y remite el expediente a juzgamiento.

**Las trampas.** Fallar en instrucción viola el art. 12. La Fiscalía no decide faltas disciplinarias. La audiencia de juzgamiento la dirige otra dependencia.''',
'M02q12': '''**La regla.** El proceso disciplinario tiene **doble instancia** (Ley 1952, art. 12, mod. Ley 2094). La apelación contra el fallo de primera instancia la decide el **superior funcional** de quien lo dictó.

**Interpretación.** La segunda instancia es una garantía del investigado: otro funcionario, de mayor jerarquía, revisa la decisión. En la PGN sigue siendo una decisión administrativa, no judicial.

**En este caso.** El auxiliar radica el recurso y explica que lo resuelve el superior funcional de la provincial de juzgamiento.

**Las trampas.** Que decida la misma provincial confunde apelación con reposición. La instrucción no puede decidir recursos del juicio. La apelación disciplinaria no va a un juez.''',
'M02q13': '''**La regla.** Las actuaciones disciplinarias son **reservadas** hasta que se cite a audiencia y se formule pliego de cargos, o se ordene el archivo definitivo, **«sin perjuicio de los derechos de los sujetos procesales»** (Ley 1952, art. 115). El investigado y su defensor son sujetos procesales.

**Interpretación.** La reserva protege la investigación y el buen nombre frente a **terceros**; no puede impedir la defensa de quien es investigado.

**En este caso.** El defensor puede conocer el expediente y pedir copias.

**Las trampas.** Extender la reserva al defensor viola el derecho de defensa. Exigir que solo lo vea con el procurador es una restricción inventada. Prensa no decide sobre el acceso de los sujetos procesales.''',
'M02q14': '''**La regla.** En el Código General Disciplinario, el **quejoso no es sujeto procesal**: puede presentar y ampliar la queja, aportar pruebas y recurrir algunas decisiones (como el archivo), pero no tiene acceso a la actuación reservada (Ley 1952, art. 115).

**Interpretación.** La queja pone en marcha la investigación, pero el proceso es entre el Estado y el investigado. Darle al quejoso acceso pleno pondría en riesgo la reserva y el buen nombre del investigado.

**En este caso.** El auxiliar le explica sus facultades y no entrega las copias.

**Las trampas.** Igualarlo al investigado. Creer que un derecho de petición levanta una reserva legal. Decir que pierde todo derecho después de la queja.''',
'M02q15': '''**La regla.** El SIRI (Ley 1952, art. 238) permite dos certificados: el **ordinario**, con las sanciones e inhabilidades **vigentes**, de uso general; y el **especial**, con **todas** las anotaciones, para la posesión en cargos que exigen ausencia de antecedentes.

**Interpretación.** Una sanción ya cumplida no debería perseguir de por vida a una persona en un empleo privado; por eso el certificado general muestra solo lo vigente.

**En este caso.** Para un empleo de vigilancia privada basta el ordinario, que se descarga en la página de la PGN.

**Las trampas.** Pedir el especial «por si acaso». Decir que el ordinario no sirve con particulares. Confundir con el certificado judicial de la Policía.''',
'M02q16': '''**La regla.** El certificado de antecedentes del SIRI solo es válido **completo** y con el **mismo número** en todas sus hojas. Ese número es el que permite verificar su autenticidad en la página de la PGN.

**Interpretación.** Si las hojas tienen números distintos, pueden venir de certificados diferentes, mezclados o alterados. El auxiliar que recibe soportes debe revisarlos, no solo archivarlos (función 6 del cargo).

**En este caso.** Se informa al contratista que debe aportar un certificado completo y vigente.

**Las trampas.** Aceptarlo por el nombre. Quedarse solo con una hoja. Corregir a mano: alterar un documento es una falta grave y puede ser delito.''',
'M02q17': '''**La regla.** La Secretaría General de la PGN tiene divisiones de apoyo (Decreto Ley 262 de 2000): **Gestión Humana** (servidores: vinculación, situaciones administrativas, certificaciones, historias laborales), **Administrativa** (bienes, almacén, servicios), **Financiera** (presupuesto y pagos) y **Registro de Sanciones** (SIRI).

**Interpretación.** Para ubicar la dependencia, pregunte de qué es el trámite: si es de una persona como servidor, es de Gestión Humana.

**En este caso.** La certificación del tiempo de servicio la expide Gestión Humana.

**Las trampas.** Financiera paga, no certifica tiempos. Selección y Carrera adelanta concursos. Registro de Sanciones maneja antecedentes, no historias laborales.''',
'M02q18': '''**La regla.** La **División Administrativa** de la Secretaría General gestiona los recursos físicos: almacén, inventarios, mantenimiento y suministros. Ante ella se tramitan los **pedidos** de elementos de consumo y se reportan los **bienes devolutivos** dañados para su baja o reparación.

**Interpretación.** Es la misma lógica de la función 8 del cargo: verificar inventarios y hacer los trámites ante el almacén.

**En este caso.** El auxiliar elabora la orden de pedido de resmas y reporta las impresoras dañadas a la Administrativa.

**Las trampas.** La Financiera interviene después, en el pago. La OCI no administra bienes. Gestión Humana administra personas.''',
'M02q19': '''**La regla.** La **División Financiera** tramita el presupuesto y los **pagos** de las obligaciones de la entidad, una vez el supervisor certifica el recibo a satisfacción y la cuenta se radica con sus soportes.

**Interpretación.** El auxiliar no paga, pero sí puede hacer seguimiento y verificar que los soportes estén completos (función 6).

**En este caso.** El recibo ya está; el seguimiento del pago se hace con la Financiera.

**Las trampas.** La Administrativa ya cumplió su parte. Prensa no gestiona pagos. Las delegadas preventivas vigilan a otras entidades, no la tesorería propia.''',
'M02q20': '''**La regla.** La **Oficina de Prensa** maneja las comunicaciones de la PGN con los medios y es la que canaliza entrevistas y comunicados. Los informes preventivos publicados son información pública, pero las declaraciones institucionales las dan los voceros autorizados.

**Interpretación.** Un auxiliar que habla con medios sin conocer el informe puede dar información incompleta o equivocada a nombre de la entidad.

**En este caso.** Se remite al periodista a Prensa, que coordinará con el procurador regional.

**Las trampas.** Dar la entrevista por cuenta propia. Decir que todo es reservado (el informe está publicado). Convertir una solicitud de entrevista en un derecho de petición de 15 días.''',
'M02q21': '''**La regla.** Con el Decreto Ley 1851 de 2021, las procuradurías territoriales (regionales, distritales y provinciales) se organizaron como **de instrucción** o **de juzgamiento**. Formulado el pliego de cargos en instrucción, el expediente pasa a la de **juzgamiento** competente.

**Interpretación.** La separación no es solo del nivel central: aplica en todo el país. En la OPEC hay una vacante en la Provincial de Juzgamiento de Cúcuta.

**En este caso.** El expediente se remite a la procuraduría de juzgamiento competente.

**Las trampas.** Decir que en el territorio no hay juzgamiento. Mandar todo a Bogotá. Devolver el caso a la personería cuando la PGN ya actúa.''',
'M02q22': '''**La regla.** La función disciplinaria de la PGN es **administrativa** (C-030 de 2023 declaró inexequible su calificación de «jurisdiccional»). Por eso, las sanciones de **destitución, suspensión e inhabilidad** a servidores de **elección popular** las decide el **juez contencioso administrativo**; a los demás servidores la PGN los sanciona directamente.

**Interpretación.** La Convención Americana exige que un funcionario elegido por voto popular solo pierda sus derechos políticos por decisión judicial.

**En este caso.** Al secretario lo sancionó la PGN; el caso del alcalde debe pasar por el juez.

**Las trampas.** Decir que la PGN no vigila alcaldes. Negar el poder preferente. Llamar jurisdiccional la sanción del secretario.''',
'M02q23': '''**La regla.** La **Sala Disciplinaria** de la PGN se mantiene, organizada en **tres salas**, cada una con tres procuradores delegados: **de Instrucción**, **Ordinaria de Juzgamiento** y **de Juzgamiento de Servidores Públicos de Elección Popular** (Decreto Ley 262 de 2000, mod. Decreto Ley 1851 de 2021).

**Interpretación.** Las tres salas reproducen en el nivel más alto la separación entre investigar y juzgar, y dan un tratamiento especial a los elegidos popularmente.

**En este caso.** El compañero confunde una sala única con la estructura actual.

**Las trampas.** No se divide por orden nacional y territorial. No es la oficina de control interno disciplinario. La Ley 2094 no la suprimió.''',
'M02q24': '''**La regla.** La reserva de la actuación disciplinaria dura hasta que se cite a audiencia y se formule pliego de cargos, **o se ordene el archivo definitivo** (Ley 1952, art. 115). Después, la decisión puede conocerse, respetando los datos personales protegidos.

**Interpretación.** Es el caso contrastado de la pregunta M02q02: allí la investigación estaba en curso y era reservada; aquí ya hay archivo definitivo en firme.

**En este caso.** El auxiliar corrige al compañero y canaliza la solicitud del periodista con Prensa.

**Las trampas.** Creer que la reserva es perpetua. Pensar que solo la levanta un fallo sancionatorio. Hacer depender la publicidad del investigado.''',
}
