# -*- coding: utf-8 -*-
"""Módulo M48 · El poder disciplinario y la dirección del despacho del procurador judicial. Fuentes leídas el 15 dic. 2026:
https://apps.procuraduria.gov.co/normograma/compilacion/docs/ley_1952_2019.htm (arts. 2, 3, 9, 10, 12, 25 a 31, 33, 38, 46 a 50, 55, 61, 65, 67, 68 a 73, con las notas de la Ley 2094 de 2021);
https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1952_2019_pr002.htm (arts. 83 a 93, texto de 2019; los arts. 86 a 89 no fueron modificados por la Ley 2094);
https://cancilleria.gov.co/normograma/compilacion/docs/ley_2094_2021.htm (arts. 3, 7, 13, 14, 54 a 57 y 73);
https://www.corteconstitucional.gov.co/relatoria/2023/C-030-23.htm (consideraciones; la parte resolutiva no se pudo leer por truncamiento);
https://www.consejodeestado.gov.co/lenguaje-claro/infografias/infografia 784 OK.pdf (C-030 de 2023 y auto de unificación del 3 dic. 2024);
https://apps.procuraduria.gov.co/normograma/compilacion/docs/11001-03-15-000-2023-00871-00_CE_SUJ.htm (auto de unificación, transcripción de la C-030);
https://cancilleria.gov.co/normograma/compilacion/docs/ley_1010_2006.htm (Ley 1010 de 2006, arts. 1, 2, 6 a 12, 14 y 18);
https://cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/decreto_0262_2000_pr005.pdf (Decreto Ley 262 de 2000, arts. 226 a 235).
Casos y textos propios. Fechas calculadas con tools/festivos.py."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

N1952 = "https://apps.procuraduria.gov.co/normograma/compilacion/docs/ley_1952_2019.htm"

LIB = [
 LB("L1952", "Ley 1952 de 2019 (Código General Disciplinario, reformado por la Ley 2094 de 2021)", "Sujetos, falta, culpabilidad, sanciones y deberes de denuncia", "Procuraduría · Normograma", N1952,
    [("Art. 2 (mod. Ley 2094, art. 1)", "El Estado es el titular de la potestad disciplinaria. A las Comisiones Nacional y Seccionales de Disciplina Judicial les corresponde ejercer la acción disciplinaria contra los funcionarios y empleados judiciales."),
     ("Art. 3", "La Procuraduría es titular del ejercicio preferente del poder disciplinario: puede iniciar, proseguir o remitir investigaciones de los órganos de control disciplinario interno y de las personerías, y asumir la segunda instancia."),
     ("Art. 9 (mod. Ley 2094, art. 2)", "La conducta es ilícita cuando afecte sustancialmente el deber funcional sin justificación alguna."),
     ("Art. 10", "Solo se sanciona la conducta realizada con culpabilidad (dolo o culpa); queda proscrita toda forma de responsabilidad objetiva."),
     ("Art. 12 (mod. Ley 2094, art. 3)", "El disciplinable debe ser investigado y luego juzgado por funcionario diferente; el instructor no puede ser el mismo que adelante el juzgamiento. Todo disciplinable tiene derecho a que el fallo sancionatorio sea revisado por una autoridad diferente (doble conformidad)."),
     ("Art. 25", "Son destinatarios los servidores públicos aunque se encuentren retirados del servicio y los particulares contemplados en esta ley."),
     ("Art. 27", "La falta puede cometerse por acción u omisión; cuando se tiene el deber jurídico de impedir un resultado, no evitarlo pudiendo hacerlo equivale a producirlo."),
     ("Arts. 28 y 29 (art. 29 mod. Ley 2094, art. 4)", "Dolo: conocer los hechos, su ilicitud y querer su realización. Culpa gravísima: ignorancia supina, desatención elemental o violación manifiesta de reglas de obligatorio cumplimiento. Culpa grave: inobservancia del cuidado necesario que cualquier persona del común imprime a sus actuaciones. La culpa leve no es sancionable."),
     ("Art. 31 (mod. Ley 2094, art. 5)", "Causales de exclusión de la responsabilidad, entre ellas la fuerza mayor, el caso fortuito, la insuperable coacción ajena y el error invencible sobre la ilicitud (num. 8). Si el error de hecho es vencible, la conducta se sanciona a título de culpa, si la falta admite esa modalidad."),
     ("Art. 38, nums. 25 y 26", "Deber de denunciar los delitos, contravenciones y faltas disciplinarias de que tenga conocimiento, salvo las excepciones de ley, y de poner en conocimiento del superior los hechos que puedan perjudicar el funcionamiento de la administración."),
     ("Arts. 46 y 47", "Las faltas son gravísimas, graves y leves. Las gravísimas están señaladas taxativamente; las graves y leves se distinguen por criterios como la forma de culpabilidad, la perturbación del servicio, la jerarquía y la trascendencia social. Num. 9: la falta objetivamente gravísima cometida con culpa grave se considera falta grave."),
     ("Art. 48", "Destitución e inhabilidad general de 10 a 20 años (gravísimas dolosas) y de 8 a 10 años (gravísimas con culpa gravísima); suspensión e inhabilidad especial de 3 a 18 meses (graves dolosas); suspensión de 1 a 12 meses (graves culposas); multa de 10 a 180 días de salario (leves dolosas); amonestación escrita (leves culposas). Parágrafo: si el sancionado ya no ejerce funciones y no es posible ejecutar la suspensión, el término se convierte en salarios básicos devengados al momento de la falta, sin perjuicio de la inhabilidad."),
     ("Art. 49 y parágrafo", "Definición de cada sanción. Si al momento del fallo el sancionado presta servicios en el mismo cargo, en uno similar o en otra entidad oficial, la sanción se comunica al representante legal o a quien corresponda para que la haga efectiva."),
     ("Art. 50", "Criterios de graduación: atenuantes como la confesión, la aceptación de cargos o el resarcimiento del daño por iniciativa propia; agravantes como haber sido sancionado en los cinco años anteriores o atribuir infundadamente la responsabilidad a un tercero."),
     ("Art. 55, nums. 5 y 10", "Faltas gravísimas: ausentarse del cumplimiento de la función por un término igual o superior a cinco días sin justificación (num. 5); la mora sistemática, que equivale a incumplir los términos en una proporción que represente el veinte por ciento de la carga laboral (num. 10)."),
     ("Art. 61, num. 3", "Falta gravísima: omitir o retardar la denuncia de faltas gravísimas o delitos dolosos investigables de oficio de que tenga conocimiento en razón del cargo."),
     ("Art. 67", "Constituye falta grave o leve el incumplimiento de los deberes, el abuso de los derechos, la extralimitación de las funciones o la incursión en prohibiciones, salvo que la conducta esté prevista como gravísima."),
     ("Art. 68", "Los hechos que contraríen en menor grado el orden administrativo al interior de cada dependencia los corrige el jefe inmediato con medidas correctivas, sin procedimiento formal y sin que generen antecedente disciplinario."),
     ("Arts. 70, 72 y 73", "Son disciplinables los particulares que ejercen funciones públicas, administran recursos públicos, cumplen labores de interventoría o supervisión en contratos estatales y los auxiliares de la justicia; no lo son quienes presten servicios públicos, salvo que en ejercicio de esa actividad cumplan funciones públicas. Solo responden por las faltas gravísimas descritas para ellos, con multa de 10 a 100 salarios mínimos e inhabilidad de uno a veinte años."),
     ("Art. 86 (preferencia)", "La Procuraduría puede asumir, mediante decisión motivada, de oficio o a petición del disciplinado, la investigación disciplinaria iniciada por otro organismo."),
     ("Art. 87", "El servidor que conozca un hecho constitutivo de posible falta, si es competente, inicia de inmediato la acción; si no lo es, lo pone en conocimiento de la autoridad competente con las pruebas que tenga."),
     ("Art. 88", "El servidor no está obligado a formular queja contra sí mismo, su cónyuge, su compañero permanente o sus parientes dentro del cuarto grado de consanguinidad, segundo de afinidad o primero civil, ni por hechos conocidos en ejercicio de actividades amparadas por el secreto profesional."),
     ("Art. 89", "La acción disciplinaria procede aunque el servidor ya no ejerza funciones públicas.")],
    nota="Los arts. 86 a 89 se leyeron en el texto de 2019 publicado por la Cancillería; la tabla de la Ley 2094 no los modifica. La numeración interna de las causales del art. 31, salvo el num. 8, no se verificó."),
 LB("L2094", "Ley 2094 de 2021", "Reforma al Código General Disciplinario", "Cancillería · Normograma",
    "https://cancilleria.gov.co/normograma/compilacion/docs/ley_2094_2021.htm",
    [("Art. 13 (art. 92 L. 1952)", "La Procuraduría conoce de la investigación y el juzgamiento de las faltas de los servidores de elección popular y de sus propios servidores; los particulares disciplinables los juzgan la Procuraduría y las personerías."),
     ("Art. 14 (art. 93 L. 1952)", "Toda entidad, salvo las competencias de la Comisión Nacional de Disciplina Judicial, organiza una oficina de control disciplinario interno del más alto nivel. Si no puede garantizar la segunda instancia por su estructura, esta corresponde a la Procuraduría. En los casos de doble conformidad, la decisión final está siempre a cargo de la Procuraduría General de la Nación."),
     ("Arts. 54 a 57 (arts. 238A a 238D L. 1952)", "Recurso extraordinario de revisión contra las decisiones sancionatorias de la Procuraduría, de competencia de las Salas Especiales de Decisión del Consejo de Estado (y de los tribunales administrativos en los casos de los procuradores regionales de juzgamiento); se interpone dentro de los 30 días siguientes a la ejecutoria; para los servidores de elección popular, la ejecución queda suspendida hasta que se resuelva.")],
    vig="Rige desde el 29 de marzo de 2022; el art. 1 desde el 29 de junio de 2021 y el art. 7 desde el 29 de diciembre de 2023."),
 LB("C030P", "Corte Constitucional, sentencia C-030 de 2023", "Potestad disciplinaria de la Procuraduría frente a servidores de elección popular", "Corte Constitucional · Relatoría",
    "https://www.corteconstitucional.gov.co/relatoria/2023/C-030-23.htm",
    [("Decisión", "La Procuraduría ejerce la potestad disciplinaria como función administrativa, no jurisdiccional. La imposición definitiva de destitución, suspensión e inhabilidad a servidores de elección popular corresponde al juez de lo contencioso administrativo."),
     ("Revisión automática", "El trámite de revisión opera de manera automática e inmediata, no está supeditado a causales taxativas y la intervención del juez es obligatoria y no rogada; el disciplinado puede ejercer su defensa dentro de los 30 días siguientes a la notificación de la providencia, y vencido ese plazo la Procuraduría envía el proceso al juez."),
     ("Multa y amonestación", "No implican una restricción severa de los derechos políticos, por lo que sobre ellas no opera la reserva judicial y pueden ser decididas por la Procuraduría.")],
    nota="La parte resolutiva no pudo leerse en la relatoría (texto truncado). El contenido se tomó de la transcripción que hace el auto de unificación del Consejo de Estado y de la infografía 784 del Consejo de Estado."),
 LB("CE2024", "Consejo de Estado, Sala Plena de lo Contencioso Administrativo, auto de unificación del 3 de diciembre de 2024, exp. 11001-03-15-000-2023-00871-00", "Revisión de sanciones disciplinarias a servidores de elección popular", "Consejo de Estado · Lenguaje claro",
    "https://www.consejodeestado.gov.co/lenguaje-claro/infografias/infografia%20784%20OK.pdf",
    [("Reglas", "La revisión procede solo contra destitución, suspensión o inhabilidad, no contra multas; se aplica a quienes estén en el cargo al momento de la sanción o cuya sanción por faltas del mandato genere inhabilidad aunque se imponga después; la sanción queda suspendida hasta la sentencia; si se confirma, cabe doble conformidad ante otra Sala Especial."),
     ("Caso", "La suspensión de una exalcaldesa se convirtió en multa al terminar su mandato; como no afectaba sus derechos políticos, la revisión no procedía y la vía era la nulidad y restablecimiento del derecho, dentro de los cuatro meses siguientes a la ejecutoria (CPACA, art. 164).")]),
 LB("L1010", "Ley 1010 de 2006 (acoso laboral)", "Prevención, corrección y sanción del acoso laboral", "Cancillería · Normograma",
    "https://cancilleria.gov.co/normograma/compilacion/docs/ley_1010_2006.htm",
    [("Art. 1, par.", "No se aplica a las relaciones civiles o comerciales de contratos de prestación de servicios sin jerarquía ni subordinación, ni a la contratación administrativa."),
     ("Art. 2", "Acoso laboral: toda conducta persistente y demostrable dirigida a infundir miedo, intimidación, terror y angustia, a causar perjuicio laboral, desmotivación o a inducir la renuncia. Modalidades: maltrato, persecución, discriminación, entorpecimiento, inequidad y desprotección laborales."),
     ("Art. 7", "Se presume acoso si se acredita la ocurrencia repetida y pública de conductas como burlas o descalificaciones humillantes ante los compañeros; excepcionalmente, un solo acto hostil basta, según su gravedad."),
     ("Art. 8", "No constituyen acoso, entre otras: los actos del poder disciplinario de los superiores; las exigencias razonables de lealtad institucional; las circulares o memorandos para exigir eficiencia y evaluar con indicadores objetivos y generales; la solicitud de deberes extras de colaboración necesarios para la continuidad del servicio; exigir los deberes de la legislación disciplinaria. Parágrafo: deben estar justificadas, fundadas en criterios objetivos y no ser discriminatorias."),
     ("Art. 9", "Las entidades deben prever un procedimiento interno, confidencial, conciliatorio y efectivo; la omisión de medidas se entiende como tolerancia."),
     ("Art. 10", "Si el autor es servidor público, el acoso es falta disciplinaria gravísima."),
     ("Art. 11", "La terminación del contrato o la destitución de la víctima que haya ejercido los procedimientos preventivos, correctivos o sancionatorios carecen de todo efecto si se profieren dentro de los seis meses siguientes a la petición o queja, siempre que la autoridad verifique la ocurrencia de los hechos."),
     ("Art. 12", "Si la víctima es servidor público, la competencia disciplinaria corresponde al Ministerio Público o a la jurisdicción disciplinaria, según el caso; si es trabajador particular, a los jueces del trabajo."),
     ("Art. 18 (mod. Ley 2209 de 2022)", "Las acciones derivadas del acoso laboral caducan en tres años desde la fecha de las conductas.")]),
 LB("D262E", "Decreto Ley 262 de 2000, evaluación del desempeño en la Procuraduría (arts. 226 a 235)", "Calificación de servicios de los empleados de carrera de la Procuraduría", "Cancillería · Normograma",
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/decreto_0262_2000_pr005.pdf",
    [("Art. 226", "La calificación es el resultado del seguimiento y control permanente del desempeño y debe ser motivada."),
     ("Art. 227", "Los responsables deben calificar dentro de los quince días hábiles siguientes al vencimiento del período; no hacerlo es causal de mala conducta. Si el calificador no califica, el servidor puede acudir al superior jerárquico para que lo ordene, y la calificación debe producirse en cinco días hábiles."),
     ("Art. 228", "Evaluaciones parciales, entre otros casos, por retiro o traslado del calificador, traslado del calificado o separación temporal superior a treinta días calendario; deben hacerse dentro de los quince días calendario siguientes."),
     ("Art. 229", "Califica el superior inmediato o quien supervise directamente al empleado."),
     ("Art. 230", "Período anual del 1 de mayo al 30 de abril del año siguiente. La calificación extraordinaria la ordena el Procurador General, ante información soportada sobre el bajo desempeño, siempre que hayan transcurrido tres meses desde la última calificación."),
     ("Art. 232", "La calificación se notifica personalmente; procede reposición ante el calificador y apelación ante la Comisión de Carrera."),
     ("Art. 233", "En ningún caso la formulación de queja de carácter disciplinario da lugar a impedimento o recusación del calificador."),
     ("Art. 235", "En firme la calificación no satisfactoria, el empleado es declarado insubsistente; contra ese acto solo procede reposición ante el Procurador General; si no se decide en treinta días hábiles, se entiende revocado y la calificación se tiene como satisfactoria con el puntaje mínimo.")],
    nota="No se verificó si estos artículos fueron modificados por normas posteriores al texto compilado por la Cancillería."),
]

LECC = [
 L('M48l1', 'Quién disciplina a quién: titularidad, preferencia, particulares y elección popular', '''
El procurador judicial recibe quejas todos los días: de usuarios de juzgados, de víctimas, de servidores de su propio despacho. Antes de valorar la conducta debe responder dos preguntas: **¿es disciplinable esa persona?** y **¿quién es competente?**

**Titularidad.** El Estado es el titular de la potestad disciplinaria (Ley 1952 de 2019, art. 2). Los **funcionarios y empleados judiciales** los disciplinan las **Comisiones de Disciplina Judicial**, no la Procuraduría. La Procuraduría tiene el **poder preferente** sobre las oficinas de control disciplinario interno y las personerías: puede iniciar, proseguir o remitir sus investigaciones y asumir la segunda instancia (art. 3); lo hace por decisión motivada, de oficio o **a petición del disciplinado** (art. 86).

**Destinatarios.** Los servidores públicos, **aunque se hayan retirado** (arts. 25 y 89), y ciertos particulares (art. 70): quienes ejercen funciones públicas, administran recursos públicos, hacen **interventoría o supervisión** de contratos estatales y los auxiliares de la justicia. **No** lo son los particulares que **prestan servicios públicos**, salvo que en esa actividad ejerzan funciones públicas. Los particulares solo responden por las **faltas gravísimas** previstas para ellos (art. 72), con multa e inhabilidad (art. 73), y los juzgan la Procuraduría y las personerías (art. 92, texto de la Ley 2094).

**Garantías orgánicas.**
| Regla | Fuente |
|---|---|
| El instructor no puede ser el mismo que juzga | Art. 12 (Ley 2094, art. 3) |
| Doble conformidad: todo fallo sancionatorio puede ser revisado por autoridad diferente | Art. 12 |
| Si la entidad no puede garantizar la segunda instancia, la asume la Procuraduría | Art. 93 (Ley 2094, art. 14) |
| En doble conformidad la decisión final es siempre de la Procuraduría | Art. 93 |

**Elección popular (C-030 de 2023).** La función disciplinaria de la Procuraduría es **administrativa**. La imposición **definitiva** de destitución, suspensión o inhabilidad a un servidor de elección popular corresponde al **juez contencioso administrativo** mediante una revisión **automática e inmediata, obligatoria y no rogada**: el disciplinado tiene 30 días desde la notificación para defenderse y luego la Procuraduría envía el proceso al juez; mientras tanto la sanción no se ejecuta. El Consejo de Estado (auto de unificación del 3 de diciembre de 2024) precisó que la revisión **no procede contra multas**: si la suspensión se convirtió en multa porque el mandato terminó, la vía es la **nulidad y restablecimiento del derecho**, dentro de los cuatro meses siguientes a la ejecutoria.

> Para recordarlo: **juez → Comisión de Disciplina Judicial; interventor sí, prestador de servicio público no; elegido suspendido → juez contencioso; multa → nulidad y restablecimiento.**
''', rec='Ley 1952: arts. 2, 3, 25, 70, 72, 86, 89; arts. 92 y 93 con la Ley 2094; art. 12. C-030/23 y auto CE 3 dic. 2024.', trampa='Abrir indagación contra un juez desde la Procuraduría, o tratar como disciplinable al empleado de una empresa privada de servicios públicos.', fuentes=['L1952', 'L2094', 'C030P', 'CE2024']),
 L('M48l2', 'La falta: ilicitud sustancial, culpabilidad, exclusión, sanción y prescripción', '''
**Ilicitud sustancial.** No basta violar una regla: la conducta debe **afectar sustancialmente el deber funcional sin justificación alguna** (art. 9). Se responde por acción u omisión, y no evitar un resultado que se tenía el deber de impedir equivale a producirlo (art. 27).

**Culpabilidad.** Está **proscrita la responsabilidad objetiva** (art. 10). Las formas son:
| Forma | Definición (arts. 28 y 29) | ¿Sanciona? |
|---|---|---|
| Dolo | Conoce los hechos, su ilicitud y quiere realizarlos | Sí |
| Culpa gravísima | Ignorancia supina, desatención elemental o violación manifiesta de reglas de obligatorio cumplimiento | Sí |
| Culpa grave | Inobservancia del cuidado que cualquier persona del común imprime a sus actuaciones | Sí |
| Culpa leve | Falta de un cuidado mayor que el del común | **No** |

**Exclusión (art. 31).** Fuerza mayor, caso fortuito, insuperable coacción ajena y **error invencible** sobre la ilicitud, entre otras. Si el **error de hecho es vencible**, la conducta se sanciona **a título de culpa**, si la falta lo admite.

**Clasificación (arts. 46, 47 y 67).** Las gravísimas son taxativas (arts. 52 y siguientes; por ejemplo, el abandono por cinco días o más sin justificación y la mora sistemática del 20 % de la carga, art. 55, nums. 5 y 10). Las graves y leves surgen del incumplimiento de deberes o de la incursión en prohibiciones (art. 67) y se distinguen con los criterios del art. 47. Clave del num. 9: **la falta objetivamente gravísima cometida con culpa grave se considera grave.**

**Sanciones (art. 48).**
| Falta | Sanción |
|---|---|
| Gravísima dolosa | Destitución e inhabilidad general 10 a 20 años |
| Gravísima con culpa gravísima | Destitución e inhabilidad general 8 a 10 años |
| Grave dolosa | Suspensión e inhabilidad especial 3 a 18 meses |
| Grave culposa | Suspensión 1 a 12 meses |
| Leve dolosa | Multa de 10 a 180 días de salario |
| Leve culposa | Amonestación escrita |
Si el sancionado ya se retiró y la suspensión no puede ejecutarse, se **convierte en salarios** de la época de la falta, sin perjuicio de la inhabilidad (parágrafo). El art. 50 trae atenuantes (confesión, resarcimiento por iniciativa propia) y agravantes (sanción en los cinco años anteriores, culpar infundadamente a un tercero).

**Prescripción (art. 33, texto de la Ley 2094, desde el 29 dic. 2023).** Cinco años: en las instantáneas desde la consumación; en las **permanentes o continuadas, desde el último acto**; en las omisivas, desde que cesa el deber de actuar. Se interrumpe con la notificación del fallo de primera instancia. Las faltas del art. 52 (DDHH y DIH) tienen doce años.

> Para recordarlo: **sin afectación sustancial no hay falta; sin culpa no hay sanción; gravísima con culpa grave baja a grave.**
''', rec='Arts. 9, 10, 27 a 31, 46 a 50, 55, 67 y 33 de la Ley 1952 (con la Ley 2094).', trampa='Sancionar por el resultado sin examinar la culpa, o aplicar la sanción de gravísima a una falta objetivamente gravísima cometida con culpa grave.', fuentes=['L1952', 'DPROC']),
 L('M48l3', 'Dirigir el despacho: denunciar, corregir y prevenir el acoso laboral', '''
El procurador judicial es **jefe inmediato** de su sustanciador, su asistente y sus auxiliares. Tres deberes marcan su día a día.

**1. Denunciar y poner en conocimiento.** Todo servidor debe **denunciar los delitos, contravenciones y faltas** que conozca, salvo las excepciones de ley (art. 38, num. 25), y poner en conocimiento del superior los hechos que perjudiquen el servicio (num. 26). Si es competente, inicia la acción de inmediato; si no lo es, remite a la autoridad competente **con las pruebas** (art. 87). **Omitir o retardar** la denuncia de faltas gravísimas o delitos dolosos investigables de oficio conocidos por razón del cargo es **falta gravísima** (art. 61, num. 3). Excepción: nadie está obligado a formular queja contra sí mismo, su cónyuge o compañero permanente, sus parientes dentro del **cuarto grado de consanguinidad, segundo de afinidad o primero civil**, ni por hechos conocidos bajo **secreto profesional** (art. 88).

**2. Corregir lo menor sin proceso.** Los hechos que contrarían **en menor grado el orden administrativo** de la dependencia los corrige el jefe inmediato con **medidas correctivas**, sin procedimiento y **sin antecedente** (art. 68). Esto no sirve para encubrir una falta: si la conducta es grave o gravísima, hay que poner el hecho en conocimiento del competente.

**3. Prevenir y atender el acoso laboral (Ley 1010 de 2006).**
| Tema | Regla |
|---|---|
| Definición | Conducta **persistente y demostrable** que busca infundir miedo, causar perjuicio o inducir la renuncia (art. 2) |
| Presunción | Conductas **repetidas y públicas**, como burlas ante los compañeros; excepcionalmente basta un acto grave (art. 7) |
| No es acoso | Ejercer el poder disciplinario, pedir deberes extras necesarios para la continuidad del servicio, evaluar con indicadores objetivos, si es justificado y no discriminatorio (art. 8) |
| Sanción | Si el autor es servidor público, **falta gravísima** (art. 10) |
| Competencia | Víctima servidora pública: **Ministerio Público** o jurisdicción disciplinaria (art. 12) |
| Represalias | Sin efecto la terminación o destitución dentro de los **seis meses** siguientes a la queja, si se verifican los hechos (art. 11) |
| Prevención | Procedimiento interno, confidencial y conciliatorio; no adoptarlo es tolerancia (art. 9) |
| Caducidad | Tres años desde las conductas (art. 18, Ley 2209 de 2022) |

**Abandono y mora.** Ausentarse cinco días o más **sin justificación** es falta gravísima (art. 55, num. 5): la fuerza mayor la excluye. La **mora sistemática** del 20 % de la carga laboral también es gravísima (num. 10).

> Para recordarlo: **lo menor se corrige; lo grave se denuncia; el acoso de un servidor es gravísimo y lo conoce el Ministerio Público.**
''', rec='Ley 1952: arts. 38 nums. 25-26, 61 num. 3, 68, 87, 88, 55 nums. 5 y 10. Ley 1010: arts. 2, 7, 8, 10, 11, 12.', trampa='Tratar como acoso la exigencia objetiva de rendimiento, o creer que el art. 68 permite archivar en silencio una falta grave.', fuentes=['L1952', 'L1010']),
 L('M48l4', 'Evaluar al equipo y ejecutar sanciones', '''
**La evaluación del desempeño en la Procuraduría (Decreto Ley 262 de 2000).** El procurador judicial, como **superior inmediato**, califica a los empleados de carrera de su despacho (art. 229).

| Pregunta | Respuesta | Art. |
|---|---|---|
| ¿Qué período? | Del 1 de mayo al 30 de abril siguiente | 230 |
| ¿Cuándo calificar? | Dentro de los **15 días hábiles** siguientes al vencimiento; no hacerlo es **causal de mala conducta** | 227 |
| ¿Si el calificador no califica? | El servidor acude al superior jerárquico, y la calificación debe hacerse en **5 días hábiles** | 227 |
| ¿Parciales? | Retiro o traslado del calificador, traslado del calificado, separación superior a 30 días calendario; dentro de los **15 días calendario** | 228 |
| ¿Extraordinaria? | La **ordena el Procurador General**, con información soportada y si han pasado **3 meses** desde la última | 230 |
| ¿Recursos? | Notificación personal; reposición y apelación ante la **Comisión de Carrera** | 232 |
| ¿Impedimento por queja? | **Nunca**: la queja disciplinaria no genera impedimento ni recusación | 233 |
| ¿No satisfactoria? | Insubsistencia; solo reposición ante el Procurador General; silencio de 30 días hábiles = revocada y puntaje mínimo satisfactorio | 235 |

**Ejemplo de término.** El período 2026-2027 vence el viernes 30 de abril de 2027. Contando 15 días hábiles desde el lunes 3 de mayo y excluyendo el festivo del lunes 10 de mayo, el plazo vence el **lunes 24 de mayo de 2027**.

**La calificación motivada** (art. 226) es la defensa del calificador: si es objetiva y se apoya en indicadores generales, no es acoso (Ley 1010, art. 8). Si es arbitraria, puede serlo.

**Ejecutar sanciones (función de apoyo).** Cuando el sancionado presta servicios en el mismo cargo, en uno similar o en **otra entidad oficial**, la sanción se **comunica al representante legal** o a quien corresponda para que la haga efectiva (Ley 1952, art. 49, par.). Si ya se retiró y la suspensión no puede ejecutarse, se convierte en salarios (art. 48, par.). Las sanciones a elegidos que impliquen destitución, suspensión o inhabilidad esperan la revisión del juez contencioso (C-030 de 2023).

> Para recordarlo: **1 de mayo a 30 de abril; 15 hábiles para calificar; parcial en 15 calendario; la extraordinaria la ordena el Procurador General; la queja no impide calificar.**
''', rec='D. L. 262: arts. 226 a 235. Ley 1952: arts. 48 par. y 49 par.', trampa='Creer que el procurador judicial puede ordenar por sí mismo una calificación extraordinaria, o que haber presentado una queja lo inhabilita para calificar.', fuentes=['D262E', 'L1952', 'L1010', 'C030P']),
]

MAPA = T('Poder disciplinario y dirección del despacho',
  T('!Sujetos y competencia', 'Jueces: Comisiones de Disciplina Judicial', 'Preferente: de oficio o a petición del disciplinado', 'Retirados: siguen siendo disciplinables', 'Interventor sí; prestador de servicio público no', 'Particulares: solo gravísimas'),
  T('!Garantías', 'Instructor distinto del juzgador', 'Doble conformidad: decisión final de la PGN', 'Elección popular: revisión automática ante el juez', 'Multa: nulidad y restablecimiento en 4 meses'),
  T('!La falta', 'Ilicitud sustancial', 'Sin responsabilidad objetiva', 'Culpa leve no sancionable', 'Error invencible excluye; de hecho vencible, culpa', 'Gravísima con culpa grave = grave'),
  T('!Sanción y prescripción', '10-20 / 8-10 años', '3-18 / 1-12 meses', 'Conversión en salarios del retirado', 'Cinco años; continuada desde el último acto'),
  T('!Dirección del despacho', 'Denunciar: omitir es gravísima', 'Exoneración: cuarto grado y secreto profesional', 'Orden interno: correctivo sin antecedente', 'Acoso: gravísima, Ministerio Público, seis meses', 'Evaluación: 15 hábiles, parcial 15 calendario'))

CARDS = [
 C('¿Quién disciplina a un juez?', 'La Comisión Seccional (o Nacional) de Disciplina Judicial, no la Procuraduría; el procurador que recibe la queja la remite con las pruebas.', 'Ley 1952, arts. 2 y 87'),
 C('Poder preferente', 'La Procuraduría asume por decisión motivada, de oficio o a petición del disciplinado, investigaciones de control interno o personerías.', 'Ley 1952, arts. 3 y 86'),
 C('Particulares disciplinables', 'Funciones públicas, recursos públicos, interventoría o supervisión y auxiliares de la justicia; no los prestadores de servicios públicos. Solo faltas gravísimas.', 'Ley 1952, arts. 70 y 72'),
 C('Ilicitud sustancial', 'Afectación sustancial del deber funcional sin justificación alguna.', 'Ley 1952, art. 9'),
 C('Las culpas', 'Gravísima: ignorancia supina, desatención elemental, violación manifiesta. Grave: falta del cuidado del común. Leve: no se sanciona.', 'Ley 1952, art. 29'),
 C('Gravísima con culpa grave', 'Se considera falta grave: suspensión de 1 a 12 meses.', 'Ley 1952, arts. 47 num. 9 y 48'),
 C('Tabla de sanciones', 'Gravísima dolosa 10-20 años; culpa gravísima 8-10 años; grave dolosa 3-18 meses; grave culposa 1-12 meses; leve dolosa multa; leve culposa amonestación.', 'Ley 1952, art. 48'),
 C('Prescripción de la falta continuada', 'Cinco años desde el último acto; doce para las del art. 52.', 'Ley 1952, art. 33 (Ley 2094, art. 7)'),
 C('Doble conformidad', 'Todo fallo sancionatorio puede ser revisado por autoridad diferente; la decisión final es de la Procuraduría.', 'Ley 1952, arts. 12 y 93'),
 C('Elegidos y C-030 de 2023', 'Destitución, suspensión o inhabilidad: revisión automática del juez contencioso, 30 días para defenderse; multa: nulidad y restablecimiento en 4 meses.', 'C-030/23; auto CE 3 dic. 2024'),
 C('Deber de denunciar', 'Omitir o retardar la denuncia de faltas gravísimas o delitos dolosos conocidos por el cargo es falta gravísima; exoneración por parentesco hasta el cuarto grado de consanguinidad.', 'Ley 1952, arts. 38, 61 y 88'),
 C('Acoso laboral', 'Repetido y público se presume; servidor autor = falta gravísima; competencia del Ministerio Público; represalias sin efecto por seis meses.', 'Ley 1010, arts. 7, 10, 11 y 12'),
 C('Evaluación en la PGN', 'Período 1 may.-30 abr.; calificar en 15 días hábiles (mala conducta si no); parcial en 15 calendario; extraordinaria la ordena el Procurador General.', 'D. L. 262, arts. 227, 228 y 230'),
]

QS1 = [
 MQ('M48q01', 'La Gobernación de Boyacá contrató a un ingeniero, persona natural, como interventor de la pavimentación de una vía hacia Tunja. El interventor firmó actas de recibo a satisfacción de tramos que no se habían construido y la entidad pagó. Un veedor ciudadano entrega la queja en su despacho, procurador judicial, y pregunta si «a un contratista se le puede abrir proceso disciplinario». El veedor es docente jubilado.',
   'De acuerdo con los artículos 70, 72 y 92 de la Ley 1952 de 2019 (este último con el texto de la Ley 2094 de 2021), la respuesta correcta es que el interventor',
  ('es disciplinable como particular que ejerce interventoría, pero solo por las faltas gravísimas previstas para los particulares', 'Correcto. Arts. 70 y 72 de la Ley 1952.'),
  [('no es disciplinable, porque es contratista y no servidor público, de modo que solo puede responder fiscal y penalmente por lo ocurrido', 'El art. 70 incluye a quienes cumplen labores de interventoría en contratos estatales.'),
   ('es disciplinable por cualquier falta gravísima, grave o leve del código, en las mismas condiciones que un servidor público de planta', 'Los particulares solo responden por las faltas gravísimas descritas para ellos (art. 72).'),
   ('solo sería disciplinable si la gobernación lo hubiera nombrado en un empleo de planta mediante decreto y acta de posesión', 'La condición de disciplinable deriva de la interventoría, no de un nombramiento.')],
  'Ley 1952 de 2019, arts. 70, 72 y 92 (Ley 2094, art. 13)', lib='L1952', d=3, b=4, f='quien', r='Interventor: particular disciplinable, solo por gravísimas.'),

 MQ('M48q02', 'Un usuario de Girardot presenta queja ante usted, procurador judicial, contra el operario de una empresa privada de aseo que presta el servicio en el municipio por concesión: dice que el operario lo insultó y se negó a recoger sus residuos. El usuario pide que «la Procuraduría lo destituya como a cualquier funcionario». La empresa no ejerce ninguna función de autoridad sobre los usuarios. El usuario vive en un conjunto residencial.',
   'A diferencia del interventor de un contrato estatal, de acuerdo con el artículo 70 de la Ley 1952 de 2019, el operario',
  ('no es sujeto disciplinable, porque los particulares que prestan servicios públicos no lo son, salvo que ejerzan funciones públicas', 'Correcto. Art. 70, exclusión expresa.'),
  [('es disciplinable, porque todo el que presta un servicio público domiciliario queda sometido al código como si fuera servidor público', 'El art. 70 dice lo contrario: no son disciplinables quienes prestan servicios públicos.'),
   ('es disciplinable, porque la empresa recibió una concesión del municipio y eso convierte a todos sus trabajadores en servidores públicos', 'La concesión no transforma a los trabajadores privados en servidores públicos.'),
   ('es disciplinable solo por faltas leves, porque a los particulares el código únicamente les aplica las faltas de menor gravedad', 'Invierte la regla: a los particulares disciplinables se les aplican faltas gravísimas.')],
  'Ley 1952 de 2019, art. 70', lib='L1952', d=3, b=4, f='contrastado', r='Prestar un servicio público no hace disciplinable al particular.'),

 MQ('M48q03', 'Una ciudadana de Sogamoso llega a su despacho, procurador judicial, con una queja escrita contra un juez civil municipal y su secretario: dice que llevan once meses sin resolver un incidente y que el secretario le pidió dinero para «mover el expediente». Aporta un audio. Su sustanciador propone abrir indagación previa «porque la Procuraduría tiene poder preferente sobre todos los servidores». La ciudadana es comerciante de lácteos.',
   'De acuerdo con los artículos 2 y 87 de la Ley 1952 de 2019, lo que usted, como procurador judicial, debe hacer con la queja recibida es',
  ('remitirla con el audio a la Comisión Seccional de Disciplina Judicial, competente para juez y secretario, y valorar la denuncia penal', 'Correcto. Arts. 2 y 87; la petición de dinero puede ser delito.'),
  [('abrir indagación previa contra ambos, porque el poder preferente de la Procuraduría alcanza a los funcionarios y empleados judiciales', 'El art. 2 asigna esa acción a las Comisiones de Disciplina Judicial; el art. 3 se refiere al control interno y las personerías.'),
   ('abrir indagación solo contra el secretario, porque es empleado y no funcionario, y remitir a la Comisión lo relativo al juez', 'Las Comisiones disciplinan a funcionarios y también a empleados judiciales.'),
   ('devolver la queja a la ciudadana para que la presente ella misma ante el Tribunal Superior, que es el superior funcional del juez', 'Art. 87: si no es competente, el servidor remite el hecho a la autoridad competente con las pruebas.')],
  'Ley 1952 de 2019, arts. 2 y 87', lib='L1952', d=3, b=4, f='quien', r='Jueces y empleados judiciales: Comisión de Disciplina Judicial.'),

 MQ('M48q04', 'La oficina de control disciplinario interno de la Alcaldía de Neiva investiga al secretario de Hacienda por un contrato. El secretario prueba que el jefe de esa oficina es nombrado por el alcalde, con quien tiene una disputa pública, y que el alcalde ha anunciado en entrevistas «su destitución». Pregunta a usted, procurador judicial, si puede pedir que la Procuraduría asuma el caso. El contrato es de suministro de papelería.',
   'De acuerdo con los artículos 3 y 86 de la Ley 1952 de 2019, sobre el poder preferente, la respuesta correcta es que',
  ('puede pedirlo, y la Procuraduría decide si asume la investigación mediante una decisión motivada, sin quedar obligada', 'Correcto. Art. 86: de oficio o a petición del disciplinado.'),
  [('no puede pedirlo, porque el poder preferente solo se ejerce de oficio y el disciplinado no tiene legitimación para solicitarlo', 'El art. 86 prevé la petición del disciplinado.'),
   ('puede pedirlo, y la Procuraduría queda obligada a asumir el caso por el solo hecho de que el disciplinado lo haya solicitado', 'La Procuraduría decide motivadamente; la petición no la obliga.'),
   ('puede pedirlo solo después del fallo de primera instancia, porque antes la Procuraduría no puede intervenir en el control interno', 'El poder preferente permite iniciar, proseguir o remitir investigaciones en curso (art. 3).')],
  'Ley 1952 de 2019, arts. 3 y 86', lib='L1952', d=3, b=4, f='mejor', r='Preferente: de oficio o a petición del disciplinado, por decisión motivada.'),

 MQ('M48q05', 'Un secretario de Planeación de Duitama cometió en 2024 una falta grave dolosa y renunció en marzo de 2025. En 2026 queda en firme el fallo que le impone suspensión de seis meses con inhabilidad especial. Hoy no trabaja en ninguna entidad pública. Su abogado le dice a usted, procurador judicial, que «el retiro hizo desaparecer la acción y la sanción». El exsecretario ahora tiene un negocio de café.',
   'De acuerdo con los artículos 48 (parágrafo) y 89 de la Ley 1952 de 2019, la consecuencia correcta es que',
  ('la acción procedía pese al retiro, y la suspensión se convierte en salarios de la época de la falta, sin perjuicio de la inhabilidad', 'Correcto. Arts. 89 y 48, parágrafo.'),
  [('la acción se extinguió con la renuncia, porque el código solo se aplica a quienes están ejerciendo funciones públicas al momento del fallo', 'Art. 89: la acción procede aunque el servidor ya no ejerza funciones.'),
   ('la sanción queda en suspenso hasta que el exservidor vuelva a vincularse a una entidad pública, momento en que deberá cumplir los seis meses', 'El parágrafo del art. 48 ordena la conversión en salarios, no la espera.'),
   ('la suspensión se reemplaza por una amonestación escrita, que es la única sanción que puede imponerse a quien ya se retiró del cargo', 'No existe esa sustitución; la suspensión se convierte en salarios.')],
  'Ley 1952 de 2019, arts. 48 (par.) y 89', lib='L1952', d=3, b=4, f='quepasa', r='El retiro no borra la falta: la suspensión se paga en salarios.'),

 MQ('M48q06', 'En Apartadó, el conductor de una ESE desvió una ambulancia que iba vacía a recoger insumos, para llevar a urgencias a una compañera que sufrió un infarto en la oficina; el desvío duró veinte minutos y los insumos se recogieron ese mismo día. Un concejal presenta queja «por uso indebido de bienes del Estado». A usted, procurador judicial, le piden concepto. La ESE tiene tres ambulancias.',
   'De acuerdo con el artículo 9 de la Ley 1952 de 2019, sobre la ilicitud sustancial, su concepto debe ser que',
  ('no hay falta, porque la conducta tuvo justificación y no afectó sustancialmente el deber funcional del conductor', 'Correcto. Art. 9: afectación sustancial sin justificación alguna.'),
  [('hay falta gravísima, porque todo uso de un vehículo oficial para un fin distinto del ordenado es ilícito, sin importar el motivo ni el efecto', 'La ilicitud exige afectación sustancial sin justificación; aquí había una urgencia vital.'),
   ('hay falta leve, porque el desvío existió y el código sanciona toda desviación de los bienes del Estado aunque haya justificación', 'Sin ilicitud sustancial no hay falta, ni siquiera leve.'),
   ('la falta depende del resultado: si la compañera se salvó no hay falta, y si murió sí la hay por haber desviado la ambulancia', 'La responsabilidad objetiva está proscrita (art. 10); el resultado no define la ilicitud.')],
  'Ley 1952 de 2019, arts. 9 y 10', lib='L1952', d=3, b=4, f='mejor', r='Sin afectación sustancial del deber, y con justificación, no hay falta.'),

 MQ('M48q07', 'El tesorero de una ESE de Cereté pagó dos veces la misma factura a un proveedor. El sistema financiero mostraba en pantalla, en rojo, la leyenda «factura pagada», y el procedimiento interno exige consultarlo antes de cada giro. No hay prueba de que conociera el doble pago ni de beneficio alguno; el proveedor devolvió el dinero un mes después. Usted, procurador judicial, revisa la calificación de la culpabilidad.',
   'De acuerdo con los artículos 10, 28 y 29 de la Ley 1952 de 2019, la calificación más ajustada de la conducta del tesorero es',
  ('culpa gravísima, porque omitir mirar una advertencia visible exigida por el procedimiento es una desatención elemental', 'Correcto. Art. 29: desatención elemental.'),
  [('dolo, porque el resultado del doble pago demuestra por sí mismo que el tesorero conocía la ilicitud y quería realizar la conducta', 'El dolo exige conocer y querer; no se deduce del resultado (art. 10).'),
   ('culpa leve, porque cualquier persona puede equivocarse al hacer un giro y ese tipo de error nunca es sancionable en el código', 'Revisar una alerta visible exigida por el procedimiento es un cuidado elemental, no superior.'),
   ('responsabilidad objetiva, porque el daño patrimonial se produjo y el tesorero responde siempre por los pagos que salen de su cuenta', 'La responsabilidad objetiva está proscrita (art. 10).')],
  'Ley 1952 de 2019, arts. 10, 28 y 29', lib='L1952', d=3, b=4, f='comprension', r='Desatención elemental = culpa gravísima.'),

 MQ('M48q08', 'En Lorica, una auxiliar liquidó los viáticos de una comisión aplicando una circular nueva, de redacción ambigua, que la oficina jurídica de la propia alcaldía interpretaba de dos maneras distintas. Escogió una de las dos lecturas razonables; meses después, la jurídica unificó el criterio en el otro sentido y la diferencia, de poco valor, se ajustó en la nómina siguiente. Usted, procurador judicial, revisa la queja.',
   'De acuerdo con el artículo 29 de la Ley 1952 de 2019, la valoración más ajustada de la culpabilidad de la auxiliar es que',
  ('a lo sumo habría culpa leve, que no es sancionable, porque evitar el error exigía más que el cuidado del común', 'Correcto. Art. 29: la culpa leve no se sanciona.'),
  [('hay culpa gravísima, porque aplicar mal una circular de la entidad es siempre una violación manifiesta de reglas de obligatorio cumplimiento', 'No hay violación manifiesta cuando la regla admitía dos lecturas razonables.'),
   ('hay culpa grave, porque cualquier persona del común habría sabido interpretar la circular en el sentido que luego unificó la oficina jurídica', 'Ni la propia oficina jurídica tenía una lectura única.'),
   ('hay dolo, porque la auxiliar escogió deliberadamente una de las dos interpretaciones posibles de la circular que se le había entregado', 'Escoger una lectura razonable no es conocer la ilicitud y quererla.')],
  'Ley 1952 de 2019, art. 29', lib='L1952', d=3, b=4, f='comprension', r='Culpa leve: no se sanciona.'),

 MQ('M48q09', 'Un comisario de familia de Barrancabermeja dejó vencer los términos en el 30 % de los procesos a su cargo durante un semestre. Se probó que llevaba su agenda sin el cuidado que cualquier persona del común pone en sus asuntos, y que no conocía ni buscaba la mora: la culpa grave quedó acreditada. Usted, procurador judicial, revisa el proyecto de fallo, que lo califica como falta gravísima dolosa. El comisario es músico aficionado.',
   'De acuerdo con los artículos 47 (numeral 9), 48 y 55 (numeral 10) de la Ley 1952 de 2019, la calificación y la sanción procedentes son',
  ('falta grave, porque la mora sistemática se cometió con culpa grave, sancionable con suspensión de uno a doce meses', 'Correcto. Art. 47, num. 9, y art. 48.'),
  [('falta gravísima dolosa, con destitución e inhabilidad general de diez a veinte años, porque la mora superó el veinte por ciento de la carga', 'No hay dolo: no conocía ni buscaba la mora; con culpa grave la falta se considera grave.'),
   ('falta leve con amonestación escrita, porque la mora culposa nunca puede ser más que leve en el código, sin importar su proporción', 'La mora sistemática es objetivamente gravísima; con culpa grave baja a grave, no a leve.'),
   ('ninguna, porque la mora solo es sancionable cuando afecta al cien por ciento de los procesos que tiene a cargo el servidor', 'El umbral del art. 55, num. 10, es el veinte por ciento.')],
  'Ley 1952 de 2019, arts. 47 num. 9, 48 y 55 num. 10', lib='L1952', d=3, b=5, f='quepasa', r='Gravísima objetiva con culpa grave: se juzga como grave.'),

 MQ('M48q10', 'En Facatativá, un almacenista entregó bienes de la entidad sin el soporte que exige una regla expresa y de obligatorio cumplimiento del manual, regla que él mismo había firmado al posesionarse. La conducta encaja objetivamente en una falta gravísima y se le probó culpa gravísima, sin dolo. Usted, procurador judicial, revisa la sanción propuesta en el proyecto de fallo. El almacenista lleva quince años en la entidad.',
   'De acuerdo con el artículo 48 de la Ley 1952 de 2019, la sanción que corresponde a una falta gravísima cometida con culpa gravísima es',
  ('destitución e inhabilidad general de ocho a diez años', 'Correcto. Art. 48.'),
  [('destitución e inhabilidad general de diez a veinte años', 'Ese rango es para las gravísimas dolosas.'),
   ('suspensión e inhabilidad especial de tres a dieciocho meses', 'Es la sanción de las faltas graves dolosas.'),
   ('suspensión en el ejercicio del cargo de uno a doce meses', 'Es la sanción de las faltas graves culposas.')],
  'Ley 1952 de 2019, art. 48', lib='L1952', d=2, b=3, f='comprension', r='Gravísima con culpa gravísima: destitución, 8 a 10 años.'),

 MQ('M48q11', 'El tesorero de Pamplona pagó una bonificación prevista en un acuerdo municipal vigente, con concepto favorable de la oficina jurídica y de la asesoría externa de la Gobernación. Un año después, el tribunal administrativo anuló el acuerdo por un vicio de competencia que ninguna autoridad había advertido. Se le abre investigación por los pagos. Usted, procurador judicial, rinde concepto. El tesorero había pedido ambos conceptos por escrito.',
   'De acuerdo con el artículo 31, numeral 8, de la Ley 1952 de 2019, sobre las causales de exclusión de la responsabilidad, su concepto debe ser que',
  ('procede la exclusión, porque obró con la convicción errada e invencible de que su conducta no era falta', 'Correcto. Art. 31, num. 8.'),
  [('responde a título de dolo, porque la nulidad declarada por el tribunal demuestra que el pago siempre fue ilícito y él lo ordenó', 'La nulidad posterior no prueba que conociera la ilicitud.'),
   ('responde a título de culpa, porque todo error sobre la ilicitud es vencible para un tesorero, que tiene el deber de conocer la ley', 'Aquí el error era invencible: lo compartían todas las autoridades consultadas.'),
   ('no puede alegar error, porque esa causal solo aplica a los errores sobre los hechos y nunca a la creencia sobre la licitud', 'El num. 8 regula precisamente el error sobre la ilicitud de la conducta.')],
  'Ley 1952 de 2019, art. 31, num. 8', lib='L1952', d=3, b=4, f='mejor', r='Error invencible sobre la ilicitud: excluye la responsabilidad.'),

 MQ('M48q12', 'En la misma Alcaldía de Pamplona, otro servidor reconoció un subsidio a una persona porque creyó que cumplía la edad exigida; la cédula, que estaba en la carpeta del trámite, mostraba que no la cumplía, y el formato de verificación pedía revisarla. La falta imputada admite la modalidad culposa. Usted, procurador judicial, compara este caso con el del tesorero. El beneficiario es vecino del servidor.',
   'Frente al error invencible del tesorero, en este caso el artículo 31, numeral 8, de la Ley 1952 de 2019 conduce a que',
  ('el error de hecho era vencible, de modo que la conducta se sanciona a título de culpa, ya que la falta admite esa modalidad', 'Correcto. Art. 31, num. 8: error de hecho vencible.'),
  [('el error excluye la responsabilidad igual que en el caso del tesorero, porque todo error de buena fe produce el mismo efecto', 'El efecto depende de si el error era vencible o invencible.'),
   ('la conducta se sanciona a título de dolo, porque el servidor tuvo la cédula a su alcance y por eso debe presumirse que conocía la edad', 'El dolo no se presume; el error vencible lleva a la culpa.'),
   ('no hay falta, porque el error sobre la edad de un beneficiario es un hecho ajeno al deber funcional del servidor que reconoce el subsidio', 'Verificar los requisitos es parte del deber funcional.')],
  'Ley 1952 de 2019, art. 31, num. 8', lib='L1952', d=3, b=4, f='contrastado', r='Error de hecho vencible: se sanciona a título de culpa.'),

 MQ('M48q13', 'La asistente de su despacho de procurador judicial en Mocoa no se presentó durante seis días hábiles: una avalancha destruyó el puente de su vereda, se cayeron las comunicaciones y la Gobernación declaró la calamidad pública. Al séptimo día llegó con la constancia de la Unidad de Gestión del Riesgo. Un compañero le sugiere a usted que ponga el caso en conocimiento como abandono del cargo. La asistente vive con su madre.',
   'De acuerdo con los artículos 31 y 55, numeral 5, de la Ley 1952 de 2019, lo que a usted le corresponde como jefe inmediato es',
  ('no tratarlo como abandono, porque la ausencia tuvo justificación por fuerza mayor y el tipo exige que sea sin justificación', 'Correcto. Art. 55, num. 5, y art. 31 (fuerza mayor).'),
  [('ponerlo en conocimiento como falta gravísima, porque toda ausencia de cinco días o más configura abandono del cargo sin excepción', 'El tipo exige ausencia «sin justificación».'),
   ('descontar los seis días del salario y anotar en la hoja de vida una amonestación, como medida correctiva del jefe inmediato', 'No hay falta que corregir; la amonestación es una sanción que requiere proceso.'),
   ('exigirle que pruebe que intentó llegar a pie por otra ruta, porque la fuerza mayor solo se acepta si el servidor agotó todos los caminos', 'Requisito inventado: la calamidad acreditada justifica la ausencia.')],
  'Ley 1952 de 2019, arts. 31 y 55, num. 5', lib='L1952', d=3, b=4, f='mejor', r='Abandono exige ausencia sin justificación: la fuerza mayor la excluye.'),

 MQ('M48q14', 'Un funcionario de catastro de Chiquinquirá cobró cada mes, desde el 1 de marzo de 2024 hasta el 30 de septiembre de 2026, una suma no autorizada a los propietarios que pedían certificados, con el mismo propósito y modo. La conducta es falta disciplinaria continuada. No se ha notificado fallo de primera instancia. Usted, procurador judicial, calcula el término de prescripción. El funcionario fue trasladado de dependencia en octubre de 2026.',
   'De acuerdo con el artículo 33 de la Ley 1952 de 2019, modificado por el artículo 7 de la Ley 2094 de 2021, la acción prescribe, si no se interrumpe, el',
  ('30 de septiembre de 2031, a los cinco años contados desde el último acto de la conducta continuada', 'Correcto. Continuadas: desde el último acto.'),
  [('1 de marzo de 2029, a los cinco años contados desde el primer cobro que hizo el funcionario', 'En las continuadas el término corre desde el último acto.'),
   ('30 de septiembre de 2038, a los doce años contados desde el último acto, por tratarse de una falta gravísima', 'Los doce años son para las faltas del art. 52, no para esta.'),
   ('30 de septiembre de 2029, a los tres años contados desde el último acto, término de la acción disciplinaria', 'El término general es de cinco años.')],
  'Ley 1952 de 2019, art. 33 (Ley 2094, art. 7)', lib='DPROC', d=3, b=5, f='calculo', r='Falta continuada: cinco años desde el último acto.'),
]

QS2 = [
 MQ('M48q15', 'En la Alcaldía de Cartago, el jefe de la oficina de control disciplinario interno instruyó la investigación contra una inspectora de policía, formuló el pliego de cargos y ahora anuncia que él mismo adelantará el juicio y dictará el fallo «porque conoce mejor el expediente». La oficina tiene otro abogado del nivel profesional. La defensa de la inspectora le pide a usted, procurador judicial, que intervenga. La inspectora trabaja en zona rural.',
   'De acuerdo con el artículo 12 de la Ley 1952 de 2019, modificado por el artículo 3 de la Ley 2094 de 2021, la advertencia correcta es que',
  ('el funcionario que instruyó no puede adelantar el juzgamiento, que debe quedar a cargo de un funcionario diferente', 'Correcto. Art. 12: el instructor no puede ser el mismo que juzga.'),
  [('el jefe puede juzgar, porque la separación entre instrucción y juzgamiento solo se exige en los procesos que adelanta la Procuraduría', 'El art. 12 es una garantía de todo proceso disciplinario.'),
   ('el jefe puede juzgar, siempre que la defensa no lo haya recusado antes de que se formulara el pliego de cargos contra la inspectora', 'La separación no depende de una recusación oportuna; es una regla del proceso.'),
   ('la separación solo se exige en la segunda instancia, de modo que en la primera el mismo funcionario puede instruir y fallar', 'La regla rige en la primera instancia, entre instrucción y juzgamiento.')],
  'Ley 1952 de 2019, art. 12 (Ley 2094, art. 3)', lib='L1952', d=3, b=4, f='quien', r='Quien instruye no juzga.'),

 MQ('M48q16', 'En la Gobernación del Quindío, en Armenia, la oficina de control disciplinario interno absolvió en primera instancia a un profesional universitario. El nominador, al resolver la apelación del quejoso, revocó la absolución y lo sancionó por primera vez con suspensión de cuatro meses. El servidor pregunta a usted, procurador judicial, si esa decisión ya es definitiva «porque era la segunda instancia». El servidor es ingeniero civil.',
   'De acuerdo con el artículo 12 de la Ley 1952 de 2019 y su artículo 93, modificado por el artículo 14 de la Ley 2094 de 2021, la respuesta correcta es que',
  ('tiene derecho a la doble conformidad de esa primera sanción, cuya decisión final está a cargo de la Procuraduría', 'Correcto. Arts. 12 y 93.'),
  [('la decisión es definitiva, porque la segunda instancia agota la vía disciplinaria y solo queda acudir a la jurisdicción contenciosa', 'La primera condena impuesta en segunda instancia activa la doble conformidad.'),
   ('puede pedir la doble conformidad, que resolverá el mismo nominador por vía de reposición, ya que fue él quien impuso la sanción', 'La doble conformidad exige una autoridad diferente; la decisión final es de la Procuraduría.'),
   ('solo puede presentar una acción de tutela, porque la doble conformidad se reserva a los fallos que profiere el Procurador General', 'El art. 12 la reconoce a todo disciplinable sancionado.')],
  'Ley 1952 de 2019, arts. 12 y 93 (Ley 2094, arts. 3 y 14)', lib='L2094', d=3, b=5, f='quien', r='Primera sanción en segunda instancia: doble conformidad, decide la PGN.'),

 MQ('M48q17', 'La Procuraduría notificó el 1 de diciembre de 2026 a un concejal de Villavicencio, en ejercicio, el fallo que lo sanciona con suspensión de cinco meses por una falta grave dolosa. El presidente del Concejo pregunta a usted, procurador judicial, si debe llamar ya al siguiente en la lista, y el concejal cree que «si no presenta un recurso, la sanción queda en firme». El Concejo sesiona los martes.',
   'De acuerdo con la sentencia C-030 de 2023 y el auto de unificación del Consejo de Estado del 3 de diciembre de 2024, la respuesta correcta es que',
  ('la suspensión no se ejecuta aún, porque la revisa de forma automática el juez contencioso, y el concejal puede defenderse en 30 días', 'Correcto. Revisión automática, no rogada, con efecto suspensivo.'),
  [('la suspensión se ejecuta de inmediato, porque la Procuraduría ejerce una función jurisdiccional y su fallo es definitivo y obligatorio', 'La C-030 declaró que la función es administrativa.'),
   ('la suspensión queda en firme si el concejal no interpone en 30 días el recurso, porque la revisión solo opera a solicitud de parte', 'La revisión es automática e inmediata, obligatoria y no rogada.'),
   ('la suspensión solo puede revisarla el juez si el concejal presenta antes una acción de tutela por violación de sus derechos políticos', 'No hace falta tutela: la revisión opera por ministerio de la decisión de la Corte.')],
  'C-030 de 2023; Consejo de Estado, auto de unificación del 3 dic. 2024', lib='C030P', d=3, b=5, f='quepasa', r='Elegido suspendido: revisión automática del juez, sin ejecución entretanto.'),

 MQ('M48q18', 'La Procuraduría sancionó a una exalcaldesa de Zipaquirá con suspensión de dos meses por una falta cometida durante su mandato; como el período ya había terminado, la sanción se convirtió en multa equivalente a dos meses de salario, sin inhabilidad. La exalcaldesa quiere que el juez revise la sanción «de forma automática, como pasa con los concejales en ejercicio». Le consulta a usted, procurador judicial.',
   'A diferencia del concejal en ejercicio suspendido, según el auto de unificación del Consejo de Estado del 3 de diciembre de 2024, en este caso',
  ('no procede la revisión, porque la multa no afecta sus derechos políticos, y la vía es la nulidad y restablecimiento en cuatro meses', 'Correcto. Auto de unificación; CPACA, art. 164.'),
  [('procede la revisión automática, porque toda sanción a quien fue elegido popularmente debe pasar por el juez contencioso antes de ejecutarse', 'La revisión procede solo contra destitución, suspensión o inhabilidad.'),
   ('procede la revisión automática, pero solo después de que la exalcaldesa pague la multa y presente el comprobante ante el Consejo de Estado', 'Condición inventada; además la revisión no procede contra multas.'),
   ('no procede ningún control judicial, porque la multa impuesta por la Procuraduría es definitiva y no admite demanda ante la jurisdicción', 'Procede la nulidad y restablecimiento del derecho.')],
  'Consejo de Estado, auto de unificación del 3 dic. 2024; CPACA, art. 164', lib='CE2024', d=3, b=5, f='contrastado', r='Multa a exalcalde: no hay revisión; nulidad y restablecimiento en 4 meses.'),

 MQ('M48q19', 'En una audiencia en Bucaramanga, usted, procurador judicial, advierte que un agente de tránsito aportó como prueba un comparendo cuyo registro original, según el sistema, fue alterado para cambiar la placa del vehículo infractor. El juez sigue con la audiencia. Su sustanciador le sugiere «esperar a que termine el proceso para no entorpecerlo» antes de informar a alguien. La audiencia se transmite por una plataforma virtual.',
   'De acuerdo con los artículos 38, numeral 25, 61, numeral 3, y 87 de la Ley 1952 de 2019, lo que usted debe hacer es',
  ('denunciar sin demora el posible delito y poner los hechos en conocimiento de la autoridad disciplinaria competente con las pruebas', 'Correcto. Arts. 38, num. 25, y 87.'),
  [('esperar a que termine el proceso, porque el deber de denunciar se cumple en cualquier momento y retardarlo no tiene consecuencias', 'Omitir o retardar la denuncia es falta gravísima (art. 61, num. 3).'),
   ('limitarse a dejar una constancia en el acta, porque solo la víctima del delito puede formular la denuncia penal correspondiente', 'El deber de denunciar es de todo servidor (art. 38, num. 25).'),
   ('informar solo al juez de la causa, porque el agente del Ministerio Público no tiene el deber de denunciar los delitos que advierte', 'El procurador judicial es servidor público y tiene ese deber.')],
  'Ley 1952 de 2019, arts. 38 num. 25, 61 num. 3 y 87', lib='L1952', d=3, b=4, f='quesigue', r='Lo que se ve en el cargo se denuncia ya: retardarlo es gravísimo.'),

 MQ('M48q20', 'La sustanciadora de su despacho de procurador judicial en San Gil le cuenta, en confianza, que su hermano, almacenista de la alcaldía, se lleva a su casa elementos de oficina de la entidad. Le pregunta a usted si está obligada a presentar la queja disciplinaria contra él, porque teme que se rompa la relación familiar. Ella supo los hechos en una reunión familiar, no en ejercicio de sus funciones.',
   'De acuerdo con el artículo 88 de la Ley 1952 de 2019, sobre la exoneración del deber de formular quejas, la respuesta correcta es que',
  ('no está obligada a formular queja contra su hermano, pariente en segundo grado de consanguinidad', 'Correcto. Art. 88: hasta el cuarto grado de consanguinidad.'),
  [('está obligada, porque la exoneración solo cubre al cónyuge y al compañero permanente, no a los hermanos', 'El art. 88 incluye a los parientes hasta el cuarto grado de consanguinidad.'),
   ('está obligada, porque la exoneración por parentesco solo protege a los padres y a los hijos del servidor', 'El grado es más amplio: cuarto de consanguinidad.'),
   ('está obligada, porque su condición de servidora de la Procuraduría la excluye de la exoneración por parentesco', 'El art. 88 no hace esa distinción.')],
  'Ley 1952 de 2019, art. 88', lib='L1952', d=2, b=3, f='comprension', r='Exoneración: cónyuge, compañero y parientes hasta el cuarto grado.'),

 MQ('M48q21', 'En su despacho de procurador judicial en Ibagué, el auxiliar dejó dos tardes seguidas la ventanilla de atención sin avisar durante quince minutos para ir a la cafetería; ningún usuario se quedó sin atención, ningún término se afectó y él reconoció el hecho. Su asistente le sugiere a usted abrir un proceso disciplinario «para que quede el antecedente». El auxiliar es el más joven del equipo.',
   'De acuerdo con el artículo 68 de la Ley 1952 de 2019, sobre la preservación del orden interno, lo procedente es',
  ('adoptar usted una medida correctiva sin procedimiento formal, que no genera antecedente disciplinario', 'Correcto. Art. 68.'),
  [('poner el hecho en conocimiento de la autoridad disciplinaria para que abra proceso y quede registrado el antecedente', 'Los hechos de menor grado se corrigen sin proceso y sin antecedente.'),
   ('descontar del salario del auxiliar el tiempo de ausencia y anotar en su hoja de vida una amonestación escrita', 'La amonestación es una sanción que exige proceso; aquí basta la medida correctiva.'),
   ('esperar a que se repita una tercera vez, porque el código solo permite actuar ante faltas que se cometen de forma reiterada', 'No existe esa regla; el jefe inmediato corrige desde el primer hecho.')],
  'Ley 1952 de 2019, art. 68', lib='L1952', d=2, b=3, f='mejor', r='Lo menor se corrige sin proceso ni antecedente.'),

 MQ('M48q22', 'Una profesional de la Gobernación del Chocó, en Quibdó, le entrega a usted, procurador judicial, videos de cuatro reuniones en las que su jefe la ridiculiza ante sus compañeros, la llama «inútil» y se burla de su acento. Ella es servidora pública de carrera. El jefe responde que «son bromas» y que el acoso laboral «solo lo conocen los jueces del trabajo». La profesional es economista.',
   'De acuerdo con los artículos 7, 10 y 12 de la Ley 1010 de 2006, la orientación correcta que usted le da a la profesional es que',
  ('se presume acoso por ser repetido y público, y al cometerlo un servidor es falta gravísima de competencia del Ministerio Público', 'Correcto. Arts. 7, 10 y 12 de la Ley 1010.'),
  [('el caso es de los jueces del trabajo, porque toda controversia sobre acoso laboral se tramita en la jurisdicción ordinaria laboral', 'Si la víctima es servidora pública, la competencia es disciplinaria (art. 12).'),
   ('no hay acoso, porque las expresiones ocurrieron en reuniones de trabajo y forman parte del poder de dirección del superior jerárquico', 'Burlarse en público no es ejercer el poder de dirección; se presume acoso (art. 7).'),
   ('la conducta es falta leve, porque el acoso laboral entre servidores públicos se sanciona con amonestación en el código disciplinario', 'El art. 10 la califica como falta gravísima.')],
  'Ley 1010 de 2006, arts. 7, 10 y 12', lib='L1010', d=3, b=4, f='quien', r='Acoso de un servidor: gravísima, la conoce el Ministerio Público.'),

 MQ('M48q23', 'Durante una emergencia por inundaciones en Santa Marta, la directora de una dependencia de la Alcaldía pidió por memorando a todo su equipo atender turnos extra los fines de semana durante tres semanas para mantener la entrega de ayudas, y evaluó a todos con los mismos indicadores de casos atendidos. Un funcionario que se negó a los turnos presenta queja por acoso laboral. La dependencia queda en el centro histórico.',
   'A diferencia del caso de las burlas en público, de acuerdo con el artículo 8 de la Ley 1010 de 2006, la conducta de la directora',
  ('no es acoso, porque pedir deberes extras necesarios para el servicio y evaluar con indicadores objetivos está permitido', 'Correcto. Art. 8 y su parágrafo.'),
  [('es acoso, porque cualquier exigencia de trabajo por fuera de la jornada ordinaria constituye por sí misma persecución laboral', 'El art. 8 permite pedir deberes extras necesarios para la continuidad del servicio.'),
   ('es acoso, porque toda evaluación de desempeño que cause inconformidad al evaluado se presume hostil y busca inducir su renuncia', 'La evaluación con indicadores objetivos y generales no es acoso.'),
   ('es acoso, porque basta la queja del funcionario para que se presuma la conducta y se invierta la carga de la prueba contra la jefa', 'La presunción exige conductas repetidas y públicas, no la sola queja.')],
  'Ley 1010 de 2006, art. 8', lib='L1010', d=3, b=4, f='contrastado', r='Exigir con justificación y medir con objetividad no es acoso.'),

 MQ('M48q24', 'Una trabajadora oficial de una empresa industrial y comercial del Estado con sede en Cúcuta presentó en junio de 2026 una queja por acoso laboral contra su jefe. En agosto de 2026, la empresa terminó unilateralmente su contrato de trabajo. Usted, procurador judicial, conoce del caso, y la autoridad competente ya verificó la ocurrencia de las conductas denunciadas. La trabajadora es madre de dos hijos.',
   'De acuerdo con los artículos 6 y 11 de la Ley 1010 de 2006, sobre las garantías contra actitudes retaliatorias, la consecuencia correcta es que',
  ('la terminación carece de efecto, porque se dio dentro de los seis meses siguientes a la queja y se verificaron los hechos', 'Correcto. Art. 11 de la Ley 1010.'),
  [('la terminación es válida, porque a los trabajadores oficiales no les aplica la ley de acoso, que solo protege a los empleados públicos', 'El art. 6 incluye a los trabajadores oficiales entre los sujetos pasivos.'),
   ('la terminación solo carece de efecto si se dio dentro de los treinta días siguientes a la queja presentada por la trabajadora', 'El término es de seis meses, no de treinta días.'),
   ('la terminación es válida mientras un juez no condene penalmente al jefe, porque la garantía exige una sentencia penal previa', 'Basta que la autoridad competente verifique los hechos.')],
  'Ley 1010 de 2006, arts. 6 y 11', lib='L1010', d=3, b=4, f='quepasa', r='Represalia en seis meses tras la queja: sin efecto, si se verifican los hechos.'),

 MQ('M48q25', 'Usted es procurador judicial en Manizales y superior inmediato de un sustanciador de carrera. El período de evaluación del desempeño 2026-2027 vence el viernes 30 de abril de 2027. Tiene audiencias toda la primera semana de mayo y piensa calificar «a finales de mes». El sustanciador le pregunta hasta cuándo tiene plazo. El lunes 10 de mayo de 2027 es festivo y no hay otro festivo hasta el 31 de mayo.',
   'De acuerdo con el artículo 227 del Decreto Ley 262 de 2000, el último día para calificar al sustanciador y la consecuencia de no hacerlo son',
  ('el lunes 24 de mayo de 2027, quince días hábiles después, y no calificar a tiempo es causal de mala conducta', 'Correcto. Art. 227 del Decreto Ley 262.'),
  [('el sábado 15 de mayo de 2027, quince días calendario después, y no calificar a tiempo solo genera un llamado de atención verbal', 'El término es de días hábiles y el incumplimiento es causal de mala conducta.'),
   ('el viernes 21 de mayo de 2027, quince días hábiles después, y no calificar a tiempo es causal de mala conducta', 'Olvida descontar el festivo del 10 de mayo.'),
   ('el martes 1 de junio de 2027, veinte días hábiles después, y no calificar a tiempo deja al sustanciador con la máxima calificación', 'El término es de quince días hábiles y no existe esa consecuencia.')],
  'Decreto Ley 262 de 2000, art. 227', lib='D262E', d=3, b=5, f='calculo', r='Calificar: 15 días hábiles tras el 30 de abril; si no, mala conducta.'),

 MQ('M48q26', 'En el mismo despacho de Manizales, meses antes de la calificación, usted presentó queja disciplinaria contra el sustanciador por la pérdida de un expediente, que sigue en trámite. Al acercarse la calificación anual, el sustanciador le pide que se declare impedido para calificarlo, porque «quien lo denunció no puede ser imparcial». Usted ha documentado mes a mes sus indicadores de producción.',
   'De acuerdo con el artículo 233 del Decreto Ley 262 de 2000, sobre impedimentos y recusaciones en la evaluación del desempeño, lo correcto es',
  ('calificarlo usted, porque la queja disciplinaria que presentó no genera impedimento ni recusación', 'Correcto. Art. 233 del Decreto Ley 262.'),
  [('declararse impedido, porque presentar una queja contra el calificado lo inhabilita siempre para evaluarlo en ese período', 'El art. 233 dispone que en ningún caso la queja genera impedimento.'),
   ('pedir a la Comisión de Carrera que designe otro calificador, porque la queja pendiente obliga a cambiar de evaluador', 'No hay tal obligación; el calificador es el superior inmediato (art. 229).'),
   ('aplazar la calificación hasta que termine el proceso disciplinario, para que el resultado de este se refleje en la evaluación', 'Aplazarla incumple el término del art. 227 y mezcla dos procedimientos distintos.')],
  'Decreto Ley 262 de 2000, arts. 229 y 233', lib='D262E', d=3, b=4, f='comprension', r='La queja no impide calificar.'),

 MQ('M48q27', 'En Pasto, usted, procurador judicial, calificó como satisfactorio a su asistente de carrera el 20 de mayo de 2026. El 10 de julio de 2026, ante un descenso fuerte del rendimiento que tiene documentado, decide hacerle «ya mismo» una calificación extraordinaria para que quede en firme una calificación no satisfactoria. Su sustanciador le dice que basta una resolución firmada por usted. La asistente trabaja en el despacho hace seis años.',
   'De acuerdo con el artículo 230 del Decreto Ley 262 de 2000, sobre la calificación extraordinaria, la respuesta correcta es que',
  ('la ordena el Procurador General con información soportada, y solo si pasaron tres meses desde la última calificación', 'Correcto. Art. 230 del Decreto Ley 262.'),
  [('puede hacerla usted por resolución en cualquier momento, porque el superior inmediato es quien califica a sus empleados de carrera', 'La extraordinaria la ordena el Procurador General, no el calificador.'),
   ('puede hacerla usted, pero solo si la asistente lo acepta por escrito, porque la calificación extraordinaria requiere su consentimiento', 'No se requiere consentimiento del calificado.'),
   ('la ordena la Comisión de Carrera a solicitud del calificador, siempre que hayan pasado seis meses desde la última calificación', 'Ni la autoridad ni el término son esos.')],
  'Decreto Ley 262 de 2000, art. 230', lib='D262E', d=3, b=4, f='quien', r='Extraordinaria: la ordena el Procurador General, tres meses después.'),

 MQ('M48q28', 'La Procuraduría sancionó con suspensión de tres meses a un exfuncionario de la Alcaldía de Popayán por una falta grave culposa cometida en ese cargo. Cuando el fallo quedó en firme, ya trabajaba como profesional en la Gobernación del Cauca. A usted, procurador judicial, le corresponde gestionar que la sanción se cumpla. El alcalde dice que «ya no es asunto suyo» y la Gobernación no ha recibido ninguna comunicación.',
   'De acuerdo con el parágrafo del artículo 49 de la Ley 1952 de 2019, para que la suspensión se haga efectiva lo procedente es',
  ('comunicar la sanción al representante legal de la Gobernación, donde hoy presta servicios, para que la ejecute', 'Correcto. Art. 49, parágrafo.'),
  [('comunicarla solo al alcalde de Popayán, porque la sanción únicamente puede ejecutarla la entidad donde se cometió la falta', 'El parágrafo ordena comunicarla a la entidad oficial donde hoy presta servicios.'),
   ('convertir de inmediato la suspensión en salarios, porque el sancionado ya no trabaja en la entidad donde se originó la falta', 'La conversión del art. 48 procede solo si ya no ejerce funciones públicas.'),
   ('archivar la ejecución, porque la sanción pierde efecto cuando el servidor se vincula a otra entidad antes de que el fallo quede en firme', 'No existe esa causal; la sanción se hace efectiva donde preste servicios.')],
  'Ley 1952 de 2019, arts. 48 (par.) y 49 (par.)', lib='L1952', d=3, b=4, f='quesigue', r='Sanción de quien cambió de entidad: se comunica a su nuevo jefe.'),
]

QS = QS1 + QS2

PACK = MOD('M48', '48', 'El poder disciplinario y la dirección del despacho del procurador judicial',
  'Sujetos disciplinables, poder preferente, particulares, ilicitud sustancial, culpabilidad, causales de exclusión, clasificación y sanción de las faltas, prescripción, separación entre instrucción y juzgamiento, doble conformidad, elección popular tras la C-030 de 2023, deber de denunciar, orden interno, acoso laboral y evaluación del desempeño en la Procuraduría',
  '#F0E6DA', 'oficial', [1, 13, 11],
  'Función 1 (intervenir en defensa del orden jurídico y recibir y tramitar quejas), función 13 (dirigir el personal del despacho: evaluación, orden interno y prevención del acoso laboral) y función 11 (apoyar la ejecución de las decisiones disciplinarias)', 3,
  LECC, MAPA, QS, CARDS)

EX = {
'M48q01': '''**La regla.** Son sujetos disciplinables los particulares que cumplen labores de **interventoría o supervisión** en contratos estatales (Ley 1952 de 2019, art. 70). Estos particulares solo responden por las **faltas gravísimas** descritas para ellos (art. 72), con multa e inhabilidad (art. 73), y los juzgan la Procuraduría y las personerías (art. 92, texto de la Ley 2094 de 2021, art. 13).

**Interpretación.** La razón es funcional: el interventor ejerce un control que el Estado le confía sobre la ejecución del contrato. No se vuelve servidor público, pero tampoco escapa del régimen disciplinario por ser contratista.

**En este caso.** Firmar actas de recibo de obras no construidas es una conducta que el procurador debe poner en conocimiento de la Procuraduría como posible falta gravísima del particular, sin perjuicio de las responsabilidades fiscal y penal. Que el veedor sea docente jubilado es irrelevante.

**Las trampas.** Creer que el contratista solo responde fiscal y penalmente; aplicarle todo el catálogo de faltas de los servidores; exigir un nombramiento de planta.''',
'M48q02': '''**La regla.** El artículo 70 de la Ley 1952 de 2019 dispone que **no son disciplinables los particulares que presten servicios públicos**, salvo que, en ejercicio de esas actividades, cumplan funciones públicas.

**Interpretación.** El criterio no es el servicio que se presta, sino la **función pública** que se ejerce. Recoger residuos por concesión es un servicio público, no el ejercicio de prerrogativas propias del Estado. La concesión no transforma a los trabajadores de la empresa en servidores públicos.

**En este caso.** El operario no es sujeto disciplinable. El procurador no puede tramitar la queja como disciplinaria contra él; el usuario conserva otras vías de reclamación frente a la empresa. Que viva en un conjunto residencial es irrelevante.

**Las trampas.** Es el contraste del caso anterior: el interventor sí es disciplinable porque ejerce un control confiado por el Estado; el prestador del servicio, no. Distractores: tratar a todo prestador como servidor, convertir la concesión en vínculo público, o afirmar que a los particulares se les aplican faltas leves, cuando solo responden por gravísimas.''',
'M48q03': '''**La regla.** A las Comisiones Nacional y Seccionales de Disciplina Judicial les corresponde ejercer la acción disciplinaria contra **los funcionarios y empleados judiciales** (Ley 1952 de 2019, art. 2, texto de la Ley 2094). El servidor que conoce un hecho y no es competente lo pone en conocimiento de la autoridad competente **con las pruebas** que tenga (art. 87). Además, debe denunciar los delitos que conozca (art. 38, num. 25).

**Interpretación.** El poder preferente de la Procuraduría (art. 3) se predica de las oficinas de control disciplinario interno y de las personerías, no de la jurisdicción disciplinaria.

**En este caso.** La queja comprende al juez (funcionario) y al secretario (empleado): ambos van a la Comisión Seccional, con el audio. La petición de dinero puede ser un delito, de modo que el procurador también debe valorar la denuncia penal. El oficio de la ciudadana es irrelevante.

**Las trampas.** Abrir indagación desde la Procuraduría; separar al secretario como si fuera de competencia de la Procuraduría; devolver la queja a la ciudadana en lugar de remitirla.''',
'M48q04': '''**La regla.** La Procuraduría es titular del ejercicio **preferente** del poder disciplinario y puede iniciar, proseguir o remitir investigaciones de los órganos de control interno y de las personerías (Ley 1952 de 2019, art. 3). Puede asumir la investigación iniciada por otro organismo **mediante decisión motivada, de oficio o a petición del disciplinado** (art. 86).

**Interpretación.** El poder preferente protege la imparcialidad cuando hay razones para temer que el control interno no sea independiente. Pero es una facultad: la Procuraduría la ejerce con una decisión motivada, no por la sola petición.

**En este caso.** El secretario puede pedirlo con las pruebas de la disputa con el alcalde, que es quien nombra al jefe de control interno. La Procuraduría decidirá motivadamente si asume. El objeto del contrato es irrelevante.

**Las trampas.** Negar la legitimación del disciplinado; convertir la petición en una orden obligatoria; creer que la preferencia solo opera después del fallo de primera instancia.''',
'M48q05': '''**La regla.** Son destinatarios del código los servidores públicos **aunque se encuentren retirados del servicio** (Ley 1952 de 2019, arts. 25 y 89). Si el disciplinado ya no ejerce funciones públicas cuando el fallo queda en firme y no es posible ejecutar la sanción, el término de suspensión se **convierte en salarios básicos devengados al momento de la falta**, sin perjuicio de la inhabilidad (art. 48, par.).

**Interpretación.** La renuncia no puede ser una vía de escape. Por eso la acción sigue y la sanción se transforma en una consecuencia ejecutable.

**En este caso.** Falta grave dolosa: suspensión e inhabilidad especial (3 a 18 meses, art. 48). Como el exsecretario no tiene vínculo público, los seis meses se convierten en salarios de 2024, y la inhabilidad especial se mantiene. El negocio de café es irrelevante.

**Las trampas.** Creer que el retiro extinguió la acción; dejar la sanción «en espera» de un nuevo vínculo; sustituirla por amonestación.''',
'M48q06': '''**La regla.** La conducta es ilícita cuando **afecta sustancialmente el deber funcional sin justificación alguna** (Ley 1952 de 2019, art. 9, texto de la Ley 2094). Queda proscrita toda forma de responsabilidad objetiva (art. 10).

**Interpretación.** La ilicitud sustancial exige dos cosas: afectación sustancial del deber y ausencia de justificación. No basta una desviación formal de la regla.

**En este caso.** El conductor desvió veinte minutos una ambulancia vacía para salvar la vida de una persona que sufría un infarto, y los insumos se recogieron ese día. Hubo justificación y no hubo afectación sustancial del servicio. El concepto del procurador debe ser que no hay falta. El número de ambulancias de la ESE es un dato irrelevante.

**Las trampas.** Declarar ilícito todo uso distinto de un bien oficial; sancionar como leve una conducta sin ilicitud sustancial; hacer depender la falta del resultado médico, lo que sería responsabilidad objetiva.''',
'M48q07': '''**La regla.** La culpa es **gravísima** cuando se incurre en la falta por ignorancia supina, **desatención elemental** o violación manifiesta de reglas de obligatorio cumplimiento; es **grave** por inobservancia del cuidado que cualquier persona del común imprime a sus actuaciones; la **leve** no es sancionable (Ley 1952 de 2019, art. 29). El dolo exige conocer los hechos, su ilicitud y quererla (art. 28). La responsabilidad objetiva está proscrita (art. 10).

**Interpretación.** El resultado (doble pago) no prueba por sí mismo el dolo. Lo que se mide es la diligencia: ¿qué tan elemental era el cuidado omitido?

**En este caso.** La pantalla mostraba en rojo «factura pagada» y el procedimiento exigía consultarla antes de cada giro. Omitir esa verificación es una desatención elemental: culpa gravísima. La devolución posterior del dinero puede ser un atenuante (art. 50), pero no cambia la forma de culpabilidad.

**Las trampas.** Deducir el dolo del resultado; llamar culpa leve a la omisión de un control básico; aplicar responsabilidad objetiva.''',
'M48q08': '''**La regla.** La culpa grave es la inobservancia del cuidado necesario que **cualquier persona del común** imprime a sus actuaciones, y **la culpa leve no es sancionable** (Ley 1952 de 2019, art. 29).

**Interpretación.** Si evitar el error exigía un cuidado superior al del común (por ejemplo, adivinar cuál de dos lecturas razonables de una norma ambigua acogería después la oficina jurídica), a lo sumo hay culpa leve. Escoger una interpretación razonable tampoco es dolo.

**En este caso.** La circular era ambigua, la propia oficina jurídica la leía de dos maneras y la diferencia, de poco valor, se ajustó en la nómina siguiente. El procurador debe conceptuar que no hay culpa sancionable.

**Las trampas.** Calificar de violación manifiesta una regla que no era clara; exigir a la auxiliar más de lo que sabía la oficina jurídica; confundir elegir una lectura con querer la ilicitud. Compárese con el caso del tesorero de Cereté: allí la advertencia era visible y el control era elemental.''',
'M48q09': '''**La regla.** La mora sistemática, que equivale a incumplir los términos en una proporción que represente **el 20 % de la carga laboral**, es falta gravísima (Ley 1952 de 2019, art. 55, num. 10). Pero **la falta objetivamente gravísima cometida con culpa grave se considera falta grave** (art. 47, num. 9). La falta grave culposa se sanciona con **suspensión de uno a doce meses** (art. 48).

**Paso a paso.** 1) ¿Se cumple el tipo objetivo? Sí: 30 % de los procesos fuera de término supera el 20 %. 2) ¿Forma de culpabilidad? Culpa grave probada; no hay dolo, porque no conocía ni buscaba la mora. 3) Aplicar el art. 47, num. 9: la falta se considera grave. 4) Grave y culposa: suspensión de 1 a 12 meses.

**Interpretación.** El código separa el tipo objetivo de la culpabilidad: la conducta sigue descrita como gravísima, pero la ley ajusta su tratamiento cuando no hay dolo ni culpa gravísima, para que la sanción sea proporcional.

**En este caso.** El proyecto que la califica como gravísima dolosa debe corregirse. La afición musical del comisario es irrelevante.

**Las trampas.** Imponer destitución sin dolo; bajar la falta a leve; exigir que la mora afecte todos los procesos.''',
'M48q10': '''**La regla.** El artículo 48 de la Ley 1952 de 2019 fija los límites: destitución e inhabilidad general de **10 a 20 años** para las gravísimas dolosas; de **8 a 10 años** para las gravísimas realizadas con **culpa gravísima**; suspensión e inhabilidad especial de 3 a 18 meses para las graves dolosas; suspensión de 1 a 12 meses para las graves culposas; multa para las leves dolosas y amonestación escrita para las leves culposas.

**Interpretación.** La forma de culpabilidad mueve el rango. La culpa gravísima no cambia la naturaleza de la sanción (sigue siendo destitución), pero reduce el máximo de la inhabilidad.

**En este caso.** El almacenista incurrió en falta gravísima con culpa gravísima: destitución e inhabilidad general de ocho a diez años. Dentro de ese rango, el operador gradúa con el artículo 50 (por ejemplo, ausencia de antecedentes). Los quince años de servicio pueden ser relevantes para la graduación, no para el rango.

**Las trampas.** Aplicar el rango doloso; confundir la gravísima culposa con una grave; olvidar que la suspensión es para faltas graves.''',
'M48q11': '''**La regla.** Está exento de responsabilidad quien realiza la conducta **con la convicción errada e invencible de que no constituye falta disciplinaria** (Ley 1952 de 2019, art. 31, num. 8). La conciencia de la ilicitud se entiende cumplida si el disciplinable tuvo oportunidad razonable de actualizar su conocimiento.

**Interpretación.** El error es invencible cuando, aun con la diligencia exigible, el servidor no podía saber que actuaba ilícitamente. Pedir conceptos por escrito a quienes tienen la competencia para darlos es una forma de diligencia, no de descuido.

**En este caso.** El acuerdo estaba vigente, la oficina jurídica y la asesoría externa conceptuaron favorablemente y el vicio de competencia no lo advirtió ninguna autoridad hasta la sentencia. El tesorero obró con un error invencible: procede la exclusión.

**Las trampas.** Deducir el dolo de la nulidad posterior; presumir que todo error del tesorero es vencible; creer que el error sobre la licitud no está regulado, cuando el num. 8 trata precisamente de él.''',
'M48q12': '''**La regla.** Si el error **de hecho es vencible**, la conducta se sanciona **a título de culpa**, siempre que la falta admita esa modalidad (Ley 1952 de 2019, art. 31, num. 8).

**Interpretación.** El error de hecho recae sobre una circunstancia fáctica (aquí, la edad del beneficiario). Es vencible cuando el servidor tenía a su alcance cómo superarlo: la cédula estaba en la carpeta y el formato pedía revisarla.

**En este caso.** El servidor creyó equivocadamente que el beneficiario cumplía la edad, pero podía verificarlo. No hay exclusión, como en el caso del tesorero, sino sanción a título de culpa. La vecindad con el beneficiario no prueba dolo por sí sola, aunque puede investigarse.

**Las trampas.** Es el contraste del caso anterior: allí el error era invencible y excluía; aquí era vencible y degrada a culpa. Distractores: equiparar todo error de buena fe; presumir el dolo porque la prueba estaba a la mano; sacar la verificación de requisitos del deber funcional.''',
'M48q13': '''**La regla.** Es falta gravísima ausentarse del cumplimiento de la función por un término igual o superior a cinco días **sin justificación** (Ley 1952 de 2019, art. 55, num. 5). La **fuerza mayor** es causal de exclusión de la responsabilidad (art. 31). El deber de poner hechos en conocimiento (arts. 38, num. 25, y 87) se refiere a posibles faltas, no a ausencias justificadas.

**Interpretación.** El jefe inmediato debe valorar primero si existe justificación. Una calamidad pública declarada, con la vía destruida y sin comunicaciones, es un hecho imprevisible e irresistible.

**En este caso.** La asistente faltó seis días por la avalancha y trae constancia de la Unidad de Gestión del Riesgo. No hay abandono del cargo. El procurador, como jefe, registra la novedad administrativa con el soporte. Que viva con su madre es irrelevante.

**Las trampas.** Leer el tipo sin la expresión «sin justificación»; imponer descuentos o amonestaciones, que son sanciones con proceso; inventar requisitos adicionales para la fuerza mayor.''',
'M48q14': '''**La regla.** La acción disciplinaria prescribe en **cinco años**; en las faltas instantáneas el término corre desde la consumación, y **en las permanentes o continuadas desde la realización del último hecho o acto**; en las omisivas, desde que cesa el deber de actuar. La prescripción se interrumpe con la notificación del fallo de primera instancia (Ley 1952 de 2019, art. 33, modificado por la Ley 2094 de 2021, art. 7, vigente desde el 29 de diciembre de 2023). Las faltas del art. 52 tienen doce años.

**Paso a paso.** 1) Tipo de falta: continuada, según el caso. 2) Último acto: 30 de septiembre de 2026. 3) Cinco años: 30 de septiembre de 2031 (martes). 4) No se ha notificado fallo de primera instancia, así que no hay interrupción. 5) No es una falta del art. 52 (DDHH o DIH), de modo que no aplican los doce años.

**Interpretación.** En la falta continuada la conducta se prolonga en una serie de actos con unidad de propósito; contar desde el primero premiaría al que persiste. Por eso el término arranca cuando la serie termina.

**En este caso.** El traslado de octubre de 2026 no cambia el cómputo, porque el último acto fue anterior.

**Las trampas.** Contar desde el primer cobro; aplicar los doce años del art. 52; usar un término de tres años, que es el de después del fallo para esas faltas.''',
'M48q15': '''**La regla.** El disciplinable debe ser investigado y luego juzgado por funcionario diferente, y **el funcionario instructor no puede ser el mismo que adelante el juzgamiento** (Ley 1952 de 2019, art. 12, texto del art. 3 de la Ley 2094 de 2021).

**Interpretación.** La separación protege la imparcialidad: quien formuló el pliego ya se formó un juicio sobre la responsabilidad. Es una garantía del proceso disciplinario en cualquier entidad, no solo en la Procuraduría, y no depende de recusaciones.

**En este caso.** El jefe de la oficina instruyó y formuló cargos; no puede juzgar. La oficina tiene otro abogado del nivel profesional, de modo que la entidad puede organizar la separación. El procurador advierte que, de no respetarse, se compromete el debido proceso. Que la inspectora trabaje en zona rural es irrelevante.

**Las trampas.** Limitar la regla a la Procuraduría; condicionarla a una recusación; trasladarla a la segunda instancia.''',
'M48q16': '''**La regla.** Todo disciplinable tiene derecho a que **el fallo sancionatorio sea revisado por una autoridad diferente** (Ley 1952 de 2019, art. 12). El art. 93, modificado por el art. 14 de la Ley 2094 de 2021, dispone que **en los casos en que deba tramitarse la doble conformidad, la decisión final estará siempre a cargo de la Procuraduría General de la Nación**.

**Interpretación.** Cuando la primera sanción aparece en la segunda instancia, el sancionado no ha tenido revisión de esa condena. La doble conformidad garantiza que otra autoridad la confirme.

**En este caso.** El profesional fue absuelto en primera instancia y sancionado por primera vez por el nominador. Tiene derecho a la doble conformidad y la decisión final corresponde a la Procuraduría. Su profesión es irrelevante.

**Las trampas.** Tratar la segunda instancia como definitiva aunque sea la primera condena; dejar la revisión al mismo nominador; reducir la doble conformidad a los fallos del Procurador General.''',
'M48q17': '''**La regla.** La sentencia C-030 de 2023 estableció que la Procuraduría ejerce la potestad disciplinaria como función **administrativa** y que la imposición **definitiva** de destitución, suspensión e inhabilidad a servidores de elección popular corresponde al juez contencioso. Ese trámite opera **de manera automática e inmediata**, es **obligatorio y no rogado**; el disciplinado puede defenderse dentro de los **30 días** siguientes a la notificación, y vencido ese plazo la Procuraduría envía el proceso al juez. El auto de unificación del Consejo de Estado del 3 de diciembre de 2024 precisó que la sanción queda **suspendida hasta la sentencia**.

**Interpretación.** La Ley 2094 hablaba de «funciones jurisdiccionales», expresión que la Corte retiró; la revisión judicial reemplaza el carácter definitivo de la decisión administrativa.

**En este caso.** El presidente del Concejo no debe llamar al siguiente de la lista todavía. El concejal no pierde la revisión por no recurrir.

**Las trampas.** Ejecutar de inmediato; convertir la revisión en un recurso rogado; exigir tutela.''',
'M48q18': '''**La regla.** El Consejo de Estado (auto de unificación del 3 de diciembre de 2024, exp. 11001-03-15-000-2023-00871-00) precisó que la revisión derivada de la C-030 de 2023 procede **solo contra destitución, suspensión o inhabilidad**, y **no contra multas**. En el caso resuelto, la suspensión de una exalcaldesa se había convertido en multa al terminar el mandato; como no afectaba sus derechos políticos, la revisión no procedía y la vía era la **nulidad y restablecimiento del derecho, dentro de los cuatro meses siguientes a la ejecutoria** (CPACA, art. 164).

**Interpretación.** La reserva judicial existe para proteger los derechos políticos. La multa y la amonestación no los restringen severamente, y por eso puede decidirlas la Procuraduría (C-030 de 2023).

**En este caso.** La exalcaldesa debe demandar en nulidad y restablecimiento dentro de los cuatro meses. El procurador se lo explica.

**Las trampas.** Es el contraste del caso del concejal en ejercicio: allí hay suspensión con efectos políticos y revisión automática; aquí hay multa y control ordinario. Distractores: revisión de toda sanción a un elegido, condiciones inventadas o ausencia total de control judicial.''',
'M48q19': '''**La regla.** Es deber de todo servidor **denunciar los delitos, contravenciones y faltas disciplinarias** de que tenga conocimiento, salvo las excepciones de ley (Ley 1952 de 2019, art. 38, num. 25). Quien conoce un hecho y no es competente lo pone en conocimiento de la autoridad competente con las pruebas (art. 87). **Omitir o retardar** la denuncia de faltas gravísimas o delitos dolosos investigables de oficio conocidos por razón del cargo es **falta gravísima** (art. 61, num. 3).

**Interpretación.** El deber no espera al final del proceso. La alteración de un registro oficial para cambiar la placa del infractor puede ser un delito doloso investigable de oficio y una falta gravísima del agente.

**En este caso.** El procurador debe denunciar sin demora y remitir los hechos a la autoridad disciplinaria con las pruebas. Además, en la audiencia, puede pedir que se valore la prueba con esa advertencia. Que la audiencia se transmita por una plataforma virtual es irrelevante.

**Las trampas.** Esperar el fin del proceso; dejar la denuncia en manos de la víctima; creer que el agente del Ministerio Público está exento.''',
'M48q20': '''**La regla.** El servidor público **no está obligado a formular queja** contra sí mismo, su cónyuge, su compañero permanente o sus parientes **dentro del cuarto grado de consanguinidad, segundo de afinidad o primero civil**, ni por hechos que conozca en ejercicio de actividades amparadas por el secreto profesional (Ley 1952 de 2019, art. 88).

**Interpretación.** La exoneración protege la unidad familiar. El hermano es pariente en segundo grado de consanguinidad, dentro del límite.

**En este caso.** La sustanciadora no está obligada a formular la queja. Conoció los hechos en una reunión familiar y no por razón de su cargo, de modo que tampoco entra en juego la falta gravísima por omitir denuncias conocidas por el cargo (art. 61, num. 3). La exoneración no le prohíbe denunciar si decide hacerlo.

**Las trampas.** Reducir la exoneración al cónyuge y al compañero permanente; limitarla a padres e hijos; excluir de ella a los servidores de la Procuraduría.''',
'M48q21': '''**La regla.** Los hechos que contraríen **en menor grado el orden administrativo** al interior de cada dependencia los corrige el **jefe inmediato** con **medidas correctivas**, sin procedimiento formal y sin que generen antecedente disciplinario (Ley 1952 de 2019, art. 68).

**Interpretación.** El art. 68 evita judicializar lo menor. No sirve, en cambio, para ocultar faltas graves: si el hecho afecta términos o usuarios, o se vuelve reiterado, debe ponerse en conocimiento de la autoridad competente.

**En este caso.** Dos ausencias de quince minutos, sin afectación de usuarios ni de términos y con reconocimiento del auxiliar, son hechos de menor grado. El procurador, como jefe inmediato, adopta una medida correctiva. La edad del auxiliar es irrelevante.

**Las trampas.** Abrir proceso «para que quede el antecedente»; imponer descuentos o amonestaciones sin proceso, porque la amonestación es una sanción; esperar una tercera vez, regla que no existe.''',
'M48q22': '''**La regla.** Se **presume** el acoso laboral si se acredita la ocurrencia **repetida y pública** de conductas como burlas o descalificaciones humillantes ante los compañeros (Ley 1010 de 2006, art. 7). Si el autor es servidor público, el acoso es **falta gravísima** (art. 10). Si la víctima es servidor público, la competencia disciplinaria corresponde al **Ministerio Público** o a la jurisdicción disciplinaria, según el caso (art. 12).

**Interpretación.** La presunción facilita la prueba: los videos de cuatro reuniones muestran conductas repetidas y públicas. «Son bromas» no desvirtúa por sí solo la presunción.

**En este caso.** El procurador orienta a la profesional para que la queja se tramite como disciplinaria ante la Procuraduría, con los videos como prueba, y le explica que los jueces del trabajo conocen cuando la víctima es trabajador particular. Su profesión es irrelevante.

**Las trampas.** Mandar todo a la jurisdicción laboral; confundir burlas con poder de dirección; calificar la conducta como leve.''',
'M48q23': '''**La regla.** No constituyen acoso laboral, entre otras, la formulación de circulares o memorandos para exigir eficiencia y **evaluar con indicadores objetivos y generales**, ni la solicitud de **deberes extras de colaboración** necesarios para la continuidad del servicio o para resolver situaciones difíciles (Ley 1010 de 2006, art. 8). Deben estar justificadas, fundadas en criterios objetivos y no ser discriminatorias (parágrafo).

**Interpretación.** La ley distingue la exigencia legítima del hostigamiento. La prueba está en la justificación, la generalidad y la objetividad de la medida.

**En este caso.** Había una emergencia, la medida fue temporal, por escrito, para todo el equipo y con indicadores iguales para todos. No es acoso. El funcionario que se negó puede discutir su situación por otras vías, pero no hay conducta de acoso.

**Las trampas.** Es el contraste del caso de las burlas en público: allí había humillación repetida; aquí, exigencias justificadas. Distractores: toda tarea extra como persecución, toda evaluación incómoda como hostil, o la queja como presunción.''',
'M48q24': '''**La regla.** La terminación unilateral del contrato de trabajo o la destitución de la víctima que haya ejercido los procedimientos de la ley **carecen de todo efecto** cuando se profieren **dentro de los seis meses** siguientes a la petición o queja, siempre que la autoridad competente **verifique la ocurrencia de los hechos** (Ley 1010 de 2006, art. 11). Los trabajadores oficiales son sujetos pasivos protegidos (art. 6).

**Interpretación.** La garantía impide la represalia: quien denuncia no puede ser despedido en ese lapso si los hechos se verifican.

**En este caso.** Queja en junio, terminación en agosto: dentro de los seis meses. La autoridad verificó los hechos. La terminación carece de efecto. El procurador lo hace valer en su intervención. Que sea madre de dos hijos es irrelevante para esta garantía.

**Las trampas.** Excluir a los trabajadores oficiales; reducir el término a treinta días; exigir condena penal.''',
'M48q25': '''**La regla.** Los responsables de evaluar deben calificar **dentro de los quince días hábiles siguientes al vencimiento del período**, y no hacerlo es **causal de mala conducta** (Decreto Ley 262 de 2000, art. 227). El período va del 1 de mayo al 30 de abril del año siguiente (art. 230).

**Paso a paso.** 1) Vencimiento: viernes 30 de abril de 2027. 2) El término corre desde el día hábil siguiente: lunes 3 de mayo. 3) Semana del 3 al 7 de mayo: 5 días. 4) Lunes 10 de mayo: festivo, no cuenta. 5) Del 11 al 14 de mayo: 4 días (9). 6) Del 17 al 21 de mayo: 5 días (14). 7) Lunes 24 de mayo: día 15. Último día: **lunes 24 de mayo de 2027**.

**Interpretación.** El término es de días hábiles, no calendario, y es un deber del calificador: por eso su incumplimiento se califica como causal de mala conducta y el servidor puede acudir al superior para que ordene la calificación.

**En este caso.** «A finales de mes» puede ser tarde. Las audiencias no suspenden el término.

**Las trampas.** Contar días calendario (15 de mayo); olvidar el festivo (21 de mayo); inventar veinte días o consecuencias que la norma no prevé.''',
'M48q26': '''**La regla.** **En ningún caso** la formulación de queja de carácter disciplinario da lugar a impedimento o recusación del calificador (Decreto Ley 262 de 2000, art. 233). Califica el superior inmediato (art. 229) dentro del término legal (art. 227).

**Interpretación.** Si la queja bastara para apartar al calificador, cualquier servidor podría escoger quién lo evalúa. La garantía del calificado está en la motivación (art. 226) y en los recursos: reposición y apelación ante la Comisión de Carrera (art. 232).

**En este caso.** El procurador califica al sustanciador con base en los indicadores mensuales que documentó, de forma motivada y objetiva, sin trasladar a la evaluación hechos que se discuten en el proceso disciplinario.

**Las trampas.** Declararse impedido; pedir otro calificador a la Comisión de Carrera; aplazar la calificación, lo que además incumpliría el término y podría ser causal de mala conducta.''',
'M48q27': '''**La regla.** La calificación extraordinaria **la ordena el Procurador General**, ante información soportada sobre el bajo desempeño del empleado, **siempre que hayan transcurrido tres meses** desde la última calificación (Decreto Ley 262 de 2000, art. 230).

**Paso a paso.** 1) Última calificación: 20 de mayo de 2026. 2) Tres meses después: 20 de agosto de 2026. 3) El 10 de julio de 2026 todavía no han pasado. 4) Aunque hubieran pasado, el procurador judicial no la ordena: debe presentar la información soportada para que el Procurador General decida.

**Interpretación.** La extraordinaria es excepcional porque puede llevar a la insubsistencia (art. 235). Por eso la ley la reserva a la cabeza de la entidad y exige soporte y un tiempo mínimo.

**En este caso.** El procurador debe seguir documentando el desempeño y, cumplidos los tres meses, enviar la información para que el Procurador General decida.

**Las trampas.** Hacerla por resolución propia; exigir el consentimiento del calificado; atribuirla a la Comisión de Carrera con un plazo de seis meses.''',
'M48q28': '''**La regla.** Si al momento del fallo el sancionado presta servicios en el mismo cargo, en uno similar o **en otra entidad oficial**, la sanción debe **comunicarse al representante legal** o a quien corresponda para que proceda a hacerla efectiva (Ley 1952 de 2019, art. 49, par.). La conversión de la suspensión en salarios procede solo cuando el sancionado **ya no ejerce funciones públicas** y no es posible ejecutarla (art. 48, par.).

**Interpretación.** La sanción sigue a la persona: si cambió de entidad, se ejecuta donde trabaja ahora.

**En este caso.** El exfuncionario trabaja en la Gobernación del Cauca. El procurador gestiona la comunicación al gobernador, como representante legal, para que haga efectiva la suspensión de tres meses. El alcalde tiene razón en que ya no le corresponde ejecutarla.

**Las trampas.** Comunicar solo a la entidad de origen; convertir la suspensión en salarios cuando el sancionado sí ejerce funciones públicas; archivar la ejecución por el cambio de entidad.''',
}

ENSAYOS = [E('P48', 'g2', 'Un lunes en el despacho: la queja contra el alcalde, el expediente perdido y la calificación del equipo', ['M48'], 8, '''
El procurador judicial no solo interviene en procesos ajenos: también recibe quejas, dirige a su equipo y responde por él. Esta lectura sigue un día de trabajo con el método **hechos → problema jurídico → norma → valoración → decisión**, y muestra cómo se cruzan el Código General Disciplinario (Ley 1952 de 2019, reformada por la Ley 2094 de 2021), la Ley 1010 de 2006 y el Decreto Ley 262 de 2000.

## Los hechos

A las 8 a. m., una profesional de la Alcaldía de Montería entrega en el despacho una memoria USB con audios de seis consejos de gobierno en los que el alcalde la llama «estorbo», se burla de su manera de hablar y anuncia ante los demás secretarios que «pronto se va». A las 10 a. m., el sustanciador informa que no aparece un expediente de intervención en un proceso penal y que la última persona que lo tuvo fue la asistente. A las 3 p. m., la asistente pregunta si el procurador la va a calificar «aunque esté pendiente lo del expediente». Es 3 de mayo de 2027.

## Primer problema: ¿qué hacer con la queja contra el alcalde?

**Norma.** La conducta descrita encaja en la presunción del artículo 7 de la Ley 1010: burlas y descalificaciones **repetidas y públicas**. Si el autor es servidor público, el acoso es **falta gravísima** (art. 10), y si la víctima es servidora pública la competencia disciplinaria es del **Ministerio Público** (art. 12). Como el alcalde es de elección popular, la investigación y el juzgamiento corresponden a la Procuraduría (Ley 1952, art. 92, texto de la Ley 2094, art. 13).

**Valoración.** El procurador judicial no es el operador disciplinario del alcalde, pero sí es servidor público que conoce un hecho constitutivo de posible falta gravísima: debe ponerlo en conocimiento de la dependencia competente **con las pruebas** (art. 87), sin demora, porque retardar la denuncia de faltas gravísimas conocidas por razón del cargo es a su vez falta gravísima (art. 61, num. 3).

**Decisión.** Remite ese mismo día la queja y los audios a la dependencia competente de la Procuraduría y deja constancia. Le explica a la profesional que, si la retiran del cargo dentro de los **seis meses** siguientes a la queja y se verifican los hechos, esa decisión **carece de efecto** (Ley 1010, art. 11).

**Lo que vendrá.** Si el alcalde llegara a ser sancionado con destitución, suspensión o inhabilidad estando en ejercicio, la sanción no se ejecutaría de inmediato: la revisa de forma **automática** el juez contencioso, y el alcalde tiene 30 días desde la notificación para defenderse (C-030 de 2023). Si al terminar su período la sanción se convirtiera en multa, ya no habría revisión automática y la vía sería la nulidad y restablecimiento en cuatro meses (Consejo de Estado, auto de unificación del 3 de diciembre de 2024).

## Segundo problema: el expediente perdido

**Norma.** Los hechos que contrarían **en menor grado** el orden interno se corrigen con medidas del jefe inmediato, sin proceso y sin antecedente (Ley 1952, art. 68). Pero la pérdida de un expediente puede ser algo más: si se debió a una desatención elemental, o si alguien lo sustrajo, hay una posible falta o incluso un delito, y el deber de poner en conocimiento (arts. 38, num. 25, y 87) no admite atajos.

**Valoración.** El procurador ordena primero buscar el expediente y reconstruirlo para no afectar la intervención en el proceso penal. Como el hecho excede el orden interno menor (está en juego la función del Ministerio Público en un proceso), pone el hecho en conocimiento de la autoridad disciplinaria competente. No califica él la culpa: esa valoración corresponde al operador, que deberá distinguir entre culpa leve (no sancionable), culpa grave y culpa gravísima (art. 29), y descartar la responsabilidad objetiva (art. 10).

**Decisión.** Informe al competente con los soportes, reconstrucción del expediente y medidas de custodia para el resto del archivo.

## Tercer problema: la calificación de la asistente

**Norma.** El período anual va del 1 de mayo al 30 de abril (Decreto Ley 262, art. 230) y debe calificarse dentro de los **15 días hábiles** siguientes, so pena de incurrir en causal de mala conducta (art. 227). La queja disciplinaria **no genera impedimento** ni recusación (art. 233).

**Paso a paso.** El período venció el viernes 30 de abril de 2027. Desde el lunes 3 de mayo se cuentan 15 días hábiles, excluyendo el festivo del lunes 10 de mayo: el plazo vence el **lunes 24 de mayo de 2027**.

**Valoración.** El procurador debe calificar con base en indicadores objetivos y generales, de forma motivada (art. 226). Si lo hace así, no incurre en acoso (Ley 1010, art. 8). Lo que no puede hacer es trasladar a la calificación un hecho que todavía se investiga, ni ordenar por sí mismo una calificación extraordinaria, que corresponde al Procurador General con información soportada y tres meses después de la última (art. 230).

**Decisión.** Califica dentro del plazo con los indicadores del año y le informa que puede interponer reposición y, en subsidio, apelación ante la Comisión de Carrera (art. 232).

## Lo que el caso enseña

| Situación | Regla | Acción |
|---|---|---|
| Queja de acoso contra un alcalde | Ley 1010, arts. 7, 10 y 12; Ley 1952, arts. 87 y 92 | Remitir con pruebas a la Procuraduría competente |
| Represalia contra la víctima | Ley 1010, art. 11 | Sin efecto dentro de seis meses, si se verifican los hechos |
| Sanción a elegido en ejercicio | C-030 de 2023 | Revisión automática del juez antes de ejecutar |
| Hecho menor del equipo | Ley 1952, art. 68 | Medida correctiva sin antecedente |
| Hecho que excede lo menor | Ley 1952, arts. 38 y 87 | Poner en conocimiento del competente |
| Calificación anual | D. L. 262, arts. 227 y 233 | 15 días hábiles; la queja no impide calificar |

En el examen, las trampas suelen ser tres: confundir el orden interno con un archivo silencioso, creer que la queja inhabilita al calificador y ejecutar de inmediato la sanción de un elegido.
''')]
