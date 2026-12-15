# -*- coding: utf-8 -*-
"""Banco ampliado v1.3 · M01 ¿Qué hace la Procuraduría? (q11-q22)."""
from _h import MQ

QS = [
MQ('M01q11', 'La Procuraduría Regional de Instrucción de Córdoba conoce, por una noticia de prensa, que la obra del hospital de un municipio lleva ocho meses paralizada y que el contrato vence en dos meses. Todavía no hay pérdida de recursos comprobada ni queja contra ningún servidor. El procurador regional decide convocar una mesa de seguimiento con el alcalde, el contratista y la interventoría para revisar el cronograma. El auxiliar debe clasificar la actuación en el sistema.', 'De acuerdo con las funciones misionales de la PGN, esa actuación corresponde a la función',
  ('preventiva, porque busca anticiparse al daño haciendo seguimiento a la gestión antes de que se materialice', 'Correcto. CP, art. 277, nums. 1 y 5.'),
  [('disciplinaria, porque la obra está paralizada y alguien debe responder por el retraso', 'Todavía no hay una conducta concreta que investigar: se actúa antes.'),
   ('de intervención, porque la Procuraduría actúa como parte dentro del contrato de obra', 'La intervención es dentro de un proceso judicial o administrativo; no se es parte del contrato.'),
   ('fiscal, porque se trata de proteger los recursos públicos destinados al hospital', 'El control fiscal es de la Contraloría.')],
  'Constitución Política, art. 277, nums. 1 y 5', lib='CP', d=1, b=3, f='quien', r='Antes del daño, seguimiento y alerta: preventiva.'),
MQ('M01q12', 'Un exempleado de una gobernación quiere reclamar unas prestaciones que le negaron y, antes de demandar ante lo contencioso administrativo, debe intentar una conciliación extrajudicial. Llega a la Procuraduría Provincial de Ibagué y pregunta si allí lo pueden atender o si debe ir a un juzgado.', 'El auxiliar lo orienta correctamente si le explica que',
  ('la conciliación extrajudicial en asuntos contencioso administrativos se adelanta ante los procuradores judiciales para asuntos administrativos', 'Correcto. La PGN ejerce la función de conciliación en estos asuntos (Ley 2220 de 2022).'),
  [('debe ir directamente a un juzgado administrativo, porque la PGN no interviene en asuntos laborales de los servidores públicos', 'Desconoce la función de conciliación de los agentes del Ministerio Público.'),
   ('debe acudir a un centro de conciliación privado, porque la PGN solo concilia los asuntos penales', 'En lo contencioso administrativo la conciliación extrajudicial es ante el Ministerio Público.'),
   ('debe presentar primero una queja disciplinaria contra quien le negó las prestaciones, como requisito previo', 'La queja disciplinaria no es requisito de la conciliación.')],
  'Ley 2220 de 2022 (conciliación); Constitución Política, art. 277, num. 7', lib='CP', d=2, b=3, f='quien', r='Conciliación contencioso administrativa: ante procuradores judiciales.'),
MQ('M01q13', 'En una visita preventiva al acueducto de un municipio del Cauca, la Procuraduría Regional encuentra que se pagó tres veces el mismo suministro de químicos, con un sobrecosto de 180 millones de pesos. El informe de la visita incluye fotos de la planta y las actas firmadas. El procurador regional le pide al auxiliar que proyecte los oficios de traslado.', 'Además de la actuación disciplinaria que corresponda, el traslado por el posible detrimento patrimonial debe dirigirse a',
  ('la Contraloría, porque el control fiscal sobre el manejo de los recursos públicos le corresponde a ella', 'Correcto. La PGN no ejerce control fiscal: da traslado (CP, arts. 267 y 277).'),
  [('la Fiscalía, porque todo sobrecosto en un contrato estatal es un delito que se investiga en el proceso penal', 'Si hay posible delito también se informa a la Fiscalía, pero el detrimento patrimonial es materia fiscal.'),
   ('la Defensoría del Pueblo, porque la comunidad del municipio tiene derecho al agua potable', 'La Defensoría promueve derechos humanos; no establece responsabilidad fiscal.'),
   ('la misma alcaldía, para que su oficina de control interno determine quién debe devolver el dinero', 'La OCI evalúa e informa; no declara responsabilidad fiscal.')],
  'Constitución Política, arts. 267 y 277', lib='CP', d=2, b=3, f='quien', r='Detrimento patrimonial: traslado a la Contraloría.'),
MQ('M01q14', 'En la inducción de nuevos servidores en Bogotá, un compañero de la División Gestión Humana afirma que la Defensoría del Pueblo es una entidad totalmente independiente del Ministerio Público y que el Procurador no tiene ninguna relación con ella.', 'Usted le responde que su compañero',
  ('no tiene razón, porque el Defensor del Pueblo forma parte del Ministerio Público y ejerce sus funciones bajo la suprema dirección del Procurador', 'Correcto. CP, arts. 118 y 281.'),
  [('tiene razón, porque el Defensor del Pueblo lo elige la Cámara de Representantes y no el Senado', 'Quién lo elige no cambia que forme parte del Ministerio Público.'),
   ('tiene razón, porque la Defensoría pertenece a la rama ejecutiva y depende del Presidente', 'La Defensoría no es de la rama ejecutiva.'),
   ('no tiene razón, porque la Defensoría es una dependencia interna de la Procuraduría, como la Secretaría General', 'Es una entidad distinta, aunque bajo la suprema dirección del Procurador.')],
  'Constitución Política, arts. 118 y 281', lib='CP', d=2, b=2, f='comprension', r='Defensoría: parte del Ministerio Público, bajo la suprema dirección del Procurador.'),
MQ('M01q15', 'La Personería de un municipio de Santander adelanta una investigación disciplinaria contra un concejal. Por la gravedad de los hechos, la Procuraduría Regional decide asumir el conocimiento del caso. El personero le pregunta al auxiliar de la regional qué debe hacer con el expediente que ya tiene.', 'Lo que corresponde es que la personería',
  ('remita el expediente a la Procuraduría y se abstenga de seguir actuando, porque la PGN ejerce un poder disciplinario preferente', 'Correcto. CP, art. 277, num. 6; Código General Disciplinario.'),
  [('continúe la investigación en paralelo, porque las dos entidades tienen la misma competencia disciplinaria', 'El poder preferente desplaza a la personería.'),
   ('archive su investigación y le pida al quejoso que presente una nueva queja ante la Procuraduría', 'No se archiva: se remite lo actuado.'),
   ('termine la investigación y luego envíe el fallo a la Procuraduría para que lo revise en segunda instancia', 'Al asumir la PGN, la personería deja de conocer.')],
  'Constitución Política, art. 277, num. 6', lib='CP', d=2, b=3, f='quesigue', r='Poder preferente: la PGN asume y la otra autoridad remite.'),
MQ('M01q16', 'Un procurador delegado de instrucción necesita inspeccionar los computadores de una entidad para verificar si se borraron archivos de un proceso de contratación. El jefe jurídico de la entidad sostiene que solo un fiscal puede ordenar esa diligencia y se niega a permitirla. El auxiliar debe preparar el oficio de respuesta.', 'Según la Constitución, el oficio debe recordar que la Procuraduría',
  ('tiene atribuciones de policía judicial para cumplir sus funciones y puede practicar las pruebas necesarias', 'Correcto. CP, art. 277, parágrafo.'),
  [('solo puede pedir información por escrito, porque las inspecciones son exclusivas de la Fiscalía', 'Desconoce las atribuciones de policía judicial de la PGN.'),
   ('necesita una orden previa de un juez de control de garantías para cualquier diligencia', 'No para el ejercicio de sus funciones de vigilancia y disciplinarias.'),
   ('puede hacer la inspección solo si el jefe de la entidad la autoriza por escrito', 'La facultad viene de la Constitución, no del permiso del vigilado.')],
  'Constitución Política, art. 277, parágrafo', lib='CP', d=2, b=3, f='quien', r='La PGN tiene atribuciones de policía judicial.'),
MQ('M01q17', 'Una estudiante de derecho que hace práctica en la Procuraduría Provincial de Tunja prepara una cartelera sobre la entidad. Escribe que el Procurador General es elegido por el Congreso en pleno, de una lista que presenta el Presidente, para un período de cinco años. Le pide al auxiliar que revise el texto.', 'El auxiliar le explica que el Procurador es elegido',
  ('por el Senado, de una terna integrada por candidatos del Presidente, la Corte Suprema y el Consejo de Estado, para cuatro años', 'Correcto. CP, art. 276.'),
  [('por el Congreso en pleno, de una terna del Presidente de la República, para cuatro años', 'Lo elige el Senado y la terna es de tres postulantes distintos.'),
   ('por la Cámara de Representantes, de una terna del Presidente, para cuatro años', 'Así se elige al Defensor del Pueblo, no al Procurador.'),
   ('por el Senado, de una terna de la Corte Suprema de Justicia, para un período de cinco años', 'La terna la integran tres postulantes y el período es de cuatro años.')],
  'Constitución Política, art. 276', lib='CP', d=1, b=1, f='comprension', r='Procurador: Senado, terna (Presidente, Corte Suprema, Consejo de Estado), 4 años.'),
MQ('M01q18', 'La Corte Constitucional estudia una demanda contra una ley que reforma el régimen de los servidores públicos. Un auxiliar del Despacho del Procurador recibe la comunicación de la Corte y le preguntan a qué dependencia debe enviarla para que un procurador delegado rinda el concepto en nombre de la entidad.', 'Lo correcto es advertir que el concepto en los procesos de control de constitucionalidad',
  ('lo rinde directamente el Procurador General, porque es una de las funciones que ejerce sin delegar', 'Correcto. CP, art. 278, num. 5, y art. 242, num. 2.'),
  [('lo rinde cualquier procurador delegado, porque el Procurador puede delegar todas sus funciones', 'Las funciones del art. 278 las ejerce directamente.'),
   ('lo rinde la Oficina Jurídica, porque se trata de un asunto de defensa judicial de la entidad', 'No es defensa judicial: es una función constitucional del Procurador.'),
   ('no es necesario, porque la Procuraduría solo interviene en los procesos penales y disciplinarios', 'En los procesos de constitucionalidad el concepto del Procurador es obligatorio.')],
  'Constitución Política, arts. 242 y 278', lib='CP', d=3, b=3, f='quien', r='Concepto en control de constitucionalidad: el Procurador, directamente.'),
MQ('M01q19', 'Varias familias desplazadas denuncian ante la Procuraduría Regional de Chocó que la alcaldía no les entrega la ayuda humanitaria a la que tienen derecho. El procurador regional pide al auxiliar que identifique con qué entidad del Ministerio Público debe coordinar la protección de estos derechos.', 'Según la Constitución, la Procuraduría protege los derechos humanos y asegura su efectividad con el auxilio de',
  ('el Defensor del Pueblo, que hace parte del Ministerio Público y promueve y divulga los derechos humanos', 'Correcto. CP, arts. 277, num. 2, y 282.'),
  [('la Fiscalía General, porque la falta de entrega de la ayuda humanitaria es siempre un delito', 'No toda omisión es delito, y la Fiscalía no es parte del Ministerio Público.'),
   ('la Contraloría General, porque la ayuda humanitaria se paga con recursos públicos', 'La Contraloría vigila el manejo de recursos; no protege derechos humanos.'),
   ('la Registraduría, porque primero hay que verificar la identidad de las familias desplazadas', 'No es la autoridad que auxilia la protección de derechos humanos.')],
  'Constitución Política, arts. 277, num. 2, y 282', lib='CP', d=1, b=2, f='quien', r='Derechos humanos: PGN con el auxilio del Defensor del Pueblo.'),
MQ('M01q20', 'La Procuraduría Provincial de Cali advierte que una secretaría de educación municipal tiene más de 600 peticiones de docentes vencidas sin respuesta. No se ha identificado aún a los responsables ni se ha recibido ninguna queja. El procurador provincial decide requerir un plan de choque con fechas y hacerle seguimiento mensual.', 'Esta actuación desarrolla la función de la PGN de',
  ('velar por el ejercicio diligente y eficiente de las funciones administrativas, en ejercicio de la función preventiva', 'Correcto. CP, art. 277, num. 5.'),
  [('ejercer el poder disciplinario preferente, porque las peticiones vencidas son siempre una falta gravísima', 'Aún no hay investigación ni responsables: es preventiva.'),
   ('intervenir en un proceso judicial en defensa de los derechos de los docentes', 'No hay proceso judicial en curso.'),
   ('rendir informe al Congreso sobre la situación de la educación en el municipio', 'El informe anual al Congreso es otra función.')],
  'Constitución Política, art. 277, num. 5', lib='CP', d=2, b=3, f='quien', r='Vigilar la gestión diligente y eficiente: función preventiva.'),
MQ('M01q21', 'Seis meses después de la mesa de seguimiento a la obra del hospital, la Procuraduría Regional de Instrucción de Córdoba recibe una queja con pruebas de que el supervisor del contrato certificó avances de obra que no existían y así se pagó al contratista. El auxiliar debe registrar la nueva actuación.', 'Frente a esta nueva situación, la actuación que corresponde es',
  ('disciplinaria, porque ya existe una conducta concreta de un servidor que debe investigarse', 'Correcto. CP, art. 277, num. 6; Código General Disciplinario.'),
  [('preventiva, porque la Procuraduría ya venía haciendo seguimiento a la obra desde antes', 'Que hubiera seguimiento no cambia que ahora hay una falta que investigar.'),
   ('de intervención, porque la Procuraduría debe hacerse parte en el contrato para corregirlo', 'No se interviene en el contrato.'),
   ('preventiva y disciplinaria a la vez, pero solo después de que la Contraloría termine su proceso', 'La acción disciplinaria no espera el proceso fiscal.')],
  'Constitución Política, art. 277, num. 6', lib='CP', d=2, b=3, f='contrastado', r='Hay una conducta concreta de un servidor: disciplinaria.'),
MQ('M01q22', 'En la Procuraduría Provincial de Armenia se adelanta una investigación disciplinaria contra un tesorero municipal. Las pruebas muestran que también pudo cometer un peculado. El tesorero, por medio de su abogado, pide que se suspenda la investigación disciplinaria hasta que la Fiscalía decida si hubo delito.', 'Frente a esta solicitud, lo correcto es',
  ('negarla, porque la acción disciplinaria es independiente de la penal, y compulsar copias a la Fiscalía', 'Correcto. Código General Disciplinario (Ley 1952 de 2019, art. 2): la acción disciplinaria es independiente de cualquier otra.'),
  [('aceptarla, porque si la Fiscalía archiva el caso penal la falta disciplinaria desaparece', 'Son responsabilidades distintas.'),
   ('aceptarla, porque nadie puede ser investigado dos veces por los mismos hechos', 'No hay doble juzgamiento: son acciones de naturaleza distinta.'),
   ('negarla, pero sin informar a la Fiscalía, porque eso le corresponde al denunciante', 'La autoridad que conoce el posible delito debe ponerlo en conocimiento.')],
  'Ley 1952 de 2019, art. 2', lib='L1952', d=2, b=4, f='quepasa', r='La acción disciplinaria es independiente de la penal.'),
]

