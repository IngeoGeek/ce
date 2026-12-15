# -*- coding: utf-8 -*-
"""Módulo M47 · Derechos humanos y derecho internacional humanitario. Fuentes leídas el 15 dic. 2026:
https://cancilleria.gov.co/sites/default/files/Normograma/docs/constitucion_politica_1991.htm (arts. 12, 44, 93 y 94);
https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/constitucion_politica_1991_pr007.pdf (art. 214);
https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/pdf/constitucion_politica_1991_pr009.pdf (art. 277);
https://cancilleria.gov.co/normograma/compilacion/docs/ley_0016_1972.htm (Convención Americana: arts. 1.1, 2, 4.1, 7.6, 8, 23, 25 y 27);
https://corteidh.or.cr/sitios/libros/todos/docs/cuadernillo7_2021.pdf (Corte IDH, cuadernillo 7, control de convencionalidad);
https://www.corteidh.or.cr/docs/casos/articulos/resumen_406_esp.pdf (Corte IDH, Petro Urrego vs. Colombia, resumen oficial);
https://cancilleria.gov.co/normograma/compilacion/docs/ley_0005_1960.htm (Convenios de Ginebra);
https://cancilleria.gov.co/normograma/compilacion/docs/ley_0171_1994.htm (Protocolo II: arts. 1, 4, 7, 8, 13, 14 y 17);
https://cancilleria.gov.co/normograma/compilacion/docs/ley_0011_1992.htm (título y nota de vigencia);
https://www.icrc.org/es/document/protocolo-i-adicional-convenios-ginebra-1949-proteccion-victimas-conflictos-armados-internacionales-1977 (arts. 48, 50, 51, 52 y 57);
https://www.corteconstitucional.gov.co/relatoria/1995/C-225-95.htm (consideraciones; la parte resolutiva no se pudo leer);
https://www.corteconstitucional.gov.co/relatoria/2007/C-291-07.htm (consideraciones parciales);
https://apps.procuraduria.gov.co/gd_1952/docs/l0589000.htm (Ley 589 de 2000);
https://www.corteconstitucional.gov.co/relatoria/2002/C-317-02.htm;
https://cancilleria.gov.co/normograma/compilacion/docs/ley_0707_2001.htm (Convención Interamericana sobre Desaparición Forzada);
https://cancilleria.gov.co/normograma/compilacion/docs/ley_0971_2005.htm (mecanismo de búsqueda urgente, arts. 1 a 20);
https://www.corteconstitucional.gov.co/relatoria/2004/T-025-04.htm (consideraciones; la parte resolutiva no se pudo leer);
https://cancilleria.gov.co/normograma/compilacion/docs/ley_1448_2011.htm (art. 3, texto de la Ley 2421 de 2024);
https://apps.procuraduria.gov.co/normograma/compilacion/docs/ley_1952_2019.htm (arts. 2, 33 y 52);
https://cancilleria.gov.co/normograma/compilacion/docs/decreto_0262_2000.htm (arts. 37, 39 y 40).
Casos y textos propios. Fechas calculadas con tools/festivos.py."""
from _h import MOD, MQ, L, C, T
from base import LB
from ensayos import E

CN = "Cancillería · Normograma"
CC = "Corte Constitucional · Relatoría"

LIB = [
 LB("CP", "Constitución Política de 1991", "Estado, función pública y Ministerio Público", CN,
    "https://cancilleria.gov.co/sites/default/files/Normograma/docs/constitucion_politica_1991.htm",
    [("Art. 12", "Nadie será sometido a desaparición forzada, a torturas ni a tratos o penas crueles, inhumanos o degradantes."),
     ("Art. 93", "Los tratados ratificados por el Congreso que reconocen derechos humanos y prohíben su limitación en los estados de excepción prevalecen en el orden interno; los derechos y deberes de la Carta se interpretan de conformidad con los tratados de derechos humanos ratificados por Colombia. Incisos 3 y 4 (Acto Legislativo 2 de 2001): reconocimiento de la Corte Penal Internacional en los términos del Estatuto de Roma."),
     ("Art. 94", "La enunciación de derechos en la Constitución y en los convenios internacionales no niega otros que, siendo inherentes a la persona humana, no figuren expresamente en ellos."),
     ("Art. 214, num. 2", "En los estados de excepción no podrán suspenderse los derechos humanos ni las libertades fundamentales, y en todo caso se respetarán las reglas del derecho internacional humanitario; una ley estatutaria regula las facultades, los controles judiciales y las garantías, y las medidas deben ser proporcionales a la gravedad de los hechos."),
     ("Art. 214, nums. 1 y 6", "Los decretos legislativos llevan la firma del Presidente y de todos los ministros y solo tratan materias relacionadas con la causa de la declaratoria; el Gobierno los envía a la Corte Constitucional al día siguiente de expedirlos y, si no lo hace, la Corte aprehende de oficio su conocimiento."),
     ("Art. 277, num. 2", "Función del Procurador General, por sí o por sus delegados y agentes: proteger los derechos humanos y asegurar su efectividad, con el auxilio del Defensor del Pueblo.")],
    nota="Arts. 12, 93 y 94 leídos en la página principal del normograma de la Cancillería; art. 214 en el PDF pr007 y art. 277 en el PDF pr009."),
 LB("CADH", "Convención Americana sobre Derechos Humanos (aprobada por la Ley 16 de 1972)", "Obligaciones del Estado y derechos que protege el sistema interamericano", CN,
    "https://cancilleria.gov.co/normograma/compilacion/docs/ley_0016_1972.htm",
    [("Arts. 1.1 y 2", "Los Estados se comprometen a respetar los derechos y libertades y a garantizar su libre y pleno ejercicio sin discriminación; si no están garantizados, deben adoptar las medidas legislativas o de otro carácter necesarias para hacerlos efectivos."),
     ("Art. 7.6", "Toda persona privada de la libertad tiene derecho a recurrir ante un juez para que decida sin demora sobre la legalidad de su detención y ordene su libertad si fuera ilegal."),
     ("Art. 8", "Derecho a ser oído con las debidas garantías y en un plazo razonable por un juez o tribunal competente, independiente e imparcial; derecho a recurrir el fallo ante juez o tribunal superior (8.2.h)."),
     ("Art. 23", "Derechos políticos; la ley solo puede reglamentarlos por razones de edad, nacionalidad, residencia, idioma, instrucción, capacidad civil o mental, o condena por juez competente en proceso penal (23.2)."),
     ("Art. 25", "Derecho a un recurso sencillo y rápido o a cualquier otro recurso efectivo ante jueces o tribunales competentes que ampare contra actos que violen derechos fundamentales."),
     ("Art. 27", "En guerra, peligro público u otra emergencia se pueden suspender obligaciones en la medida y por el tiempo estrictamente limitados; no se autoriza suspender, entre otros, el derecho a la vida, a la integridad personal ni las garantías judiciales indispensables para la protección de esos derechos.")],
    vig="Ley 16 de 1972 (30 dic.), Diario Oficial 33.780 del 5 feb. 1973."),
 LB("CIDHCC", "Corte Interamericana de Derechos Humanos, Cuadernillo de jurisprudencia n.º 7: control de convencionalidad", "Quién hace el control de convencionalidad y con qué parámetro", "Corte IDH · Publicaciones",
    "https://corteidh.or.cr/sitios/libros/todos/docs/cuadernillo7_2021.pdf",
    [("Almonacid Arellano y otros vs. Chile (2006), párr. 124", "El Poder Judicial debe ejercer una especie de «control de convencionalidad» entre las normas internas y la Convención, teniendo en cuenta el tratado y la interpretación que de él hace la Corte Interamericana, su intérprete última."),
     ("Trabajadores Cesados del Congreso vs. Perú (2006), párr. 128", "Los órganos del Poder Judicial deben ejercer el control de convencionalidad ex officio, sin limitarse a lo que planteen las partes."),
     ("Cabrera García y Montiel Flores vs. México (2010), párr. 225", "La obligación recae en los jueces y órganos vinculados a la administración de justicia en todos los niveles."),
     ("Gelman vs. Uruguay (2011), párrs. 193 y 239", "El control de convencionalidad es función y tarea de cualquier autoridad pública y no solo del Poder Judicial; se debe considerar el tratado y la interpretación que de él ha hecho la Corte Interamericana.")]),
 LB("CIDHPU", "Corte IDH, caso Petro Urrego vs. Colombia, sentencia del 8 de julio de 2020 (resumen oficial)", "Derechos políticos de funcionarios de elección popular y separación entre acusar y decidir", "Corte IDH · Casos contenciosos",
    "https://www.corteidh.or.cr/docs/casos/articulos/resumen_406_esp.pdf",
    [("Hechos", "La PGN sancionó el 9 de diciembre de 2013 al alcalde mayor de Bogotá con destitución e inhabilidad general por 15 años; el Consejo de Estado anuló las sanciones el 15 de noviembre de 2017."),
     ("Art. 23 CADH", "El artículo 23 no permite que un órgano administrativo aplique una sanción que restrinja los derechos políticos de un funcionario de elección popular; se reiteró el precedente López Mendoza vs. Venezuela."),
     ("Art. 8.1 CADH", "Concentrar investigación y sanción en una entidad no es por sí incompatible con la Convención, pero las dependencias que acusan y las que deciden deben estar separadas y las segundas no pueden estar subordinadas a las primeras; en el caso, la misma Sala formuló el pliego y juzgó."),
     ("Órdenes", "Adecuar el ordenamiento interno para que los funcionarios de elección popular no puedan ser destituidos ni inhabilitados por autoridades administrativas.")]),
 LB("L5DIH", "Ley 5 de 1960 (aprueba los cuatro Convenios de Ginebra del 12 de agosto de 1949)", "Convenios de Ginebra", CN,
    "https://cancilleria.gov.co/normograma/compilacion/docs/ley_0005_1960.htm",
    [("Convenios aprobados", "I heridos y enfermos de las fuerzas armadas en campaña; II heridos, enfermos y náufragos en el mar; III trato a los prisioneros de guerra; IV protección de las personas civiles en tiempo de guerra.")],
    vig="Ley 5 de 1960 (26 ago.)."),
 LB("L171", "Ley 171 de 1994 (aprueba el Protocolo II adicional a los Convenios de Ginebra, conflictos armados sin carácter internacional)", "Protocolo II", CN,
    "https://cancilleria.gov.co/normograma/compilacion/docs/ley_0171_1994.htm",
    [("Art. 1", "Se aplica a conflictos en el territorio de un Estado entre sus fuerzas armadas y fuerzas disidentes o grupos armados organizados que, bajo mando responsable, controlan parte del territorio y realizan operaciones militares sostenidas y concertadas. No se aplica a tensiones internas ni disturbios interiores, como motines o actos esporádicos y aislados de violencia."),
     ("Art. 4", "Las personas que no participan directamente en las hostilidades, o que han dejado de hacerlo, son tratadas con humanidad; se prohíben los atentados contra la vida, los castigos colectivos, la toma de rehenes, el terrorismo, los tratos humillantes, la esclavitud y el pillaje. Los menores de 15 años no serán reclutados ni se permitirá que participen en las hostilidades."),
     ("Arts. 7 y 8", "Los heridos y enfermos son respetados, protegidos y atendidos sin otra distinción que la médica; después de un combate se buscan y recogen los heridos y los muertos, y se da destino decoroso a los restos."),
     ("Art. 13", "La población civil y las personas civiles gozan de protección general contra los peligros de las operaciones militares y no serán objeto de ataque; se prohíben los actos o amenazas de violencia cuya finalidad principal sea aterrorizarla. Pierden la protección mientras participen directamente en las hostilidades."),
     ("Art. 14", "Se prohíbe hacer padecer hambre a los civiles como método de combate y atacar, destruir o inutilizar bienes indispensables para su supervivencia, como víveres, cosechas, ganado e instalaciones y reservas de agua potable."),
     ("Art. 17", "No se puede ordenar el desplazamiento de la población civil por razones relacionadas con el conflicto, salvo que lo exijan su seguridad o razones militares imperiosas; en ese caso se toman todas las medidas posibles para que sea acogida en condiciones de alojamiento, salubridad, higiene, seguridad y alimentación. No se puede forzar a los civiles a abandonar su propio territorio.")],
    vig="Ley 171 de 1994 (16 dic.), Diario Oficial 41.640."),
 LB("PIDIH", "Protocolo I adicional a los Convenios de Ginebra (1977): reglas sobre la conducción de hostilidades", "Distinción, proporcionalidad y precaución", "CICR · texto del tratado",
    "https://www.icrc.org/es/document/protocolo-i-adicional-convenios-ginebra-1949-proteccion-victimas-conflictos-armados-internacionales-1977",
    [("Art. 48", "Norma fundamental: las partes distinguen en todo momento entre población civil y combatientes y entre bienes civiles y objetivos militares, y dirigen sus operaciones únicamente contra objetivos militares."),
     ("Art. 50", "Es persona civil quien no pertenece a las categorías de combatientes; en caso de duda acerca de la condición de una persona, se la considera civil."),
     ("Art. 51, nums. 4 y 5.b", "Se prohíben los ataques indiscriminados, entre ellos aquellos de los que quepa prever que causarán incidentalmente muertos o heridos civiles o daños a bienes civiles excesivos en relación con la ventaja militar concreta y directa prevista."),
     ("Art. 52", "Los bienes civiles no son objeto de ataque; son objetivos militares los que por su naturaleza, ubicación, finalidad o utilización contribuyen eficazmente a la acción militar y cuya neutralización ofrece una ventaja militar definida. En caso de duda, se presume que un bien normalmente civil no se utiliza para la acción militar."),
     ("Art. 57", "Precauciones en el ataque: cuidado constante de preservar a la población civil; hacer todo lo factible para verificar que el objetivo es militar; elegir medios y métodos que reduzcan al mínimo los daños incidentales; abstenerse de un ataque desproporcionado; suspenderlo o anularlo si se advierte que el objetivo no es militar o que el daño sería excesivo.")],
    nota="El Protocolo I regula los conflictos internacionales; aquí se usa como codificación de los principios de distinción, proporcionalidad y precaución, que la Corte Constitucional trata como principios esenciales del DIH aplicables también al conflicto interno (C-291 de 2007). La Ley 11 de 1992, que lo aprobaba, figura en el normograma de la Cancillería con la nota «Ley declarada INEXEQUIBLE»; no se leyó el trámite posterior de aprobación, por eso no se cita su ley aprobatoria.", v=True),
 LB("C225", "Corte Constitucional, sentencia C-225 de 1995 (18 de mayo)", "Revisión del Protocolo II y de la Ley 171 de 1994", CC,
    "https://www.corteconstitucional.gov.co/relatoria/1995/C-225-95.htm",
    [("Bloque de constitucionalidad", "Son normas de valor constitucional que, sin figurar en el articulado de la Carta, sirven de parámetro del control de las leyes; la prevalencia de los tratados de derechos humanos y de DIH se entiende como la integración de un bloque con la Constitución que se impone a la ley."),
     ("Naturaleza del DIH", "Sus normas son ius cogens, obligan a todas las partes en conflicto, incluidos los actores no estatales, y no dependen del consentimiento ni de la reciprocidad."),
     ("Beligerancia", "Aplicar el Protocolo II no equivale a reconocer la beligerancia de los grupos insurgentes ni altera su estatus; el DIH no legitima la guerra.")],
    nota="La parte resolutiva no se pudo leer en la página de la Corte (texto truncado)."),
 LB("C291", "Corte Constitucional, sentencia C-291 de 2007", "Personas protegidas y principios del DIH en el Código Penal", CC,
    "https://www.corteconstitucional.gov.co/relatoria/2007/C-291-07.htm",
    [("Distinción", "La protección cubre a la población civil y a las personas fuera de combate (rendidas, capturadas o en poder del adversario); quien participa directamente en las hostilidades pierde la protección solo mientras dura esa participación."),
     ("Ley 599 de 2000, art. 135, parágrafo, num. 6", "Son personas protegidas los combatientes que hayan depuesto las armas por captura, rendición u otra causa análoga; la expresión «combatientes» se entiende en sentido genérico (integrantes de fuerzas o grupos armados) y así es constitucional."),
     ("Ius cogens", "Los principios esenciales del DIH son normas de ius cogens; las obligaciones de respetarlo y hacerlo respetar son erga omnes y no recíprocas.")],
    nota="Consideraciones leídas de forma parcial (texto truncado)."),
 LB("L589", "Ley 589 de 2000 (tipifica el genocidio, la desaparición forzada, el desplazamiento forzado y la tortura)", "Desaparición forzada y mecanismos de búsqueda", "Procuraduría · Normograma",
    "https://apps.procuraduria.gov.co/gd_1952/docs/l0589000.htm",
    [("Art. 268-A (hoy art. 165 de la Ley 599 de 2000)", "Desaparición forzada: someter a otra persona a privación de su libertad, seguida de su ocultamiento y de la negativa a reconocerla o a dar información sobre su paradero. Sujeto activo: el particular, el servidor público o el particular que actúe bajo su determinación o aquiescencia."),
     ("Art. 284-A", "Desplazamiento forzado: quien mediante violencia u otros actos coactivos contra un sector de la población ocasione que sus miembros cambien de residencia; no lo es el movimiento de población que realice la fuerza pública por seguridad o razones militares, conforme al DIH."),
     ("Art. 8", "Crea la Comisión Nacional y Permanente de Búsqueda de Personas Desaparecidas; la integra, entre otros, el Procurador General o su delegado permanente."),
     ("Arts. 9, 10 y 13", "Registro nacional de desaparecidos coordinado por Medicina Legal; administración provisional de los bienes del desaparecido autorizada por la autoridad judicial; mecanismo de búsqueda urgente que cualquier autoridad judicial puede ordenar de inmediato."),
     ("Art. 14", "Los delitos de esta ley no son amnistiables ni indultables.")]),
 LB("C317", "Corte Constitucional, sentencia C-317 de 2002", "Sujeto activo de la desaparición forzada", CC,
    "https://www.corteconstitucional.gov.co/relatoria/2002/C-317-02.htm",
    [("Resuelve 1", "Declara inexequible la expresión «perteneciendo a un grupo armado al margen de la ley» del inciso primero del art. 165 de la Ley 599 de 2000: cualquier particular puede cometer la desaparición forzada."),
     ("Resuelve 2", "Declara exequible el resto del inciso en el entendido de que no es necesario un requerimiento para que se configure el delito: basta la falta de información sobre el paradero de la persona."),
     ("Razón", "El art. 12 de la Constitución prohíbe la desaparición forzada sin calificar al autor; limitar el sujeto activo reducía la protección.")]),
 LB("L707", "Ley 707 de 2001 (aprueba la Convención Interamericana sobre Desaparición Forzada de Personas)", "Convención Interamericana sobre Desaparición Forzada", CN,
    "https://cancilleria.gov.co/normograma/compilacion/docs/ley_0707_2001.htm",
    [("Art. II", "Desaparición forzada: privación de la libertad cometida por agentes del Estado o por personas o grupos que actúan con su autorización, apoyo o aquiescencia, seguida de la falta de información o de la negativa a reconocerla o a informar el paradero."),
     ("Art. III", "El delito se considera continuado o permanente mientras no se establezca el destino o paradero de la víctima."),
     ("Art. IX", "Los presuntos responsables solo pueden ser juzgados por la jurisdicción de derecho común, con exclusión de toda jurisdicción especial, en particular la militar."),
     ("Arts. X y XI", "No pueden invocarse circunstancias excepcionales para justificarla; se mantienen los recursos judiciales rápidos y eficaces, y las autoridades judiciales tienen libre e inmediato acceso a los centros de detención; se llevan registros oficiales de detenidos.")],
    vig="Ley 707 de 2001 (28 nov.), Diario Oficial 44.632."),
 LB("L971", "Ley 971 de 2005 (mecanismo de búsqueda urgente)", "Búsqueda urgente de personas presuntamente desaparecidas", CN,
    "https://cancilleria.gov.co/normograma/compilacion/docs/ley_0971_2005.htm",
    [("Art. 1", "Mecanismo público tutelar de la libertad y la integridad de las personas y de los demás derechos de quienes se presume desaparecidas: las autoridades judiciales realizan de inmediato las diligencias para localizarlas. No es requisito para el hábeas corpus ni para la investigación penal."),
     ("Art. 2", "Es gratuito para los particulares."),
     ("Art. 3", "Cualquier persona que conozca la probable desaparición puede pedir su activación ante cualquier autoridad judicial; los agentes del Ministerio Público pueden pedirla sin investigaciones previas; los servidores que tengan noticia deben activarlo de oficio si son competentes o avisar de inmediato a una autoridad judicial."),
     ("Art. 4", "La solicitud puede ser verbal o escrita; el juez recaba en el acto los datos de la persona, los hechos, el posible paradero y si las autoridades negaron la retención; si faltan datos, los busca por otras fuentes."),
     ("Art. 5", "La solicitud no se somete a reparto; la tramita el juez ante quien se presenta, quien avisa de inmediato al agente del Ministerio Público y tiene un término no mayor de 24 horas para darle trámite e iniciar las diligencias; puede trasladarse a otra autoridad por razones de independencia o imparcialidad. Negarse injustificadamente a iniciarlo es falta gravísima."),
     ("Art. 6", "Si el juez la considera improcedente, decide por providencia motivada dentro de las 24 horas siguientes y la notifica al peticionario y al Ministerio Público; procede reposición, que se interpone dentro de las 24 horas y se resuelve en el mismo término, y, en subsidio, apelación, que debe resolverse dentro de las 36 horas siguientes a su interposición. No se puede exigir que transcurra un lapso antes de pedirlo."),
     ("Art. 7", "El juez puede ingresar sin previo aviso a centros de reclusión e instalaciones oficiales (a inmuebles particulares con mandamiento escrito o autorización del morador); pedir la separación provisional del cargo de servidores implicados o que obstaculicen la búsqueda; pedir apoyo de la fuerza pública y de la policía judicial; recaudar información sin formalidades. La Procuraduría contribuye en coordinación con el juez."),
     ("Art. 8", "La fuerza pública y las entidades del Estado deben permitir y facilitar el acceso a sus instalaciones; negarlo injustificadamente es falta gravísima."),
     ("Arts. 10 a 12", "Si la persona está en poder de particulares se informa a la fuerza pública para su liberación; si la tienen autoridades públicas, se dispone su liberación inmediata o se la pone a disposición de la autoridad competente, sin perjuicio del hábeas corpus. La liberación se hace en presencia de un familiar, del agente del Ministerio Público o del representante legal, o en un lugar que garantice su vida, libertad e integridad."),
     ("Art. 13", "Si no se encuentra a la persona y han transcurrido al menos dos meses desde el inicio del mecanismo, el juez ordena su terminación y remite el informe a la Fiscalía."),
     ("Arts. 14 y 15", "Si la persona aparece sin vida, se entrega el cadáver a los familiares, independientemente de que se haya identificado a los responsables, preservando los restos para la investigación. Los peticionarios y familiares tienen derecho a conocer en todo momento las diligencias de búsqueda y no se les puede oponer reserva. Ambos artículos son condicionalmente exequibles (C-029 de 2009): se aplican también a las parejas del mismo sexo.")],
    nota="Según la nota de vigencia del normograma del ICFES (https://normograma.icfes.gov.co/docs/pdf/ley_0971_2005.pdf), los arts. 14 y 15 fueron declarados condicionalmente exequibles por la sentencia C-029 de 2009, en el entendido de que sus reglas se aplican también, en igualdad de condiciones, a los integrantes de parejas del mismo sexo. La parte resolutiva de la C-029 de 2009 no pudo leerse en la relatoría (texto truncado)."),
 LB("T025", "Corte Constitucional, sentencia T-025 de 2004", "Estado de cosas inconstitucional en la población desplazada", CC,
    "https://www.corteconstitucional.gov.co/relatoria/2004/T-025-04.htm",
    [("Derechos mínimos", "Existen ciertos derechos mínimos de la población desplazada que deben ser satisfechos en cualquier circunstancia: protegen el núcleo esencial de los derechos y las condiciones básicas para sobrevivir con dignidad."),
     ("Orden de las ayudas", "La tutela no puede emplearse para alterar el orden en que serán entregadas las ayudas; las asociaciones de desplazados pueden actuar como agentes oficiosos si individualizan a sus miembros.")],
    nota="Lista detallada de los derechos mínimos no leída (texto truncado)."),
 LB("L1448", "Ley 1448 de 2011 (víctimas y restitución de tierras), art. 3 con el texto de la Ley 2421 de 2024", "Concepto de víctima", CN,
    "https://cancilleria.gov.co/normograma/compilacion/docs/ley_1448_2011.htm",
    [("Art. 3", "Son víctimas quienes individual o colectivamente sufrieron un daño por hechos ocurridos a partir del 1 de enero de 1985, con ocasión del conflicto armado interno. Par. 2: los miembros de grupos armados organizados al margen de la ley no son víctimas, salvo los niños, niñas o adolescentes desvinculados siendo menores de edad. Par. 3: los daños por actos de delincuencia común no dan esa condición. Se consideran víctimas quienes sufran desplazamiento o confinamiento.")],
    vig="Vigente hasta el 10 de junio de 2031, según la nota del normograma."),
 LB("L1952", "Ley 1952 de 2019 (Código General Disciplinario, reformado por la Ley 2094 de 2021)", "Deberes, prohibiciones y faltas del servidor público", "Procuraduría · Normograma",
    "https://apps.procuraduria.gov.co/normograma/compilacion/docs/ley_1952_2019.htm",
    [("Art. 52", "Faltas gravísimas relacionadas con DDHH y DIH: genocidio; graves infracciones a los DDHH o al DIH conforme a los instrumentos ratificados; privar de la libertad a una persona y negarse a reconocerlo o a informar su paradero (num. 3); tortura (num. 4); desplazar a personas mediante violencia u otros actos coactivos (num. 5); privar arbitrariamente de la vida (num. 6)."),
     ("Art. 33 (mod. Ley 2094, art. 7; rige desde el 29 dic. 2023)", "La acción prescribe en cinco años (instantáneas: desde la consumación; permanentes o continuadas: desde el último hecho o acto; omisivas: cuando cesa el deber de actuar); se interrumpe con la notificación del fallo de primera instancia y luego prescribe si en dos años no se notifica la segunda. Para las faltas del art. 52 el término es de doce años, y de tres años después del fallo de primera instancia."),
     ("Art. 2 (independencia)", "La acción disciplinaria es independiente de cualquier otra que pueda surgir de la misma conducta.")]),
 LB("D262J", "Decreto Ley 262 de 2000, título de los procuradores judiciales", "Funciones de los procuradores judiciales", CN,
    "https://cancilleria.gov.co/normograma/compilacion/docs/decreto_0262_2000.htm",
    [("Art. 40", "Los procuradores judiciales cumplen las funciones de protección y defensa de los derechos humanos que les asigne o delegue el Procurador General, además de las propias de su intervención.")]),
]

