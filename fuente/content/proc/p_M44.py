# -*- coding: utf-8 -*-
"""Módulo M44 · Derecho laboral y de la seguridad social. Fuentes leídas el 15 dic. 2026:
https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/constitucion_politica_1991_pr001.pdf (CP arts. 48 y 53);
https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/constitucion_politica_1991_pr002.pdf (CP art. 93);
https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=199983 (CST arts. 13, 14, 15, 21, 22, 23 y 24);
https://cancilleria.gov.co/sites/default/files/Normograma/docs/codigo_sustantivo_trabajo_pr008.htm (CST arts. 239, 240 y 241);
https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_2141_2021.htm (Ley 2141 de 2021, fuero de paternidad);
https://cancilleria.gov.co/normograma/compilacion/docs/ley_2466_2025.htm (Ley 2466 de 2025, arts. 4, 16, 17 y 62);
https://funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=84742 (C-916 de 2010, con el texto del art. 151 del CPTSS);
https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_0361_1997.htm (Ley 361 de 1997, art. 26);
https://www.corteconstitucional.gov.co/relatoria/2000/C-531-00.htm; https://www.corteconstitucional.gov.co/relatoria/1997/C-154-97.htm;
https://www.corteconstitucional.gov.co/relatoria/2017/SU049-17.htm; https://www.corteconstitucional.gov.co/relatoria/2018/SU075-18.htm;
https://www.corteconstitucional.gov.co/relatoria/2022/SU087-22.htm;
https://cancilleria.gov.co/normograma/compilacion/docs/ley_2220_2022.htm (Ley 2220 de 2022, arts. 7, 13, 51, 56, 64 y 67);
https://normativa.colpensiones.gov.co/colpens/docs/ley_0100_1993_pr001.htm (Ley 100 de 1993, arts. 33, 38 y 39);
https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/ley_0100_1993_pr001.pdf (Ley 100 de 1993, arts. 46 y 47);
https://funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=86143 (Ley 26 de 1976) y ...?i=86144 (Ley 27 de 1976).
La Ley 2381 de 2024 (reforma pensional) no se usa: su entrada en vigencia depende del control de la Corte Constitucional en 2026 y no se pudo leer en fuente oficial.
Casos y textos propios. Fechas calculadas con Python y tools/festivos.py."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

LIB = [
 LB("CP", "Constitución Política de 1991", "Trabajo, seguridad social y bloque de constitucionalidad", "Cancillería · Normograma (PDF de la Constitución, partes 1 y 2)",
    "https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/constitucion_politica_1991_pr001.pdf",
    [("Art. 48 (incisos del Acto Legislativo 01 de 2005)", "El Estado garantiza los derechos y la sostenibilidad financiera del sistema pensional y respeta los derechos adquiridos. Para pensionarse se requiere edad, tiempo de servicio, semanas o capital, con las demás condiciones legales; los requisitos y beneficios son los de las leyes del Sistema General de Pensiones y no pueden fijarse otros por pactos, convenciones o laudos. Ninguna pensión puede ser inferior al salario mínimo legal mensual vigente, salvo las excepciones legales para personas de escasos recursos."),
     ("Art. 53", "El Congreso expedirá el estatuto del trabajo con unos principios mínimos: igualdad de oportunidades; remuneración mínima vital y móvil; estabilidad en el empleo; irrenunciabilidad a los beneficios mínimos; facultades para transigir y conciliar sobre derechos inciertos y discutibles; situación más favorable al trabajador en caso de duda en la aplicación e interpretación de las fuentes formales; primacía de la realidad sobre las formalidades; garantía a la seguridad social, la capacitación y el descanso; protección especial a la mujer, a la maternidad y al trabajador menor de edad. Los convenios internacionales del trabajo debidamente ratificados hacen parte de la legislación interna. La ley, los contratos y los convenios no pueden menoscabar la libertad, la dignidad humana ni los derechos de los trabajadores."),
     ("Art. 93", "Los tratados y convenios internacionales ratificados por el Congreso que reconocen los derechos humanos y prohíben su limitación en los estados de excepción prevalecen en el orden interno; los derechos y deberes de la Carta se interpretan de conformidad con los tratados de derechos humanos ratificados por Colombia.")]),
 LB("CST", "Código Sustantivo del Trabajo (Decretos 2663 y 3743 de 1950), con las reformas de las Leyes 50 de 1990, 1822 de 2017, 2141 de 2021 y 2466 de 2025", "Principios, contrato de trabajo, fuero de maternidad y paternidad, prescripción", "Función Pública · Gestor Normativo y Cancillería · Normograma",
    "https://www.funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=199983",
    [("Arts. 13 y 14", "Las disposiciones del Código contienen el mínimo de derechos y garantías de los trabajadores; son de orden público y los derechos y prerrogativas que conceden son irrenunciables."),
     ("Art. 15", "Es válida la transacción en los asuntos del trabajo, salvo cuando se trate de derechos ciertos e indiscutibles."),
     ("Art. 21", "En caso de conflicto o duda sobre la aplicación de normas vigentes de trabajo, prevalece la más favorable al trabajador."),
     ("Art. 22", "Contrato de trabajo es aquel por el cual una persona natural se obliga a prestar un servicio personal a otra, bajo su continuada dependencia o subordinación y mediante remuneración."),
     ("Art. 23 (subrogado por la Ley 50 de 1990, art. 1; literal b modificado por la Ley 2466 de 2025, art. 16)", "Elementos esenciales: actividad personal, continuada subordinación y salario. La subordinación faculta al empleador para exigir órdenes sobre modo, tiempo o cantidad de trabajo e imponer reglamentos, sin afectar el honor, la dignidad ni los derechos mínimos; esas facultades no pueden ser factor de discriminación por sexo, identidad de género, orientación sexual, raza, discapacidad, condición familiar, edad, condiciones sobrevinientes de salud, preferencias políticas o religiosas, ni por el ejercicio de la sindicalización. Reunidos los tres elementos, hay contrato de trabajo y no deja de serlo por el nombre que se le dé."),
     ("Art. 24 (modificado por la Ley 50 de 1990, art. 2)", "Se presume que toda relación de trabajo personal está regida por un contrato de trabajo."),
     ("Art. 239 (modificado por las Leyes 1822 de 2017 y 2141 de 2021)", "Ninguna trabajadora puede ser despedida por motivo de embarazo o lactancia sin la autorización previa del Ministerio del Trabajo que avale una justa causa. Se presume el despido por embarazo o lactancia cuando ocurre durante el embarazo o dentro de las 18 semanas posteriores al parto. El despido sin autorización da derecho a una indemnización adicional de 60 días de trabajo, además de las prestaciones e indemnizaciones del contrato. Numeral 5: se prohíbe el despido del trabajador cuya cónyuge, pareja o compañera permanente esté embarazada o dentro de las 18 semanas posteriores al parto y no tenga un empleo formal; la prohibición se activa con la notificación al empleador y una declaración, bajo juramento, de que ella carece de empleo; la notificación puede ser verbal o escrita y el trabajador tiene un mes para aportar la prueba del embarazo."),
     ("Art. 240 (num. 1 modificado por la Ley 2141 de 2021)", "Para despedir a la trabajadora durante el embarazo o las 18 semanas posteriores al parto se requiere la autorización del inspector del trabajo o, donde no lo haya, del alcalde; la misma autorización se requiere para el trabajador con fuero de paternidad. La autorización solo puede fundarse en las justas causas de los arts. 62 y 63, oyendo a la trabajadora y practicando las pruebas pedidas; la decisión del alcalde es provisional y la revisa el inspector más cercano."),
     ("Art. 241", "El empleador debe conservar el puesto a la trabajadora durante los descansos remunerados de este capítulo o la licencia por enfermedad del embarazo o parto; no produce efecto el despido que se comunique en esos periodos o con un preaviso que expire durante ellos."),
     ("Art. 488 (modificado por la Ley 2466 de 2025, art. 62)", "Las acciones correspondientes a los derechos regulados en el Código prescriben en tres años, salvo las prescripciones especiales del Código Procesal del Trabajo y de la Seguridad Social o del propio estatuto; cuando se reclaman derechos emanados de una relación de trabajo, el término se cuenta desde que la respectiva obligación se hace exigible.")],
    nota="Los arts. 239 a 241 se leyeron en el normograma de la Cancillería (actualizado a 2019) y se completaron con el texto de la Ley 2141 de 2021; la reforma del art. 23, lit. b, y del art. 488 se leyó en la Ley 2466 de 2025."),
 LB("CPTSS", "Código Procesal del Trabajo y de la Seguridad Social (Decreto Ley 2158 de 1948)", "Prescripción de las acciones laborales", "Función Pública · Gestor Normativo (texto transcrito en la sentencia C-916 de 2010)",
    "https://funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=84742",
    [("Art. 151", "Las acciones que emanen de las leyes sociales prescriben en tres años, contados desde que la respectiva obligación se haya hecho exigible. El simple reclamo escrito del trabajador, recibido por el empleador, sobre un derecho o prestación debidamente determinado, interrumpe la prescripción, pero solo por un lapso igual.")],
    nota="La C-916 de 2010 se estuvo a lo resuelto en la C-072 de 1994, que declaró exequibles el art. 488 del CST y el art. 151 del CPTSS."),
 LB("L361", "Ley 361 de 1997 (integración social de las personas en situación de discapacidad)", "Estabilidad laboral reforzada por discapacidad", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_0361_1997.htm",
    [("Art. 26", "La discapacidad no puede ser motivo para obstaculizar una vinculación laboral, salvo que sea claramente incompatible e insuperable con el cargo. Ninguna persona en situación de discapacidad puede ser despedida o su contrato terminado por razón de su discapacidad, salvo autorización de la oficina de Trabajo; quien sea despedido sin ese requisito tiene derecho a una indemnización de 180 días de salario, sin perjuicio de las demás prestaciones e indemnizaciones.")],
    vig="Inciso 2 declarado exequible en la C-531 de 2000 en el entendido de que carece de todo efecto jurídico el despido sin autorización previa de la oficina de Trabajo; la C-458 de 2015 cambió «limitación» por «discapacidad»."),
 LB("L100", "Ley 100 de 1993, con las reformas de las Leyes 797 y 860 de 2003", "Pensiones de vejez, invalidez y sobrevivientes en el régimen de prima media", "Colpensiones · Normograma y Cancillería · Normograma",
    "https://normativa.colpensiones.gov.co/colpens/docs/ley_0100_1993_pr001.htm",
    [("Art. 33 (modificado por la Ley 797 de 2003, art. 9)", "Vejez: 57 años la mujer y 62 el hombre desde 2014; 1.000 semanas en cualquier tiempo, incrementadas desde 2005 hasta llegar a 1.300 en 2015. Para el cómputo cuentan, entre otros, las semanas de ambos regímenes y el tiempo servido como servidor público; semana cotizada es el periodo de siete días calendario (par. 2). Par. 4: excepción para quien padezca deficiencia del 50 % o más, con 55 años y 1.000 semanas."),
     ("Art. 38", "Es inválida la persona que por cualquier causa de origen no profesional, no provocada intencionalmente, hubiere perdido el 50 % o más de su capacidad laboral."),
     ("Art. 39 (modificado por la Ley 860 de 2003, art. 1)", "Invalidez: 50 semanas cotizadas dentro de los tres años inmediatamente anteriores a la fecha de estructuración (enfermedad) o al hecho causante (accidente). El requisito de fidelidad fue declarado inexequible. Par. 1: los menores de 20 años solo acreditan 26 semanas en el año anterior al hecho causante o a su declaratoria. Par. 2: si el afiliado cotizó al menos el 75 % de las semanas mínimas para la vejez, bastan 25 semanas en los últimos tres años."),
     ("Art. 46 (modificado por la Ley 797 de 2003, art. 12)", "Sobrevivientes: tienen derecho los miembros del grupo familiar del pensionado que fallezca y los del afiliado que fallezca habiendo cotizado 50 semanas dentro de los tres años anteriores a la muerte. El requisito de fidelidad (lit. a del num. 2) fue declarado inexequible en la C-556 de 2009."),
     ("Art. 47 (modificado por la Ley 797 de 2003, art. 13)", "Beneficiarios: el cónyuge o compañero permanente de 30 o más años (vitalicia), que si el causante era pensionado debe acreditar convivencia no menor de cinco años continuos antes de la muerte; en convivencia simultánea en los últimos cinco años, la cónyuge, condicionado por la C-1035 de 2008 en el sentido de que también es beneficiaria la compañera y la pensión se divide en proporción al tiempo convivido; si hay unión conyugal vigente con separación de hecho, la compañera con más de cinco años de convivencia recibe una cuota proporcional y la otra cuota corresponde a la cónyuge con sociedad conyugal vigente (exequible, C-336 de 2014). Lit. b: el cónyuge o compañero menor de 30 años que no procreó hijos con el causante recibe pensión temporal, máximo 20 años. Lit. c: hijos menores de 18, de 18 a 25 incapacitados para trabajar por estudios, e hijos inválidos dependientes.")]),
 LB("L2220", "Ley 2220 de 2022 (Estatuto de Conciliación)", "Conciliación en asuntos laborales y de la seguridad social", "Cancillería · Normograma",
    "https://cancilleria.gov.co/normograma/compilacion/docs/ley_2220_2022.htm",
    [("Art. 51", "La solicitud de conciliación extrajudicial ante el juez laboral se presenta sin atención a la cuantía, se reparte y la audiencia se fija dentro de los diez días siguientes a su recepción; quien la presenta responde por la citación de los demás interesados."),
     ("Art. 64", "El acta del acuerdo conciliatorio presta mérito ejecutivo y tiene carácter de cosa juzgada; produce efectos desde su firma por las partes y el conciliador.")]),
 LB("L2466", "Ley 2466 de 2025 (reforma laboral para el trabajo decente y digno; Diario Oficial 53.160 del 25 de junio de 2025)", "Principios, subordinación sin discriminación y prescripción", "Cancillería · Normograma",
    "https://cancilleria.gov.co/normograma/compilacion/docs/ley_2466_2025.htm",
    [("Art. 4, principio 7", "Entre los principios que enuncia la ley está la primacía de la realidad sobre las formalidades establecidas por los sujetos de las relaciones laborales."),
     ("Art. 16", "Modifica el literal b del art. 23 del CST: la subordinación no puede ser factor de discriminación, entre otras razones, por condiciones sobrevinientes de salud, discapacidad o ejercicio de la sindicalización; el Ministerio del Trabajo adelanta las actuaciones y sanciona."),
     ("Art. 17, num. 15", "Adiciona al art. 59 del CST la prohibición al empleador de despedir o presionar la renuncia de las personas trabajadoras por razones de enfermedad o afectaciones a la salud mental."),
     ("Art. 62", "Modifica el art. 488 del CST: tres años de prescripción, contados, cuando se reclaman derechos emanados de una relación de trabajo, desde que la obligación se hace exigible.")],
    nota="La ley regula también plataformas digitales de reparto con vigencia condicionada a la reglamentación (arts. 24 a 30); ese tema no se usa en el módulo."),
 LB("L2627", "Leyes 26 y 27 de 1976 (aprueban los Convenios 87 y 98 de la OIT)", "Libertad sindical y negociación colectiva", "Función Pública · Gestor Normativo",
    "https://funcionpublica.gov.co/eva/gestornormativo/norma_pdf.php?i=86143",
    [("Ley 26 de 1976", "Aprueba el Convenio 87 de la OIT, sobre la libertad sindical y la protección del derecho de sindicación (adoptado en 1948)."),
     ("Ley 27 de 1976", "Aprueba el Convenio 98 de la OIT, sobre el derecho de sindicación y de negociación colectiva (adoptado en 1949). Ambas se publicaron en el Diario Oficial 34.642 del 27 de septiembre de 1976.")]),
 LB("JLAB", "Jurisprudencia constitucional en materia laboral", "Contrato realidad, fuero de maternidad y estabilidad por salud", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2018/SU075-18.htm",
    [("C-154 de 1997", "Declaró exequible que los contratos de prestación de servicios del art. 32, num. 3, de la Ley 80 de 1993 no generan relación laboral ni prestaciones, «salvo que se acredite la existencia de una relación laboral subordinada». El elemento decisivo es la subordinación: si la entidad imparte órdenes y fija horario, el vínculo es laboral pese al nombre."),
     ("C-531 de 2000", "El despido o la terminación del contrato de una persona por razón de su limitación, sin autorización previa de la oficina de Trabajo que constate la justa causa, carece de todo efecto jurídico."),
     ("SU-049 de 2017", "La estabilidad ocupacional reforzada protege a quien tiene una afectación de salud que le impide o dificulta sustancialmente trabajar en condiciones regulares, sin necesidad de calificación de pérdida de capacidad moderada, severa o profunda; se extiende a los contratos de prestación de servicios y da lugar a la indemnización de 180 días del art. 26 de la Ley 361."),
     ("SU-075 de 2018", "Fuero de maternidad: si el empleador conocía el embarazo, en contrato a término indefinido el despido sin autorización es ineficaz y procede el reintegro con el pago de lo dejado de percibir; en obra o labor, el empleador debe acudir al inspector antes de terminar; si no lo hace, el juez ordena las cotizaciones del periodo de gestación, la renovación si subsisten las causas y puede imponer la sanción de 60 días. Si el empleador no conocía el embarazo, no hay estabilidad reforzada ni reintegro; la justa causa se discute ante el juez ordinario. Abandonó la regla de la SU-070 de 2013 que obligaba al empleador que no conocía el embarazo a pagar cotizaciones o la licencia."),
     ("SU-087 de 2022", "Estabilidad laboral reforzada por salud: (i) condición de salud que impida o dificulte significativamente el desempeño, (ii) conocida por el empleador antes del despido y (iii) sin justificación suficiente que descarte la discriminación. No es perentoria la calificación de pérdida de capacidad; el impacto se prueba, entre otras, con incapacidades recurrentes o recomendaciones laborales. Se presume que el despido obedece a la condición de salud y el empleador debe demostrar una causa objetiva.")]),
]

PACK = MOD('M44', '44', 'Derecho laboral y de la seguridad social',
  'Principios del art. 53, convenios OIT, contrato realidad, fuero de maternidad y paternidad, estabilidad por salud, prescripción, conciliación laboral y pensiones de vejez, invalidez y sobrevivientes',
  '#E0EEF5', 'oficial', [2, 7, 12],
  'Conocimiento esencial específico: intervención del Ministerio Público en asuntos del trabajo y de la seguridad social · Funciones 2, 7 y 12', 3,
  [L('M44l1', 'Los principios del trabajo y el bloque de constitucionalidad', '''
El art. 53 de la Constitución no es un catálogo decorativo: es la **regla de control** con la que el procurador judicial para asuntos del trabajo y la seguridad social revisa una conciliación o conceptúa en un proceso. Sus principios mínimos son: igualdad de oportunidades, remuneración mínima vital y móvil, **estabilidad en el empleo**, **irrenunciabilidad** a los beneficios mínimos, **facultad de transigir y conciliar solo sobre derechos inciertos y discutibles**, **favorabilidad** en caso de duda, **primacía de la realidad**, seguridad social y descanso, y **protección especial a la mujer, a la maternidad y al menor**.

| Principio | Desarrollo legal | Uso en el despacho |
|---|---|---|
| Irrenunciabilidad | CST arts. 13 y 14 | Un acuerdo no puede rebajar el mínimo legal |
| Transacción y conciliación | CST art. 15 | Válida, salvo sobre derechos ciertos e indiscutibles |
| Favorabilidad | CST art. 21 | En conflicto o duda entre normas vigentes, prevalece la más favorable |
| Primacía de la realidad | CST arts. 23 y 24; Ley 2466 de 2025, art. 4 | El nombre del contrato no decide |

**Bloque de constitucionalidad.** Los convenios internacionales del trabajo **debidamente ratificados hacen parte de la legislación interna** (art. 53, inc. 4), y los tratados que reconocen derechos humanos y prohíben su limitación en estados de excepción **prevalecen en el orden interno** (art. 93). Colombia aprobó el **Convenio 87** (libertad sindical) con la **Ley 26 de 1976** y el **Convenio 98** (sindicación y negociación colectiva) con la **Ley 27 de 1976**. La Ley 2466 de 2025 (art. 16) reforzó la regla en el CST: la subordinación no puede usarse para discriminar por sindicalización, salud, discapacidad, sexo u otras razones.

**Lo que hace el procurador.** El Decreto Ley 262 de 2000 asigna a los procuradores judiciales en los procesos laborales la intervención necesaria para defender el orden jurídico y los derechos fundamentales de los trabajadores (art. 48), y la Ley 2220 de 2022 los incluye entre los operadores de la conciliación laboral (art. 13). Su silla no es la del apoderado del trabajador: es la del garante de la legalidad del acuerdo y de los mínimos irrenunciables.

> Para recordarlo: **lo cierto no se negocia; lo dudoso se concilia; la realidad manda sobre el papel; lo ratificado de la OIT es ley interna.**
''', rec='Art. 53: irrenunciabilidad, conciliación solo de lo incierto, favorabilidad, primacía de la realidad, estabilidad. Convenios OIT ratificados: legislación interna (Leyes 26 y 27 de 1976).', trampa='Creer que un convenio de la OIT es una simple recomendación sin fuerza, o que la voluntad de las partes basta para validar la renuncia a un mínimo legal.', fuentes=['CP', 'CST', 'L2627', 'L2466', 'D262J', 'L2220']),
   L('M44l2', 'Contrato realidad, presunción y prescripción', '''
**Los tres elementos.** Hay contrato de trabajo cuando concurren **actividad personal**, **continuada subordinación** y **salario**; reunidos, «no deja de serlo» por el nombre que se le dé (CST art. 23). La Ley 2466 de 2025 reescribió el literal b: la subordinación faculta para dar órdenes sobre modo, tiempo o cantidad de trabajo, pero sin afectar la dignidad y sin convertirse en factor de discriminación.

**La presunción del art. 24.** «Se presume que toda relación de trabajo personal está regida por un contrato de trabajo». Consecuencia probatoria: el demandante prueba la **prestación personal**; probada esta, se presume la subordinación y **la carga pasa al contratante**, que debe demostrar autonomía real (herramientas propias, sin horario, por resultado, con su propio personal).

**En el sector público.** La Ley 80 de 1993 (art. 32, num. 3) dice que el contrato de prestación de servicios no genera relación laboral; la Corte la declaró exequible «salvo que se acredite la existencia de una relación laboral subordinada» (**C-154 de 1997**). El contrato realidad da derecho a las prestaciones, pero no convierte al contratista en empleado de carrera: el ingreso a la carrera es por mérito (CP art. 125).

**Prescripción (dos normas, misma regla).**

| Norma | Regla |
|---|---|
| CST art. 488 (mod. Ley 2466 de 2025, art. 62) | Tres años, contados desde que la obligación se hace **exigible** |
| CPTSS art. 151 | Tres años desde la exigibilidad; el **simple reclamo escrito** del trabajador, recibido por el empleador, sobre un derecho **debidamente determinado**, la **interrumpe por un lapso igual** |
| Ley 2220 de 2022, art. 56 | La **solicitud de conciliación** suspende la prescripción hasta el acta, las constancias o el vencimiento de tres meses; opera una sola vez |

Cada acreencia tiene su propia fecha de exigibilidad: el salario de un mes se cuenta desde el día en que debía pagarse; la indemnización por despido, desde el despido. La Corte declaró exequibles los arts. 488 y 151 (C-072 de 1994, reiterada en la **C-916 de 2010**).

> Para recordarlo: **pruebe que trabajó personalmente y la subordinación se presume; cuente tres años por cada acreencia desde que se hizo exigible.**
''', rec='Art. 24: probada la prestación personal, se presume el contrato. Prescripción: tres años desde la exigibilidad; reclamo escrito determinado interrumpe por igual lapso; la solicitud de conciliación suspende.', trampa='Contar la prescripción de todas las acreencias desde la terminación del contrato, o creer que un reclamo genérico interrumpe todo.', fuentes=['CST', 'CPTSS', 'L2466', 'JLAB', 'L2220']),
   L('M44l3', 'Estabilidad laboral reforzada: maternidad, paternidad y salud', '''
**Fuero de maternidad (CST arts. 239 a 241, con la Ley 2141 de 2021).** Ninguna trabajadora puede ser despedida por embarazo o lactancia **sin autorización previa del Ministerio del Trabajo** que avale una justa causa (art. 239, num. 1). Se **presume** el despido por embarazo si ocurre durante la gestación o dentro de las **18 semanas** posteriores al parto (num. 2). Sin autorización: indemnización adicional de **60 días** (num. 3). La autorización la da el **inspector del trabajo** (o el alcalde donde no lo haya, con decisión provisional) y solo por las justas causas de los arts. 62 y 63 (art. 240). Además, **no produce efecto** el despido comunicado durante la licencia o los descansos remunerados (art. 241), aunque exista justa causa.

**SU-075 de 2018 (reglas de decisión).**

| ¿El empleador conocía el embarazo? | Consecuencia |
|---|---|
| Sí, contrato indefinido | Ineficacia del despido, reintegro y pago de lo dejado de percibir |
| Sí, obra o labor | Debe ir al inspector antes de terminar; si no fue: cotizaciones de la gestación, renovación si subsisten las causas y posible sanción de 60 días |
| No lo conocía | No hay estabilidad reforzada ni reintegro; la justa causa se discute ante el juez ordinario |

**Fuero de paternidad (Ley 2141 de 2021).** Se prohíbe despedir al trabajador cuya cónyuge o compañera esté embarazada o dentro de las 18 semanas posteriores al parto **y no tenga empleo formal**. Se activa con la notificación (verbal o escrita) y la declaración jurada de que ella carece de empleo; hay **un mes** para aportar la prueba del embarazo. Requiere la misma autorización del inspector y causa la misma indemnización de 60 días.

**Estabilidad por salud y discapacidad.** Ley 361 de 1997, art. 26: nadie puede ser despedido por su discapacidad sin **autorización de la oficina de Trabajo**; sin ella, **180 días** de indemnización. La **C-531 de 2000** agregó que ese despido **carece de todo efecto jurídico**. La **SU-049 de 2017** y la **SU-087 de 2022** fijaron: basta una condición de salud que dificulte significativamente el trabajo, conocida por el empleador; **no se exige calificación** de pérdida de capacidad; el despido se **presume discriminatorio** y el empleador debe probar una causa objetiva; la protección alcanza a contratistas de prestación de servicios. La Ley 2466 de 2025 prohíbe además despedir o presionar la renuncia por enfermedad o salud mental (CST art. 59, num. 15).

> Para recordarlo: **embarazo o enfermedad conocidos + despido sin permiso del inspector = ineficacia, reintegro e indemnización (60 o 180 días).**
''', rec='Maternidad y paternidad: permiso del inspector, presunción hasta 18 semanas, 60 días. Salud: permiso de la oficina de Trabajo, ineficacia (C-531/00), 180 días, sin calificación (SU-049/17, SU-087/22).', trampa='Pensar que una justa causa probada en el juicio sustituye la autorización previa del inspector, o exigir calificación de pérdida de capacidad.', fuentes=['CST', 'L361', 'JLAB', 'L2466']),
   L('M44l4', 'La conciliación laboral ante el agente del Ministerio Público', '''
**Quién concilia.** En materia laboral son operadores los **jueces laborales**, los **inspectores de trabajo**, los delegados de la Defensoría del Pueblo y los **agentes del Ministerio Público en materia laboral**; a falta de todos en el municipio, los personeros y los jueces civiles o promiscuos municipales (Ley 2220 de 2022, art. 13). Ante el juez laboral la solicitud no depende de la cuantía y la audiencia se fija dentro de los **diez días** siguientes (art. 51).

**No es requisito de procedibilidad.** «La conciliación en asuntos laborales no constituye requisito de procedibilidad» (art. 67, par. 1). En lo contencioso administrativo también es facultativa en asuntos laborales y pensionales (CPACA art. 161, num. 1).

**Qué se concilia.** Solo lo que **no afecte derechos ciertos e indiscutibles** (Ley 2220, arts. 7 y 89; CP art. 53; CST art. 15). El análisis del procurador, pretensión por pretensión:

| Pregunta | Si la respuesta es sí |
|---|---|
| ¿El derecho nació y su monto está fijado (liquidación firmada, salario causado, pensión con requisitos cumplidos)? | Es cierto: no se rebaja ni se renuncia |
| ¿Se discute el hecho que lo genera (existencia del contrato, justa causa, horas extra no probadas)? | Es incierto: se puede transigir |
| ¿El acuerdo pacta una pensión inferior al salario mínimo o requisitos distintos de los legales? | Es contrario al art. 48 de la CP |

**Efectos del acta.** El acta presta **mérito ejecutivo** y hace **tránsito a cosa juzgada** desde su firma (art. 64). La solicitud **suspende la prescripción** una sola vez (art. 56).

**Conducta del agente.** Revisar poderes y facultades, verificar que el trabajador entiende lo que firma, separar lo cierto de lo incierto, dejar constancia y **abstenerse de avalar** la parte que lesiona mínimos. Puede proponer fórmulas, pero no es apoderado de ninguna parte.

> Para recordarlo: **el procurador no firma renuncias: separa lo cierto de lo dudoso y solo avala la transacción sobre lo dudoso.**
''', rec='Operadores laborales: jueces, inspectores, Defensoría y agentes del Ministerio Público (art. 13). No es requisito de procedibilidad. Acta: cosa juzgada y mérito ejecutivo. Nada sobre derechos ciertos.', trampa='Avalar un acuerdo porque el trabajador lo firmó con abogado, aunque rebaje una acreencia ya liquidada y reconocida.', fuentes=['L2220', 'CST', 'CP']),
   L('M44l5', 'Pensiones de vejez, invalidez y sobrevivientes (Ley 100 con Leyes 797 y 860)', '''
**Vejez (art. 33).** Hombre: **62 años**; mujer: **57** (desde 2014). Semanas: **1.300** desde 2015. Una semana son **siete días calendario** (par. 2). La Constitución (art. 48, AL 01 de 2005) prohíbe pactar requisitos o beneficios distintos de los legales y ordena que **ninguna pensión sea inferior al salario mínimo**, salvo las excepciones legales para personas de escasos recursos. *Ojo:* el número de semanas de las mujeres está sometido a decisiones posteriores de la Corte Constitucional y a la Ley 2381 de 2024; este módulo no trabaja esos casos (verificar en la versión vigente).

**Invalidez (arts. 38 y 39, mod. Ley 860 de 2003).** Inválido es quien pierde el **50 % o más** de su capacidad laboral por causa no profesional. Requisito: **50 semanas en los tres años** anteriores a la estructuración (enfermedad) o al hecho (accidente). La **fidelidad** fue declarada **inexequible**. Dos alivios: menores de 20 años, **26 semanas en el último año** (par. 1); quien ya cotizó el **75 %** de las semanas exigidas para la vejez, **25 semanas** en los últimos tres años (par. 2).

**Sobrevivientes (arts. 46 y 47, mod. Ley 797 de 2003).**

| Causante | Requisito |
|---|---|
| Pensionado | Ninguno de semanas; el cónyuge o compañero acredita **cinco años** continuos de convivencia antes de la muerte |
| Afiliado | **50 semanas** en los tres años anteriores a la muerte (fidelidad inexequible, **C-556 de 2009**) |

Beneficiarios: cónyuge o compañero de **30 años o más** (vitalicia); **menor de 30 sin hijos** con el causante: **temporal, máximo 20 años**; hijos menores de 18 o hasta 25 si estudian; hijos inválidos dependientes. **Convivencia simultánea:** el texto da la pensión a la cónyuge, pero la **C-1035 de 2008** la condicionó: también la compañera, **en proporción al tiempo convivido**. **Separación de hecho con sociedad conyugal vigente:** la compañera con más de cinco años de convivencia recibe una cuota proporcional y la otra va a la cónyuge (exequible, C-336 de 2014).

**El procurador** en una conciliación pensional verifica que los requisitos estén cumplidos (si lo están, el derecho es cierto), que no se rebaje la mesada mínima y que la distribución entre beneficiarios siga el art. 47 con sus condicionamientos.

> Para recordarlo: **62 y 1.300; 50 en tres años (25 si ya tiene el 75 %, 26 en uno si es menor de 20); sin fidelidad; convivencia simultánea: proporción.**
''', rec='Vejez hombre: 62 años y 1.300 semanas. Invalidez: 50 % y 50 semanas en tres años (excepciones de 25 y 26). Sobrevivientes: 50 semanas si es afiliado; reparto proporcional en convivencia simultánea.', trampa='Exigir el requisito de fidelidad, ya inexequible, o dar toda la pensión a la cónyuge en convivencia simultánea leyendo solo el texto literal del art. 47.', fuentes=['L100', 'CP'], v=True)],
  T('Derecho laboral y seguridad social: la silla del procurador',
    T('!Principios (CP 53)', 'Irrenunciabilidad', 'Conciliar solo lo incierto', 'Favorabilidad', 'Primacía de la realidad', 'Convenios OIT ratificados'),
    T('!Contrato realidad', 'Tres elementos (CST 23)', 'Presunción (CST 24)', 'Sector público: C-154 de 1997', 'Prescripción: 3 años desde la exigibilidad'),
    T('!Estabilidad reforzada', 'Maternidad: CST 239-241 y SU-075/18', 'Paternidad: Ley 2141 de 2021', 'Salud: Ley 361 art. 26, SU-049/17, SU-087/22'),
    T('!Conciliación laboral', 'Operadores (Ley 2220, art. 13)', 'No es requisito de procedibilidad', 'Acta: cosa juzgada y mérito ejecutivo'),
    T('!Pensiones', 'Vejez: 62 y 1.300', 'Invalidez: 50 en 3 años', 'Sobrevivientes: art. 47 y condicionamientos')),
  [
   MQ('M44q01', 'En la Procuraduría Judicial para Asuntos del Trabajo y la Seguridad Social de Montería se celebra la audiencia solicitada por Arnulfo Peña, operario despedido de una arrocera. La empresa firmó y entregó una liquidación final que reconoce $6.400.000 de cesantías e intereses, y sostiene que el despido tuvo justa causa por abandono del puesto, hecho que el trabajador niega. La fórmula propuesta: pagar $3.800.000 por las cesantías y nada por la indemnización, con paz y salvo total. Ambas partes asisten con abogado y dicen estar de acuerdo.',
    'De acuerdo con el art. 53 de la Constitución, el art. 15 del CST y los arts. 7 y 13 de la Ley 2220 de 2022, la actuación más ajustada del procurador judicial es',
    ('no avalar la rebaja de las cesantías ya liquidadas, que son un derecho cierto, y permitir que se transija solo la indemnización', 'Correcto. Las cesantías reconocidas en la liquidación firmada son ciertas e indiscutibles; la indemnización depende de la justa causa, que está en disputa.'),
    [('avalar el acuerdo completo, porque las dos partes asistieron con abogado y manifestaron su voluntad libre de terminar el conflicto', 'La voluntad de las partes no valida la renuncia a un derecho cierto (CP art. 53; CST arts. 14 y 15).'),
     ('rechazar cualquier fórmula, porque en materia laboral ningún derecho puede conciliarse y el asunto debe ir al juez del trabajo', 'Falso: se concilian los derechos inciertos y discutibles; la prohibición recae solo sobre los ciertos.'),
     ('avalar el acuerdo y remitir copia al inspector de trabajo, porque a él le corresponde revisar si hubo renuncia de derechos', 'Silla equivocada: el control de legalidad del acuerdo es del conciliador que lo avala, no de otra autoridad después.')],
    'Constitución, art. 53; CST, arts. 14 y 15; Ley 2220 de 2022, arts. 7 y 13', lib='CST', d=3, b=5, f='mejor', r='Lo liquidado y reconocido es cierto; lo que depende de un hecho discutido se puede transigir.'),

   MQ('M44q02', 'Variante del caso anterior, en la misma procuraduría de Montería. Arnulfo Peña no tenía contrato escrito: firmaba cuentas de cobro como «contratista de cargue». La arrocera niega cualquier relación laboral y aporta las cuentas; el trabajador aporta dos fotos con uniforme y dice que cumplía turnos, pero reconoce que a veces enviaba a un primo en su reemplazo. Nadie ha liquidado prestaciones. La empresa ofrece $5.000.000 como transacción total y el trabajador, asesorado, la acepta.',
    'Con base en el art. 53 de la Constitución, los arts. 15, 23 y 24 del CST y el art. 7 de la Ley 2220 de 2022, el procurador judicial puede avalar la fórmula',
    ('si verifica el consentimiento, porque la existencia del contrato está en disputa y las prestaciones reclamadas son inciertas', 'Correcto. Sin relación laboral reconocida y con prueba contradictoria (incluso sobre la prestación personal), los derechos son inciertos y pueden transigirse.'),
    [('solo si la suma cubre todas las prestaciones de los años trabajados, porque la presunción del art. 24 vuelve ciertos esos derechos', 'La presunción opera en el proceso cuando se prueba la prestación personal; aquí ni siquiera esta es pacífica.'),
     ('en ningún caso, porque toda relación personal se presume laboral y el empleador no puede negociar sobre lo que la ley presume', 'La presunción admite prueba en contrario; no convierte en indiscutible un derecho que se discute.'),
     ('solo si el trabajador desiste de ir al juez, porque la conciliación laboral es requisito de procedibilidad para la demanda', 'La conciliación laboral no es requisito de procedibilidad (Ley 2220, art. 67, par. 1).')],
    'Constitución, art. 53; CST, arts. 15, 23 y 24; Ley 2220 de 2022, arts. 7 y 67', lib='CST', d=3, b=5, f='contrastado', r='Si se discute el contrato mismo, el derecho es incierto y se puede transigir.'),

   MQ('M44q03', 'En un proceso ordinario laboral en Barrancabermeja, un sindicato de trabajadores de una contratista petrolera alega que la empresa negó la contratación de sus afiliados por pertenecer a la organización. El apoderado de la empresa sostiene que los Convenios 87 y 98 de la OIT son «recomendaciones internacionales» que obligan al Estado, pero no a los empleadores, mientras no exista una ley que los reglamente. El juez pide concepto al procurador judicial.',
    'De acuerdo con los arts. 53 y 93 de la Constitución y las Leyes 26 y 27 de 1976, el concepto del procurador judicial debe sostener que los convenios',
    ('son aplicables, porque fueron aprobados por ley y los convenios ratificados hacen parte de la legislación interna', 'Correcto. CP art. 53, inc. 4, y art. 93; Leyes 26 y 27 de 1976.'),
    [('solo obligan al Estado colombiano ante la OIT, porque los tratados no crean deberes para los particulares sin una ley que los desarrolle', 'Falso: el art. 53 los incorpora a la legislación interna, que obliga a empleadores y trabajadores.'),
     ('rigen únicamente en el sector público, porque la libertad sindical de los particulares está regulada solo por el Código Sustantivo', 'Los convenios no distinguen así; además la Ley 2466 de 2025 prohibió la discriminación por sindicalización en el CST.'),
     ('son simples criterios de interpretación, porque la Constitución solo da fuerza normativa a los tratados ratificados después de 1991', 'La Constitución no distingue por fecha de ratificación; las Leyes de 1976 los aprobaron.')],
    'Constitución, arts. 53 y 93; Leyes 26 y 27 de 1976; Ley 2466 de 2025, art. 16', lib='L2627', d=2, b=4, f='comprension', r='Convenio OIT ratificado = legislación interna; si es de derechos humanos, además prevalece.'),

   MQ('M44q04', 'En Ibagué, una trabajadora demanda el pago de un auxilio previsto en la convención colectiva «para los trabajadores con hijos en edad escolar». La empresa lo niega porque su hijo de 16 años estudia validación del bachillerato los sábados y no en colegio regular; la convención no define «edad escolar» y las dos lecturas son razonables. El juez pide concepto al procurador judicial. La demandante tiene once años de antigüedad.',
    'De acuerdo con el art. 53 de la Constitución y el art. 21 del CST, el procurador judicial debe conceptuar que la cláusula',
    ('se interprete del modo más favorable a la trabajadora, porque hay duda razonable sobre el alcance de una fuente formal', 'Correcto. El art. 53 incluye la duda en la interpretación de las fuentes formales, y la convención es una de ellas.'),
    [('se interprete a favor de la empresa, porque quien alega un beneficio extralegal tiene la carga de probar que encaja en su texto literal', 'Confunde la carga de probar los hechos con la interpretación de una norma dudosa, que se resuelve por favorabilidad.'),
     ('no se aplique, porque la favorabilidad solo resuelve conflictos entre leyes y no permite interpretar convenciones colectivas', 'El art. 53 habla de las fuentes formales de derecho; la convención colectiva es fuente formal.'),
     ('se interprete según la antigüedad, porque once años de servicio dan a la trabajadora un derecho adquirido a todos los auxilios convencionales', 'La antigüedad es dato de relleno y no convierte en adquirido un beneficio cuyos requisitos se discuten.')],
    'Constitución, art. 53; CST, art. 21', lib='CST', d=3, b=4, f='mejor', r='Duda razonable en la interpretación de una fuente formal: gana la lectura favorable al trabajador.'),

   MQ('M44q05', 'Ante el Juzgado Laboral del Circuito de Pereira, Wilmer Ospina demanda a una distribuidora de lácteos. Durante tres años repartió pedidos con «contrato de prestación de servicios». Testigos y mensajes muestran que debía llegar a las 6:00 a. m., usar uniforme, seguir rutas fijadas por un supervisor y pedir permiso para faltar; la moto era suya. La empresa insiste en que él firmó el contrato civil y facturaba mensualmente. El procurador judicial interviene en la audiencia de juzgamiento.',
    'De acuerdo con los arts. 23 y 24 del CST, con la reforma de la Ley 2466 de 2025, la intervención del procurador judicial debe pedir que se declare',
    ('la existencia del contrato de trabajo, porque se probó la prestación personal y hay órdenes, horario y control de rutas', 'Correcto. Probada la prestación personal se presume el contrato; además hay prueba directa de subordinación.'),
    [('el contrato de prestación de servicios, porque el trabajador lo firmó voluntariamente y presentó facturas mensuales por sus servicios', 'El nombre y las formas no deciden: el art. 23 dice que el contrato no deja de serlo por el nombre que se le dé.'),
     ('un contrato civil, porque la moto era del demandante y quien aporta su herramienta de trabajo no puede estar subordinado', 'La propiedad de la moto es un indicio aislado que no desvirtúa las órdenes, el horario y el control.'),
     ('la improcedencia de la demanda, porque el demandante debía probar los tres elementos y la presunción solo opera para el salario', 'La presunción del art. 24 abarca la relación de trabajo personal; no se limita al salario.')],
    'CST, arts. 23 y 24; Ley 2466 de 2025, arts. 4 y 16', lib='CST', d=3, b=5, f='mejor', r='Prestación personal probada + órdenes y horario = contrato de trabajo, se llame como se llame.'),

   MQ('M44q06', 'Variante del caso de Pereira. Ahora la distribuidora prueba que Wilmer Ospina repartía también para otras dos empresas, fijaba él mismo sus horarios, cobraba por pedido entregado, tenía un ayudante contratado y pagado por él y podía rechazar rutas sin consecuencia. Los mensajes del supervisor solo indicaban direcciones de entrega. Ospina insiste en que la presunción del art. 24 del CST juega a su favor y basta con haber trabajado personalmente.',
    'Según los arts. 23 y 24 del CST, al valorar las pruebas de la empresa el procurador judicial debe conceptuar que',
    ('la presunción quedó desvirtuada, porque la empresa probó autonomía real: varios clientes, horario propio y personal a cargo', 'Correcto. La presunción admite prueba en contrario y aquí la demandada la aportó.'),
    [('debe declararse el contrato de trabajo, porque la presunción del art. 24 es de derecho y no admite prueba en contrario de la empresa', 'Falso: es una presunción legal que se desvirtúa con prueba de autonomía.'),
     ('debe declararse el contrato, porque recibir instrucciones sobre las direcciones de entrega ya demuestra subordinación continuada', 'Indicar dónde entregar es coordinación propia de cualquier contrato; no es poder de dar órdenes sobre modo y tiempo.'),
     ('la demanda es improcedente, porque el reparto de mercancía es un oficio que la ley excluye expresamente del contrato de trabajo', 'No existe esa exclusión: lo decisivo es la subordinación, no el oficio.')],
    'CST, arts. 23 y 24', lib='CST', d=3, b=5, f='contrastado', r='La presunción se cae cuando el contratante prueba autonomía real.'),

   MQ('M44q07', 'En Cúcuta, Liliana Rojas firmó con el municipio catorce contratos de prestación de servicios seguidos durante cuatro años como auxiliar de archivo. Cumplía horario de oficina, recibía órdenes de la jefe de talento humano y hacía las mismas tareas que el personal de planta. En una conciliación con la alcaldía, su apoderado pide que se acuerde su «vinculación inmediata a la planta en carrera administrativa» y el pago de prestaciones. El procurador judicial debe orientar la fórmula.',
    'De acuerdo con la sentencia C-154 de 1997, el art. 32, num. 3, de la Ley 80 de 1993 y el art. 125 de la Constitución, el procurador judicial debe advertir que',
    ('pueden discutirse las prestaciones si se prueba subordinación, pero no puede pactarse el ingreso a carrera, que exige mérito', 'Correcto. El contrato realidad da derecho a las prestaciones; la carrera se gana por concurso (CP art. 125).'),
    [('nada puede reclamarse, porque la Ley 80 dispone que los contratos de prestación de servicios en ningún caso generan relación laboral', 'La C-154 de 1997 condicionó esa regla: salvo que se acredite la relación laboral subordinada.'),
     ('procede acordar la vinculación en carrera, porque el contrato realidad convierte al contratista en empleado público con derechos de carrera', 'El contrato realidad no sustituye el mérito como vía de ingreso a la carrera.'),
     ('debe pactarse una indemnización de 180 días, porque la renovación sucesiva de contratos genera estabilidad laboral reforzada para el contratista', 'Mezcla figuras: los 180 días son de la Ley 361 para la discapacidad, no por la renovación de contratos.')],
    'Corte Constitucional, C-154 de 1997; Ley 80 de 1993, art. 32, num. 3; Constitución, art. 125', lib='JLAB', d=3, b=5, f='mejor', r='Contrato realidad sí da prestaciones; no da carrera administrativa.'),

   MQ('M44q08', 'En Valledupar, Jairo Mendoza fue despedido sin justa causa el 15 de marzo de 2023; la indemnización se hizo exigible ese día. También reclama el salario de mayo de 2022, que debía pagarse el 31 de mayo de 2022. El 10 de febrero de 2026 la empresa recibió su escrito en el que reclama «la indemnización por despido injusto, por $9.200.000». Demandó el 9 de noviembre de 2026. La empresa propone la excepción de prescripción y el procurador judicial conceptúa.',
    'De acuerdo con el art. 488 del CST, modificado por la Ley 2466 de 2025, y el art. 151 del CPTSS, el procurador judicial debe conceptuar que',
    ('prescribió el salario de mayo de 2022, pero no la indemnización, porque el reclamo escrito la interrumpió a tiempo', 'Correcto. El salario prescribió el 31 de mayo de 2025; la indemnización vencía en marzo de 2026 y el reclamo de febrero abrió un nuevo lapso de tres años.'),
    [('ninguna acreencia prescribió, porque la prescripción de todos los derechos se cuenta desde la terminación del contrato de trabajo', 'Cada acreencia prescribe desde su propia exigibilidad, no desde la terminación.'),
     ('prescribieron las dos, porque la demanda se presentó más de tres años después del despido y el reclamo escrito no interrumpe términos', 'El reclamo escrito sobre un derecho determinado sí interrumpe, por un lapso igual.'),
     ('no prescribió ninguna, porque el reclamo del 10 de febrero de 2026 interrumpió el término de todas las acreencias del contrato', 'El reclamo solo interrumpe el derecho determinado que reclama y, además, el salario ya había prescrito.')],
    'CST, art. 488 (mod. Ley 2466 de 2025, art. 62); CPTSS, art. 151', lib='CPTSS', d=3, b=4, f='calculo', r='Cada acreencia, su exigibilidad; el reclamo escrito interrumpe solo lo que determina y solo si llega a tiempo.'),

   MQ('M44q09', 'En Riohacha, a Delia Epiayú le terminaron el contrato el 20 de febrero de 2023 y desde ese día eran exigibles las acreencias que reclama. El 2 de febrero de 2026 radicó solicitud de conciliación ante el procurador judicial para asuntos laborales; la audiencia terminó sin acuerdo y la constancia se expidió el 6 de marzo de 2026. Demandó el 18 de marzo de 2026. La empresa dice que todo prescribió el 20 de febrero de 2026. No hubo reclamo escrito previo.',
    'De acuerdo con el art. 488 del CST, el art. 151 del CPTSS y el art. 56 de la Ley 2220 de 2022, el procurador judicial debe conceptuar que la demanda',
    ('se presentó a tiempo, porque la solicitud suspendió la prescripción con 18 días pendientes, que vencían el 24 de marzo', 'Correcto. Suspensión del 2 de febrero al 6 de marzo; los 18 días restantes vencen el 24 de marzo de 2026.'),
    [('es extemporánea, porque la conciliación laboral no es requisito de procedibilidad y por eso su solicitud no afecta la prescripción', 'Que no sea obligatoria no le quita el efecto suspensivo del art. 56, que es general.'),
     ('se presentó a tiempo, porque la solicitud de conciliación interrumpe la prescripción y desde la constancia corren tres años nuevos', 'Misma conclusión, razón equivocada: la solicitud suspende, no interrumpe; no reinicia el término.'),
     ('es extemporánea, porque la suspensión solo opera si la solicitud se presenta con más de tres meses de anticipación al vencimiento', 'Esa condición no existe en la ley.')],
    'CST, art. 488; CPTSS, art. 151; Ley 2220 de 2022, art. 56', lib='L2220', d=3, b=4, f='calculo', r='La solicitud de conciliación suspende (no interrumpe) la prescripción, una sola vez.'),

   MQ('M44q10', 'En Tunja, una cadena de droguerías despidió a la auxiliar Yesenia Cárdenas, con contrato a término indefinido, alegando que tomó dinero de la caja. Tres semanas antes ella había entregado a su jefe el resultado de la prueba de embarazo, como consta en un correo. La empresa no pidió permiso al inspector del trabajo y en el proceso ordinario aporta un video que, según dice, prueba la justa causa. El procurador judicial interviene en la audiencia.',
    'De acuerdo con los arts. 239 y 240 del CST y la sentencia SU-075 de 2018, el procurador judicial debe solicitar que se declare',
    ('la ineficacia del despido, con reintegro, salarios dejados de percibir y 60 días de indemnización, por falta de permiso del inspector', 'Correcto. Con empleador enterado y contrato indefinido, el despido sin permiso es ineficaz aunque se alegue justa causa.'),
    [('válido el despido si el video prueba la justa causa, porque la autorización del inspector puede suplirse con la prueba en el juicio', 'La autorización es previa y la da el inspector; el juez no la sustituye después.'),
     ('válido el despido con pago de 60 días, porque la indemnización del art. 239 reemplaza el reintegro cuando el empleador alega justa causa', 'Con empleador enterado, la SU-075 ordena ineficacia y reintegro, además de la indemnización.'),
     ('la nulidad del despido solo si la trabajadora prueba que el motivo real fue el embarazo, porque la carga es de quien alega la discriminación', 'El despido durante el embarazo se presume por ese motivo (art. 239, num. 2).')],
    'CST, arts. 239 y 240; Corte Constitucional, SU-075 de 2018', lib='JLAB', d=3, b=5, f='mejor', r='Embarazo conocido + despido sin permiso del inspector = ineficacia, reintegro y 60 días.'),

   MQ('M44q11', 'Variante del caso de Tunja. Yesenia Cárdenas fue despedida el 3 de agosto de 2026 por el mismo hecho y sin permiso del inspector, pero ahora la prueba muestra que supo de su embarazo el 20 de agosto por un examen de laboratorio, y que ni ella ni la empresa lo sospechaban antes. Presentó tutela pidiendo el reintegro; el juez vincula al procurador judicial, que debe intervenir. La empresa reitera que hubo justa causa.',
    'De acuerdo con la sentencia SU-075 de 2018 y los arts. 239 y 240 del CST, la intervención del procurador judicial debe sostener que',
    ('no procede el reintegro por fuero, porque el empleador desconocía el embarazo; la justa causa se discute ante el juez laboral', 'Correcto. Sin conocimiento del empleador no hay estabilidad reforzada ni reintegro; la discusión sobre la justa causa va al juez ordinario.'),
    [('procede el reintegro, porque la presunción del art. 239 opera siempre que el despido ocurra durante el embarazo, lo sepa o no el empleador', 'La SU-075 exige conocimiento del empleador; sin él no hay protección reforzada.'),
     ('procede ordenar al empleador pagar la licencia de maternidad completa, porque así lo exige la regla vigente cuando hubo despido', 'La SU-075 abandonó esa regla de la SU-070 de 2013 para el empleador que no conocía el embarazo.'),
     ('procede el reintegro, porque el empleador debió pedir permiso al inspector en todo despido de una trabajadora en edad fértil', 'No existe esa exigencia general; el permiso protege a la trabajadora en embarazo conocido o posparto.')],
    'Corte Constitucional, SU-075 de 2018; CST, arts. 239 y 240', lib='JLAB', d=3, b=5, f='contrastado', r='Si el empleador no sabía del embarazo, no hay fuero de maternidad.'),

   MQ('M44q12', 'En Armenia, Fabián Correa, soldador, informó verbalmente a su jefe el 1 de septiembre de 2026 que su compañera permanente estaba embarazada y que no tenía empleo formal, pues vende empanadas en la calle; firmó la declaración jurada y el 20 de septiembre llevó el certificado médico. El 25 de septiembre la empresa lo despidió sin justa causa y sin permiso del inspector. El abogado de la empresa dice que la compañera sí trabaja y que la notificación debió ser escrita.',
    'De acuerdo con los arts. 239 y 240 del CST, modificados por la Ley 2141 de 2021, el procurador judicial debe conceptuar que',
    ('el trabajador estaba protegido, porque la notificación verbal es válida, la venta callejera no es empleo formal y aportó la prueba dentro del mes', 'Correcto. Se cumplen los presupuestos del fuero de paternidad; se requería autorización del inspector.'),
    [('no hay fuero, porque la prohibición protege solo a la trabajadora embarazada y el trabajador hombre carece de estabilidad reforzada', 'La Ley 2141 de 2021 creó el fuero de paternidad en el art. 239, num. 5.'),
     ('no hay fuero, porque la compañera desarrolla una actividad económica y la ley exige que carezca de cualquier ingreso propio', 'La ley exige que no tenga un empleo formal, no que carezca de todo ingreso.'),
     ('no hay fuero, porque la notificación al empleador debe hacerse por escrito y acompañada desde el inicio del certificado médico', 'La notificación puede ser verbal y el trabajador tiene un mes para aportar la prueba.')],
    'CST, arts. 239, num. 5, y 240, num. 1 (Ley 2141 de 2021)', lib='CST', d=3, b=4, f='quepasa', r='Fuero de paternidad: compañera embarazada sin empleo formal + notificación (verbal o escrita) + prueba en un mes.'),

   MQ('M44q13', 'En Yopal, una constructora vinculó a la topógrafa Mariela Suárez por un contrato de obra o labor para la pavimentación de una vía. En julio de 2026 ella informó por escrito su embarazo; en septiembre la empresa terminó el contrato diciendo que «su frente de trabajo concluyó», sin acudir al inspector del trabajo. Las actas de obra muestran que la pavimentación sigue y que contrataron a otro topógrafo. El procurador judicial interviene en la tutela.',
    'De acuerdo con la sentencia SU-075 de 2018 y los arts. 239 y 240 del CST, el procurador judicial debe solicitar',
    ('el pago de cotizaciones de la gestación y la renovación, porque la causa de la obra subsiste y no se acudió al inspector', 'Correcto. En obra o labor con embarazo conocido, sin ir al inspector: cotizaciones, renovación si subsisten las causas y posible sanción de 60 días.'),
    [('que se niegue el amparo, porque el contrato de obra termina por sí solo al concluir la labor y no exige ningún permiso previo', 'La SU-075 obliga al empleador a acudir al inspector antes de terminar la obra cuando conoce el embarazo.'),
     ('solo el pago de la indemnización de 60 días, porque en los contratos de obra la estabilidad reforzada no da lugar a la renovación', 'La renovación procede si se demuestra que las causas del contrato no desaparecieron, como aquí.'),
     ('la conversión del contrato en uno a término indefinido, porque toda terminación durante el embarazo transforma la modalidad contractual', 'Esa consecuencia no la prevé la ley ni la SU-075; la orden es renovar mientras subsistan las causas.')],
    'Corte Constitucional, SU-075 de 2018; CST, arts. 239 y 240', lib='JLAB', d=3, b=5, f='mejor', r='Obra o labor + embarazo conocido: inspector antes de terminar; si no, cotizaciones y renovación si la obra sigue.'),

   MQ('M44q14', 'En Funza, un operario de bodega con hernia discal tuvo cinco incapacidades en un año y recomendaciones médicas de no levantar más de 10 kg, que la empresa conocía y cumplía reasignándolo. En octubre de 2026 lo despidieron «sin justa causa» pagando la indemnización del art. 64 del CST, sin permiso de la oficina de Trabajo. No tiene calificación de pérdida de capacidad laboral. En el proceso, la empresa dice que sin calificación no hay protección. El procurador judicial conceptúa.',
    'De acuerdo con el art. 26 de la Ley 361 de 1997 y las sentencias C-531 de 2000, SU-049 de 2017 y SU-087 de 2022, el procurador judicial debe conceptuar que',
    ('el despido carece de efecto, porque su salud conocida dificultaba la labor, no se exige calificación y faltó autorización de Trabajo', 'Correcto. Se presume discriminatorio; proceden reintegro y la indemnización de 180 días.'),
    [('el despido es válido, porque la protección solo cubre a quienes tienen una pérdida de capacidad calificada como moderada, severa o profunda', 'La SU-049 de 2017 y la SU-087 de 2022 rechazaron ese requisito.'),
     ('el despido es válido, porque pagar la indemnización del art. 64 del CST suple la autorización previa de la autoridad del trabajo', 'La indemnización por despido sin justa causa no reemplaza el permiso ni desvirtúa la presunción.'),
     ('solo procede la indemnización de 180 días, porque la C-531 de 2000 excluyó el reintegro cuando el empleador pagó la indemnización', 'La C-531 dijo lo contrario: el despido sin autorización carece de todo efecto jurídico.')],
    'Ley 361 de 1997, art. 26; Corte Constitucional, C-531 de 2000, SU-049 de 2017 y SU-087 de 2022', lib='L361', d=3, b=5, f='mejor', r='Salud conocida que dificulta la labor + despido sin permiso = ineficacia, reintegro y 180 días, sin calificación.'),

   MQ('M44q15', 'En Popayán, el hospital departamental contrató por prestación de servicios, durante tres años seguidos, a Edilma Muñoz como auxiliar de facturación. En marzo de 2026 le diagnosticaron un cáncer de mama y tuvo varias incapacidades, que informó a su supervisora. En junio no le renovaron el contrato, aunque la necesidad del servicio sigue y la plaza se cubrió con otra contratista. No hay prueba de horario ni de órdenes. El procurador judicial interviene en la tutela.',
    'De acuerdo con la sentencia SU-049 de 2017 y el art. 26 de la Ley 361 de 1997, el procurador judicial debe sostener que la contratista',
    ('tiene estabilidad ocupacional reforzada aun sin probar subordinación, y procede la renovación del contrato con la indemnización de 180 días', 'Correcto. La SU-049 extendió la protección a los contratos de prestación de servicios, con la indemnización del art. 26.'),
    [('carece de protección, porque la estabilidad reforzada del art. 26 solo ampara a quienes tienen un contrato de trabajo subordinado', 'La SU-049 de 2017 la extendió a los contratistas de prestación de servicios.'),
     ('solo podría reclamar si demuestra primero un contrato realidad, porque sin subordinación no existe ningún deber de renovar', 'La protección se funda en la Constitución y no exige probar contrato realidad.'),
     ('debe esperar a una calificación de pérdida de capacidad superior al 50 %, porque solo así se acredita la debilidad manifiesta', 'No se exige calificación; basta la afectación de salud que dificulte sustancialmente el trabajo.')],
    'Corte Constitucional, SU-049 de 2017; Ley 361 de 1997, art. 26', lib='JLAB', d=3, b=5, f='mejor', r='La estabilidad por salud también cubre al contratista de prestación de servicios.'),

   MQ('M44q16', 'En Barranquilla, una asesora de un centro de llamadas con diagnóstico de depresión mayor, conocido por la empresa por sus incapacidades, firmó una carta de renuncia redactada por talento humano. Mensajes de chat prueban que su jefe le escribió: «si no renuncia, la sacamos con mala referencia». La empresa sostiene que la renuncia firmada cierra cualquier discusión. En el proceso ordinario, el procurador judicial debe conceptuar.',
    'De acuerdo con el art. 59 del CST, adicionado por la Ley 2466 de 2025, el art. 26 de la Ley 361 de 1997 y la sentencia SU-087 de 2022, el procurador judicial debe conceptuar que',
    ('la terminación no fue libre: equivale a un despido sin autorización de una trabajadora con salud afectada y conocida', 'Correcto. La presión probada vicia la renuncia; la ley prohíbe presionarla por salud mental y opera la protección de la SU-087.'),
    [('la renuncia firmada es válida, porque el documento lleva la firma de la trabajadora y las amenazas de un jefe no se atribuyen a la empresa', 'El jefe actuó como representante del empleador y la presión está probada; la firma no sanea el vicio.'),
     ('no hay protección, porque la estabilidad reforzada ampara solo afecciones físicas que impidan levantar peso o desplazarse', 'La protección cubre condiciones de salud que dificulten el trabajo, y la ley nombra la salud mental.'),
     ('la conducta solo genera una multa del Ministerio del Trabajo, porque la prohibición del art. 59 no afecta la validez de la terminación', 'La sanción administrativa no excluye la ineficacia de un despido discriminatorio ante el juez.')],
    'CST, art. 59, num. 15 (Ley 2466 de 2025, art. 17); Ley 361 de 1997, art. 26; SU-087 de 2022', lib='L2466', d=3, b=5, f='mejor', r='Renuncia presionada a una trabajadora enferma = despido discriminatorio presunto.'),

   MQ('M44q17', 'En Medellín, Gustavo Arango, de 63 años, solicitó conciliar con Colpensiones el reconocimiento de su pensión de vejez. La historia laboral, que la entidad no discute, registra 1.340 semanas, y su ingreso base de liquidación es igual al salario mínimo. El apoderado de Colpensiones propone reconocerla «en el 90 % del salario mínimo, como concesión de ambas partes para evitar el proceso». El afiliado, cansado de esperar, quiere aceptar. Asisten el procurador judicial y ambos apoderados.',
    'De acuerdo con los arts. 48 y 53 de la Constitución y el art. 33 de la Ley 100 de 1993, el procurador judicial debe',
    ('no avalar esa cuantía, porque con los requisitos cumplidos el derecho es cierto y ninguna pensión puede ser menor al mínimo', 'Correcto. Edad y semanas no discutidas: derecho cierto; además el art. 48 prohíbe pensiones inferiores al mínimo.'),
    [('avalar el acuerdo, porque el afiliado lo acepta libremente y la conciliación supone concesiones recíprocas sobre lo pedido', 'No hay concesión posible sobre un derecho cierto ni sobre el mínimo constitucional.'),
     ('avalar el acuerdo, porque al ser una entidad pública solo debe verificar que no se afecte el patrimonio público ni el interés general', 'El patrimonio público importa, pero no autoriza a desconocer derechos ciertos ni el art. 48.'),
     ('suspender la audiencia hasta que el afiliado complete 1.300 semanas, porque la conciliación pensional exige el número de semanas de 2015', 'Las 1.340 semanas ya superan las 1.300; el dato está en el caso.')],
    'Constitución, arts. 48 y 53; Ley 100 de 1993, art. 33', lib='CP', d=3, b=5, f='mejor', r='Pensión con requisitos cumplidos: derecho cierto; nunca por debajo del mínimo.'),

   MQ('M44q18', 'En Zipaquirá, Humberto León, nacido el 10 de mayo de 1964 y afiliado al régimen de prima media, cumplió 62 años el 10 de mayo de 2026 con 1.290 semanas cotizadas y siguió cotizando sin interrupción. El 16 de junio de 2026 se celebra la audiencia de conciliación en la que pide a Colpensiones el reconocimiento de la pensión «desde el día de su cumpleaños». La entidad ofrece reconocerla cuando complete los requisitos. El procurador judicial analiza la fórmula.',
    'De acuerdo con el art. 33 de la Ley 100 de 1993, modificado por la Ley 797 de 2003, el procurador judicial debe advertir que',
    ('el derecho aún no se causó, porque le faltan 10 semanas (70 días) desde su cumpleaños, que completará a mediados de julio', 'Correcto. Exige 1.300 semanas; semana = 7 días calendario (par. 2); 10 semanas = 70 días.'),
    [('el derecho se causó el 10 de mayo, porque para los hombres basta con 62 años de edad y 1.000 semanas cotizadas en cualquier tiempo', 'Las 1.000 semanas eran el punto de partida; desde 2015 se exigen 1.300.'),
     ('el derecho se causó a los 60 años, porque la edad de los hombres solo subió a 62 para quienes empezaron a cotizar después de 2014', 'El aumento a 62 años rige desde el 1 de enero de 2014 para todos.'),
     ('el derecho se causó el 10 de mayo, porque las 10 semanas faltantes pueden compensarse con la mesada que Colpensiones dejaría de pagar', 'Los requisitos no se negocian ni se compensan (CP art. 48).')],
    'Ley 100 de 1993, art. 33 (mod. Ley 797 de 2003, art. 9), par. 2; Constitución, art. 48', lib='L100', d=3, b=4, f='calculo', r='Hombre: 62 años y 1.300 semanas; semana = 7 días calendario.'),

   MQ('M44q19', 'En Garzón, a Leonor Trujillo le calificaron una pérdida de capacidad laboral del 54 % por enfermedad común, con fecha de estructuración del 15 de marzo de 2024. En los tres años anteriores a esa fecha cotizó 40 semanas; en toda su vida laboral, 1.000 semanas. Colpensiones negó la pensión de invalidez por no tener 50 semanas en los últimos tres años y porque su «fidelidad» al sistema es baja. En la conciliación, el procurador judicial debe analizar la negativa.',
    'De acuerdo con los arts. 38 y 39 de la Ley 100 de 1993, modificado este por la Ley 860 de 2003, el procurador judicial debe advertir que la afiliada',
    ('tiene derecho, porque ya cotizó más del 75 % de las 1.300 semanas de la vejez y entonces le bastan 25 semanas en los últimos tres años', 'Correcto. Par. 2 del art. 39: 975 semanas (75 % de 1.300) habilitan el requisito reducido de 25 semanas.'),
    [('no tiene derecho, porque la regla general de 50 semanas en los tres años anteriores a la estructuración no admite excepciones', 'El par. 2 del art. 39 es justamente la excepción.'),
     ('no tiene derecho, porque además de las semanas debe acreditar una fidelidad de cotización del 20 % desde los 20 años de edad', 'El requisito de fidelidad fue declarado inexequible.'),
     ('no tiene derecho, porque la pensión de invalidez exige una pérdida de capacidad laboral igual o superior al 66 % por enfermedad', 'El umbral legal es el 50 % (art. 38).')],
    'Ley 100 de 1993, arts. 38 y 39 (mod. Ley 860 de 2003, art. 1), par. 2', lib='L100', d=3, b=4, f='calculo', r='Con el 75 % de las semanas de vejez, la invalidez pide solo 25 semanas en tres años.'),

   MQ('M44q20', 'Variante en Garzón. Brayan Trujillo, de 19 años, sufrió un accidente de tránsito el 2 de agosto de 2024 que le causó una pérdida de capacidad laboral del 55 %. Empezó a trabajar a los 18 y cotizó 30 semanas en el año anterior al accidente; en total, 30 semanas. El fondo le niega la pensión de invalidez porque «no reúne 50 semanas en tres años». El procurador judicial interviene en el proceso.',
    'De acuerdo con el art. 39 de la Ley 100 de 1993, modificado por la Ley 860 de 2003, el procurador judicial debe conceptuar que el afiliado',
    ('tiene derecho, porque como menor de 20 años solo debía acreditar 26 semanas en el año inmediatamente anterior al hecho causante', 'Correcto. Par. 1 del art. 39 (condicionalmente exequible).'),
    [('no tiene derecho, porque las 30 semanas no alcanzan las 50 exigidas en los tres años anteriores al accidente', 'Aplica la regla general donde rige la excepción del par. 1.'),
     ('tiene derecho, porque cotizó el 75 % de las semanas mínimas para la vejez y entonces le bastan 25 en tres años', 'Misma conclusión, razón equivocada: 30 semanas no son el 75 % de 1.300.'),
     ('no tiene derecho, porque la invalidez causada por accidente de tránsito se paga por el seguro obligatorio y no por el fondo', 'Mezcla regímenes: el art. 39 regula expresamente la invalidez por accidente.')],
    'Ley 100 de 1993, art. 39 (mod. Ley 860 de 2003, art. 1), par. 1', lib='L100', d=3, b=4, f='contrastado', r='Menor de 20 años: 26 semanas en el último año.'),

   MQ('M44q21', 'En Florencia murió el 5 de junio de 2024 un pensionado por vejez. Se casó con Rosa en 1990, convivió con ella hasta 2010 y desde entonces estaban separados de hecho, sin liquidar la sociedad conyugal. Desde 2015 hasta su muerte convivió con Marta. Ambas, mayores de 30 años, reclaman la pensión de sobrevivientes; el fondo se la reconoció completa a Rosa «por ser la esposa». En el proceso, el procurador judicial conceptúa.',
    'De acuerdo con el art. 47 de la Ley 100 de 1993, modificado por la Ley 797 de 2003, el procurador judicial debe conceptuar que la pensión',
    ('se divide: a Marta una cuota proporcional a sus nueve años de convivencia y el resto a Rosa, con sociedad conyugal vigente', 'Correcto. Es la regla de la unión conyugal vigente con separación de hecho (declarada exequible en la C-336 de 2014).'),
    [('corresponde entera a Rosa, porque el vínculo matrimonial vigente prevalece sobre cualquier convivencia posterior del pensionado', 'El art. 47 reconoce una cuota a la compañera con más de cinco años de convivencia.'),
     ('corresponde entera a Marta, porque solo ella acredita los cinco años de convivencia inmediatamente anteriores a la muerte', 'La ley asigna la otra cuota a la cónyuge con sociedad conyugal vigente.'),
     ('se divide por partes iguales, porque cuando hay dos beneficiarias la ley ordena repartir la mesada en mitades sin otro criterio', 'La cuota de la compañera es proporcional al tiempo convivido, no por mitades.')],
    'Ley 100 de 1993, art. 47, lit. a (mod. Ley 797 de 2003, art. 13); Corte Constitucional, C-336 de 2014', lib='L100', d=3, b=4, f='quepasa', r='Separación de hecho con sociedad conyugal vigente: cuota proporcional a la compañera y el resto a la cónyuge.'),

   MQ('M44q22', 'En Sogamoso murió en 2024 un pensionado que, durante sus últimos seis años, repartió su vida entre la casa de su esposa Clara, con quien nunca se separó, y la de su compañera Inés, con quien pasaba la mitad de la semana; ambas lo cuidaron y tienen más de 30 años. El fondo reconoció la pensión solo a Clara citando el texto del art. 47: «en caso de convivencia simultánea… la beneficiaria será la esposa». El procurador judicial conceptúa en el proceso.',
    'De acuerdo con el art. 47 de la Ley 100 de 1993 y la sentencia C-1035 de 2008, el procurador judicial debe conceptuar que',
    ('ambas son beneficiarias, porque la Corte condicionó la norma y la pensión se divide en proporción al tiempo convivido', 'Correcto. La C-1035 de 2008 declaró la expresión condicionalmente exequible.'),
    [('solo Clara es beneficiaria, porque el texto legal es claro y en caso de convivencia simultánea la pensión corresponde a la esposa', 'Lee el texto sin el condicionamiento de la Corte, que es obligatorio.'),
     ('solo Inés es beneficiaria, porque la convivencia simultánea demuestra que el matrimonio ya no tenía vida en común efectiva', 'El caso prueba que el matrimonio seguía vigente y con convivencia.'),
     ('ninguna es beneficiaria, porque la convivencia simultánea impide acreditar los cinco años continuos que exige la ley', 'Cada una acreditó convivencia en los últimos seis años; la ley y la Corte prevén justamente este supuesto.')],
    'Ley 100 de 1993, art. 47 (mod. Ley 797 de 2003, art. 13); Corte Constitucional, C-1035 de 2008', lib='L100', d=3, b=4, f='contrastado', r='Convivencia simultánea: cónyuge y compañera, en proporción al tiempo convivido.'),

   MQ('M44q23', 'En Turbo murió el 10 de octubre de 2024, en un accidente, Óscar Mosquera, afiliado (no pensionado) que había cotizado 52 semanas en los tres años anteriores a su muerte y apenas 300 en toda su vida. Convivió siete años con Yuliana, de 27 años, con quien no tuvo hijos. El fondo niega la pensión por «falta de fidelidad al sistema» y, en subsidio, sostiene que sería vitalicia solo si Yuliana tuviera hijos. El procurador judicial conceptúa.',
    'De acuerdo con los arts. 46 y 47 de la Ley 100 de 1993, modificados por la Ley 797 de 2003, el procurador judicial debe conceptuar que Yuliana',
    ('tiene derecho a una pensión temporal de hasta 20 años, pues él tenía 50 semanas en tres años y ella es menor de 30 sin hijos', 'Correcto. Requisito del art. 46 cumplido (fidelidad inexequible, C-556 de 2009) y beneficiaria del lit. b del art. 47.'),
    [('no tiene derecho, porque el causante solo cotizó 300 semanas en su vida y no acreditó la fidelidad mínima exigida por la ley', 'La fidelidad fue declarada inexequible (C-556 de 2009).'),
     ('tiene derecho a una pensión vitalicia, porque la convivencia de siete años supera los cinco exigidos para cualquier beneficiario', 'La edad de la beneficiaria (menor de 30, sin hijos con el causante) determina la temporalidad.'),
     ('no tiene derecho, porque la pensión de sobrevivientes de un afiliado solo se causa si muere por enfermedad y no por accidente', 'El art. 46 no hace esa distinción.')],
    'Ley 100 de 1993, arts. 46 y 47, lit. b (mod. Ley 797 de 2003); Corte Constitucional, C-556 de 2009', lib='L100', d=3, b=4, f='quepasa', r='Afiliado: 50 semanas en tres años; menor de 30 sin hijos con él: pensión temporal.'),

   MQ('M44q24', 'El Juzgado Laboral del Circuito de Quibdó inadmitió la demanda de un grupo de corteros de madera contra un aserradero porque «no se acreditó el agotamiento de la conciliación prejudicial» y les dio cinco días para aportar la constancia. Los demandantes no conciliaron porque no quisieron. El procurador judicial adscrito al juzgado revisa el expediente y decide intervenir.',
    'De acuerdo con el art. 67, par. 1, de la Ley 2220 de 2022, la intervención del procurador judicial debe sostener que la inadmisión',
    ('es improcedente, porque en asuntos laborales la conciliación no es requisito de procedibilidad y su falta no impide tramitar la demanda', 'Correcto. Ley 2220, art. 67, par. 1.'),
    [('es procedente, porque toda demanda declarativa exige agotar antes la conciliación ante un operador autorizado por la ley', 'La regla laboral es expresa en sentido contrario.'),
     ('es procedente solo si la cuantía supera los 20 salarios mínimos, porque así lo exige la ley para los procesos ordinarios', 'Requisito inventado; la cuantía no cambia la regla.'),
     ('es improcedente, porque los trabajadores de la madera están exceptuados de conciliar por tratarse de una actividad rural', 'Misma conclusión, razón falsa: la excepción es para todo asunto laboral.')],
    'Ley 2220 de 2022, art. 67, par. 1', lib='L2220', d=2, b=3, f='quepasa', r='En lo laboral, la conciliación es voluntaria: no es requisito para demandar.'),

   MQ('M44q25', 'En Santa Marta, Rubén Vides concilió ante el inspector de trabajo en 2025 el pago de unas horas extra que la empresa discutía porque no había registro de jornada: recibió $2.500.000 y el acta fue firmada por las partes y el inspector. En 2026 demanda las mismas horas extra «porque eran más». La empresa propone cosa juzgada. Rubén alega que los derechos laborales son irrenunciables. El procurador judicial conceptúa.',
    'De acuerdo con el art. 64 de la Ley 2220 de 2022, el art. 15 del CST y el art. 53 de la Constitución, el procurador judicial debe conceptuar que',
    ('opera la cosa juzgada, porque el acta recae sobre un derecho que era incierto y discutible, y desde su firma tiene ese efecto y mérito ejecutivo', 'Correcto. El número de horas extra era discutido; la transacción fue válida.'),
    [('no opera la cosa juzgada, porque los derechos laborales son irrenunciables y cualquier acuerdo puede revisarse en un proceso posterior', 'La irrenunciabilidad protege los derechos ciertos; los inciertos sí se transigen con efecto de cosa juzgada.'),
     ('no opera la cosa juzgada, porque las actas ante inspectores de trabajo solo tienen valor si las aprueba después el juez laboral', 'El art. 64 no exige aprobación judicial; el acta produce efectos desde su firma.'),
     ('opera la cosa juzgada solo si el trabajador asistió con abogado, porque sin apoderado el acta laboral es nula de pleno derecho', 'Requisito no previsto para la validez del acta.')],
    'Ley 2220 de 2022, art. 64; CST, art. 15; Constitución, art. 53', lib='L2220', d=3, b=4, f='quepasa', r='Acta sobre derecho incierto: cosa juzgada y mérito ejecutivo.'),

   MQ('M44q26', 'En un municipio del Putumayo, a cuatro horas de Mocoa por río, no hay juez laboral, ni inspector de trabajo, ni agente del Ministerio Público en materia laboral, ni delegado de la Defensoría. Una cocinera de un restaurante quiere conciliar el pago de sus vacaciones. El personero llama al procurador judicial para asuntos laborales de Mocoa y le pregunta si puede atenderla él mismo.',
    'De acuerdo con el art. 13 de la Ley 2220 de 2022, ante la consulta de la trabajadora el procurador judicial debe responder que',
    ('el personero puede actuar como conciliador, porque sin operadores laborales en el municipio la ley lo habilita junto con los jueces', 'Correcto. Art. 13, inciso final.'),
    [('la trabajadora debe viajar a Mocoa, porque la conciliación laboral solo puede hacerse ante el agente del Ministerio Público del circuito', 'La ley prevé operadores subsidiarios en el municipio.'),
     ('puede conciliar ante un conciliador en equidad del municipio, porque es el operador natural de los conflictos laborales pequeños', 'El art. 13 no lo incluye entre los operadores en materia laboral.'),
     ('el personero puede actuar, pero el acta solo tendrá efectos cuando la apruebe el procurador judicial de Mocoa en una nueva audiencia', 'Agrega un trámite que la ley no exige; el acta produce efectos desde su firma.')],
    'Ley 2220 de 2022, arts. 13 y 64', lib='L2220', d=2, b=3, f='quien', r='Sin operadores laborales en el municipio: personero o juez civil o promiscuo municipal.'),

   MQ('M44q27', 'En Cartagena, una empresa portuaria no renovó el contrato a término fijo de tres estibadores afiliados a un sindicato recién fundado. En la audiencia de conciliación ante el procurador judicial, la empresa ofrece pagar a cada uno $12.000.000 y recontratarlos, con una cláusula según la cual «se desafiliarán del sindicato y no promoverán organizaciones en la empresa». Los trabajadores necesitan el empleo y aceptan.',
    'De acuerdo con el art. 53 de la Constitución, los Convenios 87 y 98 de la OIT (Leyes 26 y 27 de 1976) y el art. 23 del CST, modificado por la Ley 2466 de 2025, el procurador judicial debe',
    ('no avalar la cláusula de desafiliación, porque ningún acuerdo puede menoscabar la libertad sindical, y revisar lo demás', 'Correcto. El art. 53 prohíbe que los acuerdos menoscaben la libertad y los derechos de los trabajadores.'),
    [('avalar el acuerdo completo, porque los trabajadores pueden renunciar libremente a su afiliación sindical a cambio de un beneficio', 'Un acuerdo que condiciona el empleo a la desafiliación lesiona la libertad sindical.'),
     ('avalar el acuerdo, porque la libertad sindical es un derecho colectivo que solo puede defender el sindicato y no el procurador', 'El procurador defiende el orden jurídico y los derechos fundamentales de los trabajadores.'),
     ('declarar disuelto el sindicato, porque si sus afiliados aceptan desafiliarse la organización pierde el número mínimo de miembros', 'Competencia ajena y conclusión sin base: el conciliador no disuelve sindicatos.')],
    'Constitución, art. 53; Leyes 26 y 27 de 1976; CST, art. 23 (mod. Ley 2466 de 2025, art. 16)', lib='L2627', d=3, b=5, f='mejor', r='Ningún acuerdo puede comprar la renuncia a la libertad sindical.'),

   MQ('M44q28', 'En Leticia, una empresa de turismo obtuvo del inspector del trabajo la autorización para despedir a la guía Ana Ruiz por una falta grave cometida durante su embarazo, debidamente probada. La autorización quedó en firme cuando Ana ya había dado a luz, y la empresa le comunicó el despido al quinto día de su licencia de maternidad. Ana demanda; la empresa dice que, con autorización, el despido vale en cualquier momento. El procurador judicial conceptúa.',
    'De acuerdo con los arts. 239, 240 y 241 del CST, el procurador judicial debe conceptuar que el despido',
    ('no produce efecto, porque se comunicó durante la licencia, cuando debe conservarse el puesto aun con permiso del inspector', 'Correcto. El art. 241 es una regla especial que se suma a la autorización.'),
    [('es válido, porque la autorización del inspector levanta toda la protección de la maternidad y permite despedir en cualquier fecha', 'La autorización no permite comunicar el despido durante la licencia (art. 241).'),
     ('es válido, pero la empresa debe pagar la indemnización de 60 días porque el despido ocurrió dentro de las 18 semanas posteriores al parto', 'La indemnización de 60 días es para el despido sin autorización; aquí el problema es el momento de la comunicación.'),
     ('es válido, pero sus efectos se trasladan de forma automática al día siguiente a la terminación de la licencia de maternidad', 'La ley dice que el despido comunicado en ese periodo no produce efecto alguno; no lo difiere.')],
    'CST, arts. 239, 240 y 241', lib='CST', d=3, b=5, f='quepasa', r='Durante la licencia no se comunica despido, ni siquiera con autorización.'),
  ],
  [C('¿Sobre qué derechos laborales se puede conciliar?', 'Solo sobre los inciertos y discutibles; nunca sobre los ciertos e indiscutibles.', 'CP art. 53; CST art. 15; Ley 2220 arts. 7 y 89'),
   C('¿Qué valor tienen los convenios de la OIT ratificados?', 'Hacen parte de la legislación interna; si reconocen derechos humanos, prevalecen en el orden interno.', 'CP arts. 53 y 93; Leyes 26 y 27 de 1976'),
   C('¿Qué presume el art. 24 del CST?', 'Que toda relación de trabajo personal está regida por un contrato de trabajo; probada la prestación personal, el contratante debe desvirtuarla.', 'CST art. 24'),
   C('¿El contrato de prestación de servicios con el Estado puede ser contrato realidad?', 'Sí, si se acredita la relación laboral subordinada; pero no da ingreso a la carrera.', 'C-154 de 1997; CP art. 125'),
   C('¿Desde cuándo prescriben las acreencias laborales?', 'En tres años desde que cada obligación se hace exigible; el reclamo escrito determinado interrumpe por igual lapso.', 'CST art. 488 (Ley 2466); CPTSS art. 151'),
   C('¿Qué efecto tiene la solicitud de conciliación sobre la prescripción?', 'La suspende, una sola vez, hasta el acta, la constancia o los tres meses.', 'Ley 2220 art. 56'),
   C('¿Hasta cuándo se presume el despido por embarazo?', 'Durante el embarazo y las 18 semanas posteriores al parto.', 'CST art. 239, num. 2'),
   C('Embarazo conocido y despido sin permiso del inspector en contrato indefinido', 'Ineficacia, reintegro, pago de lo dejado de percibir e indemnización de 60 días.', 'CST arts. 239 y 240; SU-075 de 2018'),
   C('¿Cuándo se activa el fuero de paternidad?', 'Con la notificación (verbal o escrita) del embarazo de la compañera sin empleo formal y la declaración jurada; un mes para la prueba.', 'CST art. 239, num. 5 (Ley 2141 de 2021)'),
   C('Despido por salud sin autorización de la oficina de Trabajo', 'Carece de efecto; reintegro e indemnización de 180 días; no se exige calificación.', 'Ley 361 art. 26; C-531/00; SU-049/17; SU-087/22'),
   C('¿La conciliación laboral es requisito para demandar?', 'No.', 'Ley 2220 art. 67, par. 1'),
   C('Requisitos de la pensión de vejez del hombre', '62 años y 1.300 semanas; la semana son 7 días calendario.', 'Ley 100 art. 33'),
   C('Requisito de la pensión de invalidez y sus dos alivios', '50 semanas en tres años; 25 si ya tiene el 75 % de las de vejez; 26 en el último año si es menor de 20.', 'Ley 100 art. 39'),
   C('Convivencia simultánea en sobrevivientes', 'Cónyuge y compañera, en proporción al tiempo convivido.', 'Ley 100 art. 47; C-1035 de 2008')])

EX = {
'M44q01': '''**La regla.** El art. 53 de la Constitución da facultad para transigir y conciliar solo sobre **derechos inciertos y discutibles**; el CST declara irrenunciables los mínimos (arts. 13 y 14) y valida la transacción salvo sobre **derechos ciertos e indiscutibles** (art. 15). La Ley 2220 de 2022 repite la regla para lo laboral (art. 7) y cuenta al agente del Ministerio Público entre los operadores (art. 13).

**Interpretación.** El procurador analiza pretensión por pretensión. Un derecho es cierto cuando nació y su monto no se discute; la liquidación firmada por el propio empleador es la mejor prueba de certeza. La indemnización por despido depende de un hecho controvertido (la justa causa) y por eso es transigible.

**En este caso.** Las cesantías ($6.400.000) están reconocidas por la empresa: rebajarlas a $3.800.000 es renunciar a un derecho cierto. La indemnización, en cambio, depende del supuesto abandono, que el trabajador niega: sobre ella cabe una fórmula. El agente no avala la parte que lesiona el mínimo y deja constancia.

**Las trampas.** La asistencia con abogado y la voluntad de las partes no sanean la renuncia. Rechazar todo desconoce que lo incierto sí se concilia. Remitir al inspector es trasladar a otro un control que corresponde al propio conciliador.''',
'M44q02': '''**La regla.** Solo se concilia lo incierto y discutible (CP art. 53; CST art. 15; Ley 2220, art. 7). El art. 24 del CST presume el contrato de trabajo en toda relación de trabajo personal, pero es una presunción legal que admite prueba en contrario y opera en el proceso.

**Interpretación.** Cuando el empleador niega la existencia misma del contrato y la prueba es contradictoria, ninguna prestación es todavía cierta: depende de que un juez declare el contrato realidad. Ese es el terreno natural de la transacción. El procurador verifica entonces que el trabajador entienda lo que cede y que la suma no sea irrisoria frente al riesgo del proceso.

**En este caso.** El trabajador firmaba cuentas de cobro y admitió que a veces enviaba a un primo, lo que pone en duda incluso la prestación personal. Las fotos con uniforme son indicio, no prueba concluyente. La fórmula de $5.000.000 recae sobre derechos discutidos y puede avalarse.

**Las trampas.** La presunción no vuelve «cierto» un derecho cuya base fáctica se discute. Y la conciliación laboral no es requisito de procedibilidad (art. 67, par. 1): nadie puede condicionarla a desistir del juez.''',
'M44q03': '''**La regla.** «Los convenios internacionales del trabajo debidamente ratificados, hacen parte de la legislación interna» (CP art. 53, inc. 4). Los tratados ratificados que reconocen derechos humanos y prohíben su limitación en estados de excepción prevalecen en el orden interno (art. 93). El Convenio 87 fue aprobado por la Ley 26 de 1976 y el Convenio 98 por la Ley 27 de 1976.

**Interpretación.** Al hacer parte de la legislación interna, los convenios obligan a todos los destinatarios de las normas laborales, empleadores incluidos, sin necesidad de una ley que los «reglamente». La Ley 2466 de 2025 (art. 16) reforzó la regla en el propio CST: la subordinación no puede ser factor de discriminación por el ejercicio de la sindicalización.

**En este caso.** El concepto del procurador debe pedir que el juez aplique los convenios y examine la negativa de contratación como posible discriminación antisindical.

**Las trampas.** Llamar «recomendación» a un convenio ratificado confunde dos instrumentos distintos de la OIT. La fecha de ratificación anterior a 1991 no les quita fuerza. Y no hay base para limitarlos al sector público.''',
'M44q04': '''**La regla.** El art. 53 de la Constitución consagra la «situación más favorable al trabajador en caso de duda en la aplicación e interpretación de las fuentes formales de derecho». El art. 21 del CST establece que, en caso de conflicto o duda sobre la aplicación de normas vigentes de trabajo, prevalece la más favorable al trabajador.

**Interpretación.** La favorabilidad tiene dos caras: elegir entre dos normas aplicables y escoger entre dos interpretaciones razonables de una misma norma. La convención colectiva es fuente formal de derecho, de modo que una cláusula convencional ambigua se interpreta a favor del trabajador. Exige que ambas lecturas sean razonables; no autoriza a inventar un sentido que el texto no admite.

**En este caso.** «Edad escolar» puede leerse como edad de estar en el colegio (16 años lo es) o como asistencia a un colegio regular. Ambas lecturas son plausibles: el procurador conceptúa por la más favorable.

**Las trampas.** La carga de la prueba se refiere a hechos (que el hijo existe y estudia), no al sentido de una norma. La antigüedad de once años es dato de relleno.''',
'M44q05': '''**La regla.** Hay contrato de trabajo cuando concurren actividad personal, continuada subordinación y salario; reunidos, el contrato «no deja de serlo por razón del nombre que se le dé» (CST art. 23, con el literal b reformado por la Ley 2466 de 2025). Se presume que toda relación de trabajo personal está regida por un contrato de trabajo (art. 24). La primacía de la realidad es principio constitucional (CP art. 53) y legal (Ley 2466, art. 4).

**Interpretación.** El demandante prueba la prestación personal; probada esta, se presume el contrato y la demandada debe desvirtuarlo. Aquí, además, hay prueba directa de subordinación: hora de llegada, uniforme, rutas fijadas por un supervisor y permisos para faltar.

**En este caso.** El procurador pide declarar el contrato de trabajo y las consecuencias prestacionales. El contrato civil y las facturas son formas que ceden ante la realidad.

**Las trampas.** Que la moto sea del trabajador es un indicio aislado. La presunción no se limita al salario. Y la firma del contrato civil no tiene el poder de cambiar la naturaleza de la relación.''',
'M44q06': '''**La regla.** La presunción del art. 24 del CST es legal: admite prueba en contrario. La subordinación del art. 23 es la facultad de dar órdenes sobre el modo, el tiempo o la cantidad de trabajo e imponer reglamentos.

**Interpretación.** El contratante desvirtúa la presunción con prueba de autonomía real: el trabajador atiende varios clientes, fija su horario, cobra por resultado, contrata su propio personal y puede rechazar encargos sin sanción. Indicar las direcciones de entrega es coordinación propia de cualquier contrato de servicios.

**En este caso.** Con este cambio de hechos, la empresa probó lo que le correspondía. El procurador, que no es apoderado del trabajador, conceptúa que la presunción quedó desvirtuada: es el **caso contrastado** del anterior, y el hecho que cambia la solución es la prueba de autonomía.

**Las trampas.** Tratar la presunción como de derecho (sin prueba en contrario) es un error técnico. Ver subordinación en cualquier instrucción logística lleva a laboralizar todo contrato. Tampoco existe una exclusión legal de oficios.''',
'M44q07': '''**La regla.** La Ley 80 de 1993 (art. 32, num. 3) dispone que los contratos de prestación de servicios no generan relación laboral ni prestaciones; la Corte la declaró exequible «salvo que se acredite la existencia de una relación laboral subordinada» (C-154 de 1997). El ingreso a los empleos de carrera se hace por mérito (CP art. 125).

**Interpretación.** El contrato realidad con el Estado se prueba igual que con un particular: órdenes, horario, funciones permanentes iguales a las de planta. Su consecuencia es el pago de prestaciones y aportes. No convierte al contratista en empleado público de carrera, porque eso exigiría saltarse el concurso.

**En este caso.** Catorce contratos sucesivos, horario de oficina y órdenes de la jefe de talento humano son indicios fuertes de subordinación: la discusión sobre prestaciones es posible. La cláusula de ingreso a la planta en carrera no puede avalarse.

**Las trampas.** Leer la Ley 80 sin el condicionamiento de la C-154. Creer que el contrato realidad da carrera. Mezclar los 180 días de la Ley 361, que protegen la discapacidad, con la renovación de contratos.''',
'M44q08': '''**La regla.** Las acciones laborales prescriben en tres años contados desde que la respectiva obligación se hace exigible (CST art. 488, modificado por la Ley 2466 de 2025, art. 62; CPTSS art. 151). El simple reclamo escrito del trabajador, recibido por el empleador, sobre un derecho o prestación **debidamente determinado**, interrumpe la prescripción, pero solo por un lapso igual (art. 151).

**Interpretación.** Cada acreencia tiene su propia fecha de exigibilidad. El reclamo interrumpe solo el derecho que determina, y solo si llega antes de que el término se cumpla: no revive lo ya prescrito.

**Paso a paso.** Salario de mayo de 2022: exigible el 31 de mayo de 2022; prescribió el 31 de mayo de 2025, antes del reclamo. Indemnización: exigible el 15 de marzo de 2023; vencía en marzo de 2026. El reclamo del 10 de febrero de 2026 (antes del vencimiento, y sobre la indemnización con su monto) la interrumpió: corre un nuevo lapso de tres años, hasta febrero de 2029. La demanda del 9 de noviembre de 2026 llegó a tiempo para la indemnización.

**En este caso.** Prospera la excepción frente al salario de mayo de 2022 y no frente a la indemnización.

**Las trampas.** Contar todo desde la terminación; negar el efecto del reclamo; extender el reclamo a derechos que no menciona.''',
'M44q09': '''**La regla.** La prescripción laboral es de tres años desde la exigibilidad (CST art. 488; CPTSS art. 151). La presentación de la solicitud de conciliación extrajudicial en derecho **suspende** la prescripción hasta que se firme el acta, se expidan las constancias o venzan tres meses, lo que ocurra primero; la suspensión opera una sola vez (Ley 2220 de 2022, art. 56).

**Interpretación.** Suspender no es interrumpir: el tiempo corrido antes de la solicitud se conserva y, al cesar la suspensión, solo corre lo que faltaba. Que la conciliación laboral no sea requisito de procedibilidad no le quita a la solicitud este efecto, que la ley da a toda conciliación extrajudicial en derecho.

**Paso a paso.** Vencimiento original: 20 de febrero de 2026. Solicitud: 2 de febrero de 2026, cuando faltaban 18 días. Constancia: 6 de marzo de 2026 (menos de tres meses). Los 18 días corren desde el 6 de marzo y terminan el **24 de marzo de 2026** (martes). La demanda del 18 de marzo es oportuna.

**En este caso.** El procurador conceptúa que no prosperó la excepción de prescripción.

**Las trampas.** Decir que la solicitud «interrumpe» y reinicia tres años (misma conclusión, razón equivocada) o inventar condiciones de anticipación.''',
'M44q10': '''**La regla.** Ninguna trabajadora puede ser despedida por embarazo sin autorización previa del Ministerio del Trabajo que avale una justa causa (CST art. 239, num. 1); se presume el despido por embarazo si ocurre durante la gestación o las 18 semanas posteriores (num. 2); sin autorización, se debe una indemnización de 60 días (num. 3). La autorización la da el inspector, oyendo a la trabajadora (art. 240).

**Interpretación.** La SU-075 de 2018 fijó que, si el empleador conocía el embarazo y el contrato es indefinido, el despido sin autorización es **ineficaz** y proceden el reintegro y el pago de lo dejado de percibir. La justa causa no se discute después ante el juez como sustituto del permiso: debía someterse antes al inspector.

**En este caso.** El correo prueba que la empresa sabía del embarazo; no pidió permiso. El procurador pide la ineficacia, el reintegro, los salarios y prestaciones dejados de percibir y los 60 días.

**Las trampas.** Creer que el video presentado en el juicio suple la autorización; que la indemnización reemplaza el reintegro; o que la trabajadora debe probar el móvil discriminatorio, que la ley presume.''',
'M44q11': '''**La regla.** La SU-075 de 2018 unificó que, cuando el empleador **no conocía** el embarazo al momento del despido, no hay lugar a la estabilidad laboral reforzada, aunque se alegue una justa causa: no se ordena reintegro ni el pago de la licencia por el empleador, y la discusión sobre la justa causa corresponde al juez ordinario laboral. La trabajadora puede cotizar como independiente con su liquidación para acceder a la licencia.

**Interpretación.** La protección reforzada responde a la discriminación; sin conocimiento del embarazo no puede haber despido motivado por él. Si hay duda sobre el conocimiento, opera la presunción del art. 239, con derecho de defensa del empleador; aquí no hay duda, porque la propia trabajadora lo supo diecisiete días después.

**En este caso.** Es el **caso contrastado** del anterior: el único hecho que cambia es el conocimiento del empleador, y cambia la solución. El procurador sostiene que la tutela no procede para el reintegro por fuero.

**Las trampas.** Aplicar la presunción sin atender a la prueba de desconocimiento; revivir la regla de la SU-070 de 2013 que la SU-075 abandonó; inventar un permiso para toda trabajadora en edad fértil.''',
'M44q12': '''**La regla.** La Ley 2141 de 2021 adicionó el num. 5 al art. 239 del CST: se prohíbe despedir al trabajador cuya cónyuge, pareja o compañera esté embarazada o dentro de las 18 semanas posteriores al parto **y no tenga un empleo formal**. La prohibición se activa con la notificación al empleador y una declaración, bajo juramento, de que ella carece de empleo; la notificación puede ser **verbal o escrita** y hay **un mes** para aportar la prueba. Se requiere la autorización del inspector (art. 240, num. 1) y, sin ella, procede la indemnización de 60 días (art. 239, num. 3).

**Interpretación.** «Empleo formal» no equivale a «cualquier ingreso»: la venta callejera informal no excluye la protección. La ley quiso amparar al hogar que depende del único empleo formal.

**En este caso.** Notificación verbal del 1 de septiembre, declaración jurada, certificado aportado el 20 (dentro del mes) y despido del 25 sin permiso: el trabajador estaba protegido.

**Las trampas.** Negar el fuero por ser hombre; exigir notificación escrita o la prueba desde el primer día; confundir informalidad con empleo formal.''',
'M44q13': '''**La regla.** La SU-075 de 2018 fijó para el contrato de **obra o labor** con embarazo conocido: el empleador debe acudir al inspector antes de que concluya la obra; si el inspector considera que subsisten las causas, el contrato se extiende al menos por el embarazo y las 18 semanas posteriores. Si el empleador no acude al inspector, el juez de tutela ordena reconocer las cotizaciones durante la gestación, la renovación procede si se demuestra que las causas del contrato no desaparecieron y puede imponerse la sanción de 60 días.

**Interpretación.** La terminación por «fin de la obra» se verifica con la obra real, no con la etiqueta que el empleador le pone a un frente. Si la labor sigue y se contrató a un reemplazo, las causas subsisten.

**En este caso.** Embarazo informado por escrito, terminación sin inspector, obra en curso y otro topógrafo contratado: el procurador pide cotizaciones, renovación y la sanción del art. 239.

**Las trampas.** Creer que el contrato de obra termina sin control cuando hay embarazo conocido; reducir todo a los 60 días; o pedir una conversión a término indefinido que ninguna regla prevé.''',
'M44q14': '''**La regla.** Ninguna persona en situación de discapacidad puede ser despedida por esa razón sin autorización de la oficina de Trabajo; sin ella hay indemnización de 180 días (Ley 361 de 1997, art. 26). La C-531 de 2000 añadió que ese despido **carece de todo efecto jurídico**. La SU-049 de 2017 y la SU-087 de 2022 precisaron que basta una condición de salud que impida o dificulte significativamente el trabajo, conocida por el empleador, sin necesidad de calificación de pérdida de capacidad.

**Interpretación.** El impacto en el trabajo se prueba, entre otras formas, con incapacidades recurrentes o recomendaciones médicas. Probados esos supuestos, el despido se presume motivado por la salud y el empleador debe demostrar una causa objetiva.

**En este caso.** Cinco incapacidades, restricción de carga conocida y reubicación: la empresa sabía. Despidió sin justa causa y sin permiso. El pago del art. 64 del CST no desvirtúa la presunción. Proceden ineficacia, reintegro y 180 días.

**Las trampas.** Exigir calificación «moderada, severa o profunda» (rechazado por la SU-049); creer que la indemnización ordinaria reemplaza el permiso; leer la C-531 al revés.''',
'M44q15': '''**La regla.** La SU-049 de 2017 unificó que la estabilidad ocupacional reforzada protege a quien tiene una afectación de salud que le impide o dificulta sustancialmente trabajar, **también en contratos de prestación de servicios**, aunque no haya subordinación, porque se funda directamente en la Constitución. Su violación da lugar a la indemnización de 180 días del art. 26 de la Ley 361, y en el caso decidido la Corte ordenó renovar el contrato.

**Interpretación.** El presupuesto no es el contrato laboral sino la debilidad manifiesta conocida por el contratante y la falta de una causa objetiva para no renovar. Si la necesidad del servicio continúa y se contrata a otra persona, la no renovación se presume ligada a la enfermedad.

**En este caso.** Diagnóstico de cáncer, incapacidades informadas, plaza cubierta con otra contratista: procede la protección aunque no haya prueba de horario ni de órdenes.

**Las trampas.** Exigir primero un contrato realidad (la protección no lo requiere); limitar el art. 26 al contrato de trabajo; exigir calificación de invalidez.''',
'M44q16': '''**La regla.** La Ley 2466 de 2025 (art. 17) adicionó al art. 59 del CST la prohibición de «despedir o presionar la renuncia de las personas trabajadoras por razones de carácter de enfermedad o afectaciones a la salud mental» (num. 15), y su art. 16 prohibió que la subordinación sea factor de discriminación por condiciones sobrevinientes de salud. La SU-087 de 2022 presume discriminatorio el despido de quien tiene una condición de salud conocida que dificulta su trabajo.

**Interpretación.** Una renuncia obtenida con amenaza no es un acto libre del trabajador: es una terminación por iniciativa del empleador con apariencia de renuncia. Si la trabajadora tenía una condición de salud conocida, esa terminación se analiza como despido sin autorización.

**En este caso.** Los chats prueban la presión y la empresa conocía la depresión por las incapacidades. El procurador conceptúa que la renuncia está viciada y que opera la protección reforzada.

**Las trampas.** Dar valor absoluto a la firma; reducir la estabilidad a dolencias físicas; creer que la única consecuencia es una multa administrativa.''',
'M44q17': '''**La regla.** Para pensionarse se requiere la edad y las semanas de ley; los requisitos y beneficios son los de las leyes del sistema, y **ninguna pensión puede ser inferior al salario mínimo legal mensual vigente**, salvo las excepciones legales para personas de escasos recursos (CP art. 48, AL 01 de 2005). El hombre se pensiona con 62 años y 1.300 semanas (Ley 100, art. 33). Solo se concilia lo incierto (CP art. 53).

**Interpretación.** Cuando la entidad no discute la historia laboral y el afiliado cumple edad y semanas, la pensión es un derecho cierto. La conciliación puede versar sobre aspectos realmente discutibles, pero no sobre el monto mínimo constitucional.

**En este caso.** 63 años y 1.340 semanas no discutidas: derecho cierto. Una mesada del 90 % del mínimo viola el art. 48. El agente no avala esa cuantía, aunque el afiliado, por cansancio, quiera aceptar; deja constancia y puede proponer que se reconozca en el mínimo.

**Las trampas.** Confundir «concesiones recíprocas» con renuncia de mínimos; invocar el patrimonio público para justificar una ilegalidad; hacer mal la cuenta de semanas.''',
'M44q18': '''**La regla.** Para la pensión de vejez el hombre debe tener 62 años (desde 2014) y 1.300 semanas cotizadas (desde 2015) (Ley 100, art. 33, mod. Ley 797 de 2003). Una semana cotizada es el periodo de siete días calendario (par. 2). Los requisitos no se pactan (CP art. 48).

**Interpretación.** El derecho se causa cuando concurren los dos requisitos. Si la edad llega primero, el derecho nace el día en que se completa la última semana exigida, siempre que siga cotizando.

**Paso a paso.** Edad: 62 años el 10 de mayo de 2026. Semanas a esa fecha: 1.290. Faltan 10 semanas × 7 días = 70 días de cotización desde el día siguiente, que se completan el 19 de julio de 2026. A la audiencia del 16 de junio el derecho no se ha causado.

**En este caso.** El procurador advierte que la fórmula de la entidad (reconocer al cumplir requisitos) es la ajustada a la ley y que no puede pactarse un reconocimiento anterior.

**Las trampas.** Usar las 1.000 semanas de la versión original; usar los 60 años anteriores a 2014; compensar semanas con mesadas.''',
'M44q19': '''**La regla.** Es inválido quien pierde el 50 % o más de su capacidad laboral por causa no profesional (Ley 100, art. 38). Para la pensión de invalidez por enfermedad se exigen 50 semanas en los tres años anteriores a la estructuración (art. 39, mod. Ley 860 de 2003); la fidelidad fue declarada inexequible. Parágrafo 2: si el afiliado cotizó al menos el **75 % de las semanas mínimas para la vejez**, bastan **25 semanas** en los últimos tres años.

**Interpretación.** El 75 % se calcula sobre las semanas que exige la pensión de vejez al tiempo de la estructuración: 1.300 desde 2015, es decir, 975.

**Paso a paso.** Semanas en la vida: 1.000 ≥ 975. Requisito reducido: 25 semanas en tres años. Tiene 40. Pérdida: 54 % ≥ 50 %. Cumple.

**En este caso.** La negativa de Colpensiones aplica la regla general donde rige el parágrafo y un requisito inexequible. El procurador lo advierte en la audiencia: el derecho es cierto y no puede transigirse su reconocimiento.

**Las trampas.** Exigir 50 semanas; revivir la fidelidad; inventar un umbral del 66 %.''',
'M44q20': '''**La regla.** El art. 39 de la Ley 100, modificado por la Ley 860 de 2003, exige 50 semanas en los tres años anteriores al hecho causante cuando la invalidez proviene de accidente. Parágrafo 1: los **menores de 20 años** solo deben acreditar **26 semanas en el último año** inmediatamente anterior al hecho causante o a su declaratoria (parágrafo marcado como condicionalmente exequible).

**Interpretación.** La regla especial reconoce que un joven no ha tenido tiempo de cotizar 50 semanas en tres años. Prevalece sobre la regla general.

**Paso a paso.** Edad al accidente: 19 años. Semanas en el año anterior: 30 ≥ 26. Pérdida: 55 % ≥ 50 %. Cumple.

**En este caso.** Es el **caso contrastado** del anterior: cambia la edad del afiliado y la vía de acceso al derecho (par. 1 y no par. 2). El procurador conceptúa que tiene derecho.

**Las trampas.** Aplicar la regla general de 50 semanas; llegar a la misma conclusión por el par. 2, que no aplica (30 semanas no son el 75 % de 1.300); trasladar la invalidez al seguro de tránsito.''',
'M44q21': '''**La regla.** El art. 47, lit. a, de la Ley 100 (mod. Ley 797 de 2003) dispone que, si no existe convivencia simultánea y se mantiene la unión conyugal pero hay separación de hecho, la compañera permanente puede reclamar una cuota parte en porcentaje proporcional al tiempo convivido con el causante, siempre que haya sido superior a los últimos cinco años antes del fallecimiento; la otra cuota parte corresponde a la cónyuge con la cual existe la sociedad conyugal vigente. La Corte declaró exequible esa asignación (C-336 de 2014).

**Interpretación.** El legislador protege a la vez la convivencia real de los últimos años y el vínculo con sociedad conyugal vigente. No hay reparto por mitades ni exclusión total.

**En este caso.** Marta convivió nueve años (más de cinco) hasta la muerte; Rosa mantiene la sociedad conyugal. El reconocimiento integral a Rosa desconoce la cuota de Marta.

**Las trampas.** Dar prevalencia absoluta al matrimonio; excluir a la cónyuge por la separación; repartir por mitades sin atender a la proporción del tiempo convivido.''',
'M44q22': '''**La regla.** El art. 47 de la Ley 100 dispone que, «en caso de convivencia simultánea en los últimos cinco años», la beneficiaria es la esposa. La Corte declaró esa regla condicionalmente exequible (C-1035 de 2008): además de la esposa, también es beneficiaria la compañera permanente, y la pensión se divide **en proporción al tiempo de convivencia** con el fallecido.

**Interpretación.** Las sentencias condicionadas fijan el único sentido constitucional de la norma; aplicarla sin el condicionamiento es aplicar un texto que ya no rige en ese sentido.

**En este caso.** El pensionado convivió de manera simultánea con Clara y con Inés en sus últimos seis años. El procurador conceptúa que ambas son beneficiarias y que la mesada se reparte en proporción al tiempo convivido con cada una.

**Las trampas.** Leer solo el texto literal (excluir a Inés); concluir que el matrimonio se disolvió por la convivencia paralela; negar el derecho a ambas por no tener convivencia «exclusiva».''',
'M44q23': '''**La regla.** Tienen derecho a la pensión de sobrevivientes los miembros del grupo familiar del afiliado que fallezca habiendo cotizado **50 semanas dentro de los tres años** anteriores a la muerte (Ley 100, art. 46, num. 2, mod. Ley 797 de 2003); el requisito de fidelidad (lit. a) fue declarado inexequible en la **C-556 de 2009**. Si la cónyuge o compañera tiene **menos de 30 años y no procreó hijos** con el causante, la pensión es **temporal**, con un máximo de 20 años (art. 47, lit. b).

**Interpretación.** El análisis tiene dos pasos: primero, si el causante dejó el derecho (semanas); después, quién es beneficiario y en qué modalidad (edad e hijos).

**En este caso.** 52 semanas en los tres años: se causa el derecho. Yuliana, de 27 años, sin hijos con Óscar: pensión temporal, máximo 20 años. La causa de la muerte (accidente) no cambia nada.

**Las trampas.** Exigir fidelidad; confundir los cinco años de convivencia con la modalidad vitalicia; inventar una distinción entre enfermedad y accidente.''',
'M44q24': '''**La regla.** «La conciliación en asuntos laborales no constituye requisito de procedibilidad» (Ley 2220 de 2022, art. 67, par. 1). La ley prevé el requisito para otras materias (civil, familia, contencioso administrativo), pero no para la laboral.

**Interpretación.** La conciliación laboral sigue siendo útil y voluntaria: se puede acudir ante jueces, inspectores o agentes del Ministerio Público, pero su falta no impide demandar. Un auto que inadmite por esa razón exige un requisito que la ley no contempla.

**En este caso.** El procurador interviene para pedir que se revoque la inadmisión o, si ya hay rechazo, que se tramite la demanda; actúa en defensa del orden jurídico y del acceso a la justicia de los trabajadores.

**Las trampas.** Extender a lo laboral el requisito de los procesos declarativos civiles; inventar una cuantía; acertar con una razón falsa (no existe una excepción para la actividad rural, la excepción cubre todo lo laboral).''',
'M44q25': '''**La regla.** El acta del acuerdo conciliatorio presta mérito ejecutivo y tiene carácter de cosa juzgada desde su firma por las partes y el conciliador (Ley 2220 de 2022, art. 64). Es válida la transacción en los asuntos del trabajo salvo sobre derechos ciertos e indiscutibles (CST art. 15; CP art. 53). El inspector de trabajo es operador en materia laboral (art. 13).

**Interpretación.** La irrenunciabilidad no hace revisable todo acuerdo: protege lo cierto. Si el acta recayó sobre un derecho incierto, el acuerdo es definitivo y una nueva demanda por lo mismo choca con la cosa juzgada.

**En este caso.** No había registro de jornada y la empresa discutía las horas extra: el derecho era incierto. El acta firmada ante el inspector cerró la controversia. La afirmación posterior de que «eran más» no la reabre.

**Las trampas.** Usar la irrenunciabilidad para todo; exigir aprobación judicial de las actas laborales, que la ley no pide; inventar la asistencia obligatoria de abogado como requisito de validez.''',
'M44q26': '''**La regla.** En materia laboral son operadores de la conciliación los jueces laborales, los inspectores de trabajo, los delegados de la Defensoría del Pueblo y los agentes del Ministerio Público en materia laboral. **A falta de todos ellos en el municipio**, la conciliación puede adelantarse ante los personeros y los jueces civiles o promiscuos municipales, si el asunto es de su competencia (Ley 2220 de 2022, art. 13).

**Interpretación.** La regla subsidiaria evita que la distancia impida acceder a la conciliación. El acta que se firme produce los efectos ordinarios desde su firma (art. 64).

**En este caso.** El municipio no tiene ninguno de los operadores principales: el personero puede atender a la cocinera. El procurador judicial de Mocoa así se lo indica.

**Las trampas.** Obligar a la trabajadora a viajar; incluir al conciliador en equidad entre los operadores laborales; inventar una aprobación posterior del procurador.''',
'M44q27': '''**La regla.** El art. 53 de la Constitución dispone que «la ley, los contratos, los acuerdos y convenios de trabajo, no pueden menoscabar la libertad, la dignidad humana ni los derechos de los trabajadores», y que los convenios de la OIT ratificados hacen parte de la legislación interna. Los Convenios 87 (libertad sindical) y 98 (sindicación y negociación colectiva) fueron aprobados por las Leyes 26 y 27 de 1976. El CST, con la Ley 2466 de 2025, prohíbe usar la subordinación como factor de discriminación por el ejercicio de la sindicalización.

**Interpretación.** Una cláusula que condiciona el empleo a la desafiliación es un acuerdo que menoscaba la libertad sindical. El consentimiento de trabajadores que necesitan el empleo no la valida.

**En este caso.** El procurador no avala esa cláusula y examina el resto de la fórmula (pago y recontratación), que puede quedar si se separa de la condición ilícita.

**Las trampas.** Tratar la afiliación como un derecho disponible a cambio de dinero; creer que la libertad sindical solo la defiende el sindicato; asumir una competencia de disolución que el conciliador no tiene.''',
'M44q28': '''**La regla.** El empleador debe conservar el puesto a la trabajadora durante los descansos remunerados del capítulo de maternidad; **no produce efecto alguno** el despido que se comunique en esos periodos o con un preaviso que expire durante ellos (CST art. 241). La autorización del inspector permite despedir por justa causa durante el embarazo o las 18 semanas posteriores (art. 240), pero no deroga el art. 241.

**Interpretación.** Las dos reglas se suman: la autorización resuelve si se puede despedir; el art. 241 regula cuándo no se puede comunicar el despido. Con autorización en firme, el empleador debe esperar a que termine la licencia para comunicarlo.

**En este caso.** La empresa comunicó el despido al quinto día de la licencia: ese acto no produce efecto. El procurador lo conceptúa así, sin perjuicio de que, terminada la licencia, la empresa pueda usar la autorización obtenida.

**Las trampas.** Creer que la autorización levanta toda protección; confundir con la indemnización de 60 días (propia del despido sin permiso); suponer un aplazamiento automático que la ley no prevé.''',
}

ENSAYOS = [E('P44', 'g2', 'La audiencia de la clínica: contrato realidad, embarazo y prescripción en una sola conciliación', ['M44'], 8, '''
Esta lectura resuelve una conciliación laboral compleja con el método **hechos → problema jurídico → norma y jurisprudencia → valoración probatoria → decisión**, desde la silla del procurador judicial para asuntos del trabajo y la seguridad social.

## Los hechos

Lunes 1 de febrero de 2027, Procuraduría Judicial para Asuntos del Trabajo de Montería. Karen Polo, enfermera jefe, solicita conciliar con una clínica privada. Desde el 1 de febrero de 2023 firmó contratos de «prestación de servicios profesionales» renovados cada seis meses. Aporta los cuadros de turnos firmados por la coordinadora, correos con instrucciones sobre su rotación, el carné de la clínica y los pagos mensuales fijos. El 30 de septiembre de 2026 informó por correo a la coordinadora que estaba embarazada; el 31 de octubre de 2026 la clínica le comunicó que «no renovará el contrato por reestructuración», y en noviembre contrató a otra enfermera para el mismo servicio. Reclama: (1) prestaciones sociales desde 2023; (2) reintegro por fuero de maternidad; (3) la indemnización de 60 días.

La clínica propone pagar $18.000.000 «por todo concepto», con la renuncia a cualquier reclamación y la declaración de que «nunca existió relación laboral». Karen, que está en el séptimo mes de embarazo, dice que acepta porque necesita el dinero.

## Primer problema: ¿qué es cierto y qué es discutible?

La regla de control es el art. 53 de la Constitución: se puede transigir y conciliar sobre derechos **inciertos y discutibles**. El CST declara irrenunciables los mínimos (arts. 13 y 14) y valida la transacción salvo sobre derechos ciertos (art. 15). La Ley 2220 de 2022 lo repite (art. 7) y pone al agente del Ministerio Público entre los operadores laborales (art. 13).

Aquí la clínica niega el contrato de trabajo. Mientras un juez no lo declare, las prestaciones de 2023 a 2026 dependen de un hecho discutido: la subordinación. Sin embargo, la prueba es fuerte: cuadros de turnos, instrucciones, carné y pagos fijos. El art. 24 del CST presume el contrato cuando se prueba la prestación personal, y el art. 23 (literal b reformado por la Ley 2466 de 2025) define la subordinación como la facultad de exigir órdenes sobre modo, tiempo y cantidad de trabajo. Con esta prueba, el derecho es discutible solo en apariencia: la probabilidad de una condena es alta.

¿Basta eso para impedir la conciliación? No. La existencia del contrato sigue siendo objeto de controversia y puede transigirse. Lo que el procurador debe vigilar es que la fórmula no sea una renuncia disfrazada: una suma irrisoria frente a una prueba tan robusta, aceptada por necesidad, lesiona el mínimo.

## Segundo problema: el embarazo

El art. 239 del CST (con las Leyes 1822 de 2017 y 2141 de 2021) prohíbe despedir por embarazo sin autorización del Ministerio del Trabajo y presume el despido por esa causa durante la gestación y las 18 semanas posteriores; sin autorización hay indemnización de 60 días. La SU-075 de 2018 exige, para la estabilidad reforzada, que el empleador **conozca** el embarazo; aquí el correo del 30 de septiembre lo prueba.

La forma de la vinculación no elimina la protección: si se declara el contrato realidad, la terminación es un despido sin permiso de una trabajadora embarazada cuyo embarazo se conocía. Y aun bajo la etiqueta de prestación de servicios, la no renovación de una contratista con una condición protegida y conocida, cuando el servicio continúa y se contrata a otra persona, se analiza con la estabilidad ocupacional reforzada que la SU-049 de 2017 extendió a esos contratos.

Valoración probatoria: la «reestructuración» se cae con la contratación de otra enfermera para el mismo servicio. La presunción del art. 239 no está desvirtuada.

¿Es cierto el derecho al reintegro? Depende de que se declare el contrato, que se discute; pero la clínica no puede obtener, por vía de conciliación, una declaración de que «nunca existió relación laboral» que sirva para borrar la protección de la maternidad de una trabajadora embarazada. Ese contenido lesiona la protección especial a la maternidad del art. 53.

## Tercer problema: la prescripción

Las acciones laborales prescriben en tres años desde la exigibilidad de cada obligación (CST art. 488, modificado por la Ley 2466 de 2025; CPTSS art. 151). La solicitud de conciliación **suspende** la prescripción una sola vez (Ley 2220, art. 56). Las acreencias exigibles antes del 1 de febrero de 2024 estarían prescritas a la fecha de la solicitud si no hubo reclamo escrito; las posteriores, no. Esto afecta el valor real de la pretensión (1) y es un dato legítimo para calcular una fórmula razonable.

## Cuarto problema: ¿qué hace el procurador?

1. **No avala** la cláusula según la cual «nunca existió relación laboral» con alcance de renuncia a la protección de la maternidad, porque compromete un mínimo constitucional de una trabajadora embarazada.
2. **Separa** las pretensiones: la discusión sobre prestaciones de 2023 a 2026 puede transigirse, con una cuantía que guarde proporción con la prueba y descuente lo prescrito; la protección de la maternidad exige, como mínimo, la renovación o la continuidad hasta las 18 semanas posteriores al parto con las cotizaciones, o la indemnización de 60 días si hay terminación.
3. **Verifica el consentimiento**: explica a la trabajadora, en lenguaje claro, qué cede y qué no; deja constancia de su comprensión.
4. Si la clínica insiste en la fórmula global, **no avala** el acuerdo y expide la constancia de no acuerdo; recuerda que la conciliación laboral no es requisito de procedibilidad (art. 67, par. 1) y que la solicitud suspendió la prescripción.

## La decisión

La intervención más ajustada no es avalar porque la trabajadora «acepta», ni rechazar toda fórmula porque «los derechos laborales son irrenunciables». Es separar lo cierto de lo discutible, impedir que el acuerdo menoscabe la protección de la maternidad y, si la fórmula no se corrige, dejar constancia y abstenerse de avalarla.

> Para recordarlo: **en la mesa de conciliación, el procurador no es abogado de nadie, pero tampoco notario de renuncias: avala lo dudoso y protege lo cierto.**
''')]
