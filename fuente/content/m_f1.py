# -*- coding: utf-8 -*-
"""Fase 1 · Conocer la entidad y el Estado: M01 a M04."""
from _h import MOD, MQ, L, C, T

# ---------------------------------------------------------------- M01
M01 = MOD('M01', '1', '¿Qué hace la Procuraduría?', 'Ministerio Público, Procurador y las funciones preventiva, de intervención y disciplinaria', '#CFE3F3', 'oficial', [10],
 'Conocimiento esencial común: estructura, organización y funciones de la PGN', 3,
 [L('M01l1', 'La Procuraduría en una página', '''
La **Procuraduría General de la Nación (PGN)** es el máximo organismo del **Ministerio Público**. No pertenece a ninguna de las tres ramas del poder: es un **órgano de control** (Constitución, art. 117), autónomo e independiente (art. 113).

| Pregunta | Respuesta | Norma |
|---|---|---|
| ¿Quién ejerce el Ministerio Público? | El Procurador General, el Defensor del Pueblo, los procuradores delegados y agentes, y los personeros municipales | CP, art. 118 |
| ¿Quién lo dirige? | El **Procurador General de la Nación**, supremo director del Ministerio Público | CP, art. 275 |
| ¿Quién lo elige? | El **Senado**, de una **terna** del Presidente, la Corte Suprema y el Consejo de Estado | CP, art. 276 |
| ¿Por cuánto tiempo? | **Cuatro años** | CP, art. 276 |
| ¿Qué autonomía tiene la PGN? | Administrativa, financiera y presupuestal | Decreto Ley 262 de 2000, art. 1 |
| ¿Quién reemplaza al Procurador mientras se elige y posesiona? | El **Viceprocurador** | Decreto Ley 262, art. 3 |

**Hoy:** el Procurador es **Gregorio Eljach Pacheco**, elegido por el Senado en octubre de 2024 para el período **2025-2029**.

**En una frase:** la PGN **vigila** que los servidores públicos cumplan la Constitución y la ley, **previene** que se vulneren derechos, **interviene** en procesos para defender el orden jurídico y **disciplina** a quien falta a sus deberes.
''', rec='PGN = Ministerio Público + órgano de control. Senado elige, de terna, por 4 años. Autonomía administrativa, financiera y presupuestal.', trampa='La PGN no es de la rama ejecutiva ni de la judicial. No la confundas con la Fiscalía (rama judicial, delitos).', fuentes=['CP', 'D262']),
  L('M01l2', 'Las funciones: prevenir, intervenir y disciplinar', '''
El artículo 277 de la Constitución le da al Procurador, **por sí o por medio de sus delegados y agentes**, diez funciones. La PGN las agrupa en tres **funciones misionales** (y la de conciliación, que ejerce en asuntos administrativos):

| Función | Qué hace | Ejemplo |
|---|---|---|
| **Preventiva** | Se anticipa: vigila la gestión pública y alerta antes de que el daño ocurra | Advertir a un municipio que un contrato de alimentación escolar tiene riesgos |
| **De intervención** | Actúa como sujeto procesal en procesos judiciales y administrativos para defender el orden jurídico, el patrimonio público o los derechos fundamentales | Un procurador judicial interviene en un proceso penal o de familia |
| **Disciplinaria** | Vigila la conducta oficial de quienes desempeñan funciones públicas, **incluso los de elección popular**, investiga y sanciona | Investigar a un funcionario que no respondió peticiones a tiempo |

**Otras funciones del art. 277:** proteger los **derechos humanos** (con el Defensor del Pueblo), defender los **intereses colectivos, en especial el ambiente**, velar por el ejercicio **diligente y eficiente** de la función administrativa, **rendir informe anual al Congreso** y **exigir información** a servidores y particulares. Para cumplirlas tiene **atribuciones de policía judicial** y puede interponer las acciones necesarias.

> Preventiva = antes. Intervención = dentro de un proceso. Disciplinaria = después de la falta del servidor.
''', rec='PID: Preventiva (antes), Intervención (en el proceso), Disciplinaria (sobre la conducta del servidor).', trampa='La función disciplinaria recae sobre servidores públicos y particulares que ejercen funciones públicas, no sobre cualquier ciudadano.', fuentes=['CP']),
  L('M01l3', 'Lo que la Procuraduría no hace', '''
Muchas preguntas se construyen con la **competencia ajena**: una actuación correcta que le toca a otra entidad.

| Entidad | Qué controla | ¿La PGN puede reemplazarla? |
|---|---|---|
| **Fiscalía General** (rama judicial) | Investiga y acusa por **delitos** | No. Si la PGN conoce un posible delito, **denuncia** o compulsa copias |
| **Contraloría General** (órgano de control) | Control **fiscal**: el manejo de los recursos públicos | No. Si hay detrimento patrimonial, se da traslado a la Contraloría |
| **Defensoría del Pueblo** (Ministerio Público) | Promoción y divulgación de los **derechos humanos** | Actúa bajo la suprema dirección del Procurador |
| **Personerías** (Ministerio Público municipal) | Ministerio Público en el municipio | Pueden ejercer función disciplinaria; la PGN tiene **poder preferente** |
| **Control interno disciplinario** de cada entidad | Disciplina a sus propios servidores | La PGN puede asumir el caso por poder preferente |

**Para el auxiliar:** cuando llega a la dependencia un escrito que corresponde a otra entidad (por ejemplo, la denuncia de un hurto), no se archiva ni se responde de fondo: se **remite al competente** dentro de los 5 días y se informa al peticionario (Ley 1755, art. 21).
''', rec='Delitos: Fiscalía. Plata pública: Contraloría. Conducta del servidor: PGN o control interno disciplinario. Derechos humanos: Defensoría.', trampa='«Como la PGN vigila a todos los servidores, puede resolver cualquier queja» es falso: si no es su competencia, remite.', fuentes=['CP', 'L1755']),
 ],
 T('La Procuraduría', T('!Ministerio Público (art. 118)', 'Procurador General: supremo director (art. 275)', 'Defensor del Pueblo', 'Procuradores delegados y agentes', 'Personeros'),
   T('!Procurador', 'Elegido por el Senado de terna (Presidente, Corte Suprema, Consejo de Estado)', '4 años', 'Hoy: Gregorio Eljach (2025-2029)'),
   T('!Funciones misionales', 'Preventiva: antes del daño', 'Intervención: en procesos', 'Disciplinaria: conducta de servidores, incluso de elección popular'),
   T('No hace', 'Delitos → Fiscalía', 'Control fiscal → Contraloría')),
 [
 MQ('M01q01', 'En la ventanilla de la Procuraduría Provincial de Tunja, un ciudadano dice que viene a «poner un denuncio penal» porque un concejal le robó un celular en una fiesta. El auxiliar recibe el escrito, que no menciona ninguna actuación del concejal en ejercicio de su cargo.', 'Lo que corresponde al auxiliar es',
   ('radicar el escrito y tramitar su remisión a la Fiscalía, informando al ciudadano', 'Correcto. El hurto es un posible delito, cuya investigación es de la Fiscalía; el escrito se radica y se remite al competente (Ley 1755, art. 21).'),
   [('abrir de inmediato una investigación disciplinaria, porque el señalado es un servidor de elección popular', 'Competencia ajena y extralimitación: el auxiliar no abre investigaciones y el hecho descrito no es una conducta oficial del concejal.'),
    ('negarse a recibir el escrito, porque la Procuraduría no investiga delitos ni recibe denuncias penales', 'Inacción con razón falsa: no se puede negar la radicación de una petición (CPACA, art. 9; Ley 1755, art. 15).'),
    ('decirle que lo presente en la Personería, porque los concejales son servidores municipales y allá lo resuelven', 'Competencia ajena: la Personería tampoco investiga delitos; el competente es la Fiscalía.')],
   'Constitución Política, art. 277; Ley 1755 de 2015, art. 21', lib='L1755', d=1, b=3, f='quien', r='Delito → Fiscalía. Se radica y se remite; nunca se niega la recepción.'),
 MQ('M01q02', 'Una compañera nueva de la División Administrativa comenta en la cafetería: «Nosotros somos de la rama ejecutiva, porque el Procurador lo nombra el Presidente». Otro compañero escucha y le pide su opinión.', 'Usted le responde que su compañera',
   ('no tiene razón, porque la PGN es un órgano de control y el Procurador lo elige el Senado de una terna', 'Correcto. CP, arts. 117 y 276: órgano de control; elección por el Senado de terna del Presidente, la Corte Suprema y el Consejo de Estado.'),
   [('tiene razón, porque el Presidente postula a uno de los ternados y por eso la entidad depende del Gobierno', 'Razón legal falsa: que el Presidente postule un candidato no hace a la PGN parte de la rama ejecutiva.'),
    ('no tiene razón, porque la PGN hace parte de la rama judicial, igual que la Fiscalía y los jueces', 'Confunde la PGN con la Fiscalía: la PGN no es de la rama judicial.'),
    ('tiene razón, porque la PGN vigila a los ministerios y por eso hace parte del mismo sector administrativo', 'Razón falsa: vigilar a la administración no la convierte en parte de ella.')],
   'Constitución Política, arts. 113, 117 y 276', lib='CP', d=1, b=2, f='comprension', r='PGN: órgano de control, autónomo. Senado elige de terna.'),
 MQ('M01q03', 'La Procuraduría Delegada Preventiva para la Gobernanza Territorial revisa en septiembre que un municipio aún no ha contratado el transporte escolar del año siguiente y le envía una advertencia para evitar que los niños se queden sin servicio en febrero. Un practicante pregunta qué función se está ejerciendo.', 'Usted le explica que se trata de la función',
   ('preventiva, porque se actúa antes de que ocurra la afectación de derechos', 'Correcto. La función preventiva se anticipa al daño mediante la vigilancia de la gestión pública (CP, art. 277, num. 5).'),
   [('disciplinaria, porque se está vigilando la conducta del alcalde y por eso ya existe un proceso en su contra', 'Confunde vigilar la gestión con investigar una falta: no hay proceso disciplinario abierto.'),
    ('de intervención, porque la Procuraduría interviene en los asuntos del municipio cuando hay riesgo', 'La intervención se da dentro de procesos judiciales o administrativos, no en el seguimiento de una gestión.'),
    ('de control fiscal, porque el contrato compromete recursos públicos del municipio', 'Competencia ajena: el control fiscal es de la Contraloría.')],
   'Constitución Política, art. 277', lib='CP', d=1, b=2, f='comprension', r='Antes del daño = preventiva. Dentro de un proceso = intervención.'),
 MQ('M01q04', 'En la Procuraduría Regional de Instrucción de Santander se recibe un oficio del juzgado de familia que pide la designación de un agente del Ministerio Público en un proceso de adopción, «para que actúe en defensa del menor». El jefe le pide al auxiliar clasificar el oficio en el sistema por tipo de función.', 'El auxiliar debe clasificarlo como un asunto de la función',
   ('de intervención, porque la PGN actúa como sujeto dentro de un proceso judicial', 'Correcto. La intervención se ejerce ante autoridades judiciales y administrativas para defender el orden jurídico y los derechos (CP, art. 277, num. 7).'),
   [('preventiva, porque se busca prevenir que el menor sufra algún perjuicio dentro de la adopción', 'Aunque protege derechos, la actuación ocurre dentro de un proceso: es intervención.'),
    ('disciplinaria, porque el juzgado pide vigilar la actuación del juez en el proceso de adopción', 'No se pide investigar al juez; se pide actuar en el proceso.'),
    ('de policía judicial, porque la petición proviene de una autoridad judicial y se debe atender como orden', 'Las atribuciones de policía judicial son un medio para investigar, no la función que aquí se ejerce.')],
   'Constitución Política, art. 277, num. 7', lib='CP', d=2, b=3, f='comprension', r='Actuar dentro de un proceso judicial o administrativo = intervención.'),
 MQ('M01q05', 'Llega a la Procuraduría Provincial de Ibagué una queja contra un contador de una empresa privada de transportes por presuntos malos manejos de la caja menor de la empresa. La empresa no presta ningún servicio público ni maneja recursos del Estado.', 'Frente a esta queja, el auxiliar debe tener presente que',
   ('la función disciplinaria de la PGN recae sobre quienes ejercen funciones públicas, por lo que la queja debe remitirse a quien corresponda', 'Correcto. La PGN vigila la conducta oficial de quienes desempeñan funciones públicas (CP, art. 277, num. 6); un particular sin funciones públicas no es destinatario de la ley disciplinaria.'),
   [('toda persona que maneje dinero puede ser investigada por la Procuraduría, sin importar si es pública o privada', 'Extralimitación: la PGN no disciplina a particulares que no ejercen funciones públicas.'),
    ('la queja debe archivarse sin respuesta, porque se refiere a un particular y no genera ninguna obligación', 'Inacción: toda petición se radica y se responde; si no es competente, se remite (Ley 1755, art. 21).'),
    ('la queja debe enviarse a la Contraloría, porque se trata de un posible detrimento patrimonial', 'La Contraloría vigila recursos públicos; aquí se trata de dinero privado.')],
   'Constitución Política, art. 277, num. 6; Ley 1755 de 2015, art. 21', lib='CP', d=2, b=4, f='quien', r='Disciplinario = servidores públicos y particulares con funciones públicas.'),
 MQ('M01q06', 'Durante la inducción en la Secretaría General, el instructor pregunta qué pasa si el Procurador General renuncia y aún no se ha elegido a su reemplazo. Varios asistentes dan opiniones distintas.', 'La respuesta correcta es que, mientras se realiza la elección y la posesión,',
   ('el Viceprocurador ejerce como Procurador General de la Nación', 'Correcto. Decreto Ley 262 de 2000, art. 3.'),
   [('el Presidente de la República designa un Procurador encargado de su confianza', 'Razón falsa: el Presidente solo postula un candidato a la terna.'),
    ('el Defensor del Pueblo asume la dirección del Ministerio Público', 'Competencia ajena: el Defensor no reemplaza al Procurador.'),
    ('el Senado nombra al candidato que haya tenido más votos en la elección anterior', 'Atajo inventado: hay nueva elección, y entretanto ejerce el Viceprocurador.')],
   'Decreto Ley 262 de 2000, art. 3', lib='D262', d=2, b=1, f='quien', r='Falta del Procurador: el Viceprocurador ejerce mientras se elige y posesiona.'),
 MQ('M01q07', 'Un ciudadano escribe a la Oficina de Prensa preguntando si la Procuraduría puede pedirle a una empresa privada contratista de un hospital público información sobre la ejecución de su contrato. El periodista encargado le pide al auxiliar que busque la norma.', 'El auxiliar encuentra que la Procuraduría',
   ('puede exigir a servidores públicos y particulares la información que considere necesaria', 'Correcto. CP, art. 277, num. 9.'),
   [('solo puede pedir información a servidores públicos, nunca a particulares', 'Contradice el art. 277, num. 9, que incluye a los particulares.'),
    ('debe pedir la información a través de la Fiscalía, porque es la entidad con facultades de investigación', 'Competencia ajena: la PGN tiene su propia facultad y atribuciones de policía judicial.'),
    ('solo puede pedirla cuando haya una sentencia judicial que lo autorice expresamente', 'Requisito inventado.')],
   'Constitución Política, art. 277, num. 9', lib='CP', d=2, b=1, f='quien', r='La PGN puede exigir información a servidores y particulares (art. 277-9).'),
 MQ('M01q08', 'En una reunión de la Procuraduría Regional de Instrucción del Cauca, el jefe explica que la entidad presenta cada año un informe de su gestión. Un auxiliar debe preparar la carpeta con los reportes de la regional y pregunta a quién se dirige ese informe anual.', 'El jefe le responde que el informe anual de gestión del Procurador se rinde',
   ('al Congreso de la República', 'Correcto. CP, art. 277, num. 8; Decreto Ley 262, art. 7.'),
   [('al Presidente de la República, que es quien postula a uno de los ternados', 'El Presidente postula, pero no recibe el informe anual.'),
    ('a la Contraloría General, porque es el órgano que vigila el uso de los recursos', 'Confunde informe de gestión con control fiscal.'),
    ('a la Corte Constitucional, como guardiana de la Constitución', 'Competencia ajena.')],
   'Constitución Política, art. 277, num. 8', lib='CP', d=1, b=1, f='quien', r='Informe anual del Procurador: al Congreso.'),
 MQ('M01q09', 'Un abogado llama a la Procuraduría Provincial de Cali molesto porque «la Personería ya tiene la queja contra el secretario de tránsito y ahora la Procuraduría la quiere asumir». El auxiliar que contesta debe orientarlo.', 'Lo correcto es explicarle que',
   ('la Procuraduría puede asumir el caso por su poder preferente en materia disciplinaria', 'Correcto. La PGN tiene poder preferente sobre las personerías y oficinas de control interno disciplinario.'),
   [('el caso debe seguir en la Personería, porque quien recibe primero la queja conserva siempre la competencia', 'Regla inventada: el poder preferente permite a la PGN asumir.'),
    ('la Personería y la Procuraduría deben adelantar dos procesos paralelos por los mismos hechos', 'Duplicidad contraria al debido proceso.'),
    ('la decisión la toma el alcalde, como jefe de la administración municipal', 'Competencia ajena.')],
   'Constitución Política, art. 277, num. 6; Código General Disciplinario (poder preferente)', lib='CP', d=3, b=3, f='quien', r='Poder preferente: la PGN puede asumir lo que adelanta una personería o un control interno.', v=True),
 MQ('M01q10', 'La Procuraduría Delegada para Asuntos Ambientales recibe una queja ciudadana porque una curtiembre vierte residuos a un río. El auxiliar debe registrar la queja y anotar, en el campo «fundamento», la función constitucional relacionada.', 'El auxiliar debe anotar la función de',
   ('defender los intereses colectivos, en especial el ambiente', 'Correcto. CP, art. 277, num. 4.'),
   [('investigar y sancionar a la curtiembre por el daño ambiental causado', 'Competencia ajena: sancionar a la empresa es de la autoridad ambiental; la PGN vigila y puede intervenir.'),
    ('rendir informe anual al Congreso sobre la situación del río', 'No corresponde al asunto recibido.'),
    ('proteger los derechos humanos con el auxilio del Defensor del Pueblo', 'Aunque relacionado, la función específica es la de intereses colectivos y ambiente.')],
   'Constitución Política, art. 277, num. 4', lib='CP', d=2, b=2, f='quien', r='Ambiente = interés colectivo (art. 277-4).'),
 ],
 [C('Un ciudadano trae a la Procuraduría la denuncia de un hurto cometido por un particular.', 'Se radica y se remite a la Fiscalía dentro de 5 días, informando al ciudadano (Ley 1755, art. 21).'),
  C('¿Quién elige al Procurador y por cuánto tiempo?', 'El Senado, de terna (Presidente, Corte Suprema, Consejo de Estado), por 4 años (CP, art. 276).'),
  C('La PGN advierte a un municipio antes de que falle el transporte escolar. ¿Qué función ejerce?', 'Preventiva: se anticipa al daño.'),
  C('Un procurador judicial actúa en un proceso de familia. ¿Qué función ejerce?', 'Intervención (CP, art. 277, num. 7).'),
  C('El Procurador renuncia. ¿Quién ejerce mientras se elige al nuevo?', 'El Viceprocurador (Decreto Ley 262, art. 3).'),
  C('¿A qué rama pertenece la PGN?', 'A ninguna: es un órgano de control autónomo e independiente (CP, arts. 113 y 117).'),
  C('Una personería adelanta un disciplinario y la PGN quiere asumirlo. ¿Puede?', 'Sí, por su poder preferente.'),
  C('¿A quién rinde informe anual el Procurador?', 'Al Congreso (CP, art. 277, num. 8).'),
 ])

