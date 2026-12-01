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
| `S1/` | Sumativa 1: análisis exploratorio e inferencial |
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

El grupo usó Claude (Anthropic, 2026) como apoyo para organizar el repositorio y el esqueleto de los notebooks. Los análisis, las interpretaciones y los textos son del grupo. El detalle se declara en el anexo del informe.
