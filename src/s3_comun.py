"""Funciones comunes de la Sumativa 3.

Todos los notebooks de la S3 las usan para trabajar con los mismos datos
imputados, la misma partición 70/30, la misma preparación de variables y
las mismas métricas. Así las cifras de una sección cuadran con las de otra.

Flujo de archivos entre secciones (el "contrato" del grupo):

    S3_01 (imputación)  -> data/processed/s3_eliminacion.csv
                           data/processed/s3_simple.csv
                           data/processed/s3_regresion.csv
                           resultados/s3_estrategia_elegida.json
    S3_02 (selección)   -> resultados/s3_modelos.json   (variables de M1, M2, M3)
    S3_04 (desempeño)   -> resultados/s3_modelo_final.json (modelo final y umbral)
    S3_03 (bootstrap y diagnóstico) y S3_05 (impacto) leen el modelo final.

Se usa solo numpy, pandas, scipy y statsmodels (ya están en requirements.txt).
"""
import json

import numpy as np
import pandas as pd
import statsmodels.api as sm

from src.datos import RAIZ, SEMILLA

OBJETIVO = "TenYearCHD"
PREDICTORES = [
    "male", "age", "education", "currentSmoker", "cigsPerDay", "BPMeds",
    "prevalentStroke", "prevalentHyp", "diabetes", "totChol", "sysBP",
    "diaBP", "BMI", "heartRate", "glucose",
]
# Cuantitativas: se estandarizan con la media y la DE del entrenamiento.
CUANTITATIVAS = ["age", "cigsPerDay", "totChol", "sysBP", "diaBP", "BMI",
                 "heartRate", "glucose"]
# education (1 a 4) se codifica con variables indicadoras; la categoría 1 es la base.
CATEGORICAS = ["education"]

CARPETA_PROCESADOS = RAIZ / "data" / "processed"
ESTRATEGIAS = ["eliminacion", "simple", "regresion"]
NOMBRE_ESTRATEGIA = {"eliminacion": "Eliminación de casos",
                     "simple": "Imputación simple",
                     "regresion": "Imputación por regresión"}
RUTA_ESTRATEGIA = RAIZ / "resultados" / "s3_estrategia_elegida.json"
RUTA_MODELOS = RAIZ / "resultados" / "s3_modelos.json"
RUTA_MODELO_FINAL = RAIZ / "resultados" / "s3_modelo_final.json"


# ---------------------------------------------------------------- archivos
def _leer_json(ruta, quien):
    if not ruta.exists():
        raise FileNotFoundError(
            f"Falta {ruta.relative_to(RAIZ)}. Lo genera {quien}: hagan "
            "git pull origin main cuando esa sección esté unida a main.")
    return json.loads(ruta.read_text(encoding="utf-8"))


def guardar_json(datos, ruta):
    ruta.parent.mkdir(exist_ok=True)
    ruta.write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
    return ruta


def guardar_dataset(df_imputado, estrategia):
    """Guarda uno de los 3 datasets de la sección 1 conservando el número de fila
    original (columna id), para que todas las secciones comparen a las mismas personas."""
    if estrategia not in ESTRATEGIAS:
        raise ValueError(f"Estrategia desconocida: {estrategia}. Use una de {ESTRATEGIAS}")
    CARPETA_PROCESADOS.mkdir(parents=True, exist_ok=True)
    ruta = CARPETA_PROCESADOS / f"s3_{estrategia}.csv"
    df_imputado.to_csv(ruta, index_label="id")
    return ruta


def cargar_dataset(estrategia):
    """Lee uno de los 3 datasets que deja la sección 1 (S3_01), con el número
    de fila original como índice."""
    if estrategia not in ESTRATEGIAS:
        raise ValueError(f"Estrategia desconocida: {estrategia}. Use una de {ESTRATEGIAS}")
    ruta = CARPETA_PROCESADOS / f"s3_{estrategia}.csv"
    if not ruta.exists():
        raise FileNotFoundError(
            f"Falta {ruta.relative_to(RAIZ)}. Lo genera S3_01_imputacion (sección 1).")
    df = pd.read_csv(ruta, index_col="id")
    faltantes = int(df[PREDICTORES + [OBJETIVO]].isna().sum().sum())
    if faltantes:
        raise ValueError(f"s3_{estrategia}.csv todavía tiene {faltantes} valores faltantes.")
    return df


def estrategia_elegida():
    """Estrategia de imputación que la sección 1.3 eligió para el resto del trabajo."""
    return _leer_json(RUTA_ESTRATEGIA, "S3_01_imputacion (sección 1.3)")["estrategia"]


