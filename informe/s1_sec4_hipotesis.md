# VI. Pruebas de hipótesis

*Texto para el informe de la Sumativa 1 (versión de 2/3 de página que va en el informe). Las cifras provienen de `resultados/s1_sec4_hipotesis.csv`, generado por `S1/S1_04_hipotesis.ipynb`. Al integrar el informe, reemplazar "Tabla X" por la numeración final.*

---

Se contrastaron dos hipótesis sobre factores de riesgo candidatos al modelo de la Sumativa 3, ambas bilaterales y con α = 0,05, el estándar en investigación en salud. **Prueba A:** H0: la presión sistólica media inicial es igual en quienes desarrollaron y quienes no desarrollaron enfermedad coronaria a 10 años (μ₁ = μ₀); H1: es diferente (μ₁ ≠ μ₀). **Prueba C:** H0: la proporción de personas que desarrollaron enfermedad coronaria es igual en hombres y mujeres, es decir, el sexo y la enfermedad son independientes (p_H = p_M); H1: es diferente (p_H ≠ p_M).

**Supuestos.** Las observaciones son independientes, porque cada persona pertenece a un solo grupo. En la prueba A, la presión sistólica no es normal en ninguno de los grupos (asimetría cercana a 1 y cola derecha en los gráficos Q-Q del notebook) y las varianzas difieren (Levene, 1960; p < 0,001). Por eso se usó la t de Welch (1947), válida con más de 600 personas por grupo por el Teorema Central del Límite, y se confirmó con la U de Mann y Whitney (1947), que no supone normalidad. En la prueba C, todas las frecuencias esperadas superan 5 (la menor es 276,4), por lo que se usó chi-cuadrado de independencia. El tamaño del efecto se midió con la d de Cohen (1988) y la V de Cramér (1946).

**Tabla X.** Resultados de las pruebas de hipótesis (α = 0,05).

| Prueba | Resultado descriptivo | Estadístico | Valor p | Tamaño del efecto | Decisión |
|---|---|---|---:|---|---|
| A · Presión sistólica según enfermedad coronaria | 143,6 vs. 130,3 mmHg; diferencia de 13,3 (IC 95 %: 11,1 a 15,5) | t de Welch = 12,02 (gl = 784) | < 0,001 | d = 0,56 (moderado) | Se rechaza H0 |
| C · Enfermedad coronaria según sexo | Hombres 18,9 % vs. mujeres 12,4 %; riesgo relativo de 1,52 | χ² = 32,64 (gl = 1) | < 0,001 | V = 0,09 (pequeño) | Se rechaza H0 |

*Nota.* Grupos de la prueba A: con evento, n = 644; sin evento, n = 3.594. Grupos de la prueba C: hombres, n = 1.819; mujeres, n = 2.419. La prueba de Mann-Whitney también rechazó H0 en la prueba A (p < 0,001).

**Interpretación e implicancias.** Como la presión se midió antes de que apareciera la enfermedad, la diferencia de 13,3 mmHg no es consecuencia del evento coronario, sino una condición previa: el grupo que enfermó partió en promedio en rango de hipertensión (≥ 140 mmHg) y el otro, en rango normal alto (Grupo de Trabajo de la ESC y la ESH, 2019). Esto refuerza la importancia de detectar y controlar a tiempo la hipertensión, un factor de riesgo modificable. Los hombres tuvieron un riesgo 1,5 veces mayor que las mujeres, lo que respalda priorizarlos en el tamizaje cardiovascular, sin descuidar a las mujeres. Sin embargo, los valores p son bajos en parte por el gran tamaño muestral: la asociación con el sexo es débil y, por sí sola, no permite predecir quién enfermará. Además, ambas pruebas son bivariadas y no ajustan por la edad ni por otros factores, que se incorporarán en la regresión logística de la Sumativa 3.

---

## Referencias de esta sección (APA 7)

Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2.ª ed.). Lawrence Erlbaum Associates.

Cramér, H. (1946). *Mathematical methods of statistics*. Princeton University Press.

Grupo de Trabajo de la Sociedad Europea de Cardiología (ESC) y la European Society of Hypertension (ESH) sobre el diagnóstico y tratamiento de la hipertensión arterial. (2019). Guía ESC/ESH 2018 sobre el diagnóstico y tratamiento de la hipertensión arterial. *Revista Española de Cardiología, 72*(2), 160.e1–160.e78. https://doi.org/10.1016/j.recesp.2018.12.005

Levene, H. (1960). Robust tests for equality of variances. En I. Olkin (Ed.), *Contributions to probability and statistics: Essays in honor of Harold Hotelling* (pp. 278–292). Stanford University Press.

Mann, H. B., & Whitney, D. R. (1947). On a test of whether one of two random variables is stochastically larger than the other. *The Annals of Mathematical Statistics, 18*(1), 50–60. https://doi.org/10.1214/aoms/1177730491

Welch, B. L. (1947). The generalization of "Student's" problem when several different population variances are involved. *Biometrika, 34*(1–2), 28–35. https://doi.org/10.1093/biomet/34.1-2.28
