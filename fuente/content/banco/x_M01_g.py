# -*- coding: utf-8 -*-
"""Banco v1.5 · M01 Constitución y Ministerio Público. Caso propio (q36).
Decreto Ley 262 de 2000, arts. 8 y 17 (mod. Decreto Ley 1851 de 2021), leídos en el normograma de la Procuraduría (dic. 2026)."""
from _h import MQ

QS = [
MQ('M01q36', 'La Corte Constitucional estudia una demanda contra una ley en cuyo trámite participó el actual Procurador General, cuando era congresista. El Procurador manifiesta su impedimento para rendir el concepto y la Corte lo acepta. En el despacho, un servidor nuevo pregunta al auxiliar quién firmará entonces el concepto, porque cree que la Procuraduría quedó sin quién se pronuncie en ese proceso.',
   'De acuerdo con las funciones que el Decreto Ley 262 de 2000 asigna en la estructura de la Procuraduría, el auxiliar le explica que el concepto lo asume',
  ('el Viceprocurador General, porque a él le corresponde por ley reemplazar al Procurador General en todos los casos de impedimento', 'Decreto Ley 262, art. 17, num. 3: el Viceprocurador reemplaza al Procurador General en todos los casos de impedimento.'),
  [('el Procurador Auxiliar para Asuntos Constitucionales, porque es la dependencia que proyecta los conceptos que firma el Procurador', 'Esa dependencia proyecta los conceptos; no reemplaza al Procurador impedido.'),
   ('el Defensor del Pueblo, porque al integrar el Ministerio Público asume las funciones del Procurador cuando este se declara impedido', 'El Defensor no reemplaza al Procurador; lo hace el Viceprocurador.'),
   ('el mismo Procurador General, porque el concepto ante la Corte es una función personal que no admite impedimentos ni reemplazos', 'El Procurador sí puede estar impedido, y la ley prevé quién lo reemplaza.')],
  'Decreto Ley 262 de 2000, art. 17, num. 3 (mod. Decreto Ley 1851 de 2021)', lib='D262', d=2, b=3, f='quien',
  r='Procurador impedido: lo reemplaza el Viceprocurador General.'),
]

EX = {
'M01q36': "**La regla.** El artículo 17 del Decreto Ley 262 de 2000, modificado por el Decreto Ley 1851 de 2021, asigna al Viceprocurador General, entre otras funciones, la de asumir las funciones del Procurador General en sus ausencias temporales o absolutas, mientras se posesiona el nuevo titular (num. 2), y la de reemplazarlo en todos los casos de impedimento (num. 3). El artículo 8 del mismo decreto encarga a la Procuraduría Auxiliar para Asuntos Constitucionales proyectar para el Procurador los conceptos que debe rendir en los procesos de control de constitucionalidad. **Interpretación.** Proyectar un concepto no es lo mismo que rendirlo: la dependencia auxiliar prepara el texto, pero la firma y la responsabilidad son del Procurador o de quien legalmente lo reemplaza. **En este caso.** Aceptado el impedimento, el concepto lo rinde el Viceprocurador General. **Las trampas.** Confundir a quien proyecta con quien reemplaza; atribuir el reemplazo al Defensor del Pueblo por ser parte del Ministerio Público; creer que la función no admite impedimentos.",
}