EX = {
'M01q11': '''**La regla.** La función **preventiva** se anticipa al daño: vigila la gestión y advierte antes de que el problema se materialice (CP, art. 277, nums. 1 y 5). La **disciplinaria** investiga una conducta concreta de un servidor; la de **intervención** actúa dentro de un proceso judicial o administrativo.

**Interpretación.** La pista es el tiempo: no hay pérdida comprobada, no hay queja ni servidor señalado; hay un riesgo y la PGN convoca para evitarlo.

**En este caso.** La mesa de seguimiento busca que la obra se reactive antes de que venza el contrato: es preventiva.

**Las trampas.** «Alguien debe responder» adelanta una investigación que todavía no tiene objeto. La PGN no es parte de los contratos. El control fiscal es de la Contraloría.''',
'M01q12': '''**La regla.** La conciliación extrajudicial en asuntos de lo contencioso administrativo se adelanta ante los **agentes del Ministerio Público**, en particular los **procuradores judiciales para asuntos administrativos** (Ley 2220 de 2022, estatuto de conciliación). Es parte de la función de intervención de la PGN en defensa del orden jurídico y del patrimonio público (CP, art. 277, num. 7).

**Interpretación.** Antes de demandar a una entidad pública, la ley busca un arreglo en el que el Ministerio Público vigile que el acuerdo sea legal y no lesione el patrimonio público.

**En este caso.** La Procuraduría lo atiende: el auxiliar le indica dónde radicar la solicitud de conciliación.

**Las trampas.** Mandarlo al juzgado ignora el requisito previo. Los centros privados no concilian estos asuntos. La queja disciplinaria es otro camino.''',
'M01q13': '''**La regla.** El **control fiscal** (vigilar el manejo de los recursos públicos y establecer la responsabilidad por detrimento patrimonial) es de la **Contraloría** (CP, art. 267). La PGN, cuando encuentra un posible daño patrimonial, **da traslado** y adelanta lo que le es propio: la acción disciplinaria.

**Interpretación.** Un mismo hecho puede tener varias consecuencias: disciplinaria (PGN), fiscal (Contraloría) y penal (Fiscalía). Cada entidad actúa en lo suyo.

**En este caso.** El pago triple es un posible detrimento: traslado a la Contraloría, sin perjuicio de informar a la Fiscalía si hay indicios de delito.

**Las trampas.** «Todo sobrecosto es delito» confunde lo fiscal con lo penal. La Defensoría protege derechos. La OCI de la alcaldía no declara responsabilidades fiscales.''',
'M01q14': '''**La regla.** El Ministerio Público lo ejercen el Procurador, el **Defensor del Pueblo**, los procuradores delegados y agentes y los personeros (CP, art. 118). El Defensor del Pueblo forma parte del Ministerio Público y ejerce sus funciones **bajo la suprema dirección del Procurador General** (art. 281). Lo elige la Cámara de Representantes, de terna del Presidente.

**Interpretación.** Son entidades distintas, con presupuesto y funciones propias, pero dentro del mismo Ministerio Público, que dirige el Procurador.

**En este caso.** El compañero se equivoca: sí hay relación, de dirección suprema.

**Las trampas.** Que el Defensor lo elija la Cámara es cierto, pero no lo saca del Ministerio Público. No es rama ejecutiva. Tampoco es una dependencia interna de la PGN.''',
'M01q15': '''**La regla.** La PGN ejerce **preferentemente** el poder disciplinario (CP, art. 277, num. 6). Cuando decide asumir un caso que adelanta una personería o una oficina de control disciplinario interno, esa autoridad **pierde la competencia** y debe **remitir lo actuado**.

**Interpretación.** El poder preferente evita investigaciones paralelas y permite que la PGN asuma los casos de mayor gravedad o impacto, aprovechando lo que ya se hizo.

**En este caso.** La personería envía el expediente y deja de actuar; la regional continúa desde el estado en que se encuentra.

**Las trampas.** Investigar en paralelo rompe el principio de un solo juez disciplinario. Archivar y pedir nueva queja pierde lo actuado. La PGN no es segunda instancia de la personería en este escenario.''',
'M01q16': '''**La regla.** Para cumplir sus funciones, la Procuraduría tiene **atribuciones de policía judicial** y puede interponer las acciones que considere necesarias (CP, art. 277, parágrafo). Además puede **exigir información** a servidores y particulares (num. 9).

**Interpretación.** Sin estas facultades, la vigilancia sería de papel: la PGN necesita recaudar pruebas, inspeccionar y verificar sin depender del permiso de quien es vigilado.

**En este caso.** El oficio debe explicar que la inspección se hace en ejercicio de esas atribuciones constitucionales.

**Las trampas.** Reducir la PGN a «pedir información por escrito» desconoce el parágrafo. La autorización del jefe de la entidad no es requisito. La orden de juez de garantías es propia del proceso penal.''',
'M01q17': '''**La regla.** El Procurador General es elegido por el **Senado**, para un período de **cuatro años**, de **terna** integrada por candidatos del **Presidente de la República**, la **Corte Suprema de Justicia** y el **Consejo de Estado** (CP, art. 276).

**Interpretación.** Tres ramas proponen y el Senado elige: el diseño busca equilibrio e independencia del órgano de control.

**En este caso.** La cartelera tiene tres errores: Congreso en pleno, lista solo del Presidente y cinco años.

**Las trampas.** La Cámara de Representantes elige al **Defensor del Pueblo** (de terna del Presidente). «Terna de la Corte Suprema» deja por fuera a dos postulantes. El período es de cuatro años.''',
'M01q18': '''**La regla.** El art. 278 de la Constitución lista funciones que el Procurador ejerce **directamente**, entre ellas **rendir concepto en los procesos de control de constitucionalidad** (num. 5). El art. 242 (num. 2) ordena que el Procurador intervenga en todos esos procesos.

**Interpretación.** Son funciones que la Constitución reservó al jefe del Ministerio Público por su importancia: no se delegan.

**En este caso.** La comunicación de la Corte va al Despacho del Procurador; el concepto lo firma él.

**Las trampas.** No todas las funciones son delegables. No es un asunto de defensa judicial de la entidad. La PGN interviene en mucho más que lo penal y lo disciplinario.''',
'M01q19': '''**La regla.** Corresponde al Procurador **proteger los derechos humanos y asegurar su efectividad, con el auxilio del Defensor del Pueblo** (CP, art. 277, num. 2). El Defensor vela por la promoción, el ejercicio y la divulgación de los derechos humanos (art. 282).

**Interpretación.** La Defensoría acompaña a las víctimas y a la población vulnerable; la PGN vigila que las autoridades cumplan, y puede actuar preventiva o disciplinariamente.

**En este caso.** La coordinación natural es con la Defensoría del Pueblo, que también es Ministerio Público.

**Las trampas.** No toda omisión administrativa es delito. La Contraloría vigila recursos, no derechos. La Registraduría no tiene esa función.''',
'M01q20': '''**La regla.** Entre las funciones del art. 277 está **velar por el ejercicio diligente y eficiente de las funciones administrativas** (num. 5). Se cumple sobre todo con acciones **preventivas**: requerimientos, mesas de trabajo, planes de mejora y seguimiento.

**Interpretación.** Antes de buscar culpables, la PGN busca que la administración funcione: que se respondan las peticiones. Si después aparecen conductas concretas, se abre la acción disciplinaria.

**En este caso.** Requerir un plan de choque y vigilarlo es preventivo.

**Las trampas.** Saltar al disciplinario sin responsables identificados. Hablar de intervención sin proceso judicial. Confundir con el informe anual al Congreso (num. 8).''',
'M01q21': '''**La regla.** La función **disciplinaria** vigila la conducta oficial de quienes desempeñan funciones públicas e investiga y sanciona las faltas (CP, art. 277, num. 6). Procede cuando hay una **conducta concreta** que puede ser falta.

**Interpretación.** Es el caso contrastado de la pregunta 11: los mismos hechos de fondo (la obra del hospital), pero ahora hay una queja con pruebas de que un servidor certificó avances falsos. El tiempo cambió la función.

**En este caso.** Se registra como actuación disciplinaria; la mesa preventiva puede seguir en paralelo.

**Las trampas.** «Ya había seguimiento» no impide investigar. La PGN no se hace parte del contrato. La acción disciplinaria no espera el proceso fiscal.''',
'M01q22': '''**La regla.** La acción disciplinaria es **independiente** de cualquier otra que pueda surgir de la comisión de la falta (Código General Disciplinario, Ley 1952 de 2019, art. 2). Un mismo hecho puede dar lugar a responsabilidad disciplinaria, penal y fiscal, cada una con su autoridad.

**Interpretación.** No hay doble juzgamiento porque se protegen bienes distintos: la función pública (disciplinaria), la sociedad frente al delito (penal) y el patrimonio público (fiscal).

**En este caso.** Se niega la suspensión y se compulsan copias a la Fiscalía por el posible peculado.

**Las trampas.** El archivo penal no borra la falta disciplinaria. «Non bis in idem» no aplica entre acciones de distinta naturaleza. Quien conoce el posible delito debe informarlo.''',
}
