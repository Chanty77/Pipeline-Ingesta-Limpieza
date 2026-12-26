
from pathlib import Path

from src.extraccion import extraer_datos
from src.transformacion import transformar_datos
from src.carga import cargar_datos


# Directorio principal del proyecto
BASE_DIR = Path(__file__).resolve().parent

# Rutas de entrada y salida
RUTA_ENTRADA = BASE_DIR / "data" / "datos_ingesta.csv"
RUTA_SALIDA = BASE_DIR / "output" / "datos_limpios.parquet"


def ejecutar_pipeline():

    print("\nINICIANDO PIPELINE ETL")
    print("----------------------")

    # 1. Extracción
    datos = extraer_datos(RUTA_ENTRADA)

    # 2. Transformación
    datos_limpios = transformar_datos(datos)

    # 3. Carga
    cargar_datos(datos_limpios, RUTA_SALIDA)

    print("\nPIPELINE FINALIZADO CORRECTAMENTE")


if __name__ == "__main__":
    ejecutar_pipeline()