# ---------------------------------------------------------------- M02
M02 = MOD('M02', '2', 'Estructura y organización de la PGN', 'Nivel central y territorial, instrucción y juzgamiento, Secretaría General y sus divisiones, SIRI', '#D9E8D3', 'oficial', [4, 9, 10],
 'Conocimiento esencial común: estructura, organización y funciones de la PGN; dependencias de la OPEC', 3,
 [L('M02l1', 'Cómo está organizada la PGN', '''
La estructura está en el **Decreto Ley 262 de 2000, art. 2**, modificado por el **Decreto Ley 1851 de 2021** para separar la **instrucción** del **juzgamiento**.

### Nivel central (Bogotá)
- **Despacho del Procurador General** y **Viceprocuraduría**.
- **Sala Disciplinaria**: tres salas, cada una con tres procuradores delegados (de Instrucción, Ordinaria de Juzgamiento y de Juzgamiento de Servidores Públicos de Elección Popular).
- **Procuradurías delegadas**, por tipo de función:
  - **preventivas y de control de gestión**;
  - **disciplinarias de instrucción** (por ejemplo, la 2 y la 3 para Vigilancia Administrativa, donde hay vacantes de esta OPEC);
  - **disciplinarias de juzgamiento**;
  - **de intervención** (con las procuradurías judiciales).
- **Secretaría General**, de la que dependen divisiones de apoyo: **Administrativa**, **Financiera**, **Gestión Humana**, **Registro de Sanciones y Causas de Inhabilidad**, entre otras.
- Oficinas asesoras, como la **Oficina de Prensa** y la **Oficina de Selección y Carrera** (la que adelanta este concurso).

### Nivel territorial
- **Procuradurías regionales** (por departamento), **distritales** y **provinciales**, cada una **de instrucción** o **de juzgamiento**.

### Planta globalizada
Los cargos de esta convocatoria son de **planta global**: después del nombramiento pueden **reubicarse** en otras sedes o dependencias según las necesidades del servicio (Decreto Ley 262, art. 7, num. 34).
''', rec='Central: Despacho, Vice, Salas, Delegadas (preventivas, instrucción, juzgamiento, intervención), Secretaría General. Territorial: regionales, distritales y provinciales, de instrucción o de juzgamiento.', trampa='Planta global no es planta fija: el cargo puede moverse de sede.', fuentes=['D262']),
  L('M02l2', 'Quien instruye no juzga', '''
La **Ley 2094 de 2021** reformó el Código General Disciplinario (Ley 1952 de 2019). La regla central (art. 12 de la Ley 1952, modificado): **el disciplinable es investigado por un funcionario y juzgado por otro**, independientes entre sí, con **doble instancia**.

| Etapa | Quién | Qué hace |
|---|---|---|
| **Instrucción** | Procuraduría delegada, regional o provincial **de instrucción** | Recibe la queja, adelanta la indagación previa y la investigación, recauda pruebas, y archiva o formula pliego de cargos |
| **Juzgamiento** | Procuraduría **de juzgamiento** | Adelanta el juicio (audiencias, descargos, alegatos) y decide: absuelve o sanciona |
| **Segunda instancia** | Superior funcional | Resuelve la apelación |

**Elección popular:** la Corte Constitucional (**C-030 de 2023**) declaró inexequible que la función disciplinaria de la PGN sea «jurisdiccional». Sigue siendo **administrativa**: la PGN investiga y decide, y las sanciones de destitución, suspensión e inhabilidad a servidores de **elección popular** quedan a cargo del **juez contencioso administrativo**.

**Reserva (Ley 1952, art. 115):** las actuaciones disciplinarias son **reservadas** hasta que se cite a audiencia y se formule pliego de cargos, o se ordene el archivo definitivo, sin perjuicio de los derechos de los sujetos procesales.

**Para el auxiliar en una procuraduría de instrucción:** radicar quejas, abrir y foliar expedientes, controlar términos y **guardar la reserva**: no se muestra el expediente a terceros ni se dan detalles por teléfono.
''', rec='Instrucción investiga; juzgamiento decide. Reserva hasta pliego de cargos o archivo (art. 115).', trampa='Un periodista no es sujeto procesal: no puede ver un expediente en etapa reservada.', fuentes=['L2094', 'L1952', 'D262']),
  L('M02l3', 'La División de Registro de Sanciones y el certificado de antecedentes', '''
La Ley 1952 de 2019 (**art. 238**) ordena llevar el **registro de sanciones**. En la PGN funciona en el **SIRI** (Sistema de Información de Registro de Sanciones y Causas de Inhabilidad), que reúne anotaciones **disciplinarias, penales, contractuales, fiscales y de pérdida de investidura** que reportan las autoridades.

| Certificado | Qué contiene | Para qué |
|---|---|---|
| **Ordinario** | Solo sanciones e inhabilidades **vigentes** | Uso general; se descarga en la página de la PGN |
| **Especial** | **Todas** las anotaciones | Posesión en cargos que exigen **ausencia de antecedentes** |

**Situaciones típicas del auxiliar:**
- Una persona no aparece registrada o sus datos tienen un error: se le orienta a **solicitarlo por escrito o en persona** ante la PGN; no se «arregla» el dato a mano ni se le dice que espere.
- Una entidad pide el certificado especial de un aspirante: se expide con todas las anotaciones, conforme al art. 238, inc. 4.
- El certificado solo es válido completo y con el mismo número en todas sus hojas.
''', rec='SIRI: registro de sanciones e inhabilidades. Ordinario = vigentes; especial = todas, para cargos que exigen ausencia de antecedentes.', trampa='El auxiliar no puede borrar ni modificar anotaciones porque «ya pasó mucho tiempo»: lo decide la norma y el procedimiento.', fuentes=['L1952', 'SIRI']),
 ],
 T('Estructura PGN', T('!Nivel central', 'Despacho y Viceprocuraduría', 'Sala Disciplinaria (3 salas)', 'Delegadas: preventivas · instrucción · juzgamiento · intervención', 'Secretaría General → divisiones Administrativa, Financiera, Gestión Humana, Registro de Sanciones', 'Oficinas: Prensa, Selección y Carrera'),
   T('!Nivel territorial', 'Regionales', 'Distritales', 'Provinciales', 'Cada una: de instrucción o de juzgamiento'),
   T('!Ley 2094', 'Quien instruye no juzga', 'Doble instancia', 'Reserva hasta pliego de cargos o archivo'),
   T('SIRI', 'Ordinario: vigentes', 'Especial: todas las anotaciones')),
 [
 MQ('M02q01', 'En la Procuraduría Regional de Instrucción de Córdoba se recibe una queja contra un alcalde. La investigación avanza y la instrucción concluye que hay mérito para formular cargos. El auxiliar debe preparar el expediente para lo que sigue.', 'De acuerdo con la estructura vigente, el expediente con el pliego de cargos debe',
   ('pasar a la procuraduría de juzgamiento, porque quien instruye no puede juzgar', 'Correcto. Ley 1952, art. 12 (mod. Ley 2094): investigación y juzgamiento por funcionarios distintos.'),
   [('quedarse en la misma regional de instrucción, que adelanta el juicio y dicta el fallo', 'Norma vieja: antes de la Ley 2094 un mismo funcionario podía instruir y fallar.'),
    ('enviarse a la Fiscalía, porque formular cargos equivale a una acusación penal', 'Competencia ajena: el pliego de cargos es disciplinario, no penal.'),
    ('enviarse al Consejo de Estado, porque se trata de un servidor de elección popular', 'Confunde: el Consejo de Estado o el juez contencioso intervienen en la ejecución de ciertas sanciones, no en el juicio disciplinario.')],
   'Ley 1952 de 2019, art. 12 (mod. Ley 2094 de 2021, art. 3); Decreto Ley 1851 de 2021', lib='L2094', d=2, b=3, f='quesigue', r='Instrucción → pliego de cargos → juzgamiento (otro funcionario).'),
 MQ('M02q02', 'Un periodista llama a la Procuraduría Provincial de Armenia y pide al auxiliar que le envíe por correo «las declaraciones que hay en el expediente del concejal», en el que todavía no se ha formulado pliego de cargos ni se ha ordenado el archivo.', 'Frente a esta solicitud, el auxiliar debe',
   ('explicar que la actuación es reservada en esa etapa y orientar al periodista para que presente su petición formal', 'Correcto. Ley 1952, art. 115: reserva hasta la citación a audiencia y pliego de cargos o el archivo. La petición se radica y se responde por escrito, con la reserva motivada.'),
   [('enviar las declaraciones, porque toda información pública debe entregarse a los medios de comunicación', 'Ignora la reserva legal de la actuación disciplinaria.'),
    ('enviar solo un resumen de las declaraciones, sin los nombres de los declarantes', 'Atajo: resumir no levanta la reserva.'),
    ('colgar la llamada sin dar explicación, para no comprometer la reserva', 'Inacción: debe orientar con respeto (Ley 1952, art. 38, num. 7).')],
   'Ley 1952 de 2019, art. 115', lib='L1952', d=2, b=3, f='quepasa', r='Disciplinario: reservado hasta pliego de cargos o archivo.'),
 MQ('M02q03', 'Una aspirante a un cargo de la Registraduría se acerca a la PGN porque su certificado de antecedentes, descargado en la página, dice «no registra sanciones ni inhabilidades vigentes», pero la Registraduría le pide uno que muestre todas las anotaciones, para posesionarse.', 'El auxiliar le explica que, para cargos que exigen ausencia de antecedentes,',
   ('se certifican todas las anotaciones que figuren en el registro, no solo las vigentes', 'Correcto. Ley 1952, art. 238, inc. 4.'),
   [('basta el certificado ordinario, porque solo importan las sanciones vigentes', 'Confunde el certificado ordinario con el especial.'),
    ('debe pedir el certificado a la Fiscalía, que es la que guarda los antecedentes penales', 'Competencia ajena: el SIRI de la PGN integra las anotaciones.'),
    ('el certificado especial solo se expide por orden de un juez', 'Requisito inventado.')],
   'Ley 1952 de 2019, art. 238', lib='SIRI', d=2, b=3, f='quepasa', r='Cargo que exige ausencia de antecedentes: certificado con todas las anotaciones.'),
 MQ('M02q04', 'Un señor dice en la División de Relacionamiento que al descargar su certificado el sistema le responde que su número de cédula no se encuentra registrado. Tiene afán porque mañana firma un contrato.', 'Lo que corresponde es',
   ('orientarlo para que solicite el registro o la corrección por escrito o en persona ante la Procuraduría', 'Correcto. Es el trámite que la PGN indica para cédulas no registradas o datos con error.'),
   [('expedirle una constancia firmada por el auxiliar que diga que no tiene antecedentes', 'Extralimitación: el auxiliar no certifica antecedentes por fuera del sistema.'),
    ('decirle que pruebe al día siguiente, porque el sistema se actualiza solo', 'Inacción: no resuelve su necesidad.'),
    ('ingresar sus datos directamente en el SIRI desde el computador de la dependencia', 'Atajo: modificar el registro sin procedimiento.')],
   'Ley 1952 de 2019, art. 238; procedimiento de certificados de la PGN', lib='SIRI', d=1, b=3, f='quesigue', r='Cédula no registrada en el SIRI: se solicita el registro por escrito o en persona.'),
 MQ('M02q05', 'Usted fue nombrado en la Procuraduría Regional de Instrucción de Santander. Seis meses después, la Secretaría General lo traslada a la División Financiera en Bogotá por necesidades del servicio. Un compañero le dice que eso es ilegal porque usted concursó para Santander.', 'Usted le responde que su compañero',
   ('no tiene razón, porque el cargo es de planta globalizada y puede reubicarse según las necesidades del servicio', 'Correcto. La convocatoria lo advierte con base en el Decreto Ley 262, art. 7, num. 34.'),
   [('tiene razón, porque la ubicación inicial del concurso es un derecho adquirido que no se puede modificar', 'Razón legal falsa: la convocatoria dice que la ubicación es inicial.'),
    ('tiene razón, porque solo se puede trasladar a un servidor con su consentimiento escrito', 'Requisito inventado para la planta global.'),
    ('no tiene razón, porque la Secretaría General puede trasladar a cualquier servidor sin ningún motivo', 'Extremo: la reubicación obedece a las necesidades del servicio.')],
   'Convocatorias PGN 2026, notas generales; Decreto Ley 262 de 2000, art. 7, num. 34', lib='D262', d=2, b=3, f='comprension', r='Planta global: ubicación inicial, reubicable por necesidades del servicio.'),
 MQ('M02q06', 'En la Delegada Disciplinaria de Instrucción 2 para Vigilancia Administrativa se recibe un oficio de la Oficina de Selección y Carrera que pide información sobre los empleos vacantes de la dependencia. El auxiliar no sabe qué hace esa oficina.', 'El jefe le explica que la Oficina de Selección y Carrera',
   ('adelanta los concursos de méritos de la entidad, como el de esta convocatoria', 'Correcto. Firma la lista de admitidos y resuelve las reclamaciones del concurso (convocatorias PGN 2026).'),
   [('investiga disciplinariamente a los servidores que no superan el período de prueba', 'Confunde carrera con disciplina.'),
    ('es la que elige al Procurador General con base en el mérito', 'Al Procurador lo elige el Senado.'),
    ('vigila que las alcaldías hagan concursos de méritos para sus empleos', 'Esa vigilancia preventiva es de otras delegadas, no de esta oficina interna.')],
   'Resolución 076 de 2026', lib='R076', d=1, b=1, f='quien', r='Selección y Carrera: concursos de la PGN.'),
 MQ('M02q07', 'Una queja contra un funcionario de la Superintendencia de Sociedades llega a la Procuraduría Provincial de Juzgamiento de Cúcuta. No hay investigación abierta ni pliego de cargos.', 'El auxiliar debe advertir al jefe que, por regla general, una queja nueva debe tramitarse primero en',
   ('una procuraduría de instrucción, que es la que investiga', 'Correcto. La queja inicia la etapa de instrucción; el juzgamiento llega después del pliego de cargos.'),
   [('la misma procuraduría de juzgamiento, porque fue la que la recibió', 'Quien juzga no instruye.'),
    ('la Sala Disciplinaria de Elección Popular, porque es la de mayor jerarquía', 'No es de elección popular y no se salta la instrucción.'),
    ('la Oficina de Control Interno de la Superintendencia, sin informar a nadie', 'Aunque podría tener competencia, no se remite «sin informar»; se tramita por el procedimiento y se comunica.')],
   'Ley 1952 de 2019, art. 12 (mod. Ley 2094); Decreto Ley 1851 de 2021', lib='L2094', d=2, b=3, f='quien', r='Queja nueva → instrucción.'),
 MQ('M02q08', 'Durante una auditoría interna, le preguntan al auxiliar de la Secretaría General de qué dependencia hacen parte la División Administrativa, la Financiera y la de Gestión Humana, en las que hay vacantes del concurso de la PGN.', 'El auxiliar responde que esas divisiones dependen de',
   ('la Secretaría General', 'Correcto. Son divisiones de apoyo de la Secretaría General (Decreto Ley 262, art. 2, mod. Decreto Ley 1851).'),
   [('la Viceprocuraduría, que coordina toda la función disciplinaria', 'Confunde apoyo administrativo con lo misional.'),
    ('la Sala Disciplinaria, que dirige a todo el nivel central', 'La Sala decide asuntos disciplinarios, no administra divisiones.'),
    ('las procuradurías regionales, cada una con su propia división financiera', 'Son dependencias del nivel central.')],
   'Decreto Ley 262 de 2000, art. 2 (mod. Decreto Ley 1851 de 2021)', lib='D262', d=1, b=1, f='quien', r='Divisiones de apoyo → Secretaría General.'),
 MQ('M02q09', 'Un alcalde fue sancionado por la PGN con destitución e inhabilidad. Su abogado llama a la regional preguntando si la sanción ya se aplica «porque la Procuraduría tiene funciones de juez».', 'El auxiliar, después de consultar con su jefe, le informa que según la sentencia C-030 de 2023',
   ('la función disciplinaria de la PGN es administrativa y la ejecución de esas sanciones a servidores de elección popular corresponde al juez contencioso', 'Correcto. La Corte declaró inexequible el carácter jurisdiccional y condicionó la ejecución de esas sanciones al juez contencioso administrativo.'),
   [('la PGN actúa como juez y su fallo se ejecuta sin control de ningún otro funcionario', 'Norma vieja: el carácter jurisdiccional fue declarado inexequible.'),
    ('la Procuraduría no puede investigar a servidores de elección popular', 'Falso: puede investigarlos y decidir; lo que cambia es la ejecución de ciertas sanciones.'),
    ('la sanción debe ser ratificada por el Senado, porque es quien elige al Procurador', 'Requisito inventado.')],
   'Ley 2094 de 2021, art. 1; Corte Constitucional, C-030 de 2023', lib='L2094', d=3, b=4, f='quepasa', r='C-030/23: función disciplinaria administrativa; destitución, suspensión e inhabilidad de elegidos → juez contencioso.'),
 MQ('M02q10', 'Un ciudadano pide en la ventanilla de la Procuraduría Regional del Chocó que le digan «si el gobernador tiene procesos abiertos y qué dicen las pruebas». No se ha formulado pliego de cargos en ninguno.', 'Lo correcto es informarle que',
   ('la actuación disciplinaria es reservada en esa etapa, sin perjuicio de que radique su petición y se le responda por escrito', 'Correcto. Ley 1952, art. 115. La reserva se explica y la petición se tramita.'),
   [('puede revisar los expedientes en la oficina, siempre que no tome fotografías', 'Ignora la reserva.'),
    ('el auxiliar puede contarle lo que recuerde del expediente, pero sin entregar copias', 'Viola la reserva y el deber de custodia (art. 38, num. 6).'),
    ('esa información solo la puede pedir un congresista', 'Requisito inventado.')],
   'Ley 1952 de 2019, arts. 38 (num. 6) y 115', lib='L1952', d=2, b=3, f='quepasa', r='Reserva disciplinaria: se explica, se radica la petición y se responde por escrito.'),
 ],
 [C('Termina la instrucción con pliego de cargos. ¿Quién sigue?', 'La procuraduría de juzgamiento: quien instruye no juzga (Ley 1952, art. 12 mod. Ley 2094).'),
  C('¿Hasta cuándo es reservada la actuación disciplinaria?', 'Hasta que se cite a audiencia y se formule pliego de cargos, o se ordene el archivo definitivo (Ley 1952, art. 115).'),
  C('Certificado de antecedentes para posesión en cargo que exige ausencia de antecedentes.', 'Especial: todas las anotaciones (Ley 1952, art. 238, inc. 4).'),
  C('El sistema dice que la cédula no está registrada.', 'Se solicita el registro o la corrección por escrito o en persona ante la PGN.'),
  C('¿De quién dependen las divisiones Administrativa, Financiera y de Gestión Humana?', 'De la Secretaría General.'),
  C('Lo trasladan de Santander a Bogotá por necesidades del servicio.', 'Es válido: planta globalizada (Decreto Ley 262, art. 7, num. 34).'),
  C('¿Qué dijo la C-030 de 2023?', 'La función disciplinaria de la PGN es administrativa; destitución, suspensión e inhabilidad a elegidos popularmente → juez contencioso.'),
  C('¿Cuántas salas tiene la Sala Disciplinaria?', 'Tres: de Instrucción, Ordinaria de Juzgamiento y de Juzgamiento de Servidores de Elección Popular.'),
 ])

