# 3. Estimación de parámetros

*Texto para el informe de la Sumativa 1. Las cifras provienen de `resultados/s1_sec3_estimacion.csv` y la figura, de `figuras/s1_sec3_medias_ic95.png`, ambas generadas por `S1/S1_03_estimacion.ipynb`. Al integrar el informe, reemplazar "Tabla X" y "Figura X" por la numeración final.*

---

Para cuantificar el perfil de riesgo cardiovascular de la cohorte, se estimaron tres medias poblacionales (presión arterial sistólica, colesterol total y glucosa) y la proporción de participantes que desarrollaron enfermedad coronaria a 10 años (`TenYearCHD`). Las tres variables continuas son factores de riesgo clásicos y modificables, mientras que la proporción de eventos es la variable de interés del proyecto y define la magnitud del problema de decisión.

**Método.** Como la desviación estándar poblacional es desconocida, los intervalos de confianza al 95 % para las medias se construyeron con la distribución t de Student: x̄ ± t(0,975; n − 1) · s/√n. Con más de 3.800 observaciones por variable, el valor crítico t (1,9605) es prácticamente igual al valor z (1,96). No obstante, se mantuvo t porque es el procedimiento correcto cuando σ se estima a partir de la muestra. Este intervalo no exige que la variable tenga distribución normal, sino que la tenga la media muestral, condición que asegura el Teorema Central del Límite con muestras de este tamaño. De hecho, incluso en la glucosa, que es la variable más asimétrica (coeficiente de asimetría de 6,21), la asimetría aproximada de la media muestral es de apenas 0,10. Para la proporción se usó la aproximación normal (método de Wald), p̂ ± z(0,975) · √(p̂(1 − p̂)/n), después de verificar que hubiera al menos 10 casos en cada categoría (644 con evento y 3.594 sin evento). Como complemento se calculó el intervalo de Wilson (1927), que tiene mejor cobertura con proporciones extremas o muestras pequeñas; con este tamaño muestral, ambos prácticamente coinciden ([14,15; 16,31]). Los datos faltantes se excluyeron variable por variable, y se informa el n efectivo de cada estimación. Todos los cálculos se hicieron paso a paso y se contrastaron con las funciones de `scipy` y `statsmodels`. La Tabla X resume los resultados.

**Tabla X.** Estimación puntual e intervalos de confianza al 95 %.

| Parámetro | n | Estimación puntual | IC 95 % | Método |
|----------------------------|---------:|------------:|----------------------:|--------------|
| Presión sistólica media (mmHg) | 4.238 | 132,35 | [131,69; 133,02] | t de Student |
| Colesterol total medio (mg/dL) | 4.188 | 236,72 | [235,37; 238,07] | t de Student |
| Glucosa media (mg/dL) | 3.850 | 81,97 | [81,21; 82,72] | t de Student |
| Proporción con enfermedad coronaria a 10 años (%) | 4.238 | 15,20 | [14,12; 16,28] | Wald |

*Nota.* n corresponde a los casos con dato disponible en cada variable. Faltantes excluidos: colesterol, 50 (1,2 %); glucosa, 388 (9,2 %).

**Interpretación.** Con un 95 % de confianza, la presión sistólica media de la población representada por la cohorte de Framingham está entre 131,69 y 133,02 mmHg, el colesterol total medio está entre 235,37 y 238,07 mg/dL y la glucosa media, entre 81,21 y 82,72 mg/dL. Asimismo, la proporción de personas que desarrollan enfermedad coronaria en 10 años está entre el 14,12 % y el 16,28 %. Cabe precisar que el nivel de confianza se refiere al procedimiento y no a un intervalo en particular: si el muestreo se repitiera muchas veces, cerca del 95 % de los intervalos construidos de esta forma contendría el parámetro poblacional.

Los intervalos son muy estrechos (menos de tres unidades de ancho en todas las medias) gracias al gran tamaño muestral, por lo que la incertidumbre debida al muestreo es mínima. Sin embargo, que la media esté estimada con precisión no significa que represente bien a cada participante. La variabilidad individual es amplia, con una desviación estándar de 22,04 mmHg en la presión sistólica y de 44,59 mg/dL en el colesterol, y la Figura X muestra que una parte importante de la cohorte supera los umbrales clínicos de referencia.

