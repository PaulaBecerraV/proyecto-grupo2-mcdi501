# 1. Validación de los intervalos de confianza mediante bootstrap

*Texto para el informe de la Sumativa 2. Las cifras provienen de `resultados/s2_sec1_bootstrap.csv` y la figura, de `figuras/s2_sec1_bootstrap.png`, ambas generadas por `S2/S2_01_bootstrap.ipynb`. Al integrar el informe, reemplazar "Tabla X" y "Figura X" por la numeración final.*

---

Para comprobar si los intervalos de confianza de la Sumativa 1 dependían de supuestos que no se cumplían, se validaron con bootstrap no paramétrico siete parámetros: las medias de presión sistólica, colesterol total y glucosa, la proporción de enfermedad coronaria a 10 años y, a petición del docente, la mediana de la glucosa, la diferencia de presión sistólica entre quienes enfermaron y quienes no (13,3 mmHg) y su tamaño del efecto, la d de Cohen corregida (0,62). Se generaron 10.000 remuestras con reposición (semilla 42); en las dos medidas que comparan grupos, el remuestreo se hizo dentro de cada grupo. Para cada parámetro se calcularon el intervalo percentil y el intervalo BCa, que corrige por sesgo y asimetría (Efron, 1987), y se compararon con el intervalo clásico: t de Student, Wald y t de Welch en la S1; estadísticos de orden para la mediana, y aproximación normal de Hedges y Olkin (1985) para la d.

**Tabla X**
*Comparación de los intervalos de confianza al 95 % clásicos y bootstrap (10.000 remuestras)*

| Parámetro | Estimación | IC clásico | IC percentil | IC BCa |
|---|---|---|---|---|
| Presión sistólica media (mmHg) | 132,35 | [131,69; 133,02] | [131,68; 133,03] | [131,69; 133,03] |
| Colesterol total medio (mg/dL) | 236,72 | [235,37; 238,07] | [235,34; 238,13] | [235,34; 238,13] |
| Glucosa media (mg/dL) | 81,97 | [81,21; 82,72] | [81,24; 82,74] | [81,27; 82,79] |
| Glucosa mediana (mg/dL) | 78,00 | [77,00; 78,00] | [77,00; 78,00] | No calculable |
| Enfermedad coronaria a 10 años (%) | 15,20 | [14,12; 16,28] | [14,11; 16,30] | [14,16; 16,33] |
| Diferencia de presión sistólica (mmHg) | 13,29 | [11,10; 15,50] | [11,15; 15,49] | [11,21; 15,55] |
| d de Cohen (DE ponderada) | 0,62 | [0,53; 0,70] | [0,52; 0,72] | [0,52; 0,72] |

*Nota.* IC clásico: t de Student (medias), estadísticos de orden (mediana), Wald (proporción), t de Welch (diferencia) y Hedges y Olkin (d). En la diferencia y la d, el remuestreo se hizo dentro de cada grupo (644 con evento y 3.594 sin evento). Fuente: elaboración propia a partir de la cohorte de Framingham.

**Figura X**
*Distribución bootstrap de cada parámetro, con la estimación puntual y los intervalos de confianza al 95 % clásico, percentil y BCa*

[insertar figuras/s2_sec1_bootstrap.png]

*Nota.* 10.000 remuestras bootstrap con semilla 42. Fuente: elaboración propia a partir de la cohorte de Framingham.

En las tres medias y en la proporción, los límites de los intervalos bootstrap difieren de los de la S1 en menos de 0,1 unidades, con un sesgo prácticamente nulo y distribuciones bootstrap simétricas (Figura X). Incluso en la glucosa, la variable más asimétrica, la asimetría de la distribución bootstrap de la media fue de 0,10, el valor que se anticipó en la S1 con el Teorema Central del Límite; el BCa solo desplaza el intervalo unas centésimas hacia arriba. Por lo tanto, los intervalos clásicos de la S1 eran adecuados y sus conclusiones clínicas se mantienen. La mediana de la glucosa (78 mg/dL) queda unos 4 mg/dL bajo la media, porque esta es arrastrada por la cola de valores altos; describe mejor a la persona típica de la cohorte. Su intervalo BCa no se pudo calcular: como la glucosa se registró en números enteros y con muchos empates, quitar una observación nunca cambia la mediana y la corrección de asimetría queda indefinida, por lo que en este caso el intervalo válido es el percentil.

La diferencia de 13,3 mmHg se confirma: los intervalos bootstrap reproducen el de Welch y, aun en su extremo inferior, quienes enfermaron partían con al menos 11 mmHg más de presión sistólica. La única discrepancia apareció en la d de Cohen, cuyos intervalos bootstrap son cerca de 17 % más anchos que el clásico, porque la fórmula clásica supone normalidad y varianzas iguales, supuestos que no se cumplen; aun así, todo el intervalo indica un efecto moderado (Cohen, 1988). El bootstrap supone que la muestra representa a la población y no corrige un eventual sesgo por datos faltantes, como el 9,2 % de la glucosa. En síntesis, los métodos clásicos bastaban para las medias y la proporción; para la d conviene informar el intervalo bootstrap y, para la mediana, el percentil.

**Referencias nuevas para la bibliografía**

Efron, B. (1987). Better bootstrap confidence intervals. *Journal of the American Statistical Association, 82*(397), 171–185. https://doi.org/10.1080/01621459.1987.10478410

Hedges, L. V., y Olkin, I. (1985). *Statistical methods for meta-analysis*. Academic Press.
