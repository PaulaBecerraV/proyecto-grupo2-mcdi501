"""Carga del dataset Framingham, estilo común de gráficos y registro de cifras.

Todos los notebooks del grupo usan estas funciones, para que partan de los
mismos datos, los gráficos se vean iguales en el informe y las cifras del
informe salgan del notebook (no escritas a mano).
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

RAIZ = Path(__file__).resolve().parents[1]
RUTA_DATOS = RAIZ / "data" / "raw" / "framingham.csv"
CARPETA_FIGURAS = RAIZ / "figuras"
CARPETA_RESULTADOS = RAIZ / "resultados"

# Semilla única del proyecto: úsenla en todo lo que sea aleatorio.
SEMILLA = 42

COLUMNAS_ESPERADAS = [
    "male", "age", "education", "currentSmoker", "cigsPerDay", "BPMeds",
    "prevalentStroke", "prevalentHyp", "diabetes", "totChol", "sysBP",
    "diaBP", "BMI", "heartRate", "glucose", "TenYearCHD",
]


def cargar_datos(ruta=RUTA_DATOS):
    """Lee el CSV original de Framingham y verifica que tenga las 16
    columnas esperadas. Devuelve el DataFrame sin modificar."""
    df = pd.read_csv(ruta)
    faltan = set(COLUMNAS_ESPERADAS) - set(df.columns)
    if faltan:
        raise ValueError(f"Al archivo le faltan columnas: {sorted(faltan)}")
    return df


def estilo_graficos():
    """Aplica el estilo común de gráficos del grupo."""
    sns.set_theme(style="whitegrid", palette="colorblind")
    plt.rcParams.update({
        "figure.figsize": (8, 4.5),
        "figure.dpi": 110,
        "savefig.dpi": 200,
        "savefig.bbox": "tight",
        "axes.titleweight": "bold",
    })


def guardar_figura(fig, nombre):
    """Guarda una figura en figuras/ como PNG, lista para el informe.
    Ejemplo: guardar_figura(fig, "s1_fig01_edad")."""
    CARPETA_FIGURAS.mkdir(exist_ok=True)
    ruta = CARPETA_FIGURAS / f"{nombre}.png"
    fig.savefig(ruta)
    return ruta


def guardar_cifras(filas, nombre):
    """Guarda en resultados/ una tabla con las cifras que irán al informe.

    filas: lista de diccionarios, por ejemplo
        [{"seccion": "3", "medida": "media sysBP", "valor": 132.4,
          "ic95_inf": 131.7, "ic95_sup": 133.1}]
    El informe debe copiar las cifras desde estos CSV, así notebook e
    informe siempre dicen lo mismo.
    """
    CARPETA_RESULTADOS.mkdir(exist_ok=True)
    tabla = pd.DataFrame(filas)
    tabla.to_csv(CARPETA_RESULTADOS / f"{nombre}.csv", index=False)
    return tabla
