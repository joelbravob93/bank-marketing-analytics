from pathlib import Path

import joblib
import pandas as pd

# Ruta del modelo exportado
RUTA_MODELO = (
    Path(__file__).resolve().parent
    / "models"
    / "random_forest_banking_marketing.joblib"
)

# Cargar el modelo
modelo = joblib.load(RUTA_MODELO)


def predecir_clientes(datos):
    """
    Genera predicciones y probabilidades para nuevos clientes.

    Parámetros:
        datos (DataFrame): registros con las variables predictoras.

    Retorna:
        DataFrame: predicciones y probabilidades por cliente.
    """

    # Obtener las columnas esperadas por el modelo
    columnas_esperadas = list(modelo.feature_names_in_)

    # Validar las columnas recibidas
    columnas_faltantes = [
        columna for columna in columnas_esperadas if columna not in datos.columns
    ]

    columnas_adicionales = [
        columna for columna in datos.columns if columna not in columnas_esperadas
    ]

    if columnas_faltantes or columnas_adicionales:
        raise ValueError(
            f"Columnas faltantes: {columnas_faltantes}. "
            f"Columnas adicionales: {columnas_adicionales}."
        )

    # Ordenar las columnas según lo esperado por el modelo
    datos = datos[columnas_esperadas]

    # Generar predicciones y probabilidades
    predicciones = modelo.predict(datos)
    probabilidades = modelo.predict_proba(datos)

    # Construir resultados
    resultados = pd.DataFrame(
        {
            "prediccion": predicciones,
            "probabilidad_no": probabilidades[:, 0],
            "probabilidad_yes": probabilidades[:, 1],
        },
        index=datos.index,
    )

    return resultados