LECC = [
 L('M47l1', 'Bloque de constitucionalidad y control de convencionalidad', '''
El procurador judicial no aplica los tratados de derechos humanos como algo «extranjero»: entran a la Constitución por cuatro puertas.

| Puerta | Qué dice | Uso en la intervención |
|---|---|---|
| **Art. 93, inc. 1** | Los tratados ratificados que reconocen DDHH y **prohíben su limitación en los estados de excepción** prevalecen en el orden interno | Derechos intangibles: vida, integridad, prohibición de desaparición y tortura |
| **Art. 93, inc. 2** | Los derechos de la Carta se **interpretan** conforme a los tratados de DDHH ratificados | Pedir que el juez lea el art. 29 a la luz del art. 8 de la CADH |
| **Art. 94** | La lista de derechos no niega otros inherentes a la persona | Derechos innominados |
| **Art. 214, num. 2** | En los estados de excepción **no se suspenden** los DDHH ni las libertades fundamentales y **se respetan las reglas del DIH**; las medidas son proporcionales | Intervenir cuando un decreto legislativo se usa para negar garantías |

La Corte Constitucional explicó en la **C-225 de 1995** que el bloque está formado por normas que, sin estar en el articulado, tienen valor constitucional y sirven de parámetro para controlar las leyes: los tratados de DDHH y de DIH forman un bloque **con** la Constitución, no por encima de ella.

**La Convención Americana** (aprobada por la Ley 16 de 1972) obliga a **respetar y garantizar** (art. 1.1) y a **adecuar el derecho interno** (art. 2). En los estados de emergencia el art. 27 prohíbe suspender, entre otros, la vida, la integridad y **las garantías judiciales indispensables** para protegerlos: por eso el hábeas corpus (art. 7.6) no desaparece con una conmoción interior.

**Control de convencionalidad (Corte IDH):**
- *Almonacid Arellano vs. Chile* (2006, párr. 124): los jueces confrontan la norma interna con la Convención **y con la interpretación de la Corte IDH**.
- *Trabajadores Cesados del Congreso vs. Perú* (2006, párr. 128): se hace **de oficio**.
- *Cabrera García y Montiel Flores vs. México* (2010, párr. 225): lo hacen los jueces y órganos vinculados a la administración de justicia **en todos los niveles**.
- *Gelman vs. Uruguay* (2011, párr. 239): es tarea de **cualquier autoridad pública**, no solo del juez.

**Colombia y el art. 23 de la CADH.** En *Petro Urrego vs. Colombia* (2020) la Corte IDH dijo que un órgano administrativo no puede imponer sanciones que restrinjan los derechos políticos de un funcionario de elección popular, y ordenó adecuar el ordenamiento. Esa es la raíz de la C-030 de 2023 (módulo 48).

> Para recordarlo: los tratados de DDHH se **integran** a la Constitución, sirven para **interpretarla** y no se **suspenden** en la excepción; el control de convencionalidad lo hace toda autoridad, con la Convención y con lo que dice la Corte IDH.
''', rec='Arts. 93, 94 y 214.2 CP; CADH 1.1, 2 y 27. Control de convencionalidad: de oficio, por toda autoridad, con el tratado y la jurisprudencia de la Corte IDH.', trampa='Decir que la Convención no aplica porque «no es ley interna», o que en conmoción interior se puede suspender el hábeas corpus.', fuentes=['CP', 'CADH', 'CIDHCC', 'C225', 'CIDHPU']),
 L('M47l2', 'DIH: quién está protegido y cómo se conduce la hostilidad', '''
El **derecho internacional humanitario** limita la guerra; los **derechos humanos** rigen siempre. En Colombia aplican: los cuatro **Convenios de Ginebra** (Ley 5 de 1960), con su art. 3 común, y el **Protocolo II** (Ley 171 de 1994), para conflictos sin carácter internacional.

**¿Cuándo hay conflicto en el sentido del Protocolo II? (art. 1).** Fuerzas armadas del Estado contra grupos armados organizados que actúan **bajo mando responsable**, **controlan parte del territorio** y realizan **operaciones militares sostenidas y concertadas**. **No** se aplica a tensiones internas ni a **disturbios interiores** (motines, actos aislados de violencia): allí rigen los DDHH y las reglas del uso de la fuerza. Aplicar el DIH **no reconoce beligerancia** ni da estatus político a los grupos (C-225 de 1995), y sus reglas son **ius cogens**, obligan a todas las partes y no dependen de la reciprocidad (C-225 de 1995; C-291 de 2007).

**Los tres principios de la conducción de hostilidades** (codificados en los arts. 48 a 57 del Protocolo I; la Corte los trata como principios esenciales aplicables al conflicto interno):

| Principio | Regla | Pregunta del examen |
|---|---|---|
| **Distinción** | Atacar solo objetivos militares; **en caso de duda, la persona es civil** y el bien civil se presume no usado militarmente | ¿Llevar víveres o un radio convierte a alguien en blanco? |
| **Proporcionalidad** | Prohibido el ataque del que se prevén daños civiles incidentales **excesivos frente a la ventaja militar concreta y directa prevista** | Se juzga con lo previsible **al decidir**, no con el conteo posterior |
| **Precaución** | Verificar el objetivo, elegir medios que reduzcan el daño, **suspender o anular** si se advierte que el blanco no es militar o el daño sería excesivo | ¿Qué debía hacer el comandante al saber que había niños? |

**Personas protegidas.** El art. 4 del Protocolo II protege a quien **no participa o dejó de participar** en las hostilidades: prohíbe atentados contra la vida, rehenes, castigos colectivos, terrorismo y pillaje, y el reclutamiento de **menores de 15 años**. Los civiles pierden la protección **solo mientras** participen directamente (art. 13). La **C-291 de 2007** leyó en sentido genérico a los «combatientes que hayan depuesto las armas» del parágrafo del art. 135 del Código Penal: el guerrillero capturado o rendido es **persona protegida**.

**Bienes y población.** Prohibido hacer padecer hambre y atacar bienes indispensables, como el **agua potable** (art. 14). Prohibido ordenar desplazamientos por el conflicto, salvo **seguridad de los civiles** o **razones militares imperiosas**, y entonces con alojamiento, salubridad, seguridad y alimentación (art. 17).

> Para recordarlo: **distinguir, medir y precaver**; la duda favorece al civil, el rendido es persona protegida y el motín no es guerra.
''', rec='Protocolo II (Ley 171/94): ámbito (art. 1), garantías (art. 4), civiles (art. 13), bienes indispensables (art. 14), desplazamiento (art. 17). Distinción, proporcionalidad, precaución. Rendido = persona protegida (C-291/07).', trampa='Medir la proporcionalidad con el resultado final, o creer que quien colaboró alguna vez con un grupo es blanco legítimo para siempre.', fuentes=['L5DIH', 'L171', 'PIDIH', 'C225', 'C291']),
 L('M47l3', 'Desaparición forzada y mecanismo de búsqueda urgente', '''
**La prohibición.** «Nadie será sometido a desaparición forzada» (CP, art. 12). La Ley 589 de 2000 tipificó el delito (hoy art. 165 del Código Penal): privar de la libertad a una persona, ocultarla y **negarse a reconocerlo o a informar su paradero**. Con la **C-317 de 2002**:
- **Cualquier particular** puede cometerla (se declaró inexequible «perteneciendo a un grupo armado al margen de la ley»).
- **No se exige requerimiento previo**: basta la falta de información sobre el paradero.

La **Convención Interamericana** (Ley 707 de 2001) la considera **permanente** mientras no se establezca el paradero (art. III), excluye la **jurisdicción militar** (art. IX) y no admite circunstancias excepcionales como justificación (art. X). Sus delitos **no son amnistiables ni indultables** (Ley 589, art. 14).

**El mecanismo de búsqueda urgente (Ley 971 de 2005).** No es un proceso penal: es un instrumento para **encontrar a la persona ya**.

| Pregunta | Respuesta | Artículo |
|---|---|---|
| ¿Quién lo pide? | **Cualquier persona**; los **agentes del Ministerio Público sin investigaciones previas**; el servidor que se entere lo activa de oficio si es competente o avisa a un juez | 3 |
| ¿Ante quién? | **Cualquier autoridad judicial**, sin reparto | 3 y 5 |
| ¿Cuándo? | Desde que se presume la desaparición: **no se puede exigir que pase un tiempo** | 6 |
| ¿En cuánto? | El juez avisa de inmediato al Ministerio Público y en **24 horas** inicia diligencias | 5 |
| ¿Si lo niega? | Providencia motivada en 24 horas, notificada al MP; **reposición en 24 horas** y apelación subsidiaria resuelta en **36 horas** | 6 |
| ¿Qué puede hacer el juez? | Entrar **sin aviso** a sedes oficiales; pedir la **separación provisional** de servidores; pedir apoyo de la fuerza pública | 7 |
| ¿Y si la niegan el acceso? | **Falta gravísima** | 5 y 8 |
| ¿Cuándo termina? | Si se encuentra a la persona; si no, tras **al menos dos meses**, con informe a la Fiscalía | 10 a 13 |

**Otras reglas finas.** No es requisito del **hábeas corpus** (art. 1). Si la persona está retenida por autoridades se ordena su **libertad inmediata** o se la pone a disposición del juez competente (art. 11); la liberación se hace ante un familiar, **el agente del Ministerio Público** o el representante legal (art. 12). El cadáver se **entrega a la familia aunque no se haya identificado a los responsables**, preservando los restos (art. 14). A los familiares **no se les opone reserva** (art. 15).

**Silla del procurador.** Pide la activación, vigila el término de 24 horas, recurre la negativa, acompaña las diligencias, compulsa copias por las faltas gravísimas y coordina con el juez (art. 7, inc. final).

> Para recordarlo: **cualquiera, ante cualquier juez, ya, sin reparto ni espera; 24 horas para empezar, dos meses como mínimo para cerrar.**
''', rec='Ley 971: cualquier persona o el MP sin investigación previa; cualquier juez, sin reparto; 24 h; negativa: reposición 24 h y apelación 36 h; terminación tras al menos dos meses.', trampa='Exigir 72 horas de espera, mandar la solicitud a reparto o creer que el mecanismo debe agotarse antes del hábeas corpus.', fuentes=['CP', 'L589', 'C317', 'L707', 'L971']),
 L('M47l4', 'Desplazamiento, víctimas y la función de DDHH de la Procuraduría', '''
**La función.** El Procurador General, por sí o por sus agentes, debe **proteger los derechos humanos y asegurar su efectividad, con el auxilio del Defensor del Pueblo** (CP, art. 277, num. 2). Los procuradores judiciales tienen funciones de **protección y defensa de los DDHH** (Decreto Ley 262 de 2000, art. 37) y cumplen las que les asigne o delegue el Procurador General (art. 40). En la práctica: pedir el mecanismo de búsqueda urgente, intervenir en tutelas, oponerse a calificaciones jurídicas que diluyan una violación, compulsar copias y hacer seguimiento.

**Desplazamiento forzado.**
- **DIH:** no se puede ordenar el desplazamiento por razones del conflicto, salvo seguridad de los civiles o razones militares imperiosas, y entonces con alojamiento, salubridad, seguridad y alimentación (Protocolo II, art. 17). La Ley 589 excluyó del delito el movimiento de población que hace la fuerza pública **por seguridad o razones militares conforme al DIH**.
- **Constitucional:** la **T-025 de 2004** declaró el **estado de cosas inconstitucional** por la vulneración masiva y generalizada de derechos de la población desplazada, la omisión prolongada de las autoridades y la falta de medidas legislativas, administrativas y presupuestales. Dos subreglas útiles: hay **derechos mínimos** que deben satisfacerse **en cualquier circunstancia**, porque protegen las condiciones para sobrevivir con dignidad; y la tutela **no sirve para alterar el orden** de entrega de las ayudas.
- **Víctimas (Ley 1448 de 2011, art. 3, texto de la Ley 2421 de 2024):** daño por hechos desde el **1 de enero de 1985** con ocasión del **conflicto armado**; los miembros de grupos armados no son víctimas, **salvo los menores desvinculados siendo menores de edad**; la **delincuencia común** no da esa condición; el desplazamiento y el confinamiento sí.

**La respuesta disciplinaria.** El Código General Disciplinario (Ley 1952) califica como **gravísimas** las graves violaciones de DDHH y DIH: privar de la libertad y negar el paradero, tortura, desplazamiento por violencia, privación arbitraria de la vida (art. 52). Para estas faltas la acción **prescribe en doce años** (tres después del fallo de primera instancia), frente a la regla general de cinco (art. 33, vigente desde el 29 de diciembre de 2023). La acción disciplinaria es **independiente** de la penal (art. 2): un archivo de la Fiscalía no la extingue.

| Situación | Herramienta del procurador judicial |
|---|---|
| Persona desaparecida hace horas | Mecanismo de búsqueda urgente (Ley 971) |
| Detención sin control judicial | Hábeas corpus y vigilancia del registro de detenidos |
| Familia desplazada sin ayuda | Intervención en tutela con el mínimo de la T-025 |
| Servidor implicado | Compulsa de copias disciplinarias (art. 52 y 12 años) y denuncia penal |

> Para recordarlo: **proteger con el auxilio del Defensor**; el desplazado tiene un mínimo intocable y el servidor que viola DDHH responde, aunque la Fiscalía archive.
''', rec='CP 277.2; D. 262, arts. 37 y 40. T-025/04: ECI, mínimos en cualquier circunstancia, la tutela no altera turnos. Ley 1448, art. 3. Ley 1952: art. 52 y prescripción de 12 años.', trampa='Negar el mínimo por falta de presupuesto, o tratar al menor desvinculado como simple integrante del grupo armado.', fuentes=['CP', 'D262J', 'T025', 'L1448', 'L171', 'L1952']),
]

MAPA = T('Derechos humanos y DIH desde la silla del procurador judicial',
  T('!Bloque de constitucionalidad', 'Art. 93: prevalencia e interpretación', 'Art. 94: derechos innominados', 'Art. 214.2: no se suspenden DDHH; se respeta el DIH', 'CADH 27: garantías judiciales indispensables'),
  T('!Control de convencionalidad', 'Almonacid: tratado más interpretación de la Corte IDH', 'De oficio', 'Gelman: toda autoridad pública', 'Petro Urrego: art. 23 y elección popular'),
  T('!DIH', 'Protocolo II: umbral del art. 1', 'Distinción: la duda favorece al civil', 'Proporcionalidad: ventaja concreta y directa', 'Precaución: verificar, suspender', 'Persona protegida: el rendido'),
  T('!Desaparición forzada', 'C-317/02: cualquier particular, sin requerimiento', 'Ley 707: delito permanente, sin fuero militar', 'Ley 971: cualquiera, cualquier juez, 24 h', 'Negativa: reposición 24 h, apelación 36 h', 'Terminación: al menos dos meses'),
  T('!Desplazamiento y víctimas', 'Protocolo II art. 17', 'T-025: estado de cosas inconstitucional', 'Mínimo en cualquier circunstancia', 'Ley 1448 art. 3', 'Ley 1952 art. 52: 12 años'))

CARDS = [
 C('¿Por qué puertas entran los tratados de DDHH a la Constitución?', 'Art. 93 (prevalencia de los derechos intangibles e interpretación conforme), art. 94 (derechos innominados) y art. 214, num. 2 (no suspensión en la excepción y respeto del DIH).', 'CP, arts. 93, 94 y 214'),
 C('¿Qué garantías no se suspenden en una emergencia según la CADH?', 'Entre otras, la vida, la integridad personal y las garantías judiciales indispensables para protegerlas.', 'CADH, art. 27'),
 C('¿Quién hace el control de convencionalidad?', 'Los jueces de oficio y, según Gelman (2011), cualquier autoridad pública, teniendo en cuenta la interpretación de la Corte IDH.', 'Corte IDH, Almonacid párr. 124; Gelman párr. 239'),
 C('¿Cuándo se aplica el Protocolo II?', 'Conflicto entre fuerzas del Estado y grupos armados organizados con mando responsable, control territorial y operaciones sostenidas; no a disturbios ni tensiones internas.', 'Ley 171 de 1994, Protocolo II, art. 1'),
 C('Duda sobre si una persona es civil', 'Se la considera civil; los civiles pierden la protección solo mientras participan directamente en las hostilidades.', 'Protocolo I, art. 50; Protocolo II, art. 13'),
 C('Proporcionalidad en DIH', 'Prohibido el ataque del que se prevean daños civiles incidentales excesivos frente a la ventaja militar concreta y directa prevista.', 'Protocolo I, art. 51.5.b'),
 C('¿El guerrillero rendido o capturado es persona protegida?', 'Sí: «combatientes que hayan depuesto las armas», leído en sentido genérico.', 'CP (Ley 599), art. 135 par.; C-291 de 2007'),
 C('Dos subreglas de la C-317 de 2002', 'Cualquier particular puede cometer desaparición forzada, y no hace falta requerimiento previo: basta la falta de información sobre el paradero.', 'C-317 de 2002'),
 C('¿Quién activa el mecanismo de búsqueda urgente y ante quién?', 'Cualquier persona, y el Ministerio Público sin investigación previa, ante cualquier autoridad judicial, sin reparto.', 'Ley 971 de 2005, arts. 3 y 5'),
 C('Términos del mecanismo de búsqueda urgente', '24 horas para iniciar; negativa motivada en 24 horas; reposición en 24 horas y apelación en 36; terminación tras al menos dos meses sin hallazgo.', 'Ley 971, arts. 5, 6 y 13'),
 C('¿Qué jurisdicción juzga la desaparición forzada?', 'La ordinaria; se excluye toda jurisdicción especial, en particular la militar.', 'Ley 707 de 2001, art. IX'),
 C('¿Qué dijo la T-025 de 2004 sobre los derechos mínimos del desplazado?', 'Que hay mínimos que deben satisfacerse en cualquier circunstancia; y que la tutela no altera el orden de entrega de las ayudas.', 'T-025 de 2004'),
 C('Prescripción disciplinaria de las faltas del art. 52', 'Doce años; interrumpida con el fallo de primera instancia, prescribe si en tres años no se notifica la segunda.', 'Ley 1952, art. 33'),
]

