# Pipeline de Ingesta y Limpieza de Datos

## Descripción

Proyecto de ingeniería de datos desarrollado en Python que implementa un proceso ETL (Extract, Transform, Load).

El pipeline permite extraer información desde un archivo CSV, realizar tareas de limpieza y transformación con Pandas y generar un archivo optimizado en formato Parquet mediante PyArrow.

## Tecnologías utilizadas

- Python
- Pandas
- PyArrow
- CSV
- Parquet

## Arquitectura del proyecto

```text
Pipeline-Ingesta-Limpieza/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
├── .vscode/
├── src/
│   ├── __init__.py
│   ├── extraccion.py
│   ├── transformacion.py
│   └── carga.py
├── data/
│   └── datos_ingesta.csv
└── output/ (se genera automáticamente)
    └── datos_limpios.parquet
```

## Proceso ETL

### 1. Extracción

Módulo: `src/extraccion.py`

- Lectura de datos desde un archivo CSV.
- Definición de tipos de datos.
- Conversión de fechas.
- Manejo de errores ante la ausencia del archivo.

### 2. Transformación

Módulo: `src/transformacion.py`

- Normalización de nombres de columnas.
- Detección y eliminación de registros duplicados.
- Imputación de valores faltantes en el monto mediante la mediana.
- Reemplazo de puntos de fidelidad faltantes por cero.
- Asignación de la categoría "Sin categoría" para registros sin información.

### 3. Carga

Módulo: `src/carga.py`

- Exportación de los datos procesados a formato Parquet.
- Utilización de PyArrow como motor de escritura.
- Compresión Snappy.
- Creación automática del directorio de salida.

## Instalación y ejecución

### Requisitos

Tener Python instalado.

### Instalación de dependencias

Desde la carpeta principal del proyecto, ejecutar:

```powershell
py -m pip install -r requirements.txt
```

### Ejecución del pipeline

```powershell
py main.py
```

El proceso generará automáticamente el siguiente archivo:

`output/datos_limpios.parquet`

## Resultados obtenidos

El conjunto de datos de prueba contiene 14 registros iniciales.

Resultados de la ejecución:

| Indicador | Resultado |
|---|---:|
| Registros iniciales | 14 |
| Duplicados eliminados | 1 |
| Registros finales | 13 |
| Valores nulos restantes | 0 |

Se verificó la correcta generación y lectura del archivo Parquet, así como la conservación de los tipos de datos.

## Consideraciones técnicas

- Se utilizó un conjunto de datos simulado con fines educativos.
- La imputación de valores faltantes se realizó mediante criterios definidos para cada columna.
- El formato Parquet permite almacenar información de manera columnar y facilita su procesamiento en tareas de análisis de datos.
- El archivo de salida no se incluye en Git porque se genera nuevamente al ejecutar el pipeline.

## Pruebas automáticas

El proyecto incorpora pruebas unitarias desarrolladas con `unittest`.

Para ejecutar las pruebas:

```powershell
py -m unittest discover -s tests -v

## Autor

**Chanty77**

GitHub: [github.com/Chanty77](https://github.com/Chanty77)