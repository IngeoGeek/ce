# -*- coding: utf-8 -*-
"""Banco v1.5 · M13 MIPG, calidad y control interno. Casos propios en estilo calibrado (q44-q50).
Ley 87 de 1993, arts. 2, 3, 6 y 12, verificados en el normograma de la Procuraduría (apps.procuraduria.gov.co).
Los cálculos de indicadores siguen la fórmula que fija cada caso y se comprobaron con Python."""
from _h import MQ

QS = [
MQ('M13q44', 'En la reunión de seguimiento de la Procuraduría Provincial de Barrancabermeja, la Oficina de Control Interno advierte que el área de correspondencia no aplica el control de verificación de radicados que tiene documentado. El coordinador del área responde: «El control interno es tarea de la Oficina de Control Interno; nosotros solo radicamos».',
   'De acuerdo con lo que dispone la Ley 87 de 1993 sobre la responsabilidad del control interno, usted le responde que el coordinador',
  ('no tiene razón, porque los jefes de cada dependencia también responden por aplicar los métodos y por la calidad del control interno', 'Ley 87 de 1993, art. 6, y art. 3, lit. c.'),
  [('tiene razón, porque la Oficina de Control Interno es la única responsable de aplicar los controles en todas las dependencias', 'La oficina evalúa; las dependencias aplican.'),
   ('tiene razón, porque la responsabilidad por el control interno corresponde únicamente al representante legal de la entidad', 'El representante legal lo establece; los jefes también responden.'),
   ('no tiene razón, porque el control interno es responsabilidad exclusiva de cada servidor y no de los jefes de las dependencias', 'La ley asigna responsabilidad expresa a los jefes de dependencia.')],
  'Ley 87 de 1993, arts. 3 y 6', lib='L87', d=2, b=3, f='comprension',
  r='Establecer el control: la máxima autoridad. Aplicarlo en su área: cada jefe.'),

MQ('M13q45', 'En una capacitación para servidores nuevos de la Procuraduría, un participante afirma que «establecer, mantener y perfeccionar el sistema de control interno le corresponde a la Oficina de Control Interno, porque es la que sabe del tema». La facilitadora pide al grupo que identifique a quién le asigna la Ley 87 de 1993 esa responsabilidad.',
   'De acuerdo con las características del control interno que define la Ley 87 de 1993, la respuesta correcta es que esa responsabilidad corresponde',
  ('a la máxima autoridad de la entidad, mientras que la unidad de control interno lo evalúa de manera independiente', 'Ley 87 de 1993, art. 3, lits. b y d.'),
  [('a la Oficina de Control Interno, porque es la dependencia que diseña los controles y los aplica en cada uno de los procesos', 'La oficina evalúa en forma independiente; no establece el sistema.'),
   ('a cada servidor por separado, porque la ley no asigna a ninguna autoridad la tarea de establecer el sistema de control interno', 'La ley se la asigna a la máxima autoridad.'),
   ('al comité de coordinación de control interno, porque es la única instancia que puede establecer y perfeccionar el sistema', 'La ley asigna esa responsabilidad a la máxima autoridad.')],
  'Ley 87 de 1993, art. 3, lits. b y d', lib='L87', d=2, b=3, f='quien',
  r='La máxima autoridad establece el sistema; control interno lo evalúa con independencia.'),

MQ('M13q46', 'Para ahorrar tiempo, el auxiliar de almacén de la Procuraduría Regional de Caldas propone dejar de registrar cada salida de elementos el día que ocurre y, en su lugar, anotar todas las salidas del trimestre en una sola fecha, el último día, con un total aproximado por dependencia calculado al final.',
   'De acuerdo con las características del control interno que establece la Ley 87 de 1993, esta propuesta',
  ('no es adecuada, porque todas las transacciones de la entidad deben registrarse en forma exacta, veraz y oportuna', 'Ley 87 de 1993, art. 3, lit. e.'),
  [('es adecuada, porque lo importante para el control interno es que el saldo final del trimestre coincida con la toma física', 'El registro debe ser exacto y oportuno, no solo cuadrar al final.'),
   ('es adecuada, siempre que la Oficina de Control Interno apruebe el nuevo método de registro de las salidas del almacén', 'La oficina no puede autorizar registros inexactos o tardíos.'),
   ('no es adecuada, porque las salidas de almacén solo pueden registrarse una vez al mes y no una vez al trimestre como se propone', 'La ley no fija un registro mensual; exige oportunidad.')],
  'Ley 87 de 1993, art. 3, lit. e', lib='L87', d=2, b=3, f='mejor',
  r='Registros exactos, veraces y oportunos: el día en que ocurre el hecho.'),

MQ('M13q47', 'Hace cuatro meses la Oficina de Control Interno auditó el proceso de correspondencia de la Procuraduría Provincial de Cúcuta y recomendó varias medidas, que quedaron en un plan de mejoramiento. Ahora la oficina anuncia una visita para revisar su avance, y el coordinador comenta: «Ya nos auditaron; no tienen por qué volver».',
   'De acuerdo con las funciones que la Ley 87 de 1993 asigna a quienes ejercen la auditoría interna, la visita anunciada',
  ('es procedente, porque entre sus funciones está verificar que se implanten las medidas recomendadas en las evaluaciones', 'Ley 87 de 1993, art. 12, lit. k.'),
  [('no es procedente, porque la auditoría interna termina con el informe final y el seguimiento queda solo en cabeza del área', 'La ley incluye verificar que se implanten las medidas.'),
   ('no es procedente, porque un mismo proceso solo puede ser objeto de una evaluación de control interno en cada vigencia', 'La ley no fija ese límite al seguimiento.'),
   ('es procedente solo si el coordinador la autoriza, porque la oficina necesita su permiso para revisar el plan de mejoramiento', 'La verificación no depende del permiso del área.')],
  'Ley 87 de 1993, art. 12, lit. k', lib='L87', d=2, b=3, f='quepasa',
  r='Control interno también verifica que se cumpla lo que recomendó.'),

MQ('M13q48', 'El plan de acción de la Procuraduría Provincial de Neiva tiene para el trimestre el indicador «oportunidad de respuesta», que se calcula como peticiones respondidas a tiempo sobre peticiones recibidas, por cien, con una meta del 85 %. En el trimestre se recibieron 230 peticiones y 184 se respondieron a tiempo. El reporte pide el resultado y el cumplimiento frente a la meta.',
   'Aplicando la fórmula del indicador y la comparación con la meta que fija el plan, el reporte correcto es',
  ('un resultado del 80 %, que equivale a un cumplimiento de la meta cercano al 94 %, porque 80 dividido entre 85 da 0,94', '184 / 230 × 100 = 80 %; 80 / 85 × 100 ≈ 94,1 %.'),
  [('un resultado del 80 %, que equivale a un cumplimiento de la meta del 80 %, porque el cumplimiento y el resultado son lo mismo', 'El cumplimiento compara el resultado con la meta.'),
   ('un resultado del 125 %, porque se divide el número de peticiones recibidas entre el número de respondidas a tiempo', 'La fórmula del caso pone las respondidas en el numerador.'),
   ('un resultado del 85 %, porque cuando el resultado se acerca a la meta del plan se reporta la meta como resultado', 'Se reporta lo que se midió, no la meta.')],
  'Plan de acción: indicador de oportunidad y cumplimiento de meta', lib='', d=2, b=3, f='calculo',
  r='Resultado = logrado / total × 100. Cumplimiento = resultado / meta × 100.'),

MQ('M13q49', 'El área administrativa de la Procuraduría Regional de Antioquia hace cada mes un arqueo sorpresa de la caja menor: cuenta el efectivo, revisa los recibos y compara el total con el valor autorizado del fondo. En una inducción, el jefe pregunta a los auxiliares cuál de los objetivos del sistema de control interno de la Ley 87 de 1993 apoya directamente esta práctica.',
   'De acuerdo con los objetivos del sistema de control interno que enumera la Ley 87 de 1993, el arqueo de caja menor apoya directamente el de',
  ('proteger los recursos de la organización, buscando su adecuada administración ante los posibles riesgos que los afecten', 'Ley 87 de 1993, art. 2, lit. a.'),
  [('garantizar la correcta evaluación y seguimiento de la gestión, porque el arqueo mide el cumplimiento de las metas del plan', 'El arqueo protege el efectivo; no mide metas.'),
   ('velar porque la entidad disponga de procesos de planeación, porque el arqueo sirve para formular el presupuesto del año', 'El arqueo no es un instrumento de planeación.'),
   ('asegurar la oportunidad y confiabilidad de la información, porque el arqueo produce el informe de gestión para la ciudadanía', 'El arqueo es un control sobre recursos, no un informe de gestión.')],
  'Ley 87 de 1993, art. 2', lib='L87', d=2, b=3, f='comprension',
  r='Arqueo de caja: proteger los recursos de la organización.'),

MQ('M13q50', 'El plan de acción de una dependencia de la Procuraduría tiene tres actividades con pesos distintos: la actividad A pesa 40 %, la B 35 % y la C 25 %. Al corte, A está terminada, B lleva el 60 % y C no ha empezado. La regla del plan dice que el avance de la dependencia es la suma de cada avance multiplicado por el peso de su actividad.',
   'Aplicando la regla de avance ponderado del plan de acción, el avance de la dependencia al corte es de',
  ('61 %, porque se suman 40 puntos de la actividad A, 21 puntos de la B y ningún punto de la C, según el peso de cada una', '1 × 40 + 0,6 × 35 + 0 × 25 = 61.'),
  [('53 %, porque se promedian los tres avances (100, 60 y 0) sin tener en cuenta el peso que tiene cada actividad', 'El promedio simple ignora la regla de ponderación.'),
   ('75 %, porque se suman los pesos de las dos actividades que ya empezaron, aunque una de ellas no esté terminada', 'Se cuenta solo la parte ejecutada de B.'),
   ('40 %, porque en un plan ponderado solo se cuentan las actividades terminadas, y las que van en curso valen cero', 'La regla multiplica cada avance, incluso el parcial.')],
  'Plan de acción: avance ponderado', lib='', d=2, b=3, f='calculo',
  r='Avance ponderado = suma de (avance × peso) de cada actividad.'),
]

EX = {
'M13q44': "**La regla.** La Ley 87 de 1993, art. 6, dispone que el establecimiento y desarrollo del sistema de control interno es responsabilidad del representante legal o máximo directivo, y que la aplicación de los métodos y procedimientos, así como la calidad, eficiencia y eficacia del control interno, también es responsabilidad de los jefes de cada una de las dependencias. El art. 3, lit. c, agrega que en cada área el funcionario encargado de dirigirla es responsable por el control interno ante su jefe inmediato. **Interpretación.** La Oficina de Control Interno evalúa; no aplica los controles de las demás áreas. **En este caso.** El coordinador debe asegurar que su área aplique el control documentado. **Las trampas.** Atribuir todo a la oficina, todo al representante legal o todo a cada servidor sin responsabilidad del jefe.",
'M13q45': "**La regla.** La Ley 87 de 1993, art. 3, lit. b, dispone que corresponde a la máxima autoridad del organismo o entidad la responsabilidad de establecer, mantener y perfeccionar el sistema de control interno. El lit. d agrega que la unidad de control interno, o quien haga sus veces, es la encargada de evaluar en forma independiente el sistema y proponer al representante legal las recomendaciones para mejorarlo. **Interpretación.** Quien evalúa no puede ser quien establece, para no perder independencia. **En este caso.** La afirmación del participante confunde las dos funciones. **Las trampas.** Dar a la oficina el papel de diseñar y aplicar; negar que la ley asigne un responsable; atribuirlo al comité de coordinación, que la ley (art. 13) crea como instancia de coordinación, no como titular de esa responsabilidad.",
'M13q46': "**La regla.** La Ley 87 de 1993, art. 3, lit. e, establece como característica del control interno que todas las transacciones de las entidades deben registrarse en forma exacta, veraz y oportuna, de modo que permitan preparar informes operativos, administrativos y financieros. **Interpretación.** Un registro trimestral con totales aproximados no es exacto ni oportuno: impide saber las existencias reales en cada momento y oculta faltantes. **En este caso.** El auxiliar debe seguir registrando cada salida el día en que ocurre, con su soporte. **Las trampas.** Creer que basta con cuadrar al final; pensar que la Oficina de Control Interno puede autorizar registros inexactos; inventar un plazo mensual que la ley no fija.",
'M13q47': "**La regla.** La Ley 87 de 1993, art. 12, enumera las funciones de los auditores internos. Entre ellas: planear, dirigir y organizar la verificación y evaluación del sistema (lit. a), mantener informados a los directivos sobre el estado del control interno (lit. j) y verificar que se implanten las medidas respectivas recomendadas (lit. k). **Interpretación.** El seguimiento a las recomendaciones y al plan de mejoramiento es parte de la función, no una auditoría repetida. **En este caso.** La visita para revisar el avance es procedente y no necesita permiso del área auditada. **Las trampas.** Creer que la auditoría termina con el informe; inventar un límite de una evaluación por vigencia; condicionar la visita al permiso del coordinador.",
'M13q48': "**La regla.** El caso define el indicador: peticiones respondidas a tiempo sobre peticiones recibidas, por cien, con meta del 85 %. El cumplimiento de la meta compara el resultado con la meta. **Interpretación.** Resultado y cumplimiento son datos distintos: el resultado dice qué porcentaje se logró; el cumplimiento, qué tan cerca se quedó de la meta. **En este caso.** 184 / 230 × 100 = 80 %. Cumplimiento: 80 / 85 × 100 ≈ 94,1 %. **Paso a paso.** En Excel: =184/230 con formato de porcentaje, y =80%/85%. **Las trampas.** Igualar resultado y cumplimiento; invertir numerador y denominador (125 %); reportar la meta en lugar del dato medido.",
'M13q49': "**La regla.** La Ley 87 de 1993, art. 2, enumera los objetivos del sistema de control interno. El lit. a es proteger los recursos de la organización, buscando su adecuada administración ante posibles riesgos que los afecten. Otros literales se refieren a la eficacia y eficiencia, a la evaluación y seguimiento de la gestión, a la oportunidad y confiabilidad de la información, y a la planeación. **Interpretación.** El arqueo sorpresa es un control sobre el efectivo: busca detectar faltantes y desalentar su uso indebido. **En este caso.** Apoya directamente la protección de los recursos. **Las trampas.** Asociarlo con la medición de metas, con la planeación del presupuesto o con un informe de gestión, que son otros objetivos u otras herramientas.",
'M13q50': "**La regla.** El caso fija la regla del plan: el avance de la dependencia es la suma de cada avance multiplicado por el peso de su actividad. **Interpretación.** La ponderación reconoce que no todas las actividades valen lo mismo; una actividad pesada con poco avance baja más el total que una liviana. **En este caso.** A: 100 % × 40 = 40; B: 60 % × 35 = 21; C: 0 % × 25 = 0. Total: 61 %. **Paso a paso.** En Excel, con avances en B2:B4 y pesos en C2:C4: =SUMAPRODUCTO(B2:B4;C2:C4). **Las trampas.** El promedio simple (53 %) ignora los pesos; sumar los pesos de lo iniciado (75 %) cuenta lo no ejecutado; contar solo lo terminado (40 %) desconoce el avance parcial.",
}
