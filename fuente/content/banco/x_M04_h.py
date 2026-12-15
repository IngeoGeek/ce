# -*- coding: utf-8 -*-
"""Banco v1.7 · M04 Código General Disciplinario. Casos de dificultad 3 (q52-q54).
Ley 1952 de 2019, arts. 44, 56 nums. 1-2 y 61 num. 3, leídos en el normograma de la Procuraduría,
con el art. 12 de la Ley 1437 de 2011 para el trámite del impedimento."""
from _h import MQ

QS = [
MQ('M04q52', "Al auxiliar administrativo de una procuraduría provincial le piden revisar los documentos de las tres cotizaciones de un proceso de mínima cuantía para comprar papelería. Una de ellas es de una papelería cuyo dueño no es pariente suyo, pero con quien el auxiliar tiene desde hace dos años un negocio de venta de café los fines de semana: aportaron dinero los dos y se reparten las ganancias, sin haber constituido ninguna sociedad ante la cámara de comercio.",
   "Frente a la revisión que le asignaron y lo que dice la Ley 1952 de 2019 sobre el conflicto de intereses, el auxiliar debe",
  ("declararse impedido y enviar el asunto con escrito motivado a su superior, porque el conflicto también comprende al socio de hecho", "Ley 1952, art. 44: socio o socios de hecho o de derecho; CPACA, art. 12."),
  [("revisar las cotizaciones con normalidad, porque solo hay conflicto con parientes o con los socios de una sociedad inscrita en la cámara de comercio", "El art. 44 incluye a los socios de hecho, sin exigir sociedad inscrita."),
   ("revisar las cotizaciones y dejar una constancia de que actuará con objetividad, porque así basta para cumplir con el deber de transparencia", "Una constancia no remedia el conflicto: la ley ordena declararse impedido."),
   ("pedirle a su socio que retire la cotización, porque así desaparece el interés y el auxiliar puede terminar la revisión que le asignaron", "Intervenir ante el socio agrava el conflicto y no es el trámite que fija la ley.")],
  'Ley 1952 de 2019, art. 44; Ley 1437 de 2011, art. 12', lib='L1952', d=3, b=4, f='mejor',
  r='Conflicto de intereses: parientes, cónyuge y también socios de hecho o de derecho.'),

MQ('M04q53', "El jefe de una oficina regional, con delegación para nombrar, debe llenar una vacante en provisionalidad. Antes de firmar, el auxiliar le entrega el certificado de antecedentes del candidato, en el que figura una sanción disciplinaria de inhabilidad general que sigue vigente. El jefe lo lee, comenta que «es un buen muchacho» y firma el nombramiento ese mismo día. Al mes, la Procuraduría recibe la queja y el auxiliar de la Delegada debe proyectar la calificación de la conducta del jefe.",
   "Según el catálogo de faltas de la Ley 1952 de 2019, la conducta del jefe que nombró al candidato con la inhabilidad a la vista se califica como",
  ("falta gravísima, porque nombró a una persona a sabiendas de que en ella concurría una causal de inhabilidad que seguía vigente", "Ley 1952, art. 56, num. 2: falta gravísima."),
  [("falta leve, porque el nombramiento todavía puede revocarse y el candidato no le ha causado ningún daño a la entidad en el tiempo que lleva allí", "El art. 56 describe la conducta como gravísima, sin exigir un daño."),
   ("ninguna falta del jefe, porque es el candidato quien debía declarar bajo juramento que no estaba inhabilitado para el cargo", "El jefe conocía la inhabilidad: el deber del candidato no lo exime."),
   ("falta grave, porque las faltas gravísimas solo se configuran cuando hay un perjuicio económico probado para el patrimonio público", "Las gravísimas están en la ley y esta no exige un perjuicio económico.")],
  'Ley 1952 de 2019, art. 56, num. 2', lib='L1952', d=3, b=4, f='quien',
  r='Nombrar a sabiendas de la inhabilidad: falta gravísima (art. 56, num. 2).'),

MQ('M04q54', "Al organizar el expediente de un convenio que llegó a la procuraduría provincial, el auxiliar encuentra mensajes y recibos aportados por un contratista que muestran que un funcionario de la alcaldía le cobraba un porcentaje para aprobar cada pago. El auxiliar está atrasado con el archivo y piensa informar del hallazgo cuando termine de foliar todo el expediente, dentro de unos tres meses. Su jefe le dice que, como el funcionario es de la alcaldía y no de la Procuraduría, ese asunto no le toca.",
   "Si el auxiliar retarda hasta entonces la denuncia de lo que encontró en el expediente, según la Ley 1952 de 2019, su conducta",
  ("puede constituir falta gravísima, porque retardar la denuncia de un delito doloso del que supo en razón del cargo está descrito en el art. 61", "Ley 1952, art. 61, num. 3: omitir o retardar la denuncia."),
  [("no genera ninguna falta, porque el funcionario pertenece a otra entidad y la denuncia le corresponde a la alcaldía donde ocurrieron los hechos", "La norma no distingue la entidad del autor: cuenta que lo supo por su cargo."),
   ("no genera ninguna falta, siempre que presente la denuncia antes de que se cumpla un año contado desde el día en que encontró los documentos", "La ley no da un año: retardar la denuncia ya está descrito como falta."),
   ("solo puede constituir falta leve por incumplir un deber, porque las faltas gravísimas exigen que el auxiliar participe en el delito", "El art. 61 describe como gravísima la sola omisión o el retardo de la denuncia.")],
  'Ley 1952 de 2019, art. 61, num. 3; art. 38, num. 25', lib='L1952', d=3, b=4, f='quepasa',
  r='Delito doloso conocido por el cargo: denunciarlo sin demora (art. 61, num. 3).'),
]

EX = {
'M04q52': """**La regla.** El artículo 44 de la Ley 1952 de 2019 ordena a todo servidor público declararse impedido para actuar en un asunto cuando tenga interés particular y directo en su regulación, gestión, control o decisión, o lo tuviere su cónyuge, compañero o compañera permanente, algunos de sus parientes dentro del cuarto grado de consanguinidad, segundo de afinidad o primero civil, «o su socio o socios de hecho o de derecho». El artículo 12 de la Ley 1437 de 2011 dice cómo se tramita: el servidor envía la actuación, con escrito motivado, a su superior dentro de los tres días siguientes a conocer la causal.

**Interpretación.** La norma no exige parentesco ni una sociedad inscrita: basta un vínculo de socio, aunque sea de hecho. Un negocio con aportes comunes y reparto de ganancias es una sociedad de hecho, aunque no esté en la cámara de comercio.

**En este caso.** El dueño de la papelería es socio de hecho del auxiliar, así que este tiene un conflicto de intereses al revisar esa cotización. Debe declararse impedido y enviar el asunto a su superior, que decide quién lo revisa.

**Las trampas.** Reducir el conflicto a parientes o a sociedades inscritas. Creer que una constancia de objetividad basta. Pedirle al socio que se retire, lo que agrava la situación en lugar de resolverla.""",
'M04q53': """**La regla.** El artículo 56 de la Ley 1952 de 2019 está en el capítulo de faltas gravísimas. Su numeral 2 describe como falta gravísima «nombrar, designar, elegir, postular o intervenir en la postulación de una persona a sabiendas de que en ella concurre causal de inhabilidad, incompatibilidad o conflicto de intereses». La misma ley dice que las faltas gravísimas están taxativamente señaladas en ella.

**Interpretación.** La conducta se configura con el nombramiento hecho a sabiendas. No exige que el nombrado se posesione, ni un daño económico, ni que el acto quede en firme. El deber del candidato de declarar que no está inhabilitado no traslada al nominador la responsabilidad que ya tenía al conocer la inhabilidad.

**En este caso.** El jefe leyó el certificado con la inhabilidad vigente y firmó el nombramiento. Esa es la conducta del artículo 56, numeral 2: falta gravísima.

**Las trampas.** Calificarla como leve porque el acto se puede revocar. Pasar la culpa al candidato. Creer que las gravísimas exigen un perjuicio patrimonial.""",
'M04q54': """**La regla.** El artículo 61 de la Ley 1952 de 2019 trata de las faltas gravísimas relacionadas con el servicio, la función y el trámite de asuntos oficiales. Su numeral 3 incluye «omitir o retardar la denuncia de faltas gravísimas o delitos dolosos, preterintencionales o culposos investigables de oficio de que tenga conocimiento en razón del cargo o función». Además, el artículo 38, numeral 25, impone a todo servidor el deber de denunciar los delitos y las faltas que conozca.

**Interpretación.** La norma no distingue si el autor del delito es de la misma entidad o de otra. Lo que cuenta es que el servidor lo supo en razón de su cargo. Tampoco da un plazo de espera: retardar la denuncia es una de las conductas descritas, y no hace falta que el servidor participe en el delito.

**En este caso.** Cobrar un porcentaje para aprobar pagos es un delito doloso investigable de oficio, y el auxiliar lo supo al organizar el expediente. Si espera tres meses para informar, su conducta puede constituir la falta gravísima del artículo 61, numeral 3. Lo que corresponde es informar de inmediato por los canales institucionales.

**Las trampas.** Creer que el asunto es ajeno porque el funcionario es de otra entidad. Inventar un plazo de un año. Reducirlo a una falta leve exigiendo participación en el delito.""",
}
