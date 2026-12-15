# -*- coding: utf-8 -*-
"""Fase 3 · Gestión y competencias: M13 sistemas de gestión (MIPG, calidad, control interno), M14 competencias comportamentales."""
from _h import MOD, MQ, L, C, T

# ---------------------------------------------------------------- M13
M13 = MOD('M13', '13', 'Sistemas de gestión: MIPG, calidad y control interno', 'MIPG y MIPGN, las 7 dimensiones, procesos, PHVA, no conformidades, riesgos y líneas de defensa', '#BFE3F0', 'oficial', [5, 6, 7],
 'Conocimiento esencial común: sistemas de gestión · Competencia: organización del trabajo', 4,
 [L('M13l1', 'MIPG en palabras sencillas', '''
**De dónde sale:** la Ley 1753 de 2015 (art. 133) unió en un solo **Sistema de Gestión** los sistemas de Desarrollo Administrativo y de **Gestión de la Calidad**, articulado con el **Sistema de Control Interno**. El **Decreto 1499 de 2017** lo reglamentó y actualizó el **Modelo Integrado de Planeación y Gestión (MIPG)**.

**Qué es:** un **marco de referencia** para **dirigir, planear, ejecutar, hacer seguimiento, evaluar y controlar** la gestión, con el fin de generar resultados que atiendan las necesidades de los ciudadanos, con integridad y calidad (Decreto 1083, art. 2.2.22.3.2). **No es una certificación.**

**En la Procuraduría:** la PGN adoptó su propio modelo, el **MIPGN** (Resolución 124 de 2020), y mantiene un **Sistema de Gestión de Calidad** con **operación por procesos** (Resolución 329 de 2021, que actualizó el que estaba bajo la norma ISO 9001:2015). Además, la PGN **vigila** que otras entidades implementen MIPG.

**¿Cómo se mide?** Con el **FURAG** (Formulario Único de Reporte y Avance de Gestión), que da el Índice de Desempeño Institucional.

**¿Quién lo orienta?** El **Comité Institucional de Gestión y Desempeño**.

> Para recordarlo: MIPG = mapa para gestionar bien; FURAG = el examen que mide si se aplica.
''', rec='MIPG: marco de referencia (no certificación). PGN: MIPGN (Res. 124/2020) + SGC por procesos (Res. 329/2021). Medición: FURAG.', trampa='«MIPG es una norma ISO» es falso. ISO 9001 es la norma de calidad que se integra al modelo.', fuentes=['D1499', 'R124', 'R329']),
  L('M13l2', 'Las 7 dimensiones y dónde cae cada tarea del auxiliar', '''
| Dimensión | Políticas (ejemplos) | Tarea del auxiliar que cae aquí |
|---|---|---|
| **1. Talento humano** | Gestión del talento humano · **Integridad** | Inducción, código de integridad |
| **2. Direccionamiento estratégico y planeación** | Planeación institucional · Presupuesto · Compras y contratación | Plan de acción de la dependencia |
| **3. Gestión con valores para resultados** | Fortalecimiento organizacional y procesos · Gobierno digital · Seguridad digital · **Servicio al ciudadano** · Racionalización de trámites · Participación ciudadana · Defensa jurídica · Mejora normativa | Atender en ventanilla, contraseñas seguras |
| **4. Evaluación de resultados** | Seguimiento y evaluación del desempeño | Reportar indicadores |
| **5. Información y comunicación** | **Gestión documental** · **Transparencia y acceso a la información** · Información estadística | Radicar, archivar, expedir copias |
| **6. Gestión del conocimiento y la innovación** | Gestión del conocimiento | Documentar buenas prácticas |
| **7. Control interno** | Control interno (MECI) | Aplicar los controles de su procedimiento |

**Son 19 políticas** (la 19, compras y contratación pública, la agregó el Decreto 742 de 2021).

**Cómo lo preguntan:** describen una tarea y piden ubicarla. La **gestión documental** y la **transparencia** van en **Información y comunicación**; la **integridad**, en **Talento humano**; el **servicio al ciudadano**, en **Gestión con valores para resultados**.
''', rec='7 dimensiones. Documental y transparencia → 5 Información y comunicación. Integridad → 1 Talento humano. Servicio al ciudadano → 3 Gestión con valores.', trampa='La gestión documental no está en «Control interno» aunque ayude al control.', fuentes=['D1499']),
  L('M13l3', 'Procesos, PHVA, mejora y líneas de defensa', '''
**Operación por procesos:** la entidad organiza su trabajo en procesos **estratégicos** (direccionan), **misionales** (cumplen la misión: preventivo, intervención, disciplinario), **de apoyo** (gestión documental, talento humano, recursos físicos, financiera) y **de evaluación** (control interno). Cada proceso tiene **procedimientos**, **formatos** e **indicadores**.

**Ciclo PHVA:** **P**lanear (qué y cómo) → **H**acer (ejecutar) → **V**erificar (medir, revisar) → **A**ctuar (corregir y mejorar).

| Término | Qué es | Ejemplo |
|---|---|---|
| **No conformidad** | Incumplimiento de un requisito | Se radicaron peticiones sin fecha y hora |
| **Corrección** | Arreglar el problema puntual | Completar las constancias de esas peticiones |
| **Acción correctiva** | Eliminar la **causa** para que no se repita | Ajustar el sistema para que la fecha sea obligatoria |
| **Riesgo** | Posibilidad de que algo afecte los objetivos | Pérdida de expedientes por préstamos sin registro |
| **Control** | Medida que reduce el riesgo | Planilla de préstamo con firma |
| **Indicador** | Medida del desempeño | % de peticiones respondidas a tiempo |

**Líneas de defensa del control interno (MECI):**
- **Estratégica:** alta dirección y comité de coordinación de control interno.
- **Primera línea:** **los líderes de proceso y sus equipos**, incluido el auxiliar, que **ejecutan los controles** del día a día.
- **Segunda línea:** quienes **monitorean** riesgos y controles (planeación, coordinadores del sistema).
- **Tercera línea:** la **Oficina de Control Interno**, con **evaluación independiente** (auditorías).
''', rec='PHVA. Corrección = arreglar el caso; acción correctiva = atacar la causa. El auxiliar es primera línea: ejecuta controles.', trampa='Control Interno no diseña ni ejecuta los controles de los procesos: los evalúa.', fuentes=['D1499', 'R329']),
 ],
 T('Sistemas de gestión', T('!MIPG', 'Marco de referencia, no certificación', 'Decreto 1499 de 2017', 'Medición: FURAG', 'PGN: MIPGN (Res. 124/2020)'),
   T('!7 dimensiones', '1 Talento humano (integridad)', '2 Direccionamiento y planeación', '3 Gestión con valores (servicio al ciudadano)', '4 Evaluación de resultados', '5 Información y comunicación (documental, transparencia)', '6 Conocimiento e innovación', '7 Control interno'),
   T('Calidad', 'Procesos: estratégicos, misionales, apoyo, evaluación', 'PHVA', 'No conformidad → corrección + acción correctiva'),
   T('!Líneas de defensa', '1.ª ejecuta controles', '2.ª monitorea', '3.ª Control Interno evalúa')),
 [
 MQ('M13q01', 'En una capacitación de la Secretaría General, el instructor pide ubicar en el MIPG la tarea de aplicar las tablas de retención documental en la dependencia.', 'Esa tarea corresponde a la dimensión de',
   ('información y comunicación, en la política de gestión documental', 'Correcto. La gestión documental es una política de la dimensión 5.'),
   [('control interno, porque las TRD sirven para controlar los documentos', 'La política es gestión documental, no control interno.'),
    ('talento humano, porque la aplican los servidores', 'Todas las tareas las aplican servidores.'),
    ('direccionamiento estratégico, porque las TRD se aprueban por la dirección', 'La aprobación no define la política.')],
   'Decreto 1499 de 2017 (MIPG); Manual Operativo MIPG', lib='D1499', d=1, b=2, f='comprension', r='Gestión documental → dimensión 5, Información y comunicación.'),
 MQ('M13q02', 'Una compañera de la Oficina de Prensa dice que la Procuraduría «ya tiene MIPG certificado por el ICONTEC» y por eso no necesita hacer más reportes.', 'Usted le aclara que',
   ('MIPG es un marco de referencia de gestión y no una certificación, y su avance se mide con el FURAG', 'Correcto. Decreto 1083, arts. 2.2.22.3.2 y 2.2.22.3.10.'),
   [('tiene razón, porque una vez certificado el modelo no se vuelve a evaluar', 'Confunde MIPG con una certificación ISO.'),
    ('MIPG solo se aplica a las alcaldías y por eso la PGN no reporta', 'La PGN adoptó el MIPGN.'),
    ('la certificación la expide la Contraloría cada cuatro años', 'Dato inventado.')],
   'Decreto 1499 de 2017; Resolución PGN 124 de 2020', lib='D1499', d=2, b=2, f='comprension', r='MIPG ≠ certificación. Se mide con FURAG.'),
 MQ('M13q03', 'En una auditoría interna de la Procuraduría Regional del Atlántico se encuentra que 20 peticiones verbales se registraron sin la hora de recibo. El jefe pide «corregir eso».', 'Además de completar los registros, la dependencia debe',
   ('analizar la causa y tomar una acción correctiva para que no se repita', 'Correcto. Corrección (arreglar el caso) + acción correctiva (eliminar la causa).'),
   [('inventar la hora aproximada de cada petición para que los registros queden completos', 'Falsea información.'),
    ('esperar a la siguiente auditoría para ver si el error persiste', 'Inacción.'),
    ('eliminar los registros incompletos para que no aparezca la no conformidad', 'Destruye información.')],
   'Sistema de Gestión de Calidad (ISO 9001:2015); Resolución PGN 329 de 2021', lib='R329', d=2, b=4, f='mejor', r='No conformidad: corrección + acción correctiva sobre la causa.'),
 MQ('M13q04', 'El auxiliar de la División Administrativa registra en una planilla, con firma, cada expediente que presta y verifica su devolución. Un practicante pregunta en qué línea de defensa del control interno está ese control.', 'Usted le explica que está en',
   ('la primera línea, porque la ejecutan los servidores del proceso en su trabajo diario', 'Correcto. La primera línea diseña y ejecuta los controles del día a día.'),
   [('la tercera línea, porque es un control y los controles son de la Oficina de Control Interno', 'Control Interno evalúa; no ejecuta los controles de los procesos.'),
    ('la línea estratégica, porque lo decidió el jefe de la división', 'La estratégica define políticas generales.'),
    ('la segunda línea, porque todo registro es monitoreo', 'La segunda monitorea a la primera.')],
   'MECI (Manual Operativo MIPG)', lib='D1499', d=2, b=3, f='quien', r='Quien ejecuta el control en su proceso = primera línea.'),
 MQ('M13q05', 'En el mapa de procesos de la PGN, el auxiliar encuentra «Gestión documental», «Talento humano», «Gestión financiera» y «Disciplinario».', 'De ellos, el proceso misional es',
   ('el disciplinario', 'Correcto. Desarrolla una función misional de la PGN; los otros son de apoyo.'),
   [('la gestión documental, porque todos los procesos producen documentos', 'Es de apoyo.'),
    ('la gestión financiera, porque sin presupuesto no hay misión', 'Es de apoyo.'),
    ('el talento humano, porque las personas cumplen la misión', 'Es de apoyo.')],
   'Modelo de operación por procesos (Resolución PGN 329 de 2021)', lib='R329', d=1, b=2, f='comprension', r='Misionales: preventivo, intervención, disciplinario. Documental, financiero, humano: apoyo.'),
 MQ('M13q06', 'La Procuraduría Provincial de Cali definió como meta responder a tiempo el 95 % de las peticiones. Al final del trimestre, el auxiliar debe reportar el resultado.', 'El indicador adecuado es',
   ('el porcentaje de peticiones respondidas dentro del término sobre el total de peticiones que vencían en el período', 'Correcto. Mide lo que la meta busca.'),
   [('el número total de peticiones recibidas', 'Mide volumen, no oportunidad.'),
    ('el número de servidores que atendieron peticiones', 'No mide la meta.'),
    ('el número de oficios firmados por el procurador provincial', 'No mide oportunidad.')],
   'Indicadores de gestión (PHVA, verificar)', lib='', d=2, b=4, f='calculo', r='Indicador = lo que mide la meta (oportunidad = a tiempo / total).', v=True),
 MQ('M13q07', 'El jefe de la Delegada de Instrucción identifica que, en los últimos meses, se han extraviado folios de expedientes prestados a los abogados.', 'En el lenguaje del sistema de gestión, la situación descrita es',
   ('un riesgo, que se debe tratar con un control como el registro y la verificación de préstamos', 'Correcto. Riesgo: posibilidad de afectar objetivos; control: medida que lo reduce.'),
   [('un indicador, porque se puede medir cuántos folios se pierden', 'El indicador mide; el riesgo es el evento posible.'),
    ('una política del MIPG, porque afecta la gestión documental', 'La política es el marco; esto es un riesgo concreto.'),
    ('un proceso misional, porque los expedientes son de la misión', 'No es un proceso.')],
   'Administración del riesgo (MIPG, control interno)', lib='D1499', d=2, b=3, f='comprension', r='Riesgo → control.'),
 MQ('M13q08', 'En un taller, preguntan en qué dimensión del MIPG se ubica la atención a los ciudadanos en la ventanilla de la Procuraduría.', 'La respuesta correcta es',
   ('gestión con valores para resultados, en la política de servicio al ciudadano', 'Correcto. Servicio al ciudadano es una política de la dimensión 3.'),
   [('información y comunicación, porque se da información al ciudadano', 'Allí van documental, transparencia e información estadística.'),
    ('talento humano, porque la atiende un servidor', 'No es el criterio.'),
    ('evaluación de resultados, porque se mide la satisfacción', 'La medición es posterior; la política es servicio al ciudadano.')],
   'Decreto 1499 de 2017 (MIPG)', lib='D1499', d=2, b=2, f='comprension', r='Servicio al ciudadano → dimensión 3, Gestión con valores para resultados.'),
 MQ('M13q09', 'La Oficina de Control Interno de la PGN realiza una auditoría a la División Financiera y un auxiliar le pide que «le diseñe los controles» del procedimiento de pagos.', 'La respuesta adecuada es que la Oficina de Control Interno',
   ('evalúa de forma independiente; los controles los diseñan y ejecutan los responsables del proceso', 'Correcto. Tercera línea: aseguramiento independiente.'),
   [('debe diseñarlos, porque es la experta en control', 'Perdería su independencia.'),
    ('debe ejecutarlos directamente para garantizar su cumplimiento', 'No ejecuta controles de los procesos.'),
    ('solo puede auditar si los controles ya están certificados', 'Requisito inventado.')],
   'MECI (Manual Operativo MIPG)', lib='D1499', d=2, b=3, f='quien', r='Control Interno = tercera línea: evalúa, no diseña ni ejecuta.'),
 MQ('M13q10', 'La División Gestión Humana pide ubicar en el MIPG la aplicación del código de integridad de los servidores.', 'Debe ubicarse en la dimensión de',
   ('talento humano', 'Correcto. Integridad es política de la dimensión 1.'),
   [('control interno', 'No es la dimensión de la política de integridad.'),
    ('información y comunicación', 'No corresponde.'),
    ('direccionamiento estratégico y planeación', 'No corresponde.')],
   'Decreto 1499 de 2017 (MIPG)', lib='D1499', d=1, b=1, f='comprension', r='Integridad → Talento humano.'),
 MQ('M13q11', 'El auxiliar de la Secretaría General nota que el procedimiento de préstamo de expedientes dice que la planilla se firma, pero en la práctica nadie firma. En la revisión trimestral el jefe pregunta en qué fase del PHVA se detecta esta brecha.', 'Corresponde a la fase de',
   ('verificar, porque se compara lo que se hace con lo planeado', 'Correcto. Verificar = medir y revisar.'),
   [('planear, porque el procedimiento estaba mal escrito', 'El procedimiento está bien; falla la ejecución.'),
    ('hacer, porque el error está en la ejecución', 'El error ocurrió al hacer, pero se detecta al verificar.'),
    ('actuar, porque hay que corregir', 'Actuar viene después de detectar.')],
   'Ciclo PHVA', lib='', d=2, b=3, f='comprension', r='Detectar brechas = verificar.', v=True),
 MQ('M13q12', 'Un ciudadano escribe a la PGN preguntando si la Procuraduría puede revisar si su municipio está implementando el MIPG.', 'El auxiliar puede informarle que',
   ('la Procuraduría, en ejercicio de su función preventiva, puede hacer seguimiento a la implementación del MIPG en las entidades', 'Correcto. Es parte de la vigilancia preventiva de la función pública.'),
   [('la PGN no tiene relación con el MIPG, que es asunto exclusivo de Función Pública', 'Desconoce la función preventiva.'),
    ('la PGN puede sancionar al municipio por no tener certificado el MIPG', 'MIPG no es certificación y la sanción no es a la entidad.'),
    ('el ciudadano debe presentar una acción de tutela para que se revise', 'Requisito inventado.')],
   'Constitución Política, art. 277, num. 5; MIPG', lib='CP', d=2, b=3, f='quien', r='PGN preventiva puede vigilar la implementación de MIPG.'),
 ],
 [C('¿Qué es MIPG?', 'Un marco de referencia para dirigir, planear, ejecutar, hacer seguimiento, evaluar y controlar la gestión. No es certificación.'),
  C('¿Con qué se mide MIPG?', 'Con el FURAG (Índice de Desempeño Institucional).'),
  C('Modelo propio de la PGN.', 'MIPGN, Resolución 124 de 2020.'),
  C('¿En qué dimensión va la gestión documental?', 'Dimensión 5: Información y comunicación.'),
  C('¿En qué dimensión va la integridad?', 'Dimensión 1: Talento humano.'),
  C('¿En qué dimensión va el servicio al ciudadano?', 'Dimensión 3: Gestión con valores para resultados.'),
  C('Corrección vs. acción correctiva.', 'Corrección arregla el caso; la acción correctiva elimina la causa.'),
  C('PHVA.', 'Planear, Hacer, Verificar, Actuar.'),
  C('Primera línea de defensa.', 'Los responsables del proceso: ejecutan los controles.'),
  C('Tercera línea de defensa.', 'Oficina de Control Interno: evaluación independiente.'),
 ])

# ---------------------------------------------------------------- M14
M14 = MOD('M14', '14', 'Competencias comportamentales de la PGN', 'Las cinco competencias del cargo con su nivel, la prueba de elección forzada y casos de juicio', '#FFF1B8', 'oficial', [7, 10],
 'Competencias comportamentales de la OPEC (prueba clasificatoria del 20 %)', 2,
 [L('M14l1', 'Las cinco competencias del cargo', '''
Según el **Diccionario de Competencias Comportamentales de la PGN**, los niveles van de **A (mayor)** a **D (menor)**. Su OPEC exige:

| Competencia | Tipo | Nivel | Definición | Conducta esperada en su nivel |
|---|---|---|---|---|
| **Responsabilidad con la organización** | Transversal | **C** | Asumir con compromiso los objetivos de la PGN | Dirige su trabajo a resultados y **busca solución** a los problemas que le asignan |
| **Organización del trabajo** | Transversal | **C** | Realizar actividades siguiendo procesos, procedimientos y estándares | **Verifica que se apliquen las normas de calidad** en sus actividades y las de sus compañeros; asume las normas con disciplina |
| **Orientación al usuario** | Por perfil | **B** | Atender y satisfacer las necesidades de usuarios internos y externos | **Se anticipa** a las necesidades y mantiene la relación **hasta lograr la satisfacción** |
| **Cumplimiento de parámetros de trabajo** | Por perfil | **D** | Aplicar en sus labores la normatividad interna o externa | **Sigue normas y procedimientos** en tareas operativas y cumple las indicaciones de sus superiores |
| **Gestión de recursos** | Por perfil | **D** | Usar eficientemente los recursos públicos, garantizar el acceso a la información y evitar la discrecionalidad indebida | **Programa y racionaliza** los recursos asignados |

**Ojo con la orientación al usuario:** es la única en nivel **B**. Le piden **anticiparse**, no solo responder lo que le preguntan.
''', rec='C: responsabilidad y organización del trabajo. B: orientación al usuario (anticiparse). D: parámetros de trabajo y gestión de recursos.', trampa='Cumplir parámetros (D) no es obedecer órdenes ilegales: las indicaciones son las legítimas.', fuentes=['DICC']),
  L('M14l2', 'Cómo puede venir la prueba y cómo responderla', '''
**La prueba es escrita y clasificatoria (20 %)**, y solo se califica a quien aprueba conocimientos (Resolución 076 de 2026, art. 20).

**Formato del concurso anterior de la PGN (2012-2013):** **elección forzada** entre dos frases. En la parte de frases positivas se marca la que **más lo identifica**; en la de frases negativas, la que **menos lo identifica**. Cada par reparte 3 puntos. Esa guía es una referencia: el formato de 2026 lo dirá la guía de orientación que publique la Universidad de Antioquia.

**Cómo responder bien cualquier formato:**
1. **Sea coherente:** los ítems se repiten con otras palabras para medir consistencia.
2. **Sea realista:** nadie es perfecto; elegir siempre lo «heroico» no suma.
3. Prefiera las conductas que **siguen el procedimiento, dejan registro y resuelven** el problema del usuario.
4. Descarte: no hacer nada, saltarse el procedimiento, culpar a otros, resolver lo que no le toca.
5. **Aprender** más allá de sus funciones es bueno; **decidir** más allá de sus funciones no (CP, art. 121).

**Si viene como juicio situacional (caso con opciones):** la mejor respuesta cumple la norma sin perjudicar al usuario, es transparente, deja registro, escala por el canal formal y corresponde a su nivel.
''', rec='Coherencia, realismo y procedimiento. Aprender más: sí. Decidir lo ajeno: no.', trampa='Responder lo que «suena mejor» en vez de lo que haría de verdad genera inconsistencias que la prueba detecta.', fuentes=['DICC', 'GUIA12', 'R076']),
 ],
 T('Comportamentales', T('!Transversales (C)', 'Responsabilidad con la organización', 'Organización del trabajo'),
   T('!Por perfil', 'Orientación al usuario (B): anticiparse', 'Cumplimiento de parámetros (D): seguir normas', 'Gestión de recursos (D): programar y racionalizar'),
   T('Prueba', '20 % clasificatoria', 'Posible elección forzada', 'Coherencia y realismo')),
 [
 MQ('M14q01', 'Usted atiende en la ventanilla de la Procuraduría Regional de Santander a un señor que viene por tercera vez a preguntar por su queja, porque nunca le dicen en qué va. Usted ve en el sistema que el trámite está en curso.', 'Desde la orientación al usuario (nivel B), lo mejor es',
   ('explicarle el estado y el paso siguiente, y ofrecerle avisarle por su medio de contacto cuando haya una actuación', 'Correcto. Nivel B: anticiparse a la necesidad y mantener la relación hasta su satisfacción.'),
   [('decirle que el trámite va bien y que vuelva el próximo mes', 'Responde sin anticiparse.'),
    ('pedirle que presente un derecho de petición para conocer el estado', 'Obstáculo innecesario.'),
    ('remitirlo al abogado sustanciador para que él le explique', 'Traslada sin resolver.')],
   'Diccionario de competencias PGN: orientación al usuario, nivel B', lib='DICC', d=2, b=5, f='mejor', r='Orientación al usuario B: anticiparse y acompañar hasta la satisfacción.', k='comp'),
 MQ('M14q02', 'Su jefe le asigna organizar un archivo atrasado de dos años en la Procuraduría Provincial de Ibagué. Al revisar, usted encuentra que no hay suficientes carpetas ni cajas.', 'Desde la responsabilidad con la organización (nivel C), lo más adecuado es',
   ('avanzar con lo disponible, solicitar formalmente los insumos y proponer un cronograma al jefe', 'Correcto. Nivel C: dirige el trabajo a resultados y busca solución a los problemas asignados.'),
   [('esperar a que lleguen los insumos para empezar todo el trabajo', 'Inacción.'),
    ('decirle al jefe que la tarea no se puede hacer', 'No busca solución.'),
    ('comprar las carpetas con su dinero sin informar', 'Atajo sin procedimiento.')],
   'Diccionario de competencias PGN: responsabilidad con la organización, nivel C', lib='DICC', d=2, b=5, f='mejor', r='Responsabilidad C: buscar solución y orientar a resultados.', k='comp'),
 MQ('M14q03', 'Una compañera de la División Administrativa radica comunicaciones sin registrar la hora, porque «nadie revisa eso». Usted lo nota durante la jornada.', 'Desde la organización del trabajo (nivel C), lo más adecuado es',
   ('recordarle con respeto el procedimiento y, si persiste, informarlo al jefe por el canal regular', 'Correcto. Nivel C: verifica que se apliquen las normas de calidad en sus actividades y en las de sus compañeros.'),
   [('ignorarlo, porque no es su responsabilidad lo que hagan los compañeros', 'El nivel C incluye a los compañeros.'),
    ('corregir usted mismo las horas inventando un dato aproximado', 'Falsea.'),
    ('publicar la falla en el chat de la dependencia', 'No es el canal y afecta el clima.')],
   'Diccionario de competencias PGN: organización del trabajo, nivel C', lib='DICC', d=2, b=5, f='mejor', r='Organización C: velar por las normas propias y de los compañeros.', k='comp'),
 MQ('M14q04', 'El nuevo procedimiento de préstamo de expedientes de la Procuraduría Regional del Cauca exige firma del abogado en una planilla. A usted le parece innecesario porque todos se conocen.', 'Desde el cumplimiento de parámetros de trabajo (nivel D), lo correcto es',
   ('aplicar el procedimiento y, si cree que puede mejorarse, proponerlo por el canal formal', 'Correcto. Nivel D: sigue normas y procedimientos en tareas operativas.'),
   [('no aplicarlo con quienes conoce, porque la confianza reemplaza la firma', 'Incumple el procedimiento.'),
    ('aplicarlo solo con los abogados nuevos', 'Aplicación selectiva.'),
    ('dejar de prestar expedientes hasta que cambien el procedimiento', 'Paraliza el trabajo.')],
   'Diccionario de competencias PGN: cumplimiento de parámetros de trabajo, nivel D', lib='DICC', d=1, b=4, f='mejor', r='Parámetros D: aplicar el procedimiento; proponer mejoras formalmente.', k='comp'),
 MQ('M14q05', 'En la Procuraduría Provincial de Juzgamiento de Cúcuta se acaba el papel a mitad de mes porque cada servidor imprime todos los borradores.', 'Desde la gestión de recursos (nivel D), su mejor aporte es',
   ('revisar sus documentos en pantalla, imprimir solo las versiones finales y programar el pedido según el consumo', 'Correcto. Nivel D: programar y racionalizar los recursos asignados.'),
   [('pedir el doble de papel para el próximo mes', 'No racionaliza.'),
    ('traer papel de su casa para no quedarse sin trabajo', 'No resuelve el uso ineficiente.'),
    ('dejar de imprimir incluso los documentos que deben firmarse en físico', 'Extremo.')],
   'Diccionario de competencias PGN: gestión de recursos, nivel D', lib='DICC', d=1, b=4, f='mejor', r='Gestión de recursos D: programar y racionalizar.', k='comp'),
 MQ('M14q06', 'Un ciudadano le pide a usted, auxiliar de la Delegada de Instrucción, que le «agilice» su queja porque es amigo del procurador delegado.', 'La respuesta más adecuada es',
   ('explicarle con amabilidad que los asuntos se atienden en el orden de llegada y darle la información del estado', 'Correcto. Imparcialidad y cumplimiento de parámetros (Ley 1952, art. 38, num. 13).'),
   [('pasar su queja al principio de la fila, para no tener problemas con el delegado', 'Favorecimiento.'),
    ('decirle que se lo pida directamente al delegado', 'Traslada el favorecimiento.'),
    ('negarse a darle cualquier información', 'Desatiende al usuario.')],
   'Ley 1952 de 2019, art. 38, num. 13; Código de Integridad', lib='L1952', d=1, b=4, f='mejor', r='Amistades no cambian el orden de llegada.', k='comp'),
 MQ('M14q07', 'En una prueba de elección forzada, usted debe escoger cuál frase lo identifica más: «Termino mis tareas aunque surjan obstáculos» o «Me gusta que todos sepan cuánto trabajo».', 'Pensando en las competencias del cargo, la elección más coherente con el perfil es',
   ('la primera, porque refleja responsabilidad con la organización y orientación a resultados', 'Correcto. La segunda no se relaciona con ninguna competencia del cargo.'),
   [('la segunda, porque muestra compromiso visible con el trabajo', 'No es una conducta de las competencias evaluadas.'),
    ('cualquiera, porque en esta prueba no hay respuestas que pesen más', 'Los ítems se asocian a competencias.'),
    ('ninguna, dejando el ítem en blanco para no equivocarse', 'Perder ítems no ayuda.')],
   'Guía de pruebas PGN 2012-2013 (elección forzada); Diccionario de competencias', lib='GUIA12', d=2, b=4, f='mejor', r='Elección forzada: escoja la conducta ligada a las competencias del cargo, con coherencia.', k='comp'),
 MQ('M14q08', 'Un compañero de la División Financiera le pide que le ayude a cuadrar un informe y le propone «redondear» unas cifras que no coinciden para entregar a tiempo.', 'Lo más adecuado es',
   ('ayudarle a buscar el origen de la diferencia y, si no alcanza el tiempo, informar al jefe el retraso con la razón', 'Correcto. Honestidad, responsabilidad y cumplimiento de parámetros.'),
   [('redondear las cifras, porque la diferencia es pequeña y el plazo es importante', 'Altera la información.'),
    ('negarse a ayudar y no decir nada', 'No contribuye.'),
    ('entregar el informe sin firmarlo para no comprometerse', 'Evade la responsabilidad.')],
   'Código de Integridad; Diccionario de competencias PGN', lib='DICC', d=2, b=5, f='mejor', r='Plazo vs. exactitud: informar el retraso, nunca maquillar cifras.', k='comp'),
 MQ('M14q09', 'Usted ve que el compañero que atiende la ventanilla está desbordado con una fila larga y usted terminó sus tareas del día en la División Administrativa.', 'La conducta más adecuada es',
   ('ofrecer apoyo a su jefe para atender la ventanilla según el procedimiento', 'Correcto. Responsabilidad con la organización y orientación al usuario, por el canal regular.'),
   [('irse temprano porque ya cumplió sus tareas', 'Desconoce el tiempo reglamentario (art. 38, num. 12).'),
    ('pasar a la ventanilla y atender sin avisar a nadie', 'Sin coordinación.'),
    ('decirle al compañero que se organice mejor', 'No ayuda.')],
   'Diccionario de competencias PGN; Ley 1952, art. 38, num. 12', lib='DICC', d=1, b=4, f='mejor', r='Terminé lo mío: ofrezco apoyo por el canal regular.', k='comp'),
 MQ('M14q10', 'Le asignan una tarea nueva: escanear y cargar expedientes en el sistema electrónico, algo que nunca ha hecho. Hay un instructivo publicado.', 'Lo más adecuado es',
   ('estudiar el instructivo, preguntar lo que no entienda y aplicar el procedimiento', 'Correcto. Cumplimiento de parámetros y responsabilidad.'),
   [('decir que no sabe hacerlo y que se lo asignen a otro', 'No busca solución.'),
    ('hacerlo a su manera, porque lo importante es que quede cargado', 'Desconoce el procedimiento.'),
    ('esperar a que programen una capacitación formal', 'Inacción.')],
   'Diccionario de competencias PGN', lib='DICC', d=1, b=4, f='mejor', r='Tarea nueva: instructivo, preguntar y aplicar.', k='comp'),
 MQ('M14q11', 'Una usuaria de la Procuraduría Regional de Guainía habla una lengua indígena y no se comunica bien en español. Quiere presentar una petición verbal.', 'Lo más adecuado es',
   ('recibir la petición, buscar un intérprete y, si no lo hay, dejar constancia y grabarla para traducirla y responderla', 'Correcto. Decreto 1166 de 2016 (peticiones en lengua nativa).'),
   [('pedirle que regrese con un familiar que hable español', 'Obstáculo.'),
    ('no recibirla porque no se entiende lo que pide', 'Niega la radicación.'),
    ('escribir lo que el auxiliar supone que pide', 'Inventa el contenido.')],
   'Decreto 1166 de 2016, art. 2.2.3.12.9', lib='D1166', d=3, b=5, f='mejor', r='Lengua nativa: intérprete o constancia y grabación para traducir.', k='comp'),
 MQ('M14q12', 'Su jefe le pide archivar sin radicar unas comunicaciones que llegaron con errores de dirección, «para no inflar las estadísticas».', 'Lo más adecuado es',
   ('explicar que toda comunicación recibida se radica y proponer que se tramite su devolución o remisión registrada', 'Correcto. Parámetros de trabajo (Acuerdo 001 de 2024) y gestión transparente.'),
   [('archivarlas sin radicar, porque es una orden del jefe', 'Orden contraria al procedimiento.'),
    ('botarlas, porque no son para la entidad', 'Destruye documentos.'),
    ('guardarlas en un cajón hasta que alguien pregunte', 'Sin control.')],
   'Acuerdo 001 de 2024, art. 4.2.3; Diccionario de competencias PGN', lib='A001', d=2, b=5, f='mejor', r='Todo lo recibido se radica; estadística honesta.', k='comp'),
 ],
 [C('Competencias transversales de su OPEC y nivel.', 'Responsabilidad con la organización (C) y organización del trabajo (C).'),
  C('Orientación al usuario, nivel B.', 'Anticiparse a las necesidades y mantener la relación hasta lograr la satisfacción.'),
  C('Cumplimiento de parámetros, nivel D.', 'Seguir normas y procedimientos en tareas operativas e indicaciones legítimas del superior.'),
  C('Gestión de recursos, nivel D.', 'Programar y racionalizar los recursos asignados.'),
  C('Escala de niveles del diccionario PGN.', 'De A (mayor) a D (menor).'),
  C('Elección forzada.', 'Escoger entre dos frases la que más (o menos) lo identifica; se mide la coherencia.'),
  C('¿Quién presenta la comportamental?', 'Todos; pero solo se califica a quien aprueba conocimientos (Res. 076, art. 20).'),
 ])

MODS = [M13, M14]