QS1 = [
 MQ('M47q01', 'En una audiencia virtual de control de garantías en Arauca, la defensa de un mototaxista capturado pide que el juez valore el plazo razonable de la indagación a la luz del artículo 8.1 de la Convención Americana. El juez responde que la Convención «no es ley de la República» y que solo aplicará el Código de Procedimiento Penal. Usted, procurador judicial penal, pide la palabra; la audiencia ya lleva una hora por fallas de conexión.',
   'De acuerdo con los artículos 93 y 277, numeral 2, de la Constitución y la Ley 16 de 1972, que aprobó la Convención Americana, la intervención más ajustada del agente del Ministerio Público es',
  ('pedir que el plazo razonable se analice también con el artículo 8.1, porque los derechos de la Carta se interpretan conforme a los tratados ratificados', 'Correcto. Art. 93, inc. 2, CP: interpretación conforme a los tratados de DDHH ratificados.'),
  [('respaldar al juez, porque la Convención solo obliga a las autoridades internas cuando la Corte Interamericana ya ha condenado a Colombia por los mismos hechos', 'Falso: la Convención obliga desde su ratificación (arts. 1.1 y 2 CADH).'),
   ('pedir que se inaplique todo el Código de Procedimiento Penal, porque los tratados de derechos humanos están por encima de la Constitución y de la ley', 'Los tratados forman un bloque con la Constitución, no por encima de ella, y no desplazan todo el código.'),
   ('abstenerse de intervenir, porque la interpretación de los tratados de derechos humanos es una función exclusiva de la Defensoría del Pueblo', 'Inacción: proteger los DDHH es función del Procurador y sus agentes (CP, art. 277, num. 2).')],
  'Constitución, arts. 93 y 277, num. 2; Ley 16 de 1972 (CADH, art. 8.1); C-225 de 1995', lib='CP', d=3, b=4, f='mejor', r='Los derechos de la Carta se leen con los tratados de DDHH ratificados: art. 93, inciso 2.'),

 MQ('M47q02', 'Durante un estado de conmoción interior en la región del Catatumbo, un decreto legislativo autoriza a la Policía a retener hasta diez días a personas sospechosas sin ponerlas a disposición de un juez y dispone que en ese lapso «no procederá el hábeas corpus». En Cúcuta, una jueza se niega a tramitar un hábeas corpus invocando el decreto. El detenido es un vendedor de café de 52 años; a usted, procurador judicial penal, le comunican la decisión.',
   'De acuerdo con los artículos 4, 93 y 214, numeral 2, de la Constitución y el artículo 27 de la Convención Americana, el procurador judicial debe',
  ('pedir que se tramite el hábeas corpus sin aplicar esa regla, porque en los estados de excepción no se suspenden las garantías judiciales indispensables', 'Correcto. CP 214.2 y CADH 27; la norma incompatible se inaplica (CP, art. 4).'),
  [('aceptar la negativa, porque un decreto legislativo firmado por el Presidente y todos los ministros puede suspender cualquier derecho mientras dure la conmoción', 'La firma de todos los ministros es un requisito formal (214.1), no autoriza suspender derechos (214.2).'),
   ('esperar el control automático de la Corte Constitucional sobre el decreto, porque antes de esa decisión ninguna autoridad puede apartarse de su texto', 'Inacción: la persona sigue detenida sin juez; la Constitución es norma de normas (art. 4).'),
   ('presentar únicamente queja disciplinaria contra la jueza, porque la negativa a tramitar el hábeas corpus solo genera responsabilidad de la funcionaria', 'La queja no protege la libertad del detenido; primero está la garantía judicial.')],
  'Constitución, arts. 4, 93 y 214, num. 2; CADH, arts. 7.6 y 27', lib='CADH', d=3, b=5, f='mejor', r='Conmoción interior: se limitan derechos, no se suspenden; el hábeas corpus sigue vivo.'),

 MQ('M47q03', 'En el mismo estado de conmoción interior, otro decreto legislativo fija un toque de queda de 10 p. m. a 5 a. m. durante treinta días en dos municipios del Catatumbo, con excepciones para urgencias médicas, personal de salud y transporte de alimentos. Un comerciante de Tibú le pide a usted, procurador judicial, que presente una tutela porque «la conmoción no puede suspender la libertad de locomoción». Su restaurante cierra a medianoche.',
   'De acuerdo con el artículo 214, numerales 2 y 6, de la Constitución, la respuesta más ajustada del procurador judicial es',
  ('explicarle que es una restricción temporal, no una suspensión del derecho, válida si es proporcional, y vigilar que se respeten las excepciones', 'Correcto. El 214.2 prohíbe suspender, no limitar con proporcionalidad.'),
  [('presentar la tutela, porque cualquier restricción de la libertad de locomoción durante un estado de excepción equivale a suspender un derecho fundamental', 'Confunde restricción proporcional con suspensión.'),
   ('demandar el decreto en nulidad ante el Consejo de Estado, porque los decretos legislativos de conmoción se controlan en la jurisdicción administrativa', 'Los decretos legislativos van a la Corte Constitucional, de oficio si no se envían (214.6).'),
   ('decirle que en conmoción interior las autoridades no tienen límites, porque las reglas del DIH desplazan a los derechos humanos durante la crisis', 'El 214.2 exige respetar a la vez los DDHH y el DIH.')],
  'Constitución, art. 214, nums. 2 y 6', lib='CP', d=3, b=5, f='contrastado', r='Toque de queda proporcional y temporal: limitación válida; negar el juez: suspensión prohibida.'),

 MQ('M47q04', 'En Pereira, un inspector de policía tramita un proceso verbal por ocupación del espacio público contra una vendedora informal desplazada. Su apoderado pide que, al decidir la medida, se tengan en cuenta la Convención Americana y la jurisprudencia interamericana sobre igualdad y protección especial. El inspector responde: «el control de convencionalidad es solo para jueces». La vendedora tiene tres hijos y lleva dos años en la misma esquina. Usted, procurador judicial, hace vigilancia preventiva.',
   'De acuerdo con el artículo 93 de la Constitución y la jurisprudencia de la Corte Interamericana sobre control de convencionalidad, el procurador judicial debe advertir al inspector que',
  ('toda autoridad pública debe hacer ese control dentro de su competencia, con la Convención y la interpretación que de ella hace la Corte Interamericana', 'Correcto. Gelman vs. Uruguay, párrs. 193 y 239.'),
  [('tiene razón, porque desde el caso Almonacid Arellano la Corte Interamericana reservó el control de convencionalidad de forma exclusiva al Poder Judicial', 'Almonacid habló del Poder Judicial, pero Gelman (2011) lo extendió a cualquier autoridad pública.'),
   ('solo puede aplicar la Convención si la Corte Interamericana ya condenó a Colombia por una norma de policía idéntica a la que aplica en el proceso', 'Razón falsa: la obligación existe sin condena previa (CADH, arts. 1.1 y 2).'),
   ('el procurador declarará inconvencional el Código de Policía y le ordenará archivar el proceso, porque el agente del Ministerio Público es su superior', 'Extralimitación: el procurador no es superior del inspector ni anula normas.')],
  'Constitución, art. 93; Corte IDH, Almonacid Arellano (2006) párr. 124 y Gelman (2011) párrs. 193 y 239', lib='CIDHCC', d=3, b=4, f='mejor', r='Control de convencionalidad: de oficio y por toda autoridad, con la Convención y su intérprete.'),

 MQ('M47q05', 'Un informe militar de un operativo en zona rural de Caucasia reporta como «integrante de grupo armado dado de baja» a un hombre que llevaba un morral con víveres y un radio de comunicaciones. No se le encontró arma. Dos vecinos declaran que era un jornalero que regresaba del pueblo con el mercado; el comandante insiste en que «quien abastece al enemigo es enemigo». Usted, procurador judicial penal, interviene en la investigación. Llovió toda la noche.',
   'De acuerdo con el principio de distinción (Protocolo II, art. 13; Protocolo I, art. 50) y la sentencia C-291 de 2007, la postura más ajustada del procurador judicial es',
  ('sostener que en caso de duda la persona se considera civil, y que solo pierde la protección mientras participa directamente en las hostilidades', 'Correcto. Presunción de civil y pérdida temporal de la protección.'),
  [('aceptar el informe, porque abastecer a un grupo armado convierte a la persona en combatiente permanente y la hace blanco legítimo en cualquier momento', 'La protección se pierde solo mientras dura la participación directa (Protocolo II, art. 13).'),
   ('exigir a la familia que demuestre que era civil, porque quien invoca la protección del derecho humanitario tiene la carga de probar su condición', 'Invierte la regla: en caso de duda la persona es civil (Protocolo I, art. 50).'),
   ('pedir que no se aplique el DIH, porque Colombia no ha reconocido la beligerancia del grupo y por eso solo rigen las normas penales ordinarias', 'El DIH se aplica sin reconocer beligerancia (C-225 de 1995).')],
  'Protocolo II, art. 13 (Ley 171 de 1994); Protocolo I, art. 50; C-291 de 2007; C-225 de 1995', lib='PIDIH', d=3, b=5, f='mejor', r='Duda = civil; la protección se pierde solo mientras se participa directamente.'),

 MQ('M47q06', 'En Florencia, usted, procurador judicial, revisa el informe de un ataque aéreo contra un pequeño depósito de combustible de un grupo armado, ubicado a cuarenta metros del tanque del acueducto veredal y de cinco viviendas. La inteligencia previa advertía la presencia de familias. El depósito quedó destruido, el acueducto también y tres civiles resultaron heridos. El informe concluye que el ataque fue legal «porque el depósito era objetivo militar».',
   'De acuerdo con el principio de proporcionalidad (Protocolo I, art. 51.5.b), que la Corte Constitucional trata como principio esencial del DIH, el análisis correcto del procurador judicial es que',
  ('debe valorarse si el daño civil previsible al momento de decidir era excesivo frente a la ventaja militar concreta y directa esperada', 'Correcto. La proporcionalidad se analiza con lo previsible al decidir el ataque.'),
  [('el ataque es legal por definición, porque cuando el blanco es un objetivo militar los daños a civiles y a bienes civiles no se examinan en el DIH', 'Confunde distinción con proporcionalidad: también se examina el daño incidental.'),
   ('la proporcionalidad se mide con el resultado final, comparando cuántos combatientes murieron frente a cuántos civiles resultaron heridos', 'Se mide con lo previsible y la ventaja concreta y directa esperada, no con un conteo posterior.'),
   ('la proporcionalidad no rige en un conflicto armado interno, por lo que el caso solo puede revisarse con las reglas del Código Penal ordinario', 'Los principios esenciales del DIH rigen también en el conflicto interno (C-291 de 2007).')],
  'Protocolo I, arts. 51.5.b y 57; C-291 de 2007', lib='PIDIH', v=True, d=3, b=5, f='mejor', r='Proporcionalidad: daño civil previsible frente a ventaja concreta y directa, al decidir.'),

 MQ('M47q07', 'En zona rural de Santander de Quilichao, una unidad militar planea asaltar una casa donde, según inteligencia, se reúnen mandos de un grupo armado. Minutos antes, un dron muestra en el patio a una veintena de niños con uniforme escolar y a una maestra. El comandante ordena seguir «porque la orden ya estaba dada». Usted, procurador judicial, examina el caso para compulsar copias. La operación se planeó durante dos semanas.',
   'De acuerdo con el principio de precaución (Protocolo I, art. 57) y el artículo 13 del Protocolo II, el comandante estaba obligado a',
  ('verificar el objetivo y suspender o anular el ataque al advertir que el daño a los civiles podía ser excesivo', 'Correcto. Art. 57: verificar y suspender o anular.'),
  [('continuar, porque una vez aprobada la operación las precauciones se agotan en la planeación y no pueden revisarse en la ejecución', 'La obligación de suspender rige también durante la ejecución.'),
   ('avisar a los niños con un altavoz y luego atacar, porque el aviso previo autoriza cualquier ataque aunque los civiles no alcancen a salir', 'El aviso no convierte en lícito un ataque desproporcionado.'),
   ('pedir autorización al juez de control de garantías, porque toda operación militar con civiles cerca exige orden judicial previa', 'Razón legal falsa: el DIH no exige orden judicial para operaciones militares.')],
  'Protocolo I, art. 57; Protocolo II, art. 13', lib='PIDIH', d=3, b=4, f='quepasa', r='Precaución: verificar el objetivo y suspender si aparecen civiles en riesgo.'),

 MQ('M47q08', 'En Turbo, un soldado disparó contra un integrante de un grupo armado que, tras un combate, había entregado su fusil y estaba amarrado de manos a la espera del traslado. La Fiscalía imputó homicidio agravado del Código Penal ordinario. En la audiencia, usted, procurador judicial penal, analiza la calificación jurídica. El soldado tenía tres años de servicio y una felicitación por buena conducta.',
   'De acuerdo con el artículo 135 del Código Penal (Ley 599 de 2000), su parágrafo, y la sentencia C-291 de 2007, la intervención más ajustada del procurador judicial es',
  ('señalar que la víctima era persona protegida por haber depuesto las armas, de modo que los hechos se enmarcan en el homicidio en persona protegida', 'Correcto. Art. 135, par., num. 6, en sentido genérico (C-291 de 2007).'),
  [('avalar la imputación, porque quien perteneció a un grupo armado nunca puede ser persona protegida por el DIH, ni siquiera después de rendirse', 'Falso: el combatiente que depuso las armas es persona protegida.'),
   ('pedir la preclusión, porque dar muerte a un integrante de un grupo armado durante el conflicto es un acto lícito de guerra en cualquier circunstancia', 'Atacar a quien está fuera de combate nunca es lícito (Protocolo II, art. 4).'),
   ('guardar silencio, porque el agente del Ministerio Público no puede pronunciarse sobre la adecuación típica que hace la Fiscalía en el proceso', 'Inacción: el MP interviene en defensa del orden jurídico y de los derechos.')],
  'Ley 599 de 2000, art. 135, par., num. 6; C-291 de 2007; Protocolo II, art. 4', lib='C291', v=True, d=3, b=4, f='mejor', r='Rendido o capturado = persona protegida; matarlo es homicidio en persona protegida.'),

 MQ('M47q09', 'En otro expediente de Turbo, la Fiscalía estudia la muerte de un integrante de un grupo armado que, según tres testigos civiles y el informe balístico, disparaba contra la patrulla cuando fue alcanzado. La familia pide que se impute homicidio en persona protegida «porque toda muerte de un combatiente viola el DIH». Usted, procurador judicial penal, rinde concepto. El hecho ocurrió de madrugada en un caserío.',
   'De acuerdo con el artículo 13 del Protocolo II y la sentencia C-291 de 2007, sobre la calificación es correcto conceptuar que',
  ('si se prueba que participaba directamente en el combate, no era persona protegida en ese momento, sin perjuicio de investigar excesos', 'Correcto. Quien participa directamente pierde la protección mientras participa.'),
  [('es homicidio en persona protegida, porque todo integrante de un grupo armado es persona protegida mientras dure el conflicto armado interno', 'Solo lo es fuera de combate o tras deponer las armas.'),
   ('el DIH prohíbe dar muerte a cualquier combatiente, de modo que toda baja en combate es una infracción grave del derecho humanitario', 'El DIH limita la guerra; no prohíbe atacar a quien combate.'),
   ('la calificación no depende de los hechos sino de que el Gobierno decida reconocer o no al grupo como parte del conflicto armado', 'La aplicación del DIH no depende de reconocimientos políticos (C-225 de 1995).')],
  'Protocolo II, art. 13; C-291 de 2007; C-225 de 1995', lib='L171', d=3, b=4, f='contrastado', r='Disparando en combate: no protegido; rendido o amarrado: protegido.'),

 MQ('M47q10', 'Durante tres noches de disturbios en Barranquilla por el alza de las tarifas de energía, grupos de manifestantes bloquean vías y algunos lanzan piedras contra la fuerza pública. En el puesto de mando unificado, un oficial propone «aplicar el DIH» y tratar a los manifestantes violentos como combatientes. Usted, procurador judicial, asiste al puesto de mando. Las protestas comenzaron en un barrio del suroccidente.',
   'De acuerdo con el artículo 1 del Protocolo II (Ley 171 de 1994) y el artículo 93 de la Constitución, la advertencia más ajustada del procurador judicial es que',
  ('el Protocolo II no se aplica a disturbios interiores, por lo que rigen los derechos humanos y las reglas sobre el uso de la fuerza', 'Correcto. Art. 1.2 del Protocolo II.'),
  [('el DIH se aplica a toda situación de violencia en el territorio, de modo que los manifestantes que lanzan piedras pueden tratarse como combatientes', 'Ignora el umbral del art. 1: mando responsable, control territorial, operaciones sostenidas.'),
   ('el DIH se aplica solo si el Gobierno declara antes la conmoción interior, y desde ese momento los manifestantes pierden la protección de los civiles', 'La aplicación del DIH depende de los hechos, no de un decreto de excepción.'),
   ('en las protestas no rige ningún límite internacional, porque los tratados de derechos humanos solo se aplican en tiempo de conflicto armado', 'Al revés: los DDHH rigen siempre; el DIH solo en conflicto armado.')],
  'Protocolo II, art. 1 (Ley 171 de 1994); Constitución, art. 93', lib='L171', d=3, b=4, f='mejor', r='Motín no es guerra: DDHH y uso de la fuerza, no DIH.'),

 MQ('M47q11', 'En Mocoa, la Policía de Infancia y Adolescencia pone a disposición a una adolescente de 16 años que salió de un grupo armado en el que estuvo desde los 14. La defensora de familia abre el proceso de restablecimiento de derechos, y una funcionaria de la alcaldía afirma que «no es víctima, sino integrante del grupo armado». La adolescente estudió hasta quinto de primaria. Usted, procurador judicial de familia, interviene.',
   'De acuerdo con el artículo 3, parágrafo 2, de la Ley 1448 de 2011 (texto de la Ley 2421 de 2024) y el artículo 4 del Protocolo II, la postura correcta del procurador judicial es que la adolescente',
  ('es víctima, porque la ley exceptúa a los desvinculados siendo menores de edad, y el DIH prohibía reclutarla a los 14 años', 'Correcto. Excepción del par. 2 y prohibición de reclutar menores de 15.'),
  [('no es víctima, porque los integrantes de grupos armados organizados están excluidos sin excepción de la condición de víctima del conflicto armado', 'Aplica la regla general donde rige la excepción de los menores desvinculados.'),
   ('solo sería víctima si la hubieran reclutado antes de los 13 años, porque el Protocolo II únicamente protege a los menores de esa edad', 'El Protocolo II prohíbe reclutar menores de 15 años, y la Ley 1448 no fija esa edad.'),
   ('será víctima solo cuando un juez penal condene a quienes la reclutaron, porque esa condena es requisito para reconocerle la condición', 'La condición de víctima no depende de la condena del responsable.')],
  'Ley 1448 de 2011, art. 3, par. 2 (Ley 2421 de 2024); Protocolo II, art. 4.3.c', lib='L1448', d=3, b=4, f='mejor', r='Menor desvinculado = víctima, aunque haya estado en el grupo.'),

 MQ('M47q12', 'En una finca de Valledupar, dos escoltas privados del propietario, sin vínculo con grupo armado alguno, retuvieron a un trabajador que reclamaba salarios, lo encerraron y desde entonces niegan haberlo visto. La Fiscalía anuncia imputación por secuestro simple porque «la desaparición forzada exige un servidor público o un miembro de un grupo armado». Usted, procurador judicial penal, interviene. La finca produce palma.',
   'De acuerdo con el artículo 12 de la Constitución, el artículo 165 del Código Penal y la sentencia C-317 de 2002, el procurador judicial debe sostener que',
  ('cualquier particular puede ser autor, porque la exigencia de pertenecer a un grupo armado al margen de la ley fue declarada inexequible', 'Correcto. C-317 de 2002, resuelve primero.'),
  [('la Fiscalía acierta, porque la desaparición forzada solo la comete un agente del Estado o quien actúa con su autorización, apoyo o aquiescencia', 'Esa es la definición de la Convención (art. II), pero el tipo penal colombiano es más protector.'),
   ('la Fiscalía acierta, porque los particulares solo cometen desaparición forzada cuando pertenecen a un grupo armado organizado al margen de la ley', 'Repite la expresión que la Corte retiró del ordenamiento.'),
   ('hay que esperar a que aparezca el cuerpo, porque sin certeza de la muerte del trabajador no puede hablarse de desaparición forzada', 'La desaparición no exige muerte: es el ocultamiento y la falta de información.')],
  'Constitución, art. 12; Ley 599 de 2000, art. 165; C-317 de 2002', lib='C317', d=3, b=4, f='mejor', r='Desaparición forzada en Colombia: también la comete cualquier particular.'),

 MQ('M47q13', 'En el mismo caso de Valledupar, la defensa de los escoltas alega que no hay desaparición forzada porque la familia del trabajador «nunca les pidió formalmente información» y, por tanto, no hubo negativa. Las pruebas muestran que los escoltas ocultaron al trabajador y que, cuando la Policía preguntó en la finca, dijeron no conocerlo. Usted, procurador judicial penal, replica en la audiencia.',
   'De acuerdo con la sentencia C-317 de 2002 y el artículo III de la Convención Interamericana sobre Desaparición Forzada (Ley 707 de 2001), la réplica correcta es que',
  ('no se requiere requerimiento previo, pues basta la falta de información, y el delito subsiste mientras el paradero no se establezca', 'Correcto. C-317, resuelve segundo; Convención, art. III.'),
  [('la defensa tiene razón, porque sin una petición formal de la familia no se configura la negativa a informar que exige el tipo penal de desaparición', 'La Corte condicionó el tipo: no hace falta requerimiento.'),
   ('la negativa debe hacerse ante un juez, de modo que lo dicho a la Policía en la finca no cuenta para configurar la desaparición forzada', 'Requisito inventado: basta la falta de información.'),
   ('el delito se consumó y terminó el día de la retención, por lo que lo ocurrido después no tiene relevancia para la investigación', 'Es permanente mientras no se conozca el paradero (art. III).')],
  'C-317 de 2002; Ley 707 de 2001, art. III', lib='L707', d=3, b=4, f='contrastado', r='Sin requerimiento previo y permanente hasta que aparezca el paradero.'),

 MQ('M47q14', 'Un viernes a las 9 p. m., la hermana de un líder comunal llega al juzgado promiscuo municipal de turno en Aguachica y pide buscar a su hermano, a quien hombres armados subieron a una camioneta a las 5 p. m. El citador le dice que «hay que esperar 72 horas» y que el lunes radique la solicitud en la oficina de reparto. Ella lo llama a usted, procurador judicial. El líder también es profesor de música.',
   'De acuerdo con los artículos 3, 5 y 6 de la Ley 971 de 2005, sobre el mecanismo de búsqueda urgente, lo que corresponde es',
  ('pedir al juez de turno que reciba ya la solicitud verbal, sin reparto, y que inicie las diligencias dentro de las 24 horas', 'Correcto. Arts. 4, 5 y 6 de la Ley 971.'),
  [('aconsejar a la hermana que espere las 72 horas, porque antes de ese plazo la ley no permite presumir que una persona está desaparecida', 'Art. 6: no se puede exigir que transcurra un lapso.'),
   ('aconsejar que el lunes radique por escrito en la oficina de reparto, porque el mecanismo se asigna como cualquier otra actuación judicial', 'Art. 5: la solicitud no se reparte y puede ser verbal (art. 4).'),
   ('remitir a la hermana a la Fiscalía, porque el mecanismo de búsqueda urgente solo se activa después de presentar una denuncia penal formal', 'No es requisito la denuncia; cualquier juez lo tramita (arts. 1 y 3).')],
  'Ley 971 de 2005, arts. 3 a 6', lib='L971', d=3, b=3, f='quesigue', r='Búsqueda urgente: ya, ante cualquier juez, sin reparto ni espera.'),
]

