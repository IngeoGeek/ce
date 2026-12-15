# -*- coding: utf-8 -*-
"""Banco v1.5 · M13 Control interno. Casos propios en estilo calibrado (q51-q54).
Ley 87 de 1993, arts. 9 y 12, verificados en el normograma de la Procuraduría (apps.procuraduria.gov.co)."""
from _h import MQ

QS = [
MQ('M13q51', 'La Oficina de Control Interno de una gobernación incluye en su plan anual de auditoría la revisión de la audiencia pública de rendición de cuentas y de los canales que la entidad diseñó para que los ciudadanos propongan y vigilen proyectos. Un profesional de planeación protesta: «Eso es participación ciudadana; a control interno solo le tocan las cuentas».',
   'De acuerdo con las funciones que la Ley 87 de 1993 asigna a quienes ejercen la auditoría interna, la revisión planeada',
  ('procede, porque entre sus funciones está evaluar y verificar la aplicación de los mecanismos de participación ciudadana que diseñe la entidad', 'Ley 87 de 1993, art. 12, lit. i.'),
  [('no procede, porque la participación ciudadana la vigilan solo las veedurías y la oficina de control interno no puede intervenir en ella', 'Las veedurías no excluyen la evaluación interna.'),
   ('procede solo si el gobernador la ordena por escrito, porque el plan de auditoría no puede incluir temas distintos de los financieros y contables', 'El control interno no se limita a lo financiero.'),
   ('no procede, porque evaluar la rendición de cuentas le corresponde de forma exclusiva a la Contraloría, como parte del control fiscal', 'La ley también se lo asigna al auditor interno.')],
  'Ley 87 de 1993, art. 12, lit. i', lib='L87', d=2, b=3, f='mejor',
  r='Control interno también evalúa los mecanismos de participación ciudadana.'),

MQ('M13q52', 'En marzo, la Oficina de Control Interno de un hospital departamental detecta que el almacén no concilia sus inventarios con contabilidad desde hace seis meses. Un auxiliar de la oficina propone guardar el hallazgo para el informe de fin de año, «para no alarmar a la gerencia antes de tiempo». La jefe de la oficina debe decidir qué hacer con el hallazgo.',
   'De acuerdo con las funciones que la Ley 87 de 1993 asigna a quienes ejercen la auditoría interna, la decisión adecuada es',
  ('informar a los directivos, porque la oficina debe mantenerlos informados de forma permanente sobre las debilidades del control interno', 'Ley 87 de 1993, art. 12, lit. j.'),
  [('esperar al informe de fin de año, porque los hallazgos solo se comunican cuando concluye la vigencia y se consolidan todos los resultados', 'La ley pide informar de forma permanente, no solo al cierre.'),
   ('ordenar al almacenista que concilie los inventarios esa misma semana, porque la oficina de control interno es la que dirige los procesos', 'La oficina evalúa y recomienda; no dirige los procesos.'),
   ('trasladar el hallazgo a la Contraloría antes de informar a la gerencia, porque la oficina de control interno responde ante los órganos externos', 'Primero se informa a la dirección de la entidad.')],
  'Ley 87 de 1993, art. 12, lit. j', lib='L87', d=2, b=3, f='mejor',
  r='Debilidades del control interno: se informan a los directivos de forma permanente.'),

MQ('M13q53', 'Durante una auditoría en una entidad territorial, la Oficina de Control Interno revisa una muestra de quejas recibidas por la oficina de control disciplinario interno y verifica si se tramitaron a tiempo. La jefe de esa oficina disciplinaria se molesta y afirma: «Control interno no puede revisar nada de lo disciplinario, porque eso es reservado e independiente».',
   'De acuerdo con las funciones que la Ley 87 de 1993 asigna a quienes ejercen la auditoría interna, usted le responde que la jefe',
  ('no tiene razón, porque el auditor interno verifica que quienes aplican el régimen disciplinario ejerzan bien esa función, sin decidir los casos', 'Ley 87 de 1993, art. 12, lit. c.'),
  [('tiene razón, porque todo lo relacionado con procesos disciplinarios está excluido por completo de la evaluación de control interno', 'La ley lo incluye expresamente.'),
   ('no tiene razón, porque la Oficina de Control Interno puede revisar las quejas y además decidir los procesos que estén atrasados', 'Verificar no es decidir: los casos siguen en manos de su titular.'),
   ('tiene razón, porque solo la Procuraduría puede revisar si una oficina de control disciplinario interno tramita a tiempo y en debida forma las quejas que recibe', 'La Procuraduría tiene poder preferente, pero eso no excluye la verificación interna.')],
  'Ley 87 de 1993, art. 12, lit. c', lib='L87', d=3, b=3, f='contrastado',
  r='Control interno verifica que lo disciplinario funcione bien; no decide los casos.'),

MQ('M13q54', 'La nueva jefe de la Oficina de Control Interno de una alcaldía prepara la metodología del año. Un contratista le propone limitarse a «revisar papeles al azar cuando haya tiempo», porque «la ley no dice cómo se evalúa». Ella quiere apoyarse en lo que la Ley 87 de 1993 señala sobre los mecanismos de verificación y evaluación.',
   'De acuerdo con lo que dispone la Ley 87 de 1993 sobre la oficina de control interno, la jefe debe tener presente que',
  ('se usan las normas de auditoría generalmente aceptadas, los indicadores de desempeño, los informes de gestión y otros mecanismos modernos de control', 'Ley 87 de 1993, art. 9, par.'),
  [('la ley deja la metodología a criterio de cada jefe, de modo que revisar papeles al azar es una forma válida y suficiente de evaluar', 'La ley sí señala mecanismos de verificación.'),
   ('la oficina solo puede evaluar mediante encuestas de satisfacción a los ciudadanos, porque la ley prohíbe las auditorías internas en las alcaldías', 'La ley no prohíbe auditorías; las incluye.'),
   ('la evaluación se limita a revisar los estados financieros al cierre de la vigencia, porque el control interno es en esencia un control contable y presupuestal', 'La oficina evalúa la eficiencia, eficacia y economía de todos los controles.')],
  'Ley 87 de 1993, art. 9', lib='L87', d=2, b=3, f='mejor',
  r='Se evalúa con normas de auditoría, indicadores, informes de gestión y mecanismos modernos.'),
]

EX = {
'M13q51': "**La regla.** La Ley 87 de 1993, art. 12, enumera las funciones de los auditores internos. Su lit. i les asigna evaluar y verificar la aplicación de los mecanismos de participación ciudadana que, en desarrollo del mandato constitucional y legal, diseñe la entidad correspondiente. **Interpretación.** El control interno no se limita a lo contable: cubre todos los procesos, y la ley menciona en forma expresa la participación ciudadana. Las veedurías y la Contraloría ejercen controles externos que no reemplazan al interno. **En este caso.** La revisión de la rendición de cuentas y de los canales de participación cabe en el plan de auditoría. **Las trampas.** Reducir el control interno a las cuentas; atribuir la tarea solo a las veedurías o a la Contraloría; exigir una orden especial del gobernador.",
'M13q52': "**La regla.** La Ley 87 de 1993, art. 12, lit. j, asigna a los auditores internos mantener permanentemente informados a los directivos acerca del estado del control interno dentro de la entidad, dando cuenta de las debilidades detectadas y de las fallas en su cumplimiento. El art. 9 define la oficina como el componente que asesora a la dirección en la introducción de los correctivos necesarios. **Interpretación.** Informar a tiempo permite corregir antes de que el daño crezca; la oficina recomienda, pero no dirige los procesos. **En este caso.** La jefe debe comunicar el hallazgo a la gerencia de inmediato, con su recomendación. **Las trampas.** Guardarlo para el cierre; asumir la dirección del almacén; saltarse a la dirección de la entidad para ir a un órgano externo.",
'M13q53': "**La regla.** La Ley 87 de 1993, art. 12, lit. c, asigna a los auditores internos verificar que los controles definidos para los procesos y actividades de la organización se cumplan por los responsables de su ejecución y, en especial, que las áreas o empleados encargados de la aplicación del régimen disciplinario ejerzan adecuadamente esta función. **Interpretación.** La oficina de control interno revisa si el trámite disciplinario funciona (por ejemplo, si las quejas se atienden a tiempo), pero no decide los procesos ni sustituye al operador disciplinario. La reserva de las actuaciones se respeta en la revisión. **En este caso.** La jefe no tiene razón: la verificación está prevista en la ley. **Las trampas.** Excluir todo lo disciplinario; permitir que control interno decida los casos; creer que solo la Procuraduría puede revisar.",
'M13q54': "**La regla.** La Ley 87 de 1993, art. 9, define la oficina de control interno como el componente de nivel gerencial o directivo encargado de medir y evaluar la eficiencia, eficacia y economía de los demás controles. Su parágrafo dispone que, como mecanismos de verificación y evaluación, se utilizarán las normas de auditoría generalmente aceptadas, la selección de indicadores de desempeño, los informes de gestión y cualquier otro mecanismo moderno de control que implique el uso de la mayor tecnología, eficiencia y seguridad. **Interpretación.** La evaluación es técnica y planeada, no una revisión al azar. **En este caso.** La jefe debe construir la metodología con esos mecanismos. **Las trampas.** Dejarlo a criterio libre; reducirlo a encuestas; limitarlo a los estados financieros.",
}
