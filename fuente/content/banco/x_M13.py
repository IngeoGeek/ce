# -*- coding: utf-8 -*-
"""Banco ampliado v1.3 · M13 Sistemas de gestión: MIPG, calidad y control interno (q13-q34)."""
from _h import MQ

QS = [
MQ('M13q13', 'En enero, el jefe de planeación de una entidad pregunta hasta cuándo debe publicar en la página web el plan de acción anual, que integra el plan anticorrupción, el plan anual de adquisiciones y el plan institucional de archivos.', 'Según la dimensión de direccionamiento estratégico y planeación, el plan debe publicarse',
  ('a más tardar el 31 de enero de cada año', 'Correcto. Decreto 612 de 2018.'),
  [('a más tardar el 31 de marzo, después de que el FURAG mida los resultados del año anterior', 'La fecha es el 31 de enero.'),
   ('cuando el comité de gestión y desempeño lo apruebe, sin fecha límite', 'Hay fecha límite.'),
   ('al final del año, cuando se conozcan los resultados de la gestión', 'Se publica al inicio.')],
  'Decreto 612 de 2018; Decreto 1499 de 2017 (MIPG, 2.ª dimensión)', lib='D1499', d=2, b=1, f='cuando', r='Plan de acción integrado: publicar a más tardar el 31 de enero.'),
MQ('M13q14', 'Cada trimestre, la Procuraduría Provincial de Cali compara el porcentaje de peticiones respondidas a tiempo con la meta del plan de acción y analiza por qué hubo desviaciones.', 'Esta actividad se ubica en la dimensión de',
  ('evaluación de resultados', 'Correcto. 4.ª dimensión.'),
  [('direccionamiento estratégico y planeación, porque la meta se fijó en el plan de acción de la dependencia', 'Fijar la meta es planear; medirla es evaluar.'),
   ('control interno, porque cualquier medición la debe hacer la Oficina de Control Interno', 'La medición del desempeño es de la 4.ª dimensión.'),
   ('talento humano, porque mide el trabajo de los servidores', 'No es gestión del talento.')],
  'Decreto 1499 de 2017 (MIPG, 4.ª dimensión)', lib='D1499', d=1, b=3, f='comprension', r='Medir metas e indicadores: evaluación de resultados.'),
MQ('M13q15', 'El auxiliar de la Procuraduría Regional de Boyacá escribió una guía corta, con pantallazos, para que los nuevos compañeros aprendan a radicar en el sistema, y la compartió en la carpeta institucional.', 'Esta iniciativa contribuye principalmente a la dimensión de',
  ('gestión del conocimiento y la innovación', 'Correcto. 6.ª dimensión.'),
  [('información y comunicación, porque la guía se publicó en una carpeta compartida de la entidad', 'El aporte es conservar y compartir el conocimiento.'),
   ('talento humano, porque se dirige a los servidores nuevos', 'El centro es el conocimiento documentado.'),
   ('evaluación de resultados, porque mejora los indicadores de radicación', 'No es medición.')],
  'Decreto 1499 de 2017 (MIPG, 6.ª dimensión)', lib='D1499', d=1, b=3, f='comprension', r='Documentar y compartir lo aprendido: gestión del conocimiento.'),
MQ('M13q16', 'Una compañera pregunta cómo sabe el Gobierno qué tan avanzada está la PGN en la implementación del modelo de gestión.', 'La herramienta con la que se mide es',
  ('el FURAG, que da el índice de desempeño institucional', 'Correcto.'),
  [('el plan anual de adquisiciones, que muestra cuánto invierte la entidad en la implementación del modelo', 'No mide desempeño.'),
   ('la tabla de retención documental de cada dependencia', 'Es un instrumento archivístico.'),
   ('el informe anual del Procurador al Congreso', 'No es la medición de MIPG.')],
  'Decreto 1499 de 2017', lib='D1499', d=1, b=1, f='comprension', r='FURAG: mide el avance de MIPG.'),
MQ('M13q17', 'En la PGN se debe decidir quién orienta la implementación del modelo de gestión en la entidad y aprueba sus planes de mejora.', 'Esa instancia es',
  ('el Comité Institucional de Gestión y Desempeño', 'Correcto.'),
  [('la Oficina de Control Interno, porque es la que evalúa todo el sistema de la entidad', 'La OCI evalúa; no orienta la implementación.'),
   ('el Archivo General de la Nación, porque fija los lineamientos de la gestión documental', 'Es externo y solo para archivos.'),
   ('cada auxiliar en su dependencia, porque todos aplican el modelo', 'Todos aplican; el comité orienta.')],
  'Decreto 1499 de 2017', lib='D1499', d=1, b=2, f='quien', r='Orienta MIPG: Comité Institucional de Gestión y Desempeño.'),
MQ('M13q18', 'En un taller, preguntan cuántas políticas de gestión y desempeño tiene hoy el modelo y cuál fue la última que se agregó.', 'La respuesta correcta es',
  ('19 políticas; la última, compras y contratación pública', 'Correcto. Decreto 742 de 2021.'),
  [('7 políticas, una por cada dimensión del modelo, sin cambios desde su creación', 'Las dimensiones son 7; las políticas, 19.'),
   ('17 políticas; la última fue la de gestión documental', 'No coincide.'),
   ('19 políticas; la última fue la de integridad', 'La última fue compras y contratación.')],
  'Decreto 1499 de 2017; Decreto 742 de 2021', lib='D1499', d=2, b=1, f='comprension', r='19 políticas; la 19: compras y contratación pública.'),
MQ('M13q19', 'En el mapa de procesos de la PGN, el auxiliar debe ubicar el proceso de gestión financiera, que maneja el presupuesto y los pagos.', 'Este proceso es de tipo',
  ('apoyo', 'Correcto. Gestiona recursos para los demás procesos.'),
  [('misional, porque sin presupuesto la Procuraduría no podría cumplir ninguna de sus funciones', 'Es necesario, pero no es la misión.'),
   ('estratégico, porque el presupuesto define las prioridades de la entidad', 'El direccionamiento es estratégico; la gestión de pagos es apoyo.'),
   ('de evaluación, porque controla el uso de los recursos', 'La evaluación es otra.')],
  'Resolución PGN 329 de 2021 (operación por procesos)', lib='R329', d=1, b=2, f='comprension', r='Apoyo: gestiona recursos para los demás.'),
MQ('M13q20', 'La Oficina de Control Interno de la PGN planea su programa anual de auditorías internas a los procesos de la entidad.', 'En el mapa de procesos, la auditoría interna corresponde a un proceso de',
  ('evaluación', 'Correcto.'),
  [('apoyo, porque ayuda a los demás procesos a mejorar con sus recomendaciones', 'Se clasifica como evaluación.'),
   ('misional, porque la PGN es un órgano de control', 'La misión es preventiva, intervención y disciplinaria.'),
   ('estratégico, porque sus resultados los usa la alta dirección', 'Es evaluación.')],
  'Resolución PGN 329 de 2021', lib='R329', d=1, b=2, f='comprension', r='Auditoría interna: proceso de evaluación.'),
MQ('M13q21', 'Después de una auditoría, la División Administrativa ajustó el procedimiento de préstamo de expedientes y ahora verifica si el cambio realmente redujo las pérdidas; si funciona, lo estandariza.', 'Estandarizar el cambio que funcionó corresponde a la fase del PHVA de',
  ('actuar', 'Correcto. Mejorar y estandarizar.'),
  [('planear, porque el cambio se incorpora al procedimiento escrito para el próximo año', 'Actuar estandariza lo que funcionó.'),
   ('hacer, porque los servidores aplican el nuevo procedimiento', 'Hacer es ejecutar.'),
   ('verificar, porque se comprobó que el cambio funcionó', 'Verificar es comprobar; estandarizar es actuar.')],
  'Decreto 1499 de 2017; ciclo PHVA', lib='D1499', d=2, b=3, f='comprension', r='Actuar: corregir, mejorar, estandarizar.'),
MQ('M13q22', 'La jefe de la Procuraduría Regional de Córdoba reúne a su equipo en enero para definir las metas del año, las actividades, los responsables y los recursos de la dependencia.', 'Esta reunión corresponde a la fase del PHVA de',
  ('planear', 'Correcto.'),
  [('actuar, porque se toman decisiones sobre cómo va a funcionar la dependencia durante el año', 'Es planear.'),
   ('verificar, porque se revisa lo que pasó el año anterior', 'El foco es definir metas.'),
   ('hacer, porque la reunión ya es una actividad del año', 'No es ejecución de lo planeado.')],
  'Ciclo PHVA', lib='D1499', d=1, b=2, f='comprension', r='Planear: qué, cómo, quién, con qué.'),
MQ('M13q23', 'En la auditoría de la Procuraduría Provincial de Armenia se encontró que 15 expedientes no tenían hoja de control. El equipo diligenció las 15 hojas de control que faltaban.', 'Lo que hizo el equipo es',
  ('una corrección; falta la acción correctiva sobre la causa', 'Correcto. Contraste con M13q03.'),
  [('una acción correctiva completa, porque se eliminó el problema encontrado en la auditoría de la provincial', 'Arreglar lo puntual es corrección.'),
   ('una acción preventiva, porque evita que la auditoría se repita', 'No ataca causas.'),
   ('un indicador de gestión, porque mide cuántas hojas faltaban', 'No es medición.')],
  'Resolución PGN 329 de 2021 (no conformidades)', lib='R329', d=2, b=4, f='contrastado', r='Corrección: arregla lo puntual. Acción correctiva: elimina la causa.'),
MQ('M13q24', 'En el tablero de indicadores de la Secretaría General aparece uno llamado «IND-07: 0,91». Nadie sabe qué mide.', 'Para mejorar este indicador, lo primero es',
  ('darle un nombre que explique qué mide y su fórmula', 'Correcto. Buena práctica en la construcción de indicadores.'),
  [('cambiar la meta a un número más alto, para que el resultado de 0,91 se vea mejor ante la alta dirección', 'No resuelve la falta de claridad.'),
   ('eliminarlo, porque los indicadores sin nombre no sirven', 'Se puede corregir.'),
   ('convertirlo en porcentaje sin cambiar nada más', 'Sigue sin saberse qué mide.')],
  'Decreto 1499 de 2017 (4.ª dimensión); guía de indicadores de Función Pública', lib='D1499', d=2, b=3, f='mejor', r='Indicador: nombre que explique qué mide, fórmula y meta.'),
MQ('M13q25', 'En el trimestre, la Procuraduría Provincial de Tunja recibió 200 peticiones y respondió 180 dentro del término.', 'El indicador «porcentaje de peticiones respondidas a tiempo» es',
  ('90 %', 'Correcto. 180 / 200 × 100 = 90 %.'),
  [('111 %, porque se divide el total de peticiones entre las respondidas a tiempo y se multiplica por cien', 'Fórmula invertida.'),
   ('20 %, porque se miden las 20 que no se respondieron a tiempo', 'Ese sería otro indicador (10 %).'),
   ('180 %, porque se suman las respondidas', 'Cálculo errado.')],
  'Decreto 1499 de 2017 (4.ª dimensión)', lib='D1499', d=1, b=3, f='calculo', r='Porcentaje = logrado / total × 100.'),
MQ('M13q26', 'En el mapa de riesgos de la Delegada de Instrucción aparece: «posibilidad de que se pierdan expedientes por préstamos sin registro». Al lado dice: «planilla de préstamo con firma y revisión semanal».', 'En este mapa, la planilla con firma es',
  ('un control', 'Correcto. Medida que reduce el riesgo.'),
  [('un riesgo, porque si la planilla no se diligencia se pueden perder los expedientes', 'Es la medida, no el riesgo.'),
   ('un indicador, porque permite contar cuántos expedientes se prestan', 'Su función es controlar.'),
   ('una no conformidad, porque se detectó en una auditoría', 'No es un incumplimiento.')],
  'Resolución PGN 329 de 2021; Guía de riesgos de Función Pública', lib='GRIESGO', d=1, b=2, f='comprension', r='Riesgo: lo que puede pasar. Control: lo que lo reduce.'),
MQ('M13q27', 'En la Procuraduría Regional de Atlántico, el auxiliar revisa cada viernes la planilla de préstamos y reporta los expedientes que no se han devuelto en el plazo.', 'Esta revisión semanal es un control de tipo',
  ('detectivo', 'Correcto. Descubre el problema cuando ya está ocurriendo.'),
  [('preventivo, porque evita que los expedientes se pierdan antes de que alguien se los lleve sin registrar', 'Actúa después del préstamo.'),
   ('correctivo, porque recupera los expedientes perdidos', 'Detecta; no recupera.'),
   ('de evaluación independiente, porque lo hace un servidor distinto al que prestó el expediente', 'Es un control de la primera línea.')],
  'Guía para la administración del riesgo de Función Pública, v6', lib='GRIESGO', d=2, b=3, f='comprension', r='Detectivo: descubre mientras ocurre.'),
MQ('M13q28', 'La PGN actualizó su política de seguridad digital para proteger la información de los expedientes electrónicos frente a ataques informáticos.', 'Esta política se ubica en la dimensión de',
  ('gestión con valores para resultados', 'Correcto. 3.ª dimensión (seguridad digital).'),
  [('información y comunicación, porque protege la información que maneja la entidad en sus expedientes', 'La seguridad digital está en la 3.ª.'),
   ('control interno, porque reduce riesgos', 'Es una política de la 3.ª dimensión.'),
   ('talento humano, porque los servidores deben cumplirla', 'No es gestión del talento.')],
  'Decreto 1499 de 2017 (MIPG)', lib='D1499', d=2, b=3, f='comprension', r='Gobierno digital y seguridad digital: 3.ª dimensión.'),
MQ('M13q29', 'Al aplicar el procedimiento de radicación, el auxiliar de la Procuraduría Provincial de Ibagué identifica un paso que se repite y que podría eliminarse sin afectar el control.', 'Lo más adecuado es',
  ('proponer la mejora por el canal formal del Sistema de Gestión', 'Correcto. Mejora continua.'),
  [('dejar de aplicar ese paso desde hoy, porque considera que no aporta nada y así ahorra tiempo a los usuarios', 'No se cambia el procedimiento por cuenta propia.'),
   ('aplicarlo siempre sin comentar nada, porque el procedimiento no se discute', 'Se puede proponer la mejora.'),
   ('pedir a los usuarios que se quejen del paso para que lo eliminen', 'No es el canal.')],
  'Resolución PGN 329 de 2021 (mejora continua)', lib='R329', d=1, b=3, f='mejor', r='Mejoras: se proponen por el canal formal.'),
MQ('M13q30', 'Un compañero nuevo cree que la Procuraduría aplica exactamente el mismo MIPG que una alcaldía, sin ninguna adaptación.', 'Usted le explica que la PGN',
  ('adoptó su propio modelo, el MIPGN, por la Resolución 124 de 2020', 'Correcto.'),
  [('no aplica ningún modelo de gestión, porque es un órgano de control autónomo e independiente de las ramas', 'Sí aplica un modelo.'),
   ('aplica el MIPG solo en la División Administrativa', 'Aplica en toda la entidad.'),
   ('aplica la norma ISO 9001 en lugar del MIPG', 'Tiene el MIPGN y su SGC.')],
  'Resolución PGN 124 de 2020', lib='R124', d=2, b=2, f='comprension', r='PGN: MIPGN (Resolución 124 de 2020).'),
MQ('M13q31', 'El auxiliar de la Secretaría General quiere saber dónde se definen los procesos, procedimientos y formatos que debe seguir en su trabajo.', 'Esa información está en',
  ('el Sistema de Gestión de Calidad de la PGN', 'Correcto. Resolución PGN 329 de 2021.'),
  [('el Decreto Ley 262 de 2000, que fija paso a paso todos los procedimientos internos de la entidad', 'Fija estructura, no procedimientos detallados.'),
   ('el manual de funciones, que describe todos los formatos', 'Describe funciones, no formatos.'),
   ('el FURAG, que contiene los procedimientos de cada dependencia', 'El FURAG mide.')],
  'Resolución PGN 329 de 2021', lib='R329', d=1, b=2, f='quien', r='Procesos y formatos: Sistema de Gestión de Calidad.'),
MQ('M13q32', 'La Oficina de Planeación pide a la jefe de la Procuraduría Regional de Sucre el reporte de avance del plan de acción de la regional. La jefe sugiere que lo haga planeación, «que tiene toda la información».', 'Según las líneas de defensa, el reporte le corresponde a',
  ('la regional, como responsable del plan, mientras planeación lo monitorea', 'Correcto. Primera línea reporta; segunda monitorea.'),
  [('la Oficina de Planeación, porque es la que diseñó el formato del plan y consolida toda la información', 'Planeación monitorea; no reporta por otros.'),
   ('la Oficina de Control Interno, porque evalúa el cumplimiento de los planes', 'La OCI evalúa de forma independiente.'),
   ('el Comité de Gestión y Desempeño, porque aprueba los planes', 'El comité orienta.')],
  'Decreto 1499 de 2017 (MIPG, 7.ª dimensión)', lib='D1499', d=2, b=4, f='quien', r='Quien ejecuta el plan reporta su avance.'),
MQ('M13q33', 'Una compañera pregunta qué hace la Oficina de Planeación dentro del esquema de líneas de defensa del control interno.', 'Planeación hace parte de la',
  ('segunda línea: asesora y monitorea riesgos y controles', 'Correcto.'),
  [('primera línea, porque ejecuta directamente los controles de todos los procesos de la entidad', 'Eso es de los líderes de proceso.'),
   ('tercera línea, porque evalúa de forma independiente', 'Esa es la OCI.'),
   ('línea estratégica, porque aprueba la política de riesgos', 'Esa es la alta dirección.')],
  'Decreto 1499 de 2017 (MIPG, 7.ª dimensión)', lib='D1499', d=1, b=2, f='quien', r='Segunda línea: asesora y monitorea.'),
MQ('M13q34', 'La Procuraduría Regional de Santander organiza un encuentro con veedores y ciudadanos para presentar los resultados de su gestión y escuchar sus preguntas y propuestas.', 'Esta actividad se ubica en la dimensión de',
  ('gestión con valores para resultados, en la relación Estado-ciudadano', 'Correcto. Participación y rendición de cuentas.'),
  [('evaluación de resultados, porque se presentan los resultados alcanzados durante el año por la regional', 'El centro es el diálogo con la ciudadanía.'),
   ('talento humano, porque participan los servidores', 'No es gestión del talento.'),
   ('control interno, porque los veedores ejercen control', 'Es control social, en la 3.ª dimensión.')],
  'Decreto 1499 de 2017 (MIPG); Ley 1757 de 2015', lib='D1499', d=2, b=3, f='comprension', r='Participación y rendición de cuentas: 3.ª dimensión.'),
]

