# Pipeline de Ingesta y Limpieza de Datos

## Descripción del proyecto

Este proyecto implementa un pipeline ETL (Extract, Transform, Load) desarrollado en Python utilizando Pandas y PyArrow.

El objetivo es realizar la ingesta de datos desde un archivo CSV, aplicar procesos de limpieza y transformación, y generar un archivo optimizado en formato Parquet.

## Estructura del proyecto

```text
Pipeline-Ingesta-Limpieza/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── extraccion.py
│   ├── transformacion.py
│   └── carga.py
├── data/
│   └── datos_ingesta.csv
└── output/
    └── datos_limpios.parquet
```

## Tecnologías utilizadas

- Python
- Pandas
- PyArrow
- CSV
- Parquet

## Funcionamiento del pipeline

El proceso se divide en tres etapas:

### 1. Extracción

- Lectura del archivo CSV.
- Definición de tipos de datos.
- Conversión de fechas.
- Validación de existencia del archivo de entrada.

### 2. Transformación

- Normalización de nombres de columnas.
- Detección y eliminación de registros duplicados.
- Tratamiento de valores nulos.
- Imputación de valores faltantes en el monto mediante la mediana.
- Reemplazo de puntos de fidelidad faltantes por cero.
- Asignación de la categoría "Sin categoría" cuando no existe información.

### 3. Carga

- Exportación de los datos procesados a formato Parquet.
- Uso de PyArrow como motor de escritura.
- Compresión Snappy.
- Creación automática del directorio de salida.

## Instalación

Clonar el repositorio y ejecutar:

```bash
py -m pip install -r requirements.txt
```

## Ejecución

Desde la carpeta principal del proyecto:

```bash
py main.py
```

El pipeline generará el siguiente archivo:

```text
output/datos_limpios.parquet
```

## Resultados obtenidos

El conjunto de datos de prueba contiene 14 registros iniciales.

Luego de ejecutar el proceso:

- Registros iniciales: 14.
- Registros duplicados eliminados: 1.
- Registros finales: 13.
- Valores nulos restantes: 0.

Se verificó la lectura del archivo Parquet generado y la conservación de los tipos de datos.

## Consideraciones técnicas

Se utilizó un conjunto de datos simulado para demostrar el funcionamiento del proceso ETL.

El formato Parquet permite almacenar datos en formato columnar, facilitando su lectura y procesamiento en tareas de análisis de datos.