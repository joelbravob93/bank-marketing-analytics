# Bank Marketing & Customer Analytics

<p align="center">
  <strong>Análisis de clientes · Campañas bancarias · Machine Learning</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white" alt="Pandas">
  <img src="https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite&logoColor=white" alt="SQLite">
  <img src="https://img.shields.io/badge/Scikit--learn-Machine%20Learning-F7931E?logo=scikitlearn&logoColor=white" alt="Scikit-learn">
  <img src="https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white" alt="Jupyter">
</p>

Proyecto de análisis de datos y Machine Learning desarrollado a partir del conjunto de datos **Bank Marketing**. Su objetivo es analizar el comportamiento de los clientes frente a campañas de marketing telefónico y desarrollar un modelo predictivo que estime la probabilidad de suscripción a un depósito a plazo.

El proyecto integra distintas etapas del ciclo de análisis de datos: extracción, transformación y carga (ETL), análisis exploratorio (EDA), consultas mediante SQL, visualización e interpretación de resultados y desarrollo de un modelo de clasificación.

La finalidad es transformar los datos en información útil para comprender el comportamiento de los clientes y apoyar la toma de decisiones en futuras campañas de marketing.

---

## 🎯 Objetivos

- Explorar y comprender las características de los clientes y las campañas de marketing.
- Identificar patrones y diferencias en las tasas de aceptación del depósito a plazo.
- Preparar y transformar los datos para su análisis y modelamiento.
- Desarrollar un modelo de clasificación que estime la probabilidad de suscripción.
- Evaluar el desempeño del modelo mediante métricas de clasificación.
- Generar información que pueda apoyar la segmentación de clientes y la planificación de campañas.

## 📊 Dataset

Se utilizó el conjunto de datos **Bank Marketing**, compuesto por:

- **45.211 registros**.
- **17 variables originales**.
- Variables relacionadas con características personales, situación financiera, antecedentes de contacto y resultados de campañas.

La variable objetivo es `y`, que indica si el cliente aceptó la suscripción al depósito a plazo:

| Resultado        | Registros | Porcentaje |
| ---------------- | --------: | ---------: |
| No aceptó (`no`) |    39.922 |    88,30 % |
| Aceptó (`yes`)   |     5.289 |    11,70 % |

La distribución evidencia un desequilibrio entre las clases, aspecto considerado durante el desarrollo y evaluación del modelo.

## 🛠️ Tecnologías y herramientas

| Tecnología               | Uso en el proyecto                                         |
| ------------------------ | ---------------------------------------------------------- |
| **Python**               | Desarrollo y procesamiento de datos                        |
| **Pandas y NumPy**       | Manipulación y análisis de información                     |
| **Matplotlib y Seaborn** | Visualización de datos                                     |
| **SQLite**               | Almacenamiento y consultas de datos                        |
| **Scikit-learn**         | Preparación de datos, construcción y evaluación del modelo |
| **Joblib**               | Exportación y carga del modelo entrenado                   |
| **Jupyter Notebook**     | Desarrollo y documentación de las etapas                   |

## 🔄 Flujo de trabajo

El proyecto sigue un flujo que conecta la preparación de datos con el análisis y la generación de predicciones:

```mermaid
flowchart TD
    A[Dataset Bank Marketing] --> B[ETL: revisión y transformación]
    B --> C[Almacenamiento en SQLite y CSV]
    C --> D[Análisis exploratorio EDA]
    D --> E[Selección y preparación de variables]
    E --> F[Modelo Random Forest]
    F --> G[Evaluación del modelo]
    G --> H[Exportación con Joblib]
    H --> I[Módulo predict.py]
    I --> J[Predicciones para nuevos registros]
```

## 🔍 Desarrollo del proyecto

### 1. ETL – Extracción, transformación y carga

Se realizó el proceso de preparación de los datos, considerando la revisión de registros, estructura de variables y adecuación de la información para su posterior análisis.

Los datos procesados fueron almacenados en una base de datos SQLite, facilitando su consulta y reutilización durante las siguientes etapas. También se conservó una versión en formato CSV.

### 2. Análisis exploratorio de datos (EDA)

Se desarrolló un análisis exploratorio para comprender la distribución de las variables e identificar relaciones entre las características de los clientes y la aceptación del depósito a plazo.

Se utilizaron estadísticas descriptivas, tablas de frecuencia, comparaciones porcentuales y visualizaciones para examinar el comportamiento de los registros.

#### Principales hallazgos y oportunidades de análisis

**1. Distribución de la variable objetivo**

El 88,30 % de los registros corresponde a clientes que no aceptaron la propuesta, mientras que el 11,70 % sí aceptó el depósito a plazo.

Este desequilibrio es relevante para el modelamiento, ya que la evaluación debe considerar la capacidad de identificar correctamente a los clientes que aceptan la propuesta y no solamente la exactitud general del modelo.

**2. Características financieras de los clientes**

Se observaron diferencias en las tasas de aceptación según la situación crediticia:

- Clientes sin préstamo hipotecario: **16,70 %** de aceptación.
- Clientes con préstamo hipotecario: **7,70 %**.
- Clientes sin préstamo personal: **12,66 %**.
- Clientes con préstamo personal: **6,68 %**.

Estos resultados permiten identificar diferencias de comportamiento entre los grupos y aportan información para profundizar en la segmentación de clientes.

**3. Ocupación y comportamiento de suscripción**

Las ocupaciones con mayor tasa de aceptación fueron:

| Ocupación    | Tasa de aceptación |
| ------------ | -----------------: |
| `student`    |            28,68 % |
| `retired`    |            22,79 % |
| `unemployed` |            15,50 % |

En contraste, la categoría `blue-collar`, que concentra la mayor cantidad de registros, presenta una tasa de aceptación del **7,27 %**.

Esto evidencia que los segmentos con mayor volumen de clientes no necesariamente son los que presentan una mayor proporción de aceptación.

**4. Medio y temporalidad del contacto**

El contacto mediante celular presenta una tasa de aceptación del **14,92 %**, mientras que el teléfono convencional alcanza el **13,42 %**.

También se identificaron diferencias según el mes de contacto. Mayo concentra la mayor cantidad de registros, pero presenta una aceptación del **6,72 %**. En cambio, marzo alcanza un **51,99 %**, aunque cuenta con una cantidad considerablemente menor de observaciones.

Este resultado demuestra la importancia de analizar tanto el volumen de registros como las tasas de aceptación, considerando además el tamaño de cada grupo.

**5. Cantidad de contactos durante la campaña**

Los registros con un contacto durante la campaña presentan una tasa de aceptación del **14,60 %**, mientras que aquellos con cuatro contactos alcanzan el **9,00 %**.

Se observa una tendencia general a la disminución de la aceptación conforme aumenta la cantidad de contactos. Esto sugiere que una mayor frecuencia de contacto no necesariamente se traduce en mejores resultados.

**6. Antecedentes de campañas anteriores**

Los registros con contactos previos presentan una tasa de aceptación del **23,07 %**, frente al **9,16 %** de aquellos sin antecedentes de contacto.

Destaca especialmente el resultado de las campañas anteriores: los registros clasificados como `success` alcanzan una tasa de aceptación del **64,73 %** en la campaña actual.

Este hallazgo muestra el valor analítico de los antecedentes de campañas para comprender el comportamiento de suscripción.

**7. Duración de las llamadas**

Los registros que aceptaron el depósito a plazo presentan una duración media de llamada de **537,29 segundos**, mientras que aquellos que no aceptaron registran una media de **221,18 segundos**.

Aunque esta diferencia resulta relevante desde el análisis descriptivo, la variable `duration` fue excluida del modelo predictivo principal, ya que su valor solo se conoce una vez finalizada la llamada. Su utilización podría generar fuga de información (_data leakage_).

#### Interpretación general del análisis

Los resultados permiten identificar diferencias en el comportamiento de suscripción según las características financieras, ocupacionales y los antecedentes de contacto de los clientes.

Desde una perspectiva de Analytics/BI, estos hallazgos pueden orientar el análisis de segmentos, la evaluación de campañas y la identificación de grupos que presentan distintas tasas de aceptación. Se trata de asociaciones observadas en los datos y no de relaciones causales.

### 3. Preparación de datos y modelamiento

Para el modelo predictivo se utilizaron **11 variables explicativas**:

```text
age, job, marital, education, default, balance,
housing, loan, pdays, previous, poutcome
```

Se excluyeron las variables `contact`, `day`, `month`, `duration`, `campaign` y `y` del conjunto de predictores, considerando el enfoque definido para la predicción y evitando utilizar información que no estaría disponible en el escenario planteado.

La variable objetivo fue codificada como:

- `no` = 0
- `yes` = 1

Se construyó un pipeline de procesamiento y clasificación utilizando Scikit-learn.

### 4. Modelo de Machine Learning

Se implementó un modelo **Random Forest Classifier**, configurado con los siguientes parámetros:

| Parámetro          |      Valor |
| ------------------ | ---------: |
| `n_estimators`     |        300 |
| `max_depth`        |         10 |
| `min_samples_leaf` |          5 |
| `class_weight`     | `balanced` |
| `random_state`     |         42 |
| `n_jobs`           |         -1 |

Se utilizó una estrategia de división de datos en entrenamiento, validación y prueba, manteniendo la proporción de las clases mediante estratificación.

### 5. Evaluación del modelo

El desempeño se evaluó mediante métricas de clasificación, considerando especialmente la identificación de clientes que aceptaron el depósito a plazo.

**Resultados obtenidos en el conjunto de prueba:**