# ---------------------------------------------------------------- M03
M03 = MOD('M03', '3', 'Estado, función pública e integridad', 'Ramas y órganos de control, servidor público, función administrativa, carrera e integridad', '#F3E3C3', 'oficial', [10],
 'Conocimiento esencial común: gestión pública y funcionamiento del Estado', 2,
 [L('M03l1', 'Cómo funciona el Estado colombiano', '''
**Colombia es un Estado social de derecho** (CP, art. 1). El poder público se organiza así (art. 113):

| Componente | Quiénes | Qué hacen |
|---|---|---|
| **Rama legislativa** | Congreso (Senado y Cámara) | Hace las leyes, ejerce control político, **elige al Procurador** |
| **Rama ejecutiva** | Presidente, ministerios, departamentos administrativos, gobernaciones, alcaldías y entidades descentralizadas | Gobierna y administra |
| **Rama judicial** | Cortes, Consejo de Estado, jueces, **Fiscalía** | Administra justicia |
| **Órganos de control** (art. 117) | **Ministerio Público** (PGN, Defensoría) y **Contraloría** | Vigilan la conducta y la gestión |
| **Organización electoral** | Consejo Nacional Electoral y Registraduría | Organiza las elecciones |
| **Otros autónomos** | Banco de la República, CAR, Comisión Nacional del Servicio Civil, entre otros | Funciones especiales |

**Fines del Estado** (art. 2): servir a la comunidad, promover la prosperidad general y garantizar los derechos.

**Función administrativa** (art. 209): está al servicio de los intereses generales y se rige por los principios de **igualdad, moralidad, eficacia, economía, celeridad, imparcialidad y publicidad**.

> Para recordarlo: «IMEECIP» — Igualdad, Moralidad, Eficacia, Economía, Celeridad, Imparcialidad, Publicidad.
''', rec='3 ramas + órganos de control + organización electoral + autónomos. Art. 209: IMEECIP.', trampa='La Fiscalía es rama judicial; la PGN no.', fuentes=['CP']),
  L('M03l2', 'El servidor público y la carrera', '''
| Regla | Qué dice | Norma |
|---|---|---|
| **Responsabilidad** | El particular responde por infringir la ley; el servidor, además, por **omisión o extralimitación** | CP, art. 6 |
| **Legalidad de funciones** | Ninguna autoridad ejerce funciones distintas de las que le asignan la Constitución y la ley | CP, art. 121 |
| **Empleo con funciones** | No hay empleo público sin funciones detalladas en ley o reglamento (por eso existe el **manual de funciones**) | CP, art. 122 |
| **Servidores públicos** | Miembros de corporaciones públicas, **empleados** y trabajadores del Estado; están al servicio del Estado y de la comunidad | CP, art. 123 |
| **Carrera y mérito** | Los empleos son de carrera; el ingreso y el ascenso se hacen por **concurso de méritos** | CP, art. 125 |
| **Carrera de la PGN** | Es un **sistema especial**: la ley regula el ingreso y el concurso de la PGN | CP, art. 279; Decreto Ley 262 de 2000 |

**Por eso este concurso lo hace la propia PGN** (con la Universidad de Antioquia), y no la Comisión Nacional del Servicio Civil.

**Pregunta típica:** «el jefe le pide hacer una tarea de otra dependencia que no está en su manual». Se cumple la orden **legítima** acorde con el nivel y el propósito del cargo (función 10 de la OPEC), pero no se asume una competencia que la ley asigna a otro (art. 121).
''', rec='Art. 6: el servidor responde también por omisión y extralimitación. Art. 121: solo las funciones asignadas. PGN: carrera especial, concurso propio.', trampa='«Ayudar» decidiendo un asunto ajeno es extralimitación, aunque la intención sea buena.', fuentes=['CP', 'D262']),
  L('M03l3', 'Integridad: los cinco valores', '''
El **Código de Integridad del Servicio Público** (política de integridad del MIPG) tiene cinco valores:

| Valor | En la práctica del auxiliar |
|---|---|
| **Honestidad** | No altera un radicado ni la fecha de recibo; reporta un faltante del inventario aunque nadie lo note |
| **Respeto** | Trata igual al abogado y al campesino; no discrimina |
| **Compromiso** | Entiende la necesidad del usuario y se pone en sus zapatos |
| **Diligencia** | Cumple a tiempo, con cuidado, y usa bien los recursos |
| **Justicia** | Actúa con imparcialidad, sin favorecer a nadie |

**Conflicto de interés:** si le asignan el trámite de un familiar o de alguien con quien tiene un interés, **lo informa por escrito a su jefe** antes de actuar, para que decida.

**Dádivas:** no recibe regalos ni favores por hacer su trabajo (Ley 1952, art. 38, num. 9: no buscar beneficios distintos a la remuneración).

> Para recordarlo: «HRCDJ» — Honestidad, Respeto, Compromiso, Diligencia, Justicia.
''', rec='Cinco valores: honestidad, respeto, compromiso, diligencia, justicia. Conflicto de interés: informar por escrito antes de actuar.', trampa='Aceptar «un detalle» para agilizar un trámite nunca es cortesía: es una dádiva.', fuentes=['L1952'], tipo=''),
 ],
 T('Estado', T('!Ramas', 'Legislativa: Congreso', 'Ejecutiva: Gobierno y administración', 'Judicial: jueces y Fiscalía'),
   T('!Órganos de control', 'Ministerio Público: PGN y Defensoría', 'Contraloría'),
   T('!Servidor público', 'Art. 6: omisión y extralimitación', 'Art. 121: solo sus funciones', 'Art. 125: mérito'),
   T('Art. 209', 'Igualdad', 'Moralidad', 'Eficacia', 'Economía', 'Celeridad', 'Imparcialidad', 'Publicidad'),
   T('Integridad', 'Honestidad', 'Respeto', 'Compromiso', 'Diligencia', 'Justicia')),
 [
 MQ('M03q01', 'El jefe de la Procuraduría Provincial de Tunja le pide al auxiliar que, como «ya conoce el caso», decida si archiva una queja contra un inspector de policía, porque el abogado sustanciador está de vacaciones.', 'El auxiliar debe',
   ('explicar al jefe que decidir el archivo no es una función de su empleo y ofrecer apoyo en la preparación del expediente', 'Correcto. CP, arts. 6 y 121: el servidor responde por extralimitación y solo ejerce las funciones asignadas.'),
   [('decidir el archivo, porque la orden del jefe inmediato lo autoriza a actuar en reemplazo del abogado', 'Extralimitación: una orden no transfiere una competencia legal.'),
    ('dejar la queja quieta hasta que el abogado vuelva de vacaciones, sin informar nada', 'Inacción: no informa ni aporta solución.'),
    ('firmar el archivo con el nombre del abogado, para que no se venza el término', 'Falsedad: además de extralimitación, es una conducta gravísima.')],
   'Constitución Política, arts. 6 y 121', lib='CP', d=2, b=4, f='mejor', r='Orden del jefe ≠ competencia legal. Apoyar sí; decidir lo ajeno, no.'),
 MQ('M03q02', 'En la División Administrativa, un contratista ofrece al auxiliar unas boletas de cine «como agradecimiento» por haber tramitado rápido su cuenta de cobro, que estaba completa y se tramitó en el orden de llegada.', 'Lo correcto es',
   ('agradecer y no recibir las boletas, porque el servidor no puede obtener beneficios distintos a su remuneración', 'Correcto. Ley 1952, art. 38, num. 9; valor de honestidad.'),
   [('recibirlas, porque el trámite ya se hizo y por eso no hay ningún favorecimiento', 'Atajo: el regalo por el trabajo hecho también está prohibido.'),
    ('recibirlas y compartirlas con todo el equipo, para que nadie quede por fuera', 'Repartirlo no cambia la naturaleza de la dádiva.'),
    ('recibirlas solo si el valor es inferior a un salario mínimo diario', 'Regla inventada.')],
   'Ley 1952 de 2019, art. 38, num. 9; Código de Integridad', lib='L1952', d=1, b=3, f='mejor', r='Ningún regalo por el trabajo: ni antes ni después.'),
 MQ('M03q03', 'Le asignan al auxiliar de la Procuraduría Regional de Sucre la radicación y el control de términos de una queja presentada por su propio hermano contra un funcionario de la alcaldía.', 'Antes de actuar, el auxiliar debe',
   ('informar por escrito a su jefe el posible conflicto de interés para que decida a quién reasigna el trámite', 'Correcto. Ante un interés particular, se informa antes de actuar y el superior decide.'),
   [('tramitar la queja con mucho cuidado, porque solo es radicación y no hay ningún riesgo', 'Atajo: el control de términos también puede favorecer o perjudicar.'),
    ('devolverle la queja al hermano para que la presente en otra ciudad', 'Inacción con perjuicio para el peticionario.'),
    ('tramitarla pidiéndole a un compañero que firme por él', 'Encubre el conflicto en lugar de declararlo.')],
   'Código General Disciplinario (conflicto de intereses); Código de Integridad', lib='L1952', d=2, b=4, f='mejor', r='Conflicto de interés: se declara por escrito antes de actuar.'),
 MQ('M03q04', 'En una capacitación de la Secretaría General, el instructor pregunta qué principio de la función administrativa se vulnera cuando una dependencia atiende primero a los abogados conocidos del jefe y deja esperando a los demás usuarios que llegaron antes.', 'Los asistentes deben responder que se vulnera principalmente el principio de',
   ('igualdad, porque se da trato preferente sin causa legal', 'Correcto. CP, art. 209; además, Ley 1952, art. 38, num. 39: respetar el orden de las solicitudes.'),
   [('publicidad, porque los usuarios no saben quiénes son los abogados conocidos', 'Publicidad se refiere a dar a conocer las actuaciones.'),
    ('economía, porque atender abogados toma más tiempo que atender a ciudadanos', 'No es el núcleo del problema.'),
    ('eficacia, porque al final todos los usuarios terminan siendo atendidos', 'Que todos sean atendidos no corrige el trato desigual.')],
   'Constitución Política, art. 209; Ley 1952 de 2019, art. 38, num. 39', lib='CP', d=1, b=2, f='comprension', r='Trato preferente sin causa legal = viola igualdad e imparcialidad.'),
 MQ('M03q05', 'Un usuario de la Procuraduría Regional del Atlántico se queja porque «la Procuraduría es parte del Gobierno y por eso no investiga al gobernador». El auxiliar debe responderle con claridad al registrar la queja.', 'Lo correcto es explicarle que la Procuraduría',
   ('es un órgano de control autónomo, que no hace parte de la rama ejecutiva', 'Correcto. CP, arts. 113 y 117.'),
   [('sí hace parte del Gobierno, pero tiene independencia para investigar', 'Error conceptual.'),
    ('depende de la Contraloría, que es la que decide a quién se investiga', 'Falso.'),
    ('es parte de la rama judicial y por eso actúa como un juez', 'Falso; además la C-030 de 2023 descartó el carácter jurisdiccional.')],
   'Constitución Política, arts. 113 y 117', lib='CP', d=1, b=2, f='comprension', r='PGN: órgano de control autónomo.'),
 MQ('M03q06', 'Una compañera de la Oficina de Prensa dice que no entiende por qué el concurso de la Procuraduría no se hizo en el SIMO de la Comisión Nacional del Servicio Civil, como los de los ministerios.', 'Usted le explica que eso ocurre porque',
   ('la PGN tiene un sistema especial de carrera, regulado por su propia ley, y adelanta su propio concurso', 'Correcto. CP, art. 279; Decreto Ley 262 de 2000.'),
   [('la Comisión Nacional del Servicio Civil se negó a hacer el concurso por falta de presupuesto', 'Hecho inventado.'),
    ('los cargos de la PGN son de libre nombramiento y el concurso es solo una formalidad', 'Contradice el art. 125 y la naturaleza del concurso.'),
    ('la Universidad de Antioquia es la dueña de los concursos de los órganos de control', 'La universidad es operador, no titular del concurso.')],
   'Constitución Política, arts. 125 y 279; Decreto Ley 262 de 2000', lib='CP', d=2, b=2, f='comprension', r='PGN: carrera especial y concurso propio.'),
 MQ('M03q07', 'Un auxiliar de la Procuraduría Provincial de Cali nota que olvidó remitir a tiempo una petición que no era de competencia de la PGN, y el ciudadano perdió la oportunidad de presentar su solicitud a la entidad correcta.', 'Desde el punto de vista de la responsabilidad del servidor, el auxiliar',
   ('puede responder por omisión en el ejercicio de sus funciones', 'Correcto. CP, art. 6: los servidores responden también por omisión.'),
   [('no tiene ninguna responsabilidad, porque la petición no era de competencia de la PGN', 'Remitir sí era su deber (Ley 1755, art. 21).'),
    ('solo responde si el ciudadano presenta una queja formal en su contra', 'La responsabilidad no depende de que haya queja.'),
    ('solo responde por extralimitación, nunca por omisión', 'El art. 6 incluye la omisión.')],
   'Constitución Política, art. 6; Ley 1755 de 2015, art. 21', lib='CP', d=2, b=3, f='quepasa', r='El servidor responde por omisión y por extralimitación.'),
 MQ('M03q08', 'En la Procuraduría Regional de Guainía, el jefe le pide al auxiliar que organice el archivo de la oficina de la Personería municipal, que está en desorden, «para ayudar». La Personería no ha pedido apoyo formal.', 'La respuesta más adecuada del auxiliar es',
   ('advertir que esa tarea no corresponde a la PGN y sugerir que, si se requiere apoyo, se coordine formalmente entre las entidades', 'Correcto. Art. 121: cada entidad ejerce sus funciones; el apoyo interinstitucional se formaliza.'),
   [('ir de inmediato a la Personería, porque las órdenes del jefe se cumplen sin discutir', 'Una orden ajena a las funciones puede advertirse respetuosamente.'),
    ('negarse sin dar explicaciones, porque no está en su manual de funciones', 'Forma inadecuada: debe explicar y proponer.'),
    ('organizar el archivo de la Personería y llevarse los documentos a la oficina de la PGN para hacerlo con calma', 'Saca documentos de su entidad: vulnera la custodia.')],
   'Constitución Política, art. 121; Ley 594 de 2000', lib='CP', d=3, b=5, f='mejor', r='Advertir con respeto y proponer el canal formal.'),
 MQ('M03q09', 'En la Procuraduría Regional del Cauca, al cerrar la jornada todavía hay cinco personas en la fila que ingresaron antes de la hora de cierre. Un compañero propone decirles que vuelvan mañana.', 'Lo correcto es',
   ('atender a todas las personas que ingresaron dentro del horario', 'Correcto. CPACA, art. 7: deber de atender a quienes ingresaron dentro del horario.'),
   [('entregarles un turno para el día siguiente, porque la jornada laboral ya terminó', 'Contradice el deber del art. 7 del CPACA.'),
    ('atender solo a los adultos mayores y pedir a los demás que regresen', 'La atención preferente no excluye a los demás.'),
    ('recibir los documentos sin radicarlos y radicarlos al día siguiente', 'Atajo: la radicación es inmediata.')],
   'Ley 1437 de 2011, art. 7', lib='L1437', d=1, b=3, f='quesigue', r='Quien ingresó en horario se atiende.'),
 MQ('M03q10', 'Al hacer la verificación de inventario, el auxiliar de la División Administrativa descubre que falta una impresora que estaba a su cargo. Nadie más lo ha notado.', 'Desde el valor de la honestidad, lo correcto es',
   ('informar de inmediato el faltante a su jefe y al almacén por escrito', 'Correcto. Honestidad y deber de responder por los bienes a su cargo (Ley 1952, art. 38, nums. 22 y 23).'),
   [('comprar una impresora igual con su dinero y ponerla en el mismo lugar', 'Atajo que oculta el hecho y altera el control.'),
    ('esperar a la próxima toma física, por si la impresora aparece', 'Inacción.'),
    ('cambiar el inventario para que la impresora aparezca dada de baja', 'Falsedad.')],
   'Ley 1952 de 2019, art. 38, nums. 22 y 23; Código de Integridad', lib='L1952', d=1, b=3, f='mejor', r='Faltante = informe escrito inmediato.'),
 ],
 [C('El servidor responde por infringir la ley y, además, por…', 'Omisión o extralimitación en sus funciones (CP, art. 6).'),
  C('El jefe le ordena decidir un asunto que no es de su competencia.', 'Advierte con respeto que no es su función y ofrece apoyo (CP, art. 121).'),
  C('Principios de la función administrativa (art. 209).', 'Igualdad, moralidad, eficacia, economía, celeridad, imparcialidad y publicidad.'),
  C('Le ofrecen un regalo por un trámite ya hecho.', 'No lo recibe (Ley 1952, art. 38, num. 9).'),
  C('Le asignan el trámite de un familiar.', 'Informa por escrito el conflicto de interés antes de actuar.'),
  C('¿Por qué el concurso PGN no está en el SIMO?', 'La PGN tiene carrera especial y concurso propio (CP, art. 279).'),
  C('Cinco valores del Código de Integridad.', 'Honestidad, respeto, compromiso, diligencia y justicia.'),
  C('Usuarios en fila a la hora de cierre.', 'Se atiende a todos los que ingresaron dentro del horario (CPACA, art. 7).'),
 ])