def modelos_candidatos():
    """Variables de los 3 modelos de la sección 2.2: {"M1": [...], "M2": [...], "M3": [...]}."""
    return _leer_json(RUTA_MODELOS, "S3_02_preparacion_seleccion (sección 2.2)")["modelos"]


def modelo_final():
    """Modelo final elegido en la sección 2.5: {"modelo", "variables", "umbral"}."""
    return _leer_json(RUTA_MODELO_FINAL, "S3_04_desempeno (sección 2.5)")


# ------------------------------------------------------ partición y preparación
def particion(df, prop_prueba=0.30, semilla=SEMILLA):
    """Partición 70/30 estratificada por TenYearCHD (mantiene el 15,2 % de
    eventos en ambos conjuntos). Devuelve (df_entrenamiento, df_prueba).
    Con la misma semilla y los mismos datos, siempre da la misma partición."""
    rng = np.random.default_rng(semilla)
    prueba = []
    for _, grupo in df.groupby(OBJETIVO):
        n_prueba = int(round(len(grupo) * prop_prueba))
        prueba.extend(rng.choice(grupo.index.to_numpy(), size=n_prueba, replace=False))
    es_prueba = df.index.isin(prueba)
    return df.loc[~es_prueba].copy(), df.loc[es_prueba].copy()

def preparar_particion_regresion(df, prop_prueba=0.30, semilla=SEMILLA):
    """
    Realiza una partición estratificada e imputa los datos faltantes
    utilizando exclusivamente información del entrenamiento.

    Reproduce la estrategia de regresión definida en S3_01,
    evitando que el conjunto de prueba participe en la estimación
    de los parámetros de imputación.

    Retorna:
        entrenamiento: DataFrame de entrenamiento imputado.
        prueba: DataFrame de prueba imputado.
        resumen: DataFrame con cantidades imputadas y R².
    """

    entrenamiento, prueba = particion(
        df,
        prop_prueba=prop_prueba,
        semilla=semilla
    )

    predictores_imputacion = {
        "glucose": [
            "male", "diabetes", "sysBP", "age", "heartRate"
        ],
        "BMI": [
            "age", "male", "sysBP", "heartRate"
        ],
        "totChol": [
            "age", "BMI", "sysBP", "male"
        ],
        "cigsPerDay": [
            "currentSmoker", "age", "male"
        ],
        "heartRate": [
            "age", "BMI", "male"
        ]
    }

    resumen_imputacion = []

    # Imputación de variables cuantitativas
    for variable, predictores in predictores_imputacion.items():

        completos = entrenamiento.dropna(
            subset=predictores + [variable]
        )

        X = sm.add_constant(
            completos[predictores],
            has_constant="add"
        )

        y = completos[variable]

        modelo = sm.OLS(y, X).fit()

        cantidades = []

        # Aplicar el mismo modelo a ambos conjuntos
        for datos in [entrenamiento, prueba]:

            faltantes = (
                datos[variable].isna()
                & datos[predictores].notna().all(axis=1)
            )

            cantidades.append(int(faltantes.sum()))

            if faltantes.any():

                X_pred = sm.add_constant(
                    datos.loc[faltantes, predictores],
                    has_constant="add"
                )

                datos.loc[faltantes, variable] = (
                    modelo.predict(X_pred)
                )

        resumen_imputacion.append({
            "Variable": variable,
            "Método": "Regresión",
            "Entrenamiento": cantidades[0],
            "Prueba": cantidades[1],
            "R² entrenamiento": modelo.rsquared
        })

    # Imputación de variables categóricas
    for variable in ["education", "BPMeds"]:

        moda = entrenamiento[variable].mode().iloc[0]

        cantidades = []

        for datos in [entrenamiento, prueba]:

            cantidades.append(
                int(datos[variable].isna().sum())
            )

            datos[variable] = datos[variable].fillna(moda)

        resumen_imputacion.append({
            "Variable": variable,
            "Método": "Moda",
            "Entrenamiento": cantidades[0],
            "Prueba": cantidades[1],
            "R² entrenamiento": np.nan
        })

    # Consolidación de resultados
    resumen = pd.DataFrame(resumen_imputacion)

    resumen["Total"] = (
        resumen["Entrenamiento"] + resumen["Prueba"]
    )

    # Verificación de integridad
    for nombre, datos in [
        ("entrenamiento", entrenamiento),
        ("prueba", prueba)
    ]:

        faltantes = int(datos.isna().sum().sum())

        if faltantes > 0:
            raise ValueError(
                f"Persisten {faltantes} valores faltantes "
                f"en {nombre}."
            )

    if entrenamiento.index.intersection(prueba.index).size > 0:
        raise ValueError(
            "Existen registros compartidos entre conjuntos."
        )

    if len(entrenamiento) + len(prueba) != len(df):
        raise ValueError(
            "La partición no conserva el tamaño muestral."
        )

    return entrenamiento, prueba, resumen

