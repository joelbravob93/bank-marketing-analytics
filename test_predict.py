import sqlite3
import pandas as pd

from predict import predecir_clientes

# Conexión con la base de datos
conexion = sqlite3.connect("data/processed/bank_marketing.db")

# Cargar datos
df = pd.read_sql_query("SELECT * FROM bank_marketing", conexion)

conexion.close()

# Seleccionar 5 registros para realizar la prueba
datos = df.drop(columns=["contact", "day", "month", "duration", "campaign", "y"]).head(
    5
)

# Generar predicciones
resultados = predecir_clientes(datos)

print("Resultados de la predicción:")
print(resultados.round(4))


# Prueba de validación: eliminar una columna obligatoria
datos_invalidos = datos.drop(columns=["age"])

try:
    predecir_clientes(datos_invalidos)
except ValueError as error:
    print("\nValidación de datos:")
    print(error)


# Prueba de validación: agregar una columna no esperada
datos_adicionales = datos.copy()
datos_adicionales["columna_extra"] = 100

try:
    predecir_clientes(datos_adicionales)
except ValueError as error:
    print("\nValidación de columnas adicionales:")
    print(error)


# Prueba de validación: cambiar el orden de las columnas
datos_reordenados = datos[datos.columns[::-1]]

resultados_reordenados = predecir_clientes(datos_reordenados)

print("\nPrueba con columnas reordenadas:")
print(resultados_reordenados.round(4))
