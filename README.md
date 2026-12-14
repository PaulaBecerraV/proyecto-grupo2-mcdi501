# Proyecto Grupo 2 · MCDI501

**Estadística Computacional para la Toma de Decisiones** · Magíster en Ciencia de Datos e Inteligencia Artificial, UNAB · 2026
Docente: Jean Paul Maidana González

**Integrantes:** Paula Becerra Villablanca · Constanza Jaque Morales · Michael Ibacache Villalón · Sebastián Dinamarca

## Dataset

**Framingham Heart Study**: unos 4.000 participantes del estudio cardiovascular de Framingham (Massachusetts), con 15 variables demográficas, conductuales y clínicas. La variable a predecir es `TenYearCHD`: si la persona desarrolló enfermedad coronaria en los 10 años siguientes (1 = sí, 0 = no).

- Fuente: [Kaggle – Heart Disease Prediction using Logistic Regression](https://www.kaggle.com/datasets/dileep070/heart-disease-prediction-using-logistic-regression)
- Archivo: `data/raw/framingham.csv` (se versiona sin modificar).
- Trae datos faltantes reales en `education`, `cigsPerDay`, `BPMeds`, `totChol`, `BMI`, `heartRate` y `glucose`. En la Sumativa 3 se imputan.

## Estructura

| Carpeta | Contenido |
|---|---|
| `data/raw/` | Datos originales, sin modificar |
| `data/processed/` | Datos limpios o transformados que generen los notebooks |
| `src/datos.py` | Funciones comunes: carga de datos, estilo de gráficos, guardar figuras y cifras |
| `src/s3_comun.py` | Funciones comunes de la S3: datasets imputados, partición 70/30, preparación de variables, regresión logística y métricas |
| `S1/` | Sumativa 1: análisis exploratorio e inferencial |
| `S2/` | Sumativa 2: validación, simulación y remuestreo |
| `S3/` | Sumativa 3: imputación, regresión logística y comunicación de resultados |
| `figuras/` | Gráficos que van al informe (PNG) |
| `resultados/` | Tablas de cifras (CSV) que van al informe |
| `informe/` | Informe en Word y PDF |

## Sumativa 1 (entrega: miércoles 2 de diciembre, 23:59)

| Sección | Responsable | Notebook |
|---|---|---|
| 1. Preparación y carga de datos | Sebastián | `S1/S1_01_carga_calidad.ipynb` |
| 2. Análisis exploratorio | Michael | `S1/S1_02_exploratorio.ipynb` |
| 3. Estimación de parámetros | Constanza | `S1/S1_03_estimacion.ipynb` |
| 4. Pruebas de hipótesis | Paula | `S1/S1_04_hipotesis.ipynb` |
| Notebook final integrado | Paula | `S1/S1_00_notebook_final.ipynb` |
| Informe PDF (máx. 8 páginas) | Constanza | `informe/` |

## Sumativa 2 (entrega: miércoles 9 de diciembre, 23:59)

| Sección | Responsable | Notebook |
|---|---|---|
| 1. Validación de IC mediante bootstrap | Constanza | `S2/S2_01_bootstrap.ipynb` |
| 2. Validación de pruebas de hipótesis mediante permutación | Paula | `S2/S2_02_permutacion.ipynb` |
| 3. Estabilidad de correlaciones | Michael | `S2/S2_03_correlaciones.ipynb` |
| 4. Simulación Monte Carlo | Sebastián | `S2/S2_04_montecarlo.ipynb` |
| 5. Análisis de robustez | Michael | `S2/S2_05_robustez.ipynb` |
| 6. Preparación para la Sumativa 3 | Paula | `S2/S2_06_reporte_s3.ipynb` |
| Notebook final integrado | Paula | `S2/S2_00_notebook_final.ipynb` |

## Sumativa 3 (entrega: miércoles 16 de diciembre, 23:59)

| Parte | Responsable | Notebook |
|---|---|---|
| 1. Manejo inteligente de datos faltantes | Sebastián | `S3/S3_01_imputacion.ipynb` |
| 2.1–2.2 Preparación de datos y selección de variables | Michael | `S3/S3_02_preparacion_seleccion.ipynb` |
| 2.3–2.4 Bootstrap del modelo final y diagnóstico de supuestos | Constanza | `S3/S3_03_bootstrap_diagnostico.ipynb` |
| 2.5 Desempeño predictivo y elección del modelo final | Paula | `S3/S3_04_desempeno.ipynb` |
| 3. Impacto de la imputación | Paula | `S3/S3_05_impacto_imputacion.ipynb` |
| Notebook maestro | Constanza | `S3/S3_00_notebook_maestro.ipynb` |
| Informe final (máx. 10 páginas) | Michael | `informe/` |
| README, control de cifras y edición del video | Paula | — |

Las secciones dependen unas de otras, así que se ejecutan en este orden y cada una deja archivos que la siguiente lee (todo pasa por `src/s3_comun.py`):

```
S3_01 imputación  ──> data/processed/s3_eliminacion.csv, s3_simple.csv, s3_regresion.csv
                      resultados/s3_estrategia_elegida.json
S3_02 selección   ──> resultados/s3_modelos.json        (variables de M1, M2 y M3)
S3_04 desempeño   ──> resultados/s3_modelo_final.json   (modelo final y umbral)
S3_03 bootstrap y diagnóstico, S3_05 impacto  ──> leen el modelo final
```

## Cómo trabajar

1. Clonar el repositorio y crear el entorno:
   ```bash
   git clone https://github.com/PaulaBecerraV/proyecto-grupo2-mcdi501.git
   cd proyecto-grupo2-mcdi501
   python -m venv .venv
   source .venv/Scripts/activate   # Git Bash en Windows
   pip install -r requirements.txt
   ```
2. Cada integrante trabaja **solo en su notebook**, en una rama propia (por ejemplo `s1-sebastian`), y la sube con un pull request.
3. No modifiquen la celda común de carga. Si necesitan excluir faltantes, háganlo dentro de su sección y dejen escrito cuántos casos quedaron (`n`).
4. Las cifras que van al informe se guardan con `guardar_cifras(...)` en `resultados/`, y los gráficos con `guardar_figura(...)` en `figuras/`. El informe copia desde ahí, para que notebook e informe digan lo mismo.
5. Para todo lo aleatorio se usa `SEMILLA = 42` (está en `src/datos.py`).
6. Antes de subir: **Kernel → Restart Kernel and Run All Cells** sin errores.

## Uso de inteligencia artificial

El grupo usó Claude (Anthropic, 2026) como apoyo para organizar el repositorio, el esqueleto de los notebooks y las funciones comunes de `src/`. Los análisis, las interpretaciones y los textos son del grupo. El detalle se declara en el anexo del informe.