Desde la perspectiva de la prevención cardiovascular, los resultados describen una población con un perfil de riesgo relevante. La presión sistólica media supera los 130 mmHg, aunque queda bajo el umbral de hipertensión de 140 mmHg (Grupo de Trabajo de la ESC y la ESH, 2019). Por su parte, el colesterol total medio se ubica en el rango limítrofe alto (200 a 239 mg/dL), muy cerca del umbral de colesterol alto (Expert Panel on Detection, Evaluation, and Treatment of High Blood Cholesterol in Adults, 2001). En cambio, la glucosa media se mantiene muy por debajo del umbral diagnóstico de diabetes en ayunas, de 126 mg/dL (American Diabetes Association Professional Practice Committee for Diabetes, 2026). Por último, cerca de 15 de cada 100 participantes presentaron un evento coronario durante el seguimiento, lo que confirma un desbalance de clases que habrá que considerar en las etapas de modelamiento.

**Figura X.** Distribución de la presión sistólica, el colesterol total y la glucosa, con la media, su IC 95 % (franja sombreada, casi superpuesta a la línea de la media por lo estrecha que es), la mediana y el umbral clínico de referencia. Los ejes se recortaron al percentil 99 para facilitar la lectura.

**Limitaciones.** En primer lugar, excluir los datos faltantes supone que estos ocurren completamente al azar. Si no fuera así, la media de la glucosa, con un 9,2 % de valores faltantes, podría estar sesgada, y el intervalo solo cuantifica el error de muestreo, no ese posible sesgo. En segundo lugar, la marcada asimetría de la glucosa hace que su media (81,97 mg/dL) supere a la mediana (78 mg/dL) y sea sensible a los valores extremos de las personas con diabetes. Por ello, en la Sumativa 2 estos intervalos se compararán con intervalos bootstrap, que no dependen de la aproximación normal. En tercer lugar, la cohorte proviene de una sola ciudad de Estados Unidos, de modo que las estimaciones no se pueden extrapolar directamente a otras poblaciones, como la chilena. Finalmente, la presión sistólica incluye a personas en tratamiento antihipertensivo, cuyos valores están influidos por la medicación, y el dataset no indica si la glucosa se midió en ayunas, por lo que su comparación con el umbral diagnóstico es solo referencial.

---

## Referencias de esta sección (APA 7)

American Diabetes Association Professional Practice Committee for Diabetes. (2026). 2. Diagnosis and classification of diabetes: Standards of Care in Diabetes—2026. *Diabetes Care, 49*(Supplement 1), S27–S49. https://doi.org/10.2337/dc26-S002

Expert Panel on Detection, Evaluation, and Treatment of High Blood Cholesterol in Adults. (2001). Executive summary of the Third Report of the National Cholesterol Education Program (NCEP) Expert Panel on Detection, Evaluation, and Treatment of High Blood Cholesterol in Adults (Adult Treatment Panel III). *JAMA, 285*(19), 2486–2497. https://doi.org/10.1001/jama.285.19.2486

Grupo de Trabajo de la Sociedad Europea de Cardiología (ESC) y la European Society of Hypertension (ESH) sobre el diagnóstico y tratamiento de la hipertensión arterial. (2019). Guía ESC/ESH 2018 sobre el diagnóstico y tratamiento de la hipertensión arterial. *Revista Española de Cardiología, 72*(2), 160.e1–160.e78. https://doi.org/10.1016/j.recesp.2018.12.005

Seabold, S., & Perktold, J. (2010). Statsmodels: Econometric and statistical modeling with Python. En *Proceedings of the 9th Python in Science Conference* (pp. 92–96). https://doi.org/10.25080/Majora-92bf1922-011

Virtanen, P., Gommers, R., Oliphant, T. E., Haberland, M., Reddy, T., Cournapeau, D., Burovski, E., Peterson, P., Weckesser, W., Bright, J., van der Walt, S. J., Brett, M., Wilson, J., Millman, K. J., Mayorov, N., Nelson, A. R. J., Jones, E., Kern, R., Larson, E., … SciPy 1.0 Contributors. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. *Nature Methods, 17*(3), 261–272. https://doi.org/10.1038/s41592-019-0686-2

Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. *Journal of the American Statistical Association, 22*(158), 209–212. https://doi.org/10.1080/01621459.1927.10502953
