# Plan: casos de dificultad 3 (pedido del 11 dic. 2026)

Meta del aspirante: PGN al menos 300 casos de dificultad 3; CAR al menos 500.

Qué es dificultad 3 en este banco (criterio para casos nuevos y para subir casos viejos):
- exige al menos dos de: combinar dos reglas o una regla con su excepción; contar un término o hacer un cálculo de varios pasos; separar el hecho decisivo de datos de relleno o de un caso vecino; distractores de «misma conclusión, razón equivocada» o de regla general aplicada donde rige la excepción; elegir entre actuaciones válidas la más ajustada.
- caso de 300 a 600 caracteres, enunciado con el marco normativo, cuatro opciones «x, porque…» de longitud pareja, la correcta casi nunca la más larga.
- explicación de cuatro partes (más «Paso a paso» si hay cálculo); fechas calculadas con el calendario de festivos; norma verificada en fuente oficial o marcada v=False.

Casos viejos subidos a 3: content/dif3.py (24 en cada app; el id no cambia).
Casos nuevos: archivos content/banco/x_Mnn_h.py.

PGN: 85 de dificultad 3 + 24 subidos = 109; faltan 191 nuevos.
Reparto: M01 13 · M02 10 · M03 7 · M04 3 · M05 21 · M06 20 · M07 20 · M08 5 · M09 11 · M10 12 · M11 9 · M12 4 · M13 19 · M14 6 · M15 11 · M16 6 · M17 14.
Estado:
- M05: 21 (M05q53-q73), Ley 594 y Acuerdo AGN 001 de 2024; 2 con v=False (q67 destino de la transferencia secundaria, q72 borradores).
- M06: 20 (M06q53-q72), Ley 1755, Ley 1437 y Ley 594; todos verificados.
- M07: 20 (M07q53-q72), Ley 1755 y Ley 1437; todos verificados; fechas 2027 con festivos.
- M13: 19 (M13q55-q73), Ley 87 de 1993 (arts. 2, 3, 4, 5, 6, 9, 11, 12, 13 y 14) y cálculos de indicadores comprobados con Python; todos verificados.
- M17: 14 (M17q36-q49), Decreto Ley 019 de 2012, Ley 1757 de 2015 y Ley 1618 de 2013; todos verificados.
- M01: 13 (M01q37-q49), Constitución arts. 276-278, 281, 284 y Decreto Ley 262 arts. 7, 8, 17, 22, 25 y 27; todos verificados.
- M10: 12 (M10q62-q73), Excel (referencias, BUSCARV aproximada, SI anidado, DIA.LAB/DIAS.LAB con festivos 2027, CONTAR.SI.CONJUNTO con fechas, PROMEDIO.SI, SUMAPRODUCTO, TEXTO) y suplantación; cálculos comprobados con Python.
- M09: 11 (M09q37-q47), documentos de oficina: tipo de documento, lenguaje claro y respuesta de fondo (Ley 1755 arts. 13 y 17), datos personales en circulares (Ley 1712 art. 18), actas, y cálculos de informes, cuenta de cobro y pedido comprobados con Python; sin cifras de la GTC 185.
- M15: 11 (M15q49-q59), Ley 489 de 1998 (arts. 9-12, 14, 38 par. 1 y 69) y Decreto 2591 de 1991 (arts. 5, 6, 8, 10, 23, 25, 27, 29, 31 y 52); fecha de la tutela transitoria comprobada con Python; todos verificados.
- M02: 10 (M02q39-q48), Decreto Ley 262 de 2000 con el Decreto Ley 1851 de 2021 (arts. 9-13, 15-18B y 20): reparto entre dependencias; todos verificados.
- M11: 9 (M11q44-q52), almacén: promedio ponderado, PEPS, punto de pedido, cobertura, reparto proporcional, pedido por cajas, recepción, conciliación de la toma física y corrección del kardex; cálculos comprobados con Python.
- M03: 7 casos d3 (q50-q56): arts. 122, 125, 126, 127 y 128 de la Constitución, leídos en el normograma de la PGN. chk sin problemas.
- M14: 6 casos d3 (q41-q46): dilemas de competencias apoyados en Ley 1437 arts. 7 y 9, Ley 1755 arts. 14, 15 y 21, DL 019 art. 9, Ley 594 art. 15 y Acuerdo AGN 001 de 2024. chk sin problemas.
- M16: 6 casos d3 (q65-q70): CPACA arts. 56, 69, 72, 76, 83, 86, 91, 92 y 97, leídos en el navegador; fechas de 2027 con festivos calculadas con Python. chk sin problemas.
- M08: 5 casos d3 (q50-q54): Ley 1712 arts. 3, 4 par., 5 par., 6 lit. k (con C-274 de 2013), 19, 21, 25 par. y 28, leídos en el navegador. chk sin problemas.
- M12: 4 casos d3 (q41-q44): CPACA arts. 12, 14 y 30 leídos en el navegador; Ley 4 de 1913 art. 62 (Gestor Normativo); formato condicional de Excel con referencias mixtas. Fechas 2027 con festivos calculadas con Python. chk sin problemas.
- M04: 3 casos d3 (x_M04_h, q52-q54): Ley 1952 arts. 44 (socio de hecho), 56 num. 2 y 61 num. 3, leídos en el normograma. PGN completo: 300 casos d3 en la app.