| Métrica   | Resultado |
| --------- | --------: |
| Accuracy  |    0,7871 |
| Precision |    0,2851 |
| Recall    |    0,5435 |
| F1-score  |    0,3740 |
| ROC-AUC   |    0,7381 |

#### Lectura de los resultados

- **Accuracy (78,71 %):** proporción total de predicciones correctas.
- **Precision (28,51 %):** proporción de predicciones positivas que efectivamente correspondieron a clientes que aceptaron.
- **Recall (54,35 %):** el modelo identificó aproximadamente el 54,35 % de los registros que efectivamente aceptaron la propuesta.
- **F1-score (37,40 %):** combina Precision y Recall en una sola medida.
- **ROC-AUC (0,7381):** refleja la capacidad del modelo para distinguir entre ambas clases a través de distintos umbrales.

La precisión de 28,51 % indica que todavía existe una proporción importante de falsos positivos. Por ello, los resultados deben interpretarse considerando el desequilibrio de clases y el objetivo de negocio, especialmente el equilibrio entre identificar potenciales clientes y evitar contactos innecesarios.

### 6. Exportación y reutilización del modelo

El modelo entrenado fue exportado mediante Joblib para permitir su reutilización sin necesidad de repetir el proceso de entrenamiento.

Además, se desarrolló el módulo `predict.py`, que permite:

- Cargar el modelo previamente entrenado.
- Recibir nuevos registros de clientes.
- Validar que las columnas de entrada coincidan con las esperadas.
- Generar predicciones de clasificación.
- Obtener probabilidades estimadas para ambas categorías.

Se realizaron pruebas para verificar el funcionamiento del módulo, incluyendo la detección de columnas faltantes, columnas adicionales y cambios en el orden de las variables.

## 📁 Estructura del proyecto

```text
bank-marketing-analytics/
│
├── data/
│   └── processed/
│       ├── bank_marketing.db
│       └── bank_marketing_clean.csv
│
├── models/
│   └── random_forest_banking_marketing.joblib
│
├── notebooks/
│   ├── 01_etl.ipynb
│   ├── 02_eda.ipynb
│   ├── 03_modelo.ipynb
│   └── 04_validacion_modelo.ipynb
│
├── predict.py
├── test_predict.py
├── requirements.txt
└── README.md
```

**Datos procesados:** los datos se encuentran disponibles en formato CSV y SQLite. La base de datos `bank_marketing.db` es la utilizada por el flujo actual de verificación y pruebas del proyecto. El archivo `bank_marketing_clean.csv` también se conserva dentro de la carpeta de datos procesados.

## 🚀 Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/joelbravob93/bank-marketing-analytics.git
cd bank-marketing-analytics
```

### 2. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 3. Ejecutar las pruebas del módulo predictivo

```bash
py test_predict.py
```

### 4. Utilizar el módulo de predicción

El módulo `predict.py` permite generar predicciones a partir de un DataFrame de Pandas que contenga las 11 variables esperadas por el modelo.

**Ejemplo:**

```python
import pandas as pd
from predict import predecir_clientes

datos = pd.DataFrame([
    {
        "age": 35,
        "job": "management",
        "marital": "married",
        "education": "tertiary",
        "default": "no",
        "balance": 1500,
        "housing": "yes",
        "loan": "no",
        "pdays": -1,
        "previous": 0,
        "poutcome": "unknown"
    }
])

resultado = predecir_clientes(datos)
print(resultado)
```

## 💡 Conclusiones

El desarrollo de este proyecto permitió integrar herramientas de análisis de datos, SQL, visualización y Machine Learning para estudiar el comportamiento de los clientes frente a campañas de marketing telefónico.

El análisis exploratorio permitió identificar patrones relevantes, especialmente en relación con los antecedentes de campañas anteriores, las características financieras y la frecuencia de contacto. Estos resultados aportan una perspectiva de negocio que complementa el desarrollo del modelo predictivo.

Por otra parte, la implementación del modelo Random Forest permitió estimar la probabilidad de suscripción al depósito a plazo y evaluar su capacidad para identificar clientes potenciales.

En conjunto, el proyecto demuestra un flujo de trabajo que combina **Data Analytics, Business Intelligence y Machine Learning**, desde la preparación y exploración de los datos hasta la generación de predicciones reutilizables.

## ⚠️ Consideraciones y limitaciones

- Las tasas y patrones descritos corresponden al conjunto de datos analizado y no representan relaciones causales.
- Los resultados del modelo corresponden a la evaluación realizada con los datos disponibles y no garantizan el mismo desempeño en nuevos escenarios.
- La variable `duration` se conserva para el análisis exploratorio, pero se excluye del modelo predictivo principal para evitar fuga de información.
- Las predicciones deben utilizarse como apoyo analítico y no como una decisión automática sobre los clientes.