QS2 = [
 MQ('M47q15', 'A las 11 a. m., una emisora comunitaria de Riohacha informa que tres hombres con prendas de uso privativo de la fuerza pública se llevaron a una autoridad tradicional wayuu desde su ranchería y que nadie sabe dónde está. Ningún familiar ha acudido a una autoridad y la Fiscalía no tiene noticia criminal. Usted, procurador judicial, escucha la noticia en su despacho. La ranchería queda a dos horas por trocha.',
   'Frente a la activación del mecanismo de búsqueda urgente, según el artículo 3 de la Ley 971 de 2005, usted como agente del Ministerio Público',
  ('puede pedir usted mismo su activación ante cualquier autoridad judicial, sin necesidad de adelantar investigaciones previas sobre el hecho', 'Correcto. Art. 3 de la Ley 971.'),
  [('debe esperar a que un familiar presente la solicitud, porque el mecanismo solo se activa a petición de quien tenga parentesco con la persona', 'Art. 3: cualquier persona puede pedirlo, y el Ministerio Público sin investigaciones previas.'),
   ('debe abrir antes una indagación previa que confirme la retención, porque sin pruebas mínimas no puede pedir que se active el mecanismo', 'El art. 3 exime al Ministerio Público de investigaciones previas.'),
   ('debe remitir la noticia a la Defensoría del Pueblo, que es la única entidad del Ministerio Público legitimada para pedir la búsqueda', 'La ley legitima a todos los agentes del Ministerio Público, incluido el procurador judicial.')],
  'Ley 971 de 2005, art. 3', lib='L971', d=3, b=4, f='quien', r='El Ministerio Público pide la búsqueda urgente sin investigación previa.'),

 MQ('M47q16', 'El martes a las 10 a. m., un juez penal municipal de Montería le notifica a usted, procurador judicial, el auto motivado con el que declaró improcedente la búsqueda urgente pedida por la madre de una joven de 19 años que no volvió a casa: según el juez, «es mayor de edad y pudo irse por voluntad propia». La madre aportó mensajes en los que la joven dice que un hombre armado la obliga a subir a una moto. La madre vende arepas en el centro.',
   'De acuerdo con el artículo 6 de la Ley 971 de 2005, la actuación correcta frente al auto del juez que negó el mecanismo es',
  ('interponer reposición dentro de las 24 horas y, en subsidio, apelación, que debe resolverse en 36 horas', 'Correcto. Art. 6 de la Ley 971.'),
  [('interponer apelación directa ante el juez del circuito dentro de los tres días hábiles siguientes, como en cualquier auto penal', 'El art. 6 fija reposición en 24 horas con apelación en subsidio, no los términos ordinarios.'),
   ('aceptar la decisión, porque contra el auto que declara improcedente el mecanismo no cabe recurso y solo queda la acción de tutela', 'El art. 6 concede expresamente reposición y apelación subsidiaria.'),
   ('presentar reposición dentro de los diez días siguientes, plazo que la ley fija para que el juez reconsidere con nuevas pruebas', 'Plazo inventado: la reposición se interpone dentro de las 24 horas.')],
  'Ley 971 de 2005, art. 6', lib='L971', d=3, b=4, f='cuando', r='Negativa: reposición en 24 horas y apelación subsidiaria en 36.'),

 MQ('M47q17', 'La compañera de un vendedor ambulante le cuenta a usted, procurador judicial, que hace tres días unos policías se lo llevaron de una plaza de Cartagena a una estación, que allí lo tienen sin llevarlo ante un juez y que los uniformados le dicen que «no está». Un abogado le aconsejó activar primero el mecanismo de búsqueda urgente y, solo si fracasa, presentar un hábeas corpus. Ella tiene anotada la placa de la patrulla.',
   'Según los artículos 1 y 11 de la Ley 971 de 2005, sobre la relación entre el mecanismo de búsqueda urgente y el hábeas corpus, el consejo correcto es que',
  ('el mecanismo no es requisito del hábeas corpus y, si lo hallan retenido ilegalmente, el juez ordena su liberación inmediata', 'Correcto. Arts. 1 y 11 de la Ley 971.'),
  [('el abogado tiene razón, porque el hábeas corpus solo procede cuando el mecanismo de búsqueda urgente ha terminado sin resultados', 'Art. 1: el mecanismo no es presupuesto para el hábeas corpus.'),
   ('no procede ninguno de los dos, porque una retención policial de tres días se controla solo dentro de la investigación disciplinaria', 'Ambas garantías proceden; lo disciplinario es independiente.'),
   ('debe escoger uno solo, porque si activa el mecanismo pierde el derecho a pedir el hábeas corpus por la misma privación de libertad', 'Art. 11: la liberación se ordena sin perjuicio del hábeas corpus.')],
  'Ley 971 de 2005, arts. 1 y 11', lib='L971', d=3, b=4, f='mejor', r='La búsqueda urgente no se agota antes del hábeas corpus.'),

 MQ('M47q18', 'En desarrollo de una búsqueda urgente, la jueza promiscua municipal de Melgar llega con usted, procurador judicial, a la entrada de una base militar adonde, según testigos, fue llevado un joven retenido en un retén. El oficial de guardia les impide entrar: dice que necesita autorización escrita del comandante de la brigada y aviso con 24 horas de anticipación «por razones de seguridad». La base tiene un casino de oficiales.',
   'De acuerdo con los artículos 7 y 8 de la Ley 971 de 2005, ante la negativa del oficial de guardia lo procedente es',
  ('exigir el ingreso inmediato sin aviso previo y compulsar copias, porque negarlo sin justificación es falta gravísima', 'Correcto. Arts. 7 y 8 de la Ley 971.'),
  [('pedir la autorización del comandante de la brigada y regresar al día siguiente, porque las instalaciones militares exigen aviso previo', 'Art. 7: el juez entra sin previo aviso a las instalaciones oficiales.'),
   ('solicitar a la Fiscalía una orden de allanamiento, porque una jueza de búsqueda urgente no puede entrar por sí misma a una base', 'La facultad de ingreso es propia del juez del mecanismo (art. 7).'),
   ('retirarse y dejar constancia, porque las bases militares están excluidas del mecanismo por razones de seguridad nacional del Estado', 'No hay tal excepción; el art. 8 obliga a facilitar el acceso.')],
  'Ley 971 de 2005, arts. 7 y 8', lib='L971', d=3, b=4, f='quepasa', r='Base militar: el juez entra sin aviso; negarle el paso es falta gravísima.'),

 MQ('M47q19', 'El lunes 8 de marzo de 2027, un juez penal del circuito de Popayán inició el mecanismo de búsqueda urgente que usted, procurador judicial, pidió para hallar a una defensora ambiental. El miércoles 24 de marzo, tras varias diligencias infructuosas, el juez anuncia que dará por terminada la actuación «porque ya pasaron más de diez días hábiles sin resultados». La Fiscalía ya abrió investigación por desaparición forzada.',
   'Según el artículo 13 de la Ley 971 de 2005, si la defensora no aparece, la fecha a partir de la cual el juez podría ordenar la terminación del mecanismo es',
  ('el sábado 8 de mayo de 2027, cuando se cumplen los dos meses contados desde que se inició el mecanismo', 'Correcto. Art. 13: al menos dos meses desde la iniciación.'),
  [('el jueves 8 de abril de 2027, porque basta un mes de diligencias sin resultados para dar por terminado el mecanismo', 'El art. 13 exige cuando menos dos meses, no uno.'),
   ('ninguna, porque el mecanismo dura mientras no aparezca la persona, dado que la desaparición es delito permanente', 'La permanencia del delito no impide terminar el mecanismo; la investigación penal sigue.'),
   ('el miércoles 24 de marzo de 2027, porque ya pasaron diez días hábiles, plazo legal para terminar el mecanismo', 'No existe ese plazo de diez días hábiles.')],
  'Ley 971 de 2005, art. 13', lib='L971', d=3, b=5, f='calculo', r='Cerrar la búsqueda urgente: al menos dos meses, y el informe va a la Fiscalía.'),

 MQ('M47q20', 'La madre de un estudiante desaparecido en Ibagué pide al juez que tramita la búsqueda urgente copia de las diligencias practicadas. El secretario se la niega: «todo lo relacionado con desapariciones tiene reserva sumarial y solo lo conocen el juez, la Fiscalía y el Ministerio Público». La madre lo busca a usted, procurador judicial, en su despacho. Ella trabaja como enfermera en un hospital del municipio.',
   'De acuerdo con el artículo 15 de la Ley 971 de 2005, su intervención ante el juez del mecanismo debe sostener que',
  ('la madre tiene derecho a conocer en todo momento las diligencias y no se le puede oponer reserva', 'Correcto. Art. 15 de la Ley 971.'),
  [('la reserva vale hasta que la Fiscalía formule imputación, momento en el cual la familia podrá conocer las diligencias', 'El art. 15 no admite reserva frente a familiares y peticionarios.'),
   ('la madre solo puede conocer el informe final que el juez envíe a la Fiscalía al terminar el mecanismo', 'El derecho es a conocer las diligencias en todo momento.'),
   ('la madre debe pedir la información por derecho de petición a Medicina Legal, que lleva el registro de desaparecidos', 'Es el juez del mecanismo quien debe darle acceso; no hay que acudir a otra entidad.')],
  'Ley 971 de 2005, art. 15', lib='L971', d=2, b=3, f='comprension', r='A la familia no se le opone reserva en la búsqueda urgente.'),

 MQ('M47q21', 'En una búsqueda urgente en Yopal, la jueza y usted, procurador judicial, encuentran a un joven en un calabozo de una estación de policía, sin orden de captura ni registro de su ingreso. Son las 11 p. m. El comandante acepta dejarlo libre, pero propone soltarlo de inmediato en la salida del pueblo «para evitar escándalos». La familia vive a una hora y el joven dice que teme por su vida.',
   'Según los artículos 11 y 12 de la Ley 971 de 2005, la liberación del joven que estaba retenido ilegalmente debe hacerse',
  ('en presencia de un familiar, del agente del Ministerio Público o de su representante, o en un lugar que lo proteja', 'Correcto. Art. 12 de la Ley 971.'),
  [('en la salida del pueblo, como propone el comandante, porque lo único que exige la ley es que la libertad sea inmediata', 'El art. 12 fija garantías para la liberación, no solo rapidez.'),
   ('solo al día siguiente y ante el juez de control de garantías, único que puede ordenar la libertad de un retenido', 'Art. 11: el juez del mecanismo dispone la liberación inmediata.'),
   ('en la estación y sin acompañantes, porque los terceros solo se exigen cuando la persona estaba en poder de particulares', 'Las garantías del art. 12 aplican a toda liberación.')],
  'Ley 971 de 2005, arts. 11 y 12', lib='L971', d=2, b=3, f='mejor', r='Liberar con garantías: familiar, Ministerio Público o lugar seguro.'),

 MQ('M47q22', 'En Pasto, el cuerpo de un líder estudiantil desaparecido aparece en una fosa durante la búsqueda urgente. Su compañero permanente, con quien convivía hace seis años, pide que se lo entreguen para sepultarlo. El fiscal se niega por dos razones: el cuerpo debe quedarse «hasta identificar a los responsables» y la ley habla de «familiares», que según él no incluye a una pareja del mismo sexo. La madre del líder vive en el exterior.',
   'De acuerdo con el artículo 14 de la Ley 971 de 2005 y su lectura constitucional, usted, procurador judicial, debe pedir que',
  ('se entregue el cuerpo al compañero permanente sin esperar a los responsables, preservando los restos para la investigación', 'Correcto. Art. 14 de la Ley 971 y sentencia C-029 de 2009.'),
  [('el cuerpo se conserve hasta que se identifique a los responsables, porque la entrega anticipada destruiría la prueba del delito', 'Art. 14: la entrega no depende de identificar a los responsables; los restos se preservan.'),
   ('se espere a que la madre regrese del exterior, porque la pareja del mismo sexo no es familiar para recibir el cuerpo', 'La C-029 de 2009 extendió estas reglas a las parejas del mismo sexo.'),
   ('se entregue el cuerpo solo después de la sentencia penal condenatoria, porque antes de ella no puede cerrarse la búsqueda', 'La entrega es inmediata, con independencia del proceso penal.')],
  'Ley 971 de 2005, art. 14; C-029 de 2009', lib='L971', d=3, b=4, f='mejor', r='El cuerpo se entrega ya, sin esperar responsables, también a la pareja del mismo sexo.'),

 MQ('M47q23', 'En una vereda de Tumaco, un comandante del Ejército ordena evacuar a cuarenta familias porque una disidencia anunció un ataque contra la tropa acantonada junto a la escuela. Las familias deberán pasar varias noches en el coliseo municipal. Un concejal le pide a usted, procurador judicial, que diga si la orden es un desplazamiento forzado prohibido por el DIH. El coliseo tiene techo de zinc.',
   'De acuerdo con el artículo 17 del Protocolo II adicional a los Convenios de Ginebra (Ley 171 de 1994), la orden de evacuación',
  ('solo es lícita por seguridad de los civiles o razones militares imperiosas, con alojamiento, higiene, seguridad y alimentación', 'Correcto. Protocolo II, art. 17.'),
  [('está prohibida en todo caso, porque el DIH no permite a una parte en conflicto ordenar el traslado de población civil por ninguna razón', 'El art. 17 admite la excepción por seguridad o razones militares imperiosas.'),
   ('es lícita sin condiciones, porque la fuerza pública puede trasladar civiles siempre que lo considere conveniente para sus operaciones', 'La excepción es estricta y exige condiciones satisfactorias de acogida.'),
   ('solo es lícita si la autoriza antes un juez de control de garantías, que debe verificar la necesidad militar del traslado', 'El Protocolo II no exige autorización judicial previa; exige causa y condiciones.')],
  'Protocolo II, art. 17 (Ley 171 de 1994)', lib='L171', d=3, b=4, f='quepasa', r='Evacuar civiles: solo por su seguridad o razón militar imperiosa, y con acogida digna.'),

 MQ('M47q24', 'Una madre cabeza de familia llegó a Sincelejo desplazada con tres hijos, uno de ellos de ocho meses, después de que un grupo armado ocupó su parcela. Lleva veinte días durmiendo en un parque. En la tutela, la entidad responsable contesta que su caso está registrado pero que «no hay presupuesto este año» y que la atenderá en 2028. Usted, procurador judicial, interviene en el trámite de la acción.',
   'Conforme a la sentencia T-025 de 2004, que declaró el estado de cosas inconstitucional en materia de desplazamiento, su concepto debe ser que',
  ('hay derechos mínimos que deben satisfacerse en cualquier circunstancia, de modo que la falta de presupuesto no excusa a la entidad', 'Correcto. T-025 de 2004.'),
  [('la tutela es improcedente, porque la declaratoria del estado de cosas inconstitucional reemplaza las acciones individuales', 'La T-025 se dictó en tutelas individuales y no las excluye.'),
   ('la entidad actuó bien, porque la atención a desplazados depende por completo de la disponibilidad presupuestal de cada año', 'El mínimo se satisface en cualquier circunstancia.'),
   ('el juez debe ordenar que la madre pase al primer lugar de todas las listas de ayudas, incluida la de subsidio de vivienda', 'La tutela no altera el orden de los turnos; protege el mínimo.')],
  'Sentencia T-025 de 2004', lib='T025', d=3, b=4, f='mejor', r='El mínimo del desplazado no espera presupuesto.'),

 MQ('M47q25', 'En Sincelejo, una familia desplazada que ya recibe alojamiento temporal, alimentación y atención en salud presenta tutela para que se le entregue de inmediato el subsidio de vivienda, aunque en la lista hay doscientas familias en igual situación con turno anterior. Alega que el estado de cosas inconstitucional obliga al juez a darle prioridad sobre las demás. Usted, procurador judicial, rinde concepto.',
   'Frente a la regla de la sentencia T-025 de 2004 sobre el orden de entrega de las ayudas, a diferencia del caso de quien no recibe el mínimo, su concepto es que',
  ('la tutela no puede usarse para alterar el orden de entrega de las ayudas en perjuicio de otras familias con turno anterior', 'Correcto. T-025 de 2004.'),
  [('la tutela debe concederse, porque el estado de cosas inconstitucional autoriza al juez a adelantar a quien primero demande', 'Eso sacrificaría a familias en igual situación; la T-025 lo descarta.'),
   ('la tutela es improcedente, porque las familias desplazadas solo pueden reclamar por acción de grupo y nunca de forma individual', 'La T-025 admite la tutela individual e incluso la agencia oficiosa de asociaciones.'),
   ('la familia pierde su lugar en la lista por haber presentado la tutela, como sanción por intentar saltarse el orden de los turnos', 'No existe esa sanción; la tutela simplemente no altera el orden.')],
  'Sentencia T-025 de 2004', lib='T025', d=3, b=4, f='contrastado', r='Mínimo sí, siempre; saltarse el turno, no.'),

 MQ('M47q26', 'En Buenaventura, un tendero fue atracado por un ladrón del barrio que, con un cuchillo, le quitó la motocicleta. La Policía capturó al ladrón, que no pertenece a ningún grupo armado ni actuó por encargo de alguno. El tendero pide que lo inscriban como víctima del conflicto para acceder a la reparación administrativa de la Ley 1448 de 2011. Le consulta a usted, procurador judicial.',
   'De acuerdo con el artículo 3 de la Ley 1448 de 2011, con el texto de la Ley 2421 de 2024, la respuesta correcta es que',
  ('no es víctima para esa ley, porque el daño viene de delincuencia común, aunque sí lo es del delito en el proceso penal', 'Correcto. Ley 1448, art. 3, par. 3.'),
  [('sí es víctima del conflicto, porque cualquier delito cometido en Buenaventura se entiende ocurrido con ocasión del conflicto armado', 'Debe haber relación con el conflicto; no hay presunción por el lugar.'),
   ('sí es víctima del conflicto, porque la ley protege a todo el que haya sufrido un daño por un hecho ocurrido desde el 1 de enero de 1985', 'La fecha es solo uno de los requisitos; falta la ocasión del conflicto.'),
   ('no es víctima de nada, porque el robo de bienes materiales no da a nadie la calidad de víctima en el derecho colombiano', 'En el proceso penal sí tiene la calidad de víctima del delito.')],
  'Ley 1448 de 2011, art. 3 (texto de la Ley 2421 de 2024)', lib='L1448', d=2, b=3, f='comprension', r='Delincuencia común: víctima del delito, no del conflicto.'),

 MQ('M47q27', 'En 2025, dos suboficiales del Ejército fueron señalados de retener a un campesino en San José del Guaviare durante un patrullaje, llevárselo en un vehículo oficial y negar luego su paradero. La defensa pide que el proceso pase a la Justicia Penal Militar porque «los hechos ocurrieron en servicio y con armas de dotación». Usted, procurador judicial penal, interviene en la audiencia.',
   'De acuerdo con el artículo IX de la Convención Interamericana sobre Desaparición Forzada de Personas (Ley 707 de 2001), su postura debe ser que',
  ('el caso es de la jurisdicción ordinaria, porque la Convención excluye para este delito toda jurisdicción especial, incluida la militar', 'Correcto. Convención, art. IX.'),
  [('el caso es de la Justicia Penal Militar, porque la conducta se cometió durante un patrullaje y con las armas y vehículos oficiales del servicio', 'El art. IX excluye la jurisdicción militar para la desaparición forzada.'),
   ('el caso es de la Justicia Penal Militar solo si se prueba que el campesino era integrante de un grupo armado ilegal en ese momento', 'La condición de la víctima no cambia la regla del art. IX.'),
   ('el juez debe enviar el caso a la jurisdicción que escoja la familia de la víctima, que decide si prefiere la justicia ordinaria', 'La jurisdicción la fija la ley, no la elección de la familia.')],
  'Ley 707 de 2001, art. IX', lib='L707', d=3, b=4, f='quien', r='Desaparición forzada: jurisdicción ordinaria, nunca la militar.'),

 MQ('M47q28', 'En marzo de 2025, un patrullero de Chaparral retuvo a un joven, lo mantuvo varias horas en un vehículo oficial y negó a la familia que estuviera con él; el joven apareció días después con lesiones. En 2026 la Fiscalía archivó la indagación penal por falta de pruebas sobre la autoría. El operador disciplinario propone archivar también porque «la justicia penal ya decidió». Usted, procurador judicial, revisa el expediente.',
   'De acuerdo con los artículos 2, 33 y 52 de la Ley 1952 de 2019, con las reformas de la Ley 2094 de 2021, lo correcto es sostener que',
  ('la acción disciplinaria es independiente del archivo penal, la conducta encaja en una falta gravísima y prescribe en doce años', 'Correcto. Arts. 2, 33 y 52 de la Ley 1952.'),
  [('el archivo penal obliga a archivar la actuación disciplinaria, porque las dos acciones dependen de una misma prueba sobre la autoría del hecho', 'Art. 2: la acción disciplinaria es independiente.'),
   ('la acción disciplinaria sigue, aunque como falta grave común que prescribe en cinco años contados desde el día de la retención', 'Es falta gravísima del art. 52, con prescripción de doce años.'),
   ('la acción disciplinaria ya prescribió, porque el término para faltas contra los derechos humanos es de un año desde el hecho', 'No hay término de un año; es de doce para el art. 52.')],
  'Ley 1952 de 2019, arts. 2, 33 y 52', lib='L1952', d=3, b=5, f='quepasa', r='El archivo penal no arrastra lo disciplinario; DDHH: doce años.'),
]