def preparar(df_tr, df_te, variables):
    """Arma las matrices X de entrenamiento y prueba para las variables pedidas:
    estandariza las cuantitativas con la media y la DE del entrenamiento (sin
    mirar la prueba) y codifica education con indicadoras. Devuelve (X_tr, X_te)."""
    X_tr, X_te = df_tr[variables].copy(), df_te[variables].copy()
    for v in variables:
        if v in CUANTITATIVAS:
            media, de = X_tr[v].mean(), X_tr[v].std()
            X_tr[v] = (X_tr[v] - media) / de
            X_te[v] = (X_te[v] - media) / de
    for v in [c for c in variables if c in CATEGORICAS]:
        categorias = sorted(df_tr[v].round().astype(int).unique())[1:]
        for k in categorias:
            X_tr[f"{v}_{k}"] = (df_tr[v].round() == k).astype(float)
            X_te[f"{v}_{k}"] = (df_te[v].round() == k).astype(float)
        X_tr, X_te = X_tr.drop(columns=v), X_te.drop(columns=v)
    return X_tr.astype(float), X_te.astype(float)


def pesos_clases(y):
    """Pesos balanceados: cada clase pesa lo mismo en total. Con 15,2 % de eventos,
    cada caso pesa cerca de 3,3 y cada no caso cerca de 0,59 (lo que recomendó
    el profesor en la retroalimentación de la S2)."""
    y = np.asarray(y).astype(int)
    n, n1 = len(y), y.sum()
    return np.where(y == 1, n / (2 * n1), n / (2 * (n - n1)))


def ajustar_logit(X, y, ponderar=True):
    """Regresión logística (statsmodels GLM binomial), con constante.
    Por defecto pondera las clases con pesos_clases(y) para compensar el
    desbalance; con ponderar=False ajusta la logística sin pesos."""
    y = np.asarray(y, dtype=float)
    pesos = pesos_clases(y) if ponderar else None
    return sm.GLM(y, sm.add_constant(X, has_constant="add"), family=sm.families.Binomial(),
                  freq_weights=pesos).fit(maxiter=200)


def predecir(modelo, X):
    return np.asarray(modelo.predict(sm.add_constant(X, has_constant="add")))


# ------------------------------------------------------------------ métricas
def auc(y, p):
    """Área bajo la curva ROC = probabilidad de que un caso con evento tenga
    mayor probabilidad predicha que uno sin evento (empates cuentan 1/2)."""
    y = np.asarray(y).astype(bool)
    rangos = pd.Series(np.asarray(p)).rank().to_numpy()
    n1, n0 = y.sum(), (~y).sum()
    return (rangos[y].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


def curva_roc(y, p):
    """Devuelve (fpr, tpr, umbrales) recorriendo todos los umbrales posibles."""
    y = np.asarray(y).astype(int)
    p = np.asarray(p)
    umbrales = np.r_[np.inf, np.sort(np.unique(p))[::-1]]
    tpr = np.array([((p >= u) & (y == 1)).sum() for u in umbrales]) / y.sum()
    fpr = np.array([((p >= u) & (y == 0)).sum() for u in umbrales]) / (y == 0).sum()
    return fpr, tpr, umbrales


def umbral_youden(y, p):
    """Umbral que maximiza sensibilidad + especificidad - 1 (índice de Youden)."""
    fpr, tpr, umbrales = curva_roc(y, p)
    i = np.argmax(tpr - fpr)
    return float(umbrales[i])


def matriz_confusion(y, p, umbral):
    """Matriz 2x2 [[VN, FP], [FN, VP]] con filas = real y columnas = predicho."""
    y = np.asarray(y).astype(int)
    pred = (np.asarray(p) >= umbral).astype(int)
    return np.array([[((y == 0) & (pred == 0)).sum(), ((y == 0) & (pred == 1)).sum()],
                     [((y == 1) & (pred == 0)).sum(), ((y == 1) & (pred == 1)).sum()]])


def metricas(y, p, umbral):
    """Accuracy, precision, recall (sensibilidad), especificidad, F1 y AUC."""
    (vn, fp), (fn, vp) = matriz_confusion(y, p, umbral)
    precision = vp / (vp + fp) if vp + fp else 0.0
    recall = vp / (vp + fn) if vp + fn else 0.0
    return {
        "accuracy": (vp + vn) / (vp + vn + fp + fn),
        "precision": precision,
        "recall": recall,
        "especificidad": vn / (vn + fp) if vn + fp else 0.0,
        "f1": 2 * precision * recall / (precision + recall) if precision + recall else 0.0,
        "auc": auc(y, p),
    }