# ---------------------------------------------------------------- M04
M04 = MOD('M04', '4', 'Deberes del servidor y régimen disciplinario', 'Lo que el auxiliar debe y no debe hacer, faltas, sanciones y reserva', '#E9D8F0', 'inferido', [3, 4, 6, 7],
 'Inferido: aplica a todo servidor de la PGN y es el oficio de las dependencias de instrucción donde hay vacantes', 2,
 [L('M04l1', 'Los deberes que más se preguntan', '''
El **Código General Disciplinario** (Ley 1952 de 2019, reformada por la Ley 2094 de 2021) lista los deberes en el **artículo 38**. Para un auxiliar administrativo estos son los que más aparecen en los casos:

| Num. | Deber | Ejemplo en el cargo |
|---|---|---|
| **1** | Cumplir y hacer cumplir la Constitución, la ley y las órdenes superiores **legítimas** | Seguir el procedimiento de radicación |
| **5** | Usar bienes, recursos e información reservada **solo para su fin** | No usar el vehículo oficial para un mandado personal |
| **6** | **Custodiar y cuidar la documentación** e impedir su sustracción, destrucción u ocultamiento | No llevarse expedientes a la casa |
| **7** | Tratar con **respeto, imparcialidad y rectitud** | Atender igual a todos los usuarios |
| **12** | Dedicar **todo el tiempo reglamentario** a sus funciones | No hacer trámites personales en horario |
| **13** | Resolver los asuntos **en el orden de llegada**, salvo prelación legal o urgencia | No adelantar el expediente de un conocido |
| **22** | **Vigilar y salvaguardar los bienes** encomendados | Controlar el inventario de la dependencia |
| **23** | Responder por la **conservación de útiles y equipos** y rendir cuenta de su uso | Reportar el daño de un equipo |
| **39** | Trato imparcial, **respetar el orden** de las solicitudes y **cumplir los términos** | Llevar el control de vencimientos |

**La lógica:** casi todos los casos del auxiliar se resuelven con tres preguntas: ¿estoy cuidando el documento o el bien? ¿estoy respetando el orden y el término? ¿estoy tratando a todos igual?
''', rec='Deberes clave: 6 (custodia de documentos), 13 (orden de llegada), 22 y 23 (bienes), 39 (términos e imparcialidad).', trampa='La orden del superior debe ser legítima: una orden de alterar un documento no se cumple.', fuentes=['L1952']),
  L('M04l2', 'Faltas, sanciones y cómo avanza un proceso', '''
**Qué es una falta:** incumplir deberes, extralimitarse en las funciones o incurrir en prohibiciones, inhabilidades, incompatibilidades o conflictos de interés, sin causal que lo justifique. La conducta es ilícita cuando **afecta sustancialmente el deber funcional** sin justificación (Ley 1952, art. 9, mod. Ley 2094).

**Clases de faltas:** **gravísimas**, **graves** y **leves**. Las gravísimas están enumeradas taxativamente en la ley; las demás se gradúan con criterios como la culpabilidad, la jerarquía del cargo y el perjuicio causado.

**Sanciones** (de mayor a menor): destitución e inhabilidad general; suspensión en el ejercicio del cargo e inhabilidad especial; suspensión; multa; amonestación escrita.

**Cómo avanza el proceso (en la PGN):**
1. **Queja, informe o de oficio.**
2. **Instrucción** (procuraduría de instrucción): indagación previa e investigación; termina en **archivo** o en **pliego de cargos**.
3. **Juzgamiento** (procuraduría de juzgamiento): descargos, pruebas, alegatos y **fallo**.
4. **Segunda instancia**: apelación ante el superior.

**Reserva (art. 115):** hasta que se cite a audiencia y se formule pliego de cargos, o se ordene el archivo definitivo.

**Gratuidad (art. 17):** ninguna actuación causa costo a quien interviene, salvo el valor de las **copias** que pidan los sujetos procesales.
''', rec='Faltas: gravísimas, graves, leves. Proceso: queja → instrucción (archivo o cargos) → juzgamiento → segunda instancia.', trampa='La queja anónima no se descarta automáticamente: la ley prevé su trámite cuando trae medios de prueba suficientes.', fuentes=['L1952', 'L2094'], v=True),
 ],
 T('Régimen disciplinario', T('!Deberes art. 38', '6 custodiar documentos', '13 orden de llegada', '22 y 23 bienes y equipos', '39 términos e imparcialidad'),
   T('!Faltas', 'Gravísimas (lista taxativa)', 'Graves', 'Leves'),
   T('Proceso PGN', 'Queja', 'Instrucción → archivo o cargos', 'Juzgamiento → fallo', 'Segunda instancia'),
   T('Reserva art. 115')),
 [
 MQ('M04q01', 'El auxiliar de la Procuraduría Delegada de Instrucción 3 para Vigilancia Administrativa tiene pendiente foliar un expediente de 600 folios y propone llevárselo el fin de semana a la casa para adelantar el trabajo.', 'Frente a esta propuesta, lo correcto es',
   ('no llevarse el expediente y organizar el trabajo dentro de la oficina', 'Correcto. Deber de custodia (Ley 1952, art. 38, num. 6) y los documentos públicos no salen de la entidad sin procedimiento.'),
   [('llevárselo, porque la intención es cumplir con los términos y eso justifica sacarlo', 'Una buena intención no autoriza sacar un expediente reservado.'),
    ('llevárselo, siempre que deje una nota en el escritorio diciendo dónde está', 'Atajo sin control ni autorización.'),
    ('fotocopiarlo completo y trabajar con la copia en la casa', 'Reproduce un expediente reservado sin autorización.')],
   'Ley 1952 de 2019, art. 38, num. 6; Ley 594 de 2000', lib='L1952', d=1, b=3, f='mejor', r='Expedientes: no salen de la oficina sin procedimiento.'),
 MQ('M04q02', 'En la Procuraduría Provincial de Armenia hay veinte quejas por radicar y repartir. Llega un abogado amigo del coordinador y pide que su queja, que llegó de última, se reparta primero «porque es urgente», sin explicar ninguna razón legal.', 'El auxiliar debe',
   ('tramitarla en el orden de llegada, salvo que exista una prelación legal o una urgencia acreditada', 'Correcto. Ley 1952, art. 38, nums. 13 y 39.'),
   [('repartirla primero, porque el coordinador es el jefe y el abogado es de su confianza', 'Favorecimiento contrario al orden de llegada.'),
    ('repartirla primero, porque un abogado conoce mejor la urgencia que el auxiliar', 'La urgencia debe tener causa legal o acreditada.'),
    ('devolver la queja para que la presente otro día, cuando haya menos trabajo', 'Inacción: no se puede negar la radicación.')],
   'Ley 1952 de 2019, art. 38, nums. 13 y 39', lib='L1952', d=1, b=3, f='mejor', r='Orden de llegada, salvo prelación legal o urgencia.'),
 MQ('M04q03', 'Un auxiliar de la División Financiera usa el computador de la oficina en horario laboral para administrar la tienda en línea de su esposa, aunque dice que «el trabajo de la división lo tiene al día».', 'Esta conducta',
   ('desconoce el deber de dedicar el tiempo de trabajo a sus funciones y el de usar los bienes solo para su fin', 'Correcto. Ley 1952, art. 38, nums. 5 y 12.'),
   [('es aceptable, porque tener el trabajo al día lo autoriza a usar el tiempo sobrante', 'Razón falsa.'),
    ('solo sería falta si la tienda tuviera relación con contratos de la Procuraduría', 'Reduce el deber a un solo supuesto.'),
    ('es un asunto privado que el jefe no puede revisar', 'Los bienes y el tiempo son públicos.')],
   'Ley 1952 de 2019, art. 38, nums. 5 y 12', lib='L1952', d=1, b=3, f='quepasa', r='Tiempo y bienes públicos: solo para la función.'),
 MQ('M04q04', 'Un ciudadano presenta en la Procuraduría Regional de Boyacá una queja contra un funcionario y pregunta cuánto le cuesta «el proceso». El auxiliar debe orientarlo.', 'Lo correcto es informarle que',
   ('la actuación disciplinaria es gratuita y solo podría pagar el valor de las copias que pida un sujeto procesal', 'Correcto. Ley 1952, art. 17 (gratuidad).'),
   [('debe pagar una tasa de radicación para que la queja sea tramitada', 'Cobro inventado.'),
    ('debe contratar un abogado, porque sin abogado la queja no se tramita', 'No se requiere abogado para presentar una queja.'),
    ('el valor depende de cuántos investigados haya en la queja', 'Regla inventada.')],
   'Ley 1952 de 2019, art. 17', lib='L1952', d=1, b=2, f='quepasa', r='Disciplinario: gratuito, salvo copias.'),
 MQ('M04q05', 'La investigación de una regional terminó sin mérito para formular cargos. El investigado pide al auxiliar copia del auto de archivo y de todo el expediente.', 'Respecto de la reserva, el auxiliar debe tener en cuenta que',
   ('con la orden de archivo definitivo termina la reserva de la actuación, sin perjuicio de las demás reservas legales', 'Correcto. Ley 1952, art. 115; y el investigado es sujeto procesal.'),
   [('el expediente archivado queda reservado para siempre y nadie puede verlo', 'Contradice el art. 115.'),
    ('solo un juez puede ordenar la entrega de copias de un expediente archivado', 'Requisito inventado.'),
    ('las copias se entregan sin verificar si hay documentos con otras reservas legales', 'Atajo: pueden existir datos protegidos (Ley 1712, arts. 18 y 19).')],
   'Ley 1952 de 2019, art. 115; Ley 1712 de 2014, art. 21', lib='L1952', d=3, b=4, f='quepasa', r='Archivo definitivo o pliego de cargos: termina la reserva disciplinaria, no las demás.'),
 MQ('M04q06', 'El jefe de la Procuraduría Provincial de Tunja le ordena al auxiliar cambiar la fecha de radicación de una queja para que el término de una actuación no aparezca vencido.', 'Frente a esta orden, el auxiliar debe',
   ('abstenerse de cumplirla, porque no es una orden legítima, y dejar constancia de su negativa', 'Correcto. Solo se cumplen las órdenes legítimas (Ley 1952, art. 38, num. 1); alterar un radicado está prohibido (Acuerdo 001 de 2024, art. 4.2.3).'),
   [('cumplirla, porque la responsabilidad recae únicamente en el jefe que la dio', 'La orden ilegítima no exonera a quien la ejecuta.'),
    ('cumplirla, pero dejar una nota a lápiz con la fecha real', 'Sigue alterando el radicado.'),
    ('pedirle a otro compañero que la cumpla', 'Traslada la conducta ilícita.')],
   'Ley 1952 de 2019, art. 38, num. 1; Acuerdo 001 de 2024, art. 4.2.3', lib='A001', d=2, b=4, f='mejor', r='Orden ilegítima no se cumple. El radicado no se altera.'),
 MQ('M04q07', 'Una compañera de la Procuraduría Regional del Chocó recibe una queja anónima contra un funcionario. La queja trae fotografías y documentos que respaldan los hechos.', 'Lo correcto es',
   ('radicarla y darle el trámite previsto, porque la ley permite tramitar quejas anónimas que aportan medios de prueba', 'Correcto. La queja anónima con medios probatorios suficientes se tramita; además, todo escrito se radica (Acuerdo 001 de 2024, art. 4.2.6).'),
   [('destruirla, porque las quejas anónimas no tienen ningún valor', 'Destrucción de documentos: vulnera la custodia.'),
    ('archivarla sin radicar, porque no hay a quién responderle', 'Atajo: todo escrito se radica.'),
    ('enviarla al funcionario señalado para que se defienda', 'Viola la reserva.')],
   'Ley 1952 de 2019 (queja anónima); Acuerdo 001 de 2024, art. 4.2.6', lib='L1952', d=2, b=3, f='quesigue', r='Anónima con pruebas: se radica y se tramita.', v=True),
 MQ('M04q08', 'Un auxiliar de la Secretaría General nota que un compañero se lleva cada viernes resmas de papel y tóneres de la oficina para el negocio de impresiones de su familia.', 'La actuación más adecuada del auxiliar es',
   ('informar los hechos a su jefe o al área competente por el canal formal', 'Correcto. Deber de salvaguardar los bienes (art. 38, num. 22) y de denunciar irregularidades.'),
   [('no decir nada, porque los insumos de oficina son de poco valor', 'Inacción: el valor no cambia el deber.'),
    ('reponer él mismo los insumos para evitar problemas al compañero', 'Encubre la conducta.'),
    ('publicar lo ocurrido en las redes sociales de la entidad', 'No es el canal formal y afecta la reserva y el buen nombre.')],
   'Ley 1952 de 2019, art. 38, num. 22', lib='L1952', d=1, b=3, f='mejor', r='Irregularidad con bienes: canal formal.'),
 ],
 [C('Deber de custodiar la documentación (Ley 1952).', 'Art. 38, num. 6: custodiar, cuidar e impedir sustracción, destrucción u ocultamiento.'),
  C('Un conocido del jefe pide que su asunto pase primero.', 'Orden de llegada, salvo prelación legal o urgencia (art. 38, nums. 13 y 39).'),
  C('El jefe ordena alterar la fecha de un radicado.', 'Orden ilegítima: no se cumple y se deja constancia.'),
  C('¿Cuánto cuesta una queja disciplinaria?', 'Nada; solo las copias de los sujetos procesales (art. 17).'),
  C('Clases de faltas disciplinarias.', 'Gravísimas, graves y leves.'),
  C('Sanciones de mayor a menor.', 'Destitución e inhabilidad general; suspensión e inhabilidad especial; suspensión; multa; amonestación escrita.'),
  C('Queja anónima con fotos y documentos.', 'Se radica y se tramita.'),
  C('Faltan insumos que un compañero se lleva.', 'Se informa por el canal formal (art. 38, num. 22).'),
 ])

MODS = [M01, M02, M03, M04]