QS = QS1 + QS2

PACK = MOD('M47', '47', 'Derechos humanos y derecho internacional humanitario',
  'Bloque de constitucionalidad, Convención Americana y control de convencionalidad, DIH (distinción, precaución, proporcionalidad y personas protegidas), desaparición forzada, mecanismo de búsqueda urgente, desplazamiento y estado de cosas inconstitucional, desde la silla del procurador judicial',
  '#E3E7F7', 'oficial', [1, 3, 6],
  'Función 1 (intervenir como Ministerio Público en defensa del orden jurídico y de los derechos fundamentales), función 3 (protección y defensa de los derechos humanos) y función 6 (acciones y mecanismos de protección); CP, art. 277, num. 2', 3,
  LECC, MAPA, QS, CARDS)

EX = {
'M47q01': '''**La regla.** El artículo 93, inciso 2, de la Constitución ordena interpretar los derechos y deberes de la Carta de conformidad con los tratados de derechos humanos ratificados por Colombia. La Convención Americana fue aprobada por la Ley 16 de 1972 y su artículo 8.1 consagra el derecho a ser oído dentro de un plazo razonable. El artículo 277, numeral 2, encarga al Procurador y a sus agentes proteger los derechos humanos.

**Interpretación.** La Convención no es un texto «extranjero»: es derecho vigente aprobado por ley e integra el bloque de constitucionalidad (C-225 de 1995), que forma un todo **con** la Constitución, no por encima de ella. El juez no tiene que escoger entre el Código y la Convención: debe leer el Código a la luz de ella.

**En este caso.** La intervención útil es pedir que el plazo razonable se examine con el artículo 8.1, sin pedir inaplicar todo el estatuto procesal. Las fallas de conexión son un dato irrelevante.

**Las trampas.** Exigir una condena previa de la Corte IDH; poner los tratados por encima de la Constitución; creer que solo la Defensoría puede invocar tratados.''',
'M47q02': '''**La regla.** El artículo 214, numeral 2, de la Constitución dispone que en los estados de excepción no pueden suspenderse los derechos humanos ni las libertades fundamentales y que se respetarán las reglas del DIH. El artículo 27 de la Convención Americana prohíbe suspender las garantías judiciales indispensables para proteger los derechos intangibles, y el hábeas corpus (art. 7.6) es una de ellas.

**Interpretación.** Un decreto legislativo puede restringir con proporcionalidad, pero no eliminar el control judicial de la privación de la libertad. Cuando una norma choca con la Constitución, se aplica la Constitución (art. 4), sin esperar el control automático de la Corte.

**En este caso.** La regla del decreto que excluye el hábeas corpus por diez días es incompatible con los artículos 93 y 214.2. El procurador pide que el hábeas corpus se tramite y que no se aplique esa regla. La edad y el oficio del detenido no cambian la solución.

**Las trampas.** Confundir el requisito formal de la firma de todos los ministros con un permiso para suspender derechos; esperar a la Corte mientras la persona sigue detenida; reducir la respuesta a una queja disciplinaria.''',
'M47q03': '''**La regla.** El artículo 214, numeral 2, prohíbe **suspender** los derechos durante los estados de excepción, pero admite medidas **proporcionales** a la gravedad de los hechos. El numeral 6 asigna el control de los decretos legislativos a la Corte Constitucional, que decide de oficio si el Gobierno no los envía.

**Interpretación.** Restringir no es suspender. Un toque de queda nocturno, temporal, con excepciones para salud y alimentos, limita la locomoción sin anularla; su validez depende de la proporcionalidad.

**En este caso.** El procurador explica la diferencia al comerciante y vigila que las excepciones se respeten en la práctica. La hora de cierre del restaurante es un dato irrelevante para la validez de la medida.

**Las trampas.** Tratar toda restricción como suspensión; llevar un decreto legislativo al Consejo de Estado, cuando su control es de la Corte Constitucional; creer que en la excepción desaparecen los derechos humanos porque «rige el DIH», cuando la Constitución exige respetar ambos a la vez. Es un caso contrastado con el anterior: allí se eliminaba una garantía judicial; aquí solo se limita un derecho.''',
'M47q04': '''**La regla.** La Corte Interamericana, en Almonacid Arellano (2006, párr. 124), dijo que el Poder Judicial debe ejercer un control de convencionalidad entre las normas internas y la Convención, teniendo en cuenta también la interpretación de la Corte. En Gelman vs. Uruguay (2011, párrs. 193 y 239) precisó que ese control es función de **cualquier autoridad pública**, no solo del juez, dentro de sus competencias.

**Interpretación.** El inspector de policía es autoridad pública y aplica derechos humanos al decidir. No anula normas, pero debe interpretar y aplicar el Código de Policía de forma compatible con la Convención y con la protección especial de la población desplazada.

**En este caso.** El procurador, en vigilancia preventiva, advierte al inspector que debe hacer ese control en su órbita. No le da órdenes ni declara nada inconvencional, porque no es su superior jerárquico.

**Las trampas.** Quedarse en Almonacid y olvidar Gelman; exigir una condena previa contra Colombia; atribuir al procurador una facultad de anular normas o de ordenar archivos que no tiene.''',
'M47q05': '''**La regla.** El principio de distinción obliga a diferenciar entre población civil y combatientes. La población civil goza de protección general y la pierde solo **mientras** participa directamente en las hostilidades (Protocolo II, art. 13, aprobado por la Ley 171 de 1994). En caso de duda, la persona se considera civil (Protocolo I, art. 50, aplicado como regla de interpretación por la C-291 de 2007).

**Interpretación.** Llevar víveres o un radio no equivale, por sí solo, a participar directamente en las hostilidades. La pérdida de la protección es temporal y ligada a la conducta, no a una etiqueta permanente.

**En este caso.** Sin arma y con testigos que lo describen como jornalero, la duda debe resolverse a favor de la condición de civil. El procurador lo sostiene y pide que la investigación esclarezca la participación real. La lluvia es un dato irrelevante.

**Las trampas.** Convertir al «abastecedor» en blanco permanente; poner en la familia la carga de probar la condición de civil; creer que el DIH requiere reconocer la beligerancia del grupo (la C-225 de 1995 dice que no).''',
'M47q06': '''**La regla.** El principio de proporcionalidad prohíbe el ataque cuando sea de prever que causará daños incidentales a civiles o bienes civiles **excesivos en relación con la ventaja militar concreta y directa prevista** (Protocolo I, art. 51.5.b). La C-291 de 2007 lo trata como principio esencial del DIH aplicable al conflicto interno.

**Interpretación.** No basta que el blanco sea un objetivo militar: eso responde a la distinción. La proporcionalidad se juzga **ex ante**, con la información disponible al decidir, y compara daño previsible con ventaja esperada.

**En este caso.** La inteligencia advertía la presencia de familias y el depósito estaba a cuarenta metros del acueducto y de viviendas. El procurador debe pedir que se valore si ese daño previsible era excesivo frente a la ventaja de destruir un depósito pequeño.

**Las trampas.** Dar por legal todo ataque a un objetivo militar; medir la proporcionalidad con el conteo de bajas posterior; negar que la proporcionalidad rija en el conflicto interno.''',
'M47q07': '''**La regla.** El principio de precaución obliga a quien prepara o decide un ataque a verificar que los objetivos no son personas ni bienes civiles, y a **suspender o anular** el ataque si se advierte que causará daños excesivos a civiles (Protocolo I, art. 57). El artículo 13 del Protocolo II protege a la población civil contra los peligros de las operaciones militares.

**Interpretación.** La precaución no se agota en la planeación: es un deber continuo que acompaña la ejecución. Una información nueva (el dron que muestra a los niños) obliga a reevaluar.

**En este caso.** El comandante debía verificar y suspender o anular el ataque. Seguir «porque la orden ya estaba dada» es contrario al DIH y justifica compulsar copias. Las dos semanas de planeación no cambian el deber.

**Las trampas.** Tratar la orden como irrevocable; creer que un aviso por altavoz legitima cualquier ataque; inventar una autorización judicial previa para operaciones militares, que el DIH no exige.''',
'M47q08': '''**La regla.** El parágrafo del artículo 135 del Código Penal enumera las personas protegidas por el DIH; su numeral 6 incluye a los combatientes que hayan depuesto las armas por captura, rendición u otra causa análoga. La C-291 de 2007 precisó que la expresión «combatientes» se entiende en sentido genérico, aplicable al conflicto interno. El artículo 4 del Protocolo II protege a quien no participa o ha dejado de participar en las hostilidades.

**Interpretación.** El rendido, desarmado y amarrado está fuera de combate. Darle muerte no es un acto de guerra, sino una infracción grave del DIH con tipo penal propio.

**En este caso.** El procurador pide que los hechos se encuadren en homicidio en persona protegida y no en homicidio agravado común. La felicitación por buena conducta del soldado no altera la calificación.

**Las trampas.** Creer que haber sido integrante de un grupo armado impide ser persona protegida; pedir preclusión por «acto de guerra»; callar ante la adecuación típica, cuando el Ministerio Público interviene precisamente en defensa del orden jurídico.''',
'M47q09': '''**La regla.** Quien participa directamente en las hostilidades no goza de la protección de la población civil mientras dura esa participación (Protocolo II, art. 13). La categoría de persona protegida del Código Penal (art. 135, par.) cubre al combatiente fuera de combate, no al que está disparando.

**Interpretación.** El DIH no prohíbe atacar a quien combate: limita los medios, los métodos y protege a quienes no participan o dejaron de hacerlo. La calificación depende de los hechos probados, no de decisiones políticas sobre el grupo.

**En este caso.** Con tres testigos y un informe balístico que lo ubican disparando contra la patrulla, no era persona protegida en ese momento. El concepto del procurador debe decirlo, dejando a salvo la investigación de posibles excesos (por ejemplo, si después de herido fue rematado).

**Las trampas.** Extender la protección a todo integrante de un grupo armado; afirmar que toda baja en combate es una infracción grave; atar la aplicación del DIH a un reconocimiento del Gobierno. Es el contraste del caso anterior: allí la víctima estaba rendida.''',
'M47q10': '''**La regla.** El Protocolo II se aplica a conflictos entre las fuerzas armadas y grupos armados organizados con mando responsable, control territorial que les permita operaciones sostenidas y concertadas y capacidad de aplicar el Protocolo (art. 1.1). No se aplica a tensiones internas ni a disturbios interiores, como motines o actos esporádicos de violencia (art. 1.2).

**Interpretación.** El DIH tiene un umbral de aplicación que depende de los hechos. Por debajo de él, rigen los derechos humanos, que se aplican siempre, y las reglas sobre uso de la fuerza en el mantenimiento del orden público.

**En este caso.** Las protestas con bloqueos y piedras son disturbios interiores. El procurador advierte que los manifestantes no son combatientes y que la fuerza pública debe actuar con las reglas de derechos humanos. El barrio donde comenzaron es irrelevante.

**Las trampas.** Aplicar el DIH a toda violencia; atar el DIH a una declaratoria de conmoción; creer que los tratados de derechos humanos solo rigen en conflicto armado.''',
'M47q11': '''**La regla.** El artículo 3 de la Ley 1448 de 2011 (texto de la Ley 2421 de 2024) excluye como víctimas a los miembros de grupos armados organizados al margen de la ley, **salvo** los niños, niñas o adolescentes que se desvincularon siendo menores de edad (par. 2). El Protocolo II (art. 4.3.c) prohíbe reclutar a menores de 15 años o permitir que participen en las hostilidades.

**Interpretación.** La excepción responde a que el menor reclutado es, ante todo, víctima del reclutamiento. Su condición no depende de una condena penal previa de los reclutadores.

**En este caso.** La adolescente fue reclutada a los 14 años y se desvinculó a los 16: es víctima. El procurador de familia interviene en el restablecimiento de derechos sosteniendo esa calidad. Su nivel de estudios es un dato irrelevante.

**Las trampas.** Aplicar la regla general de exclusión sin ver la excepción; inventar un límite de 13 años; exigir la condena del responsable para reconocer la condición de víctima.''',
'M47q12': '''**La regla.** El artículo 12 de la Constitución prohíbe la desaparición forzada sin calificar al autor. La C-317 de 2002 declaró inexequible la expresión «perteneciendo a un grupo armado al margen de la ley» del artículo 165 del Código Penal, de modo que **cualquier particular** puede cometer el delito.

**Interpretación.** El tipo penal colombiano es más protector que la definición de la Convención Interamericana (art. II), que piensa en agentes del Estado o en quienes actúan con su aquiescencia. Un tratado fija mínimos; la ley interna puede ir más allá.

**En este caso.** Los escoltas privados privaron de la libertad al trabajador, lo ocultaron y niegan información: es desaparición forzada, no secuestro simple. El procurador debe oponerse a la calificación de la Fiscalía. Que la finca produzca palma es irrelevante.

**Las trampas.** Limitar el sujeto activo al servidor público o al grupo armado, que es justamente lo que la Corte retiró; exigir la aparición del cadáver, cuando el delito se configura con el ocultamiento y la falta de información.''',
'M47q13': '''**La regla.** La C-317 de 2002 declaró exequible el resto del inciso del artículo 165 del Código Penal **en el entendido** de que no es necesario el requerimiento para que se configure el delito: basta la falta de información sobre el paradero. El artículo III de la Convención Interamericana (Ley 707 de 2001) dice que el delito es continuado o permanente mientras no se establezca el destino o paradero de la víctima.

**Interpretación.** La negativa no exige una petición formal previa de la familia ni debe producirse ante un juez: el silencio o la mentira sobre el paradero bastan. Y como el delito es permanente, lo ocurrido después de la retención sigue siendo relevante.

**En este caso.** Los escoltas ocultaron al trabajador y dijeron a la Policía no conocerlo. El procurador replica con el condicionamiento de la C-317 y con el artículo III.

**Las trampas.** Exigir requerimiento formal; trasladar la negativa a un escenario judicial; tratar el delito como instantáneo. Es contrastado con el caso anterior, que discutía el autor; este discute la conducta.''',
'M47q14': '''**La regla.** El mecanismo de búsqueda urgente puede pedirlo cualquier persona ante cualquier autoridad judicial (Ley 971 de 2005, art. 3); la solicitud puede ser verbal (art. 4); **no se somete a reparto** y el juez que la recibe tiene un término no mayor de 24 horas para darle trámite e iniciar las diligencias (art. 5); no se puede exigir que transcurra un lapso para pedirlo (art. 6).

**Interpretación.** La búsqueda urgente existe porque las primeras horas son decisivas. Las reglas ordinarias de radicación y reparto no aplican, y el juez de turno es competente.

**En este caso.** El procurador pide al juez de turno que reciba ya la solicitud verbal de la hermana y que inicie diligencias dentro de las 24 horas. El dato de que el líder es profesor de música es irrelevante.

**Las trampas.** La «espera de 72 horas», que la ley prohíbe; mandar la solicitud a reparto el lunes; exigir antes una denuncia penal, cuando el mecanismo no depende de la investigación (art. 1).''',
'M47q15': '''**La regla.** El artículo 3 de la Ley 971 de 2005 legitima a cualquier persona que conozca la probable desaparición para pedir la activación del mecanismo ante cualquier autoridad judicial, y dispone que **los agentes del Ministerio Público pueden pedirla sin necesidad de investigaciones previas**. Los servidores que tengan noticia deben activarlo de oficio si son competentes o avisar de inmediato a una autoridad judicial.

**Interpretación.** El procurador judicial es agente del Ministerio Público (CP, art. 277, num. 2; Decreto Ley 262 de 2000, art. 37). La noticia pública le basta; no necesita esperar a la familia ni abrir una indagación previa.

**En este caso.** Con la información de la emisora, el procurador pide de inmediato la activación ante cualquier juez. La distancia de la ranchería no cambia la solución.

**Las trampas.** Exigir solicitud de un pariente; abrir una indagación previa que consume las horas decisivas; creer que solo la Defensoría puede pedir la búsqueda.''',
'M47q16': '''**La regla.** Si el juez considera improcedente la solicitud, lo declara por providencia motivada dentro de las 24 horas y la notifica al peticionario y al Ministerio Público. Contra ella procede **reposición**, que se interpone dentro de las 24 horas y se resuelve en el mismo término, y, en subsidio, **apelación**, que debe resolverse dentro de las 36 horas siguientes a su interposición (Ley 971 de 2005, art. 6).

**Interpretación.** Los términos son de horas, no de días hábiles. El recurso ordinario de apelación directa no aplica; tampoco la tutela es el camino principal, porque la ley ya da recursos rápidos.

**En este caso.** Notificado el martes a las 10 a. m., el procurador debe presentar reposición con apelación subsidiaria a más tardar el miércoles a las 10 a. m., aportando los mensajes que muestran la coacción. El oficio de la madre es irrelevante.

**Las trampas.** Aplicar los tres días del procedimiento penal; creer que la decisión no tiene recurso; inventar un plazo de diez días.''',
'M47q17': '''**La regla.** El mecanismo de búsqueda urgente **no es requisito** para presentar el hábeas corpus ni para iniciar la investigación penal (Ley 971 de 2005, art. 1). Si la persona es hallada privada de la libertad ilegalmente por autoridades públicas, se dispone su liberación inmediata o, si no procede, se la pone a disposición de la autoridad competente, sin perjuicio del hábeas corpus (art. 11).

**Interpretación.** Las dos garantías son complementarias: el hábeas corpus protege la libertad cuando se sabe o se presume quién retiene; la búsqueda urgente sirve cuando el paradero se niega o se desconoce. Ninguna se agota antes de la otra.

**En este caso.** Tres días en una estación sin control judicial y con negación de la retención justifican ambas acciones a la vez. El procurador corrige el consejo del abogado. La placa de la patrulla es un dato útil para la investigación, no para la elección de la vía.

**Las trampas.** Creer que el hábeas corpus espera el fracaso de la búsqueda; mandar todo a lo disciplinario; pensar que activar una vía hace perder la otra.''',
'M47q18': '''**La regla.** En la búsqueda urgente, el juez puede **ingresar sin previo aviso** a centros de reclusión e instalaciones oficiales (Ley 971 de 2005, art. 7). La fuerza pública y las entidades del Estado deben permitir y facilitar el acceso, y negarlo injustificadamente constituye **falta gravísima** (art. 8).

**Interpretación.** El ingreso es una facultad propia del juez del mecanismo; no necesita orden de la Fiscalía ni autorización de la cadena de mando. La «seguridad» genérica no es justificación suficiente para negar el acceso.

**En este caso.** El procurador apoya a la jueza para exigir el ingreso inmediato y deja constancia para compulsar copias disciplinarias por la negativa. El casino de oficiales es un dato irrelevante.

**Las trampas.** Aceptar el aviso de 24 horas, que daría tiempo para ocultar a la persona; pedir un allanamiento a la Fiscalía; creer que las bases militares están excluidas del mecanismo.''',
'M47q19': '''**La regla.** Si no se encuentra a la persona y han transcurrido **cuando menos dos meses** desde la iniciación del mecanismo, el juez ordena terminar la actuación y remite el informe a la Fiscalía (Ley 971 de 2005, art. 13).

**Paso a paso.** 1) Inicio del mecanismo: lunes 8 de marzo de 2027. 2) El plazo se cuenta en meses calendario, no en días hábiles: dos meses después es el 8 de mayo de 2027. 3) El 8 de mayo de 2027 cae sábado; el texto exige que hayan transcurrido al menos dos meses, de modo que la terminación es posible **a partir** de esa fecha, nunca antes. 4) El 24 de marzo apenas habían pasado dieciséis días calendario.

**Interpretación.** El término es un mínimo de protección: evita que la búsqueda se cierre antes de agotar diligencias. Terminar el mecanismo no extingue la investigación penal, que sigue por el delito permanente.

**En este caso.** El procurador se opone a la terminación anunciada el 24 de marzo e insiste en nuevas diligencias.

**Las trampas.** Contar diez días hábiles; contar un mes; creer que el mecanismo no termina nunca, confundiendo su duración con la permanencia del delito.''',
'M47q20': '''**La regla.** Los peticionarios y los familiares tienen derecho a conocer **en todo momento** las diligencias realizadas para la búsqueda, y **no se les puede oponer reserva** de la información sobre el desarrollo del mecanismo (Ley 971 de 2005, art. 15, declarado condicionalmente exequible por la C-029 de 2009 para extenderlo a las parejas del mismo sexo). El juez puede autorizar su participación siempre que no obstaculice la búsqueda.

**Interpretación.** El mecanismo es un instrumento de protección, no una investigación penal reservada. La familia es la primera interesada y a menudo la fuente de información más valiosa.

**En este caso.** El procurador interviene ante el juez para que la madre conozca las diligencias. Su oficio de enfermera es irrelevante.

**Las trampas.** Trasladar la reserva sumarial del proceso penal al mecanismo; limitar el acceso al informe final; mandar a la madre a otra entidad, cuando es el juez del mecanismo quien debe darle la información.''',
'M47q21': '''**La regla.** Si la persona está privada de la libertad ilegalmente por autoridades públicas, se dispone su liberación inmediata (Ley 971 de 2005, art. 11). La liberación debe producirse en presencia de un familiar, de un agente del Ministerio Público o del representante legal de la víctima, o en un lugar que garantice plenamente su vida, su libertad y su integridad (art. 12).

**Interpretación.** La libertad no es solo abrir la puerta: es garantizar que la persona quede a salvo. Las garantías del artículo 12 aplican a cualquier liberación dentro del mecanismo.

**En este caso.** Soltar al joven a las 11 p. m. en la salida del pueblo, cuando teme por su vida, desconoce el artículo 12. El procurador, que está presente, puede acompañar la liberación o exigir que se haga en un lugar seguro, mientras llega la familia.

**Las trampas.** Reducir la garantía a la inmediatez; remitir al juez de garantías, cuando el juez del mecanismo dispone la liberación; creer que las garantías solo aplican si la persona estaba en poder de particulares.''',
'M47q22': '''**La regla.** Si la persona es hallada sin vida, se adoptan las medidas para **entregar el cadáver a los familiares, independientemente de que se haya identificado a los responsables**, preservando los restos para la investigación (Ley 971 de 2005, art. 14). Según la nota de vigencia consultada, la C-029 de 2009 declaró condicionalmente exequible el artículo en el entendido de que se aplica también, en igualdad de condiciones, a los integrantes de parejas del mismo sexo.

**Interpretación.** La entrega del cuerpo es parte del derecho de la familia al duelo y a la verdad. La prueba se protege preservando los restos (necropsia, muestras, registro), no reteniendo el cuerpo hasta el final del proceso.

**En este caso.** El compañero permanente del líder tiene derecho a recibir el cuerpo. El procurador pide la entrega sin esperar a los responsables ni a la madre.

**Las trampas.** Condicionar la entrega a la identificación de los autores o a una condena; excluir a la pareja del mismo sexo de la noción de familiares.''',
'M47q23': '''**La regla.** No se puede ordenar el desplazamiento de la población civil por razones relacionadas con el conflicto, **salvo** que lo exijan la seguridad de los civiles o razones militares imperiosas; en ese caso se toman todas las medidas posibles para que la población sea acogida en condiciones satisfactorias de alojamiento, salubridad, higiene, seguridad y alimentación (Protocolo II, art. 17, aprobado por la Ley 171 de 1994).

**Interpretación.** La regla general es la prohibición; la excepción es estricta y condicionada. La Ley 589 de 2000 excluyó del delito de desplazamiento forzado el movimiento de población que hace la fuerza pública por seguridad o razones militares conforme al DIH.

**En este caso.** El anuncio de un ataque contra la tropa acantonada junto a la escuela puede justificar la evacuación por seguridad de los civiles, pero el procurador debe verificar que el coliseo ofrezca condiciones satisfactorias y que la medida sea temporal. El techo de zinc es un dato menor.

**Las trampas.** Prohibir toda evacuación; permitirla sin condiciones; inventar una autorización judicial previa.''',
'M47q24': '''**La regla.** La sentencia T-025 de 2004 declaró el **estado de cosas inconstitucional** en materia de desplazamiento forzado y precisó que existen **derechos mínimos** de la población desplazada que deben satisfacerse **en cualquier circunstancia**, porque protegen el núcleo esencial de sus derechos y las condiciones básicas para sobrevivir con dignidad.

**Interpretación.** La insuficiencia presupuestal explica, pero no justifica, dejar a una familia sin el mínimo. El estado de cosas inconstitucional no reemplaza la tutela individual; la propia T-025 se dictó al resolver tutelas.

**En este caso.** Una madre con un bebé de ocho meses que duerme en un parque está por debajo del mínimo. El procurador conceptúa que la entidad debe atenderla ya. No se trata de saltar turnos en los programas de largo plazo, sino de garantizar lo indispensable para sobrevivir.

**Las trampas.** Declarar improcedente la tutela por la existencia del estado de cosas inconstitucional; aceptar la excusa presupuestal; pedir que la madre pase al primer lugar de todas las listas, lo que la T-025 descarta.''',
'M47q25': '''**La regla.** La T-025 de 2004 señaló que la tutela **no puede emplearse para alterar el orden** en que serán entregadas las ayudas, pues ello sacrificaría a otras personas en igual situación. Admitió, en cambio, la tutela individual y la agencia oficiosa de asociaciones de desplazados que individualicen a sus miembros.

**Interpretación.** Hay que separar dos situaciones: quien no recibe el mínimo (caso anterior), que debe ser atendido en cualquier circunstancia, y quien ya lo recibe y pide anticipar una prestación de largo plazo, como el subsidio de vivienda, frente a otros con turno anterior.

**En este caso.** La familia tiene alojamiento, alimentación y salud. Su pretensión de saltar a doscientas familias no puede prosperar. El procurador lo conceptúa así, sin perjuicio de vigilar que el turno se respete y avance.

**Las trampas.** Creer que el estado de cosas inconstitucional premia a quien primero demanda; negar la tutela individual; inventar una sanción de pérdida del turno.''',
'M47q26': '''**La regla.** Son víctimas para la Ley 1448 de 2011 quienes sufrieron un daño por hechos ocurridos desde el 1 de enero de 1985, **con ocasión del conflicto armado interno**. El parágrafo 3 del artículo 3 (texto de la Ley 2421 de 2024) aclara que no lo son quienes sufrieron daños por actos de **delincuencia común**.

**Interpretación.** La fecha es solo uno de los requisitos: el otro, decisivo, es la relación con el conflicto. El lugar donde ocurrió el hecho no crea una presunción de relación. Aunque no sea víctima para efectos de la reparación administrativa, el tendero sí es víctima del delito y tiene sus derechos en el proceso penal.

**En este caso.** El atraco lo cometió un ladrón común, sin vínculo con grupo armado ni encargo de uno. El procurador le explica que no procede la inscripción, pero que puede actuar como víctima en el proceso penal.

**Las trampas.** Presumir la relación con el conflicto por el municipio; quedarse con la fecha de 1985; negar toda condición de víctima.''',
'M47q27': '''**La regla.** El artículo IX de la Convención Interamericana sobre Desaparición Forzada de Personas (Ley 707 de 2001) dispone que los presuntos responsables solo pueden ser juzgados por las jurisdicciones de derecho común competentes, con exclusión de toda jurisdicción especial, en particular la militar; la desaparición forzada no se considera cometida en el ejercicio de funciones militares.

**Interpretación.** Que la conducta ocurra durante un patrullaje y con elementos oficiales no la convierte en acto del servicio. La regla protege la independencia del juzgamiento en un delito que, por definición, suele involucrar a agentes estatales.

**En este caso.** Los suboficiales deben ser juzgados por la jurisdicción ordinaria. El procurador se opone a la solicitud de la defensa. Los hechos ocurrieron en 2025, de modo que no hay discusión sobre la competencia de la Jurisdicción Especial para la Paz.

**Las trampas.** Confundir «en servicio» con «relacionado con el servicio»; hacer depender la jurisdicción de la condición de la víctima; dejar la elección a la familia.''',
'M47q28': '''**La regla.** La acción disciplinaria es independiente de cualquier otra acción que surja de la misma conducta (Ley 1952 de 2019, art. 2). Privar de la libertad a una persona y negarse a reconocerlo o a informar su paradero es falta gravísima (art. 52, num. 3). Para las faltas del artículo 52, la acción prescribe en **doce años** (art. 33, modificado por el art. 7 de la Ley 2094 de 2021, vigente desde el 29 de diciembre de 2023).

**Interpretación.** El archivo penal por falta de prueba de la autoría no impide valorar la prueba en sede disciplinaria, con su propio estándar y su propio objeto: el incumplimiento de deberes funcionales.

**En este caso.** Los hechos son de marzo de 2025, cuando ya regía el texto modificado del artículo 33. El procurador sostiene que la actuación sigue, que la conducta encaja en el artículo 52 y que el término es de doce años.

**Las trampas.** Archivar por el archivo penal; degradar la conducta a falta grave común con cinco años; inventar un término de un año.''',
}

ENSAYOS = [E('P47', 'g2', 'La búsqueda de un líder social: del mecanismo de búsqueda urgente al juicio por desaparición forzada', ['M47'], 8, '''
Los casos de derechos humanos llegan al procurador judicial sin aviso y con el reloj en contra. La Constitución le da la herramienta general (proteger los derechos humanos y asegurar su efectividad, art. 277, num. 2) y la ley le da instrumentos concretos. Esta lectura sigue un caso completo con el método **hechos → problema jurídico → norma y jurisprudencia → valoración → decisión**.

## Los hechos

Un sábado a las 7 p. m., en un corregimiento de Santander de Quilichao, cuatro hombres armados con brazaletes de un grupo disidente suben a una camioneta a un líder de una junta de acción comunal que denunciaba cultivos ilícitos. Una hora después, la camioneta pasa por un puesto de control militar y, según un testigo, los soldados la dejan seguir tras hablar con el conductor. A las 9 p. m. la esposa del líder llama al procurador judicial de turno. Ella no tiene abogado y pregunta si debe «esperar a que pasen las 72 horas».

## Primer problema: ¿cómo y ante quién se activa la búsqueda?

**Norma.** La Ley 971 de 2005 creó el mecanismo de búsqueda urgente como mecanismo público tutelar de la libertad y la integridad (art. 1). Puede pedirlo cualquier persona ante **cualquier autoridad judicial**, y el agente del Ministerio Público puede hacerlo sin investigaciones previas (art. 3). La solicitud puede ser verbal (art. 4), **no se reparte** y el juez tiene un máximo de 24 horas para iniciar las diligencias (art. 5). No se puede exigir que transcurra un lapso (art. 6).

**Decisión.** El procurador no espera: esa misma noche pide la activación ante el juez promiscuo municipal de turno y le aporta los datos que recogió de la esposa: descripción de la camioneta, hora, ruta probable y el dato del puesto militar.

## Segundo problema: el juez lo niega

El domingo a las 8 a. m. el juez declara improcedente la solicitud: «se trata de un secuestro por un grupo armado ilegal y eso le corresponde a la Fiscalía; la desaparición forzada exige agentes del Estado».

**Norma y jurisprudencia.** El argumento falla dos veces. Primero, el mecanismo no depende de la calificación penal: protege a cualquier persona que se presuma desaparecida. Segundo, en Colombia la desaparición forzada puede cometerla **cualquier particular** (Constitución, art. 12; C-317 de 2002, que retiró la exigencia de pertenecer a un grupo armado al margen de la ley), y no requiere requerimiento previo: basta la falta de información sobre el paradero.

**Decisión.** Contra el auto, el procurador interpone **reposición dentro de las 24 horas** y, en subsidio, **apelación**, que debe resolverse en 36 horas (art. 6). El juez repone y activa el mecanismo.

## Tercer problema: el puesto militar

Al iniciar las diligencias, el juez decide ir a la base de la que depende el puesto de control para revisar el libro de registro y entrevistar a los soldados. El oficial de guardia exige autorización del comando.

**Norma.** El juez puede **ingresar sin previo aviso** a instalaciones oficiales (art. 7), y la fuerza pública debe facilitar el acceso; negarlo injustificadamente es **falta gravísima** (art. 8). Si aparece la posible aquiescencia de los soldados, la conducta puede encuadrar también en la definición de la Convención Interamericana (art. II), y los responsables solo pueden ser juzgados por la **jurisdicción ordinaria** (art. IX).

**Valoración.** El registro muestra que la camioneta pasó y que no fue requisada pese a una orden de control. Esa omisión no prueba por sí sola la desaparición, pero obliga a investigar la aquiescencia. El procurador deja constancia, pide compulsa de copias disciplinarias y solicita al juez que pida la separación provisional del servidor que obstaculizó la búsqueda (art. 7).

## Cuarto problema: el DIH en la zona

Mientras avanza la búsqueda, el Ejército anuncia una operación contra el campamento donde se cree que está el líder. El procurador recuerda tres principios: **distinción** (en caso de duda, la persona es civil), **precaución** (verificar el objetivo y suspender o anular el ataque si se advierte un daño excesivo a los civiles, Protocolo I, art. 57) y **proporcionalidad** (el daño incidental previsible no puede ser excesivo frente a la ventaja militar concreta y directa). El líder retenido es persona protegida: cualquier operación debe planearse para no ponerlo en riesgo. El procurador no dirige la operación, pero advierte por escrito y vigila.

## Quinto problema: el resultado

A las tres semanas, la búsqueda encuentra el cuerpo del líder en una fosa. El fiscal propone retenerlo hasta identificar a los responsables.

**Norma.** El artículo 14 ordena **entregar el cadáver a los familiares, independientemente de que se haya identificado a los responsables**, preservando los restos para la investigación. La familia tuvo además derecho, durante todo el trámite, a conocer las diligencias sin que se le opusiera reserva (art. 15).

**Decisión.** El procurador pide la entrega inmediata, con necropsia y toma de muestras previas. Luego interviene en el proceso penal para que la calificación sea la de desaparición forzada seguida de homicidio y, frente a los soldados, para que el caso se tramite en la jurisdicción ordinaria. En lo disciplinario, recuerda que la acción es independiente de la penal (Ley 1952 de 2019, art. 2) y que, para las faltas gravísimas del artículo 52, prescribe en doce años.

## Lo que el caso enseña

| Momento | Norma | Acción del procurador |
|---|---|---|
| Noticia | Ley 971, arts. 3 a 6 | Pedir la búsqueda ya, sin reparto ni espera |
| Negativa | Art. 6 | Reposición en 24 horas, apelación subsidiaria |
| Instalación militar | Arts. 7 y 8 | Exigir ingreso y compulsar copias |
| Operación militar | Protocolo II, art. 13; Protocolo I, art. 57 | Advertir distinción, precaución y proporcionalidad |
| Hallazgo sin vida | Art. 14 | Entrega inmediata con preservación de restos |
| Juzgamiento | C-317 de 2002; Ley 707, art. IX | Calificación correcta y jurisdicción ordinaria |

En el examen, las trampas se repiten: esperas que la ley prohíbe, autores restringidos que la Corte amplió, recursos de días cuando la ley habla de horas, y la confusión entre la permanencia del delito y la duración del mecanismo, que termina cuando han pasado al menos dos meses sin hallazgo.
''')]