EX = {
'M13q13': '''**La regla.** El Decreto 612 de 2018 ordenó integrar los planes institucionales y estratégicos (entre ellos el plan anticorrupción, el plan anual de adquisiciones y el plan institucional de archivos) al **plan de acción**, y publicarlo en la página web **a más tardar el 31 de enero** de cada año. Es parte de la 2.ª dimensión de MIPG (direccionamiento estratégico y planeación).

**Interpretación.** La ciudadanía debe conocer desde el inicio del año qué hará la entidad y con qué recursos.

**En este caso.** La fecha límite es el 31 de enero.

**Las trampas.** El FURAG no fija la fecha de publicación. El comité aprueba, pero hay plazo. El plan se publica al comienzo, no al final.''',
'M13q14': '''**La regla.** La **4.ª dimensión, evaluación de resultados**, busca que la entidad conozca de forma permanente sus avances: hace seguimiento a los indicadores y metas, detecta desviaciones y toma correctivos (Decreto 1499 de 2017).

**Interpretación.** Fijar la meta es planear (2.ª dimensión); medirla y analizar las desviaciones es evaluar (4.ª). La OCI hace una evaluación independiente, pero la medición del desempeño la hace cada dependencia.

**En este caso.** El seguimiento trimestral es evaluación de resultados.

**Las trampas.** Confundir planeación con evaluación, o la evaluación de resultados con la auditoría de control interno.''',
'M13q15': '''**La regla.** La **6.ª dimensión, gestión del conocimiento y la innovación**, busca que el conocimiento de los servidores se documente, se comparta y se convierta en memoria institucional (Decreto 1499 de 2017).

**Interpretación.** Una guía con pantallazos convierte lo que sabe un servidor en algo que otros pueden aprender, aunque él se vaya.

**En este caso.** El aporte principal es a la gestión del conocimiento.

**Las trampas.** Usar la carpeta compartida no la vuelve información y comunicación. Que la usen los nuevos no la vuelve talento humano. No es medición.''',
'M13q16': '''**La regla.** El avance en la implementación de MIPG se mide con el **FURAG** (Formulario Único de Reporte y Avance de Gestión), que produce el **Índice de Desempeño Institucional** (Decreto 1499 de 2017).

**Interpretación.** MIPG no se certifica: se mide. El FURAG es el «examen» anual que diligencian las entidades.

**En este caso.** La respuesta es el FURAG.

**Las trampas.** El plan de adquisiciones planea compras. La TRD es archivística. El informe al Congreso es una función constitucional del Procurador, distinta de la medición de MIPG.''',
'M13q17': '''**La regla.** El **Comité Institucional de Gestión y Desempeño** orienta la implementación y operación de MIPG en cada entidad (Decreto 1499 de 2017). El comité de coordinación de control interno es otra instancia.

**Interpretación.** El comité reúne a los directivos para tomar decisiones sobre el modelo: priorizar políticas, aprobar planes de mejora y revisar el FURAG.

**En este caso.** La instancia es el Comité Institucional de Gestión y Desempeño.

**Las trampas.** La OCI evalúa, no orienta. El AGN rige la política archivística. Todos aplican MIPG, pero alguien debe orientarlo.''',
'M13q18': '''**La regla.** MIPG tiene **7 dimensiones** y **19 políticas** de gestión y desempeño. La política 19, **compras y contratación pública**, la agregó el **Decreto 742 de 2021**.

**Interpretación.** Las dimensiones agrupan las políticas; no son lo mismo. Saber el número y la última política es una pregunta de memoria que suele aparecer como distractor.

**En este caso.** 19 políticas; la última, compras y contratación pública.

**Las trampas.** Confundir dimensiones (7) con políticas (19). La integridad y la gestión documental son políticas anteriores.''',
'M13q19': '''**La regla.** En la **operación por procesos**, los procesos son: **estratégicos** (direccionan), **misionales** (cumplen la misión: preventivo, intervención y disciplinario), **de apoyo** (gestionan recursos: financiera, talento humano, documental, administrativa) y **de evaluación** (miden y auditan) (Resolución PGN 329 de 2021).

**Interpretación.** El proceso financiero es indispensable, pero existe para que los misionales funcionen: es de apoyo.

**En este caso.** Gestión financiera es apoyo.

**Las trampas.** «Sin presupuesto no hay misión» no lo vuelve misional. El direccionamiento presupuestal de alto nivel es estratégico; los pagos, apoyo.''',
'M13q20': '''**La regla.** Los procesos de **evaluación** miden, auditan y verifican el funcionamiento de los demás procesos. La **auditoría interna** que hace la Oficina de Control Interno es el ejemplo típico.

**Interpretación.** La OCI es la tercera línea de defensa: su trabajo es independiente de la ejecución de los procesos que evalúa.

**En este caso.** La auditoría interna es un proceso de evaluación.

**Las trampas.** Que sus recomendaciones ayuden no la vuelve apoyo. La PGN es órgano de control, pero su misión es preventiva, de intervención y disciplinaria sobre otros, no la auditoría interna. Que la usen los directivos no la vuelve estratégica.''',
'M13q21': '''**La regla.** El ciclo **PHVA**: **Planear** (qué y cómo), **Hacer** (ejecutar), **Verificar** (medir y revisar) y **Actuar** (corregir, mejorar y **estandarizar** lo que funcionó).

**Interpretación.** Verificar responde «¿funcionó?»; actuar responde «¿qué hacemos con eso?». Si funcionó, se estandariza; si no, se ajusta.

**En este caso.** Estandarizar el cambio es actuar.

**Las trampas.** Incorporar al procedimiento no es planear el año siguiente: es actuar sobre lo verificado. Hacer es aplicar; verificar es comprobar.''',
'M13q22': '''**La regla.** **Planear** es definir objetivos, metas, actividades, responsables y recursos antes de ejecutar (ciclo PHVA).

**Interpretación.** La reunión de enero fija el rumbo del año: eso es planear. Las demás fases vendrán después: hacer las actividades, verificar los resultados y actuar.

**En este caso.** La reunión es la fase de planear.

**Las trampas.** Decidir cómo funcionará la dependencia es planear, no actuar. Revisar el año anterior puede ser insumo, pero el foco es definir metas. La reunión no es la ejecución de lo planeado.''',
'M13q23': '''**La regla.** La **corrección** arregla el problema puntual; la **acción correctiva** elimina la **causa** para que no se repita (Sistema de Gestión de Calidad, Resolución PGN 329 de 2021).

**Interpretación.** Es el caso contrastado de M13q03. Diligenciar las 15 hojas faltantes es necesario, pero si no se averigua por qué faltaban (¿falta de formato?, ¿desconocimiento?, ¿carga de trabajo?), el problema volverá.

**En este caso.** Se hizo la corrección; falta la acción correctiva.

**Las trampas.** Llamar acción correctiva a la corrección. La preventiva ataca causas potenciales. Contar hojas no es un indicador de gestión.''',
'M13q24': '''**La regla.** Un buen indicador tiene un **nombre que dice qué mide**, una **fórmula**, una **meta**, una **frecuencia** y un **responsable** (orientaciones de Función Pública sobre indicadores, 4.ª dimensión de MIPG).

**Interpretación.** «IND-07: 0,91» no permite saber si el resultado es bueno o malo. Algo como «Porcentaje de peticiones respondidas a tiempo = respondidas a tiempo / recibidas × 100» sí lo permite.

**En este caso.** Primero se le da nombre y fórmula.

**Las trampas.** Cambiar la meta maquilla el resultado. Eliminarlo pierde la medición. Pasarlo a porcentaje no explica qué mide.''',
'M13q25': '''**La regla.** Porcentaje = (valor logrado / total) × 100.

**Paso a paso.**
1. Respondidas a tiempo: 180.
2. Total recibidas: 200.
3. 180 / 200 = 0,9.
4. 0,9 × 100 = **90 %**.

**En Excel:** `=180/200` y aplicar formato de porcentaje, o con celdas: `=B2/C2` con formato %. Si se quiere el porcentaje no cumplido: `=1-B2/C2` (10 %).

**Interpretación.** Si la meta era 95 %, la provincial está 5 puntos por debajo y debe analizar por qué.

**Las trampas.** Invertir la división (111 %), confundir el indicador con lo no cumplido o sumar en lugar de dividir.''',
'M13q26': '''**La regla.** El **riesgo** es la posibilidad de que algo afecte los objetivos; el **control** es la medida que lo reduce (Guía de riesgos de Función Pública; Sistema de Gestión de la PGN).

**Interpretación.** En el mapa de riesgos, cada riesgo va con sus controles. La planilla con firma es lo que se hace para que el riesgo no ocurra.

**En este caso.** La planilla es un control.

**Las trampas.** Que la planilla pueda fallar no la convierte en riesgo. Puede alimentar un indicador, pero su función es controlar. No es una no conformidad.''',
'M13q27': '''**La regla.** Los controles se clasifican en **preventivos** (actúan antes, sobre la causa), **detectivos** (descubren el problema mientras ocurre) y **correctivos** (actúan después, sobre el impacto) (Guía de riesgos de Función Pública, v6).

**Interpretación.** La revisión semanal no impide que alguien se lleve un expediente sin registrar, pero permite descubrir a tiempo los que no se devolvieron.

**En este caso.** Es un control detectivo, ejecutado por la primera línea.

**Las trampas.** No previene (eso lo hace la planilla con firma). No recupera por sí mismo. No es evaluación independiente: la hace el mismo proceso.''',
'M13q28': '''**La regla.** En MIPG, las políticas de **gobierno digital** y **seguridad digital** se ubican en la **3.ª dimensión, gestión con valores para resultados**, junto con procesos, servicio al ciudadano, trámites y participación (Decreto 1499 de 2017).

**Interpretación.** Aunque la seguridad digital protege información, su ubicación en el modelo está en la dimensión que hace operar a la entidad.

**En este caso.** La política se ubica en la 3.ª dimensión.

**Las trampas.** La 5.ª dimensión contiene gestión documental, transparencia e información estadística, no seguridad digital. La 7.ª es control interno.''',
'M13q29': '''**La regla.** El Sistema de Gestión de Calidad promueve la **mejora continua**: cualquier servidor puede proponer mejoras a los procedimientos por el **canal formal** (acciones de mejora, solicitudes de cambio documental). Mientras el cambio se aprueba, se aplica el procedimiento vigente.

**Interpretación.** Saltarse un paso por cuenta propia rompe el control y deja al auxiliar expuesto si ese paso tenía una razón que él no conocía.

**En este caso.** Propone la mejora y sigue aplicando el procedimiento hasta que se cambie.

**Las trampas.** Dejar de aplicarlo. Aplicarlo en silencio sin aportar. Usar a los usuarios como canal de cambio.''',
'M13q30': '''**La regla.** La PGN adoptó su propio modelo, el **MIPGN**, mediante la **Resolución 124 de 2020**, y mantiene un **Sistema de Gestión de Calidad** con operación por procesos (Resolución 329 de 2021).

**Interpretación.** Por su autonomía, la PGN adapta el modelo a su naturaleza de órgano de control, sin dejar de aplicar sus principios.

**En este caso.** El compañero se equivoca: la PGN tiene el MIPGN.

**Las trampas.** Decir que no aplica ningún modelo; limitarlo a una división; confundirlo con una certificación ISO.''',
'M13q31': '''**La regla.** El **Sistema de Gestión de Calidad** de la PGN (Resolución 329 de 2021) define los **procesos, procedimientos, instructivos y formatos** vigentes de la entidad.

**Interpretación.** El Decreto Ley 262 fija la estructura y funciones de las dependencias; el manual de funciones describe qué hace cada empleo; el SGC dice **cómo** se hace.

**En este caso.** El auxiliar consulta el SGC.

**Las trampas.** Confundir estructura (Decreto 262) o funciones (manual) con procedimientos. El FURAG mide; no contiene procedimientos.''',
'M13q32': '''**La regla.** En el esquema de líneas de defensa (MIPG, 7.ª dimensión), la **primera línea** (los líderes de proceso y sus equipos) ejecuta los planes y controles y **reporta sus avances**; la **segunda línea** (planeación y riesgos) **asesora y monitorea**; la **tercera** (OCI) evalúa de forma independiente.

**Interpretación.** Si planeación reporta por la regional, nadie en la regional asume la responsabilidad del plan y planeación pierde su papel de monitor.

**En este caso.** La regional reporta; planeación revisa.

**Las trampas.** Trasladar el reporte a planeación, a la OCI o al comité.''',
'M13q33': '''**La regla.** La **segunda línea de defensa** la integran las áreas que **asesoran y monitorean** la gestión de riesgos y controles: planeación, coordinadores del sistema de gestión, gestión del riesgo (MIPG, 7.ª dimensión).

**Interpretación.** Planeación no ejecuta los controles de los procesos (primera línea) ni hace auditoría independiente (tercera línea, OCI).

**En este caso.** Planeación es segunda línea.

**Las trampas.** Confundir las cuatro líneas: estratégica (alta dirección y comité), primera (líderes de proceso), segunda (asesoría y monitoreo) y tercera (OCI).''',
'M13q34': '''**La regla.** La **participación ciudadana** y la **rendición de cuentas** forman parte de la relación **Estado-ciudadano** en la **3.ª dimensión** de MIPG, gestión con valores para resultados. La rendición de cuentas incluye **información, diálogo y responsabilidad** (Ley 1757 de 2015, art. 48).

**Interpretación.** El encuentro no solo presenta resultados (lo que sería información): abre el diálogo con veedores y ciudadanos.

**En este caso.** Se ubica en la 3.ª dimensión.

**Las trampas.** Presentar resultados no la vuelve 4.ª dimensión. Los veedores ejercen control social, no control interno.''',
}
