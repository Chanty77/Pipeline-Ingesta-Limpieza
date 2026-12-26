
import pandas as pd
from pathlib import Path


def extraer_datos(ruta_archivo):
    """
    Lee el archivo CSV y devuelve un DataFrame.
    """

    try:
        df = pd.read_csv(
            ruta_archivo,
            dtype={
                "id_transaccion": "Int32",
                "categoria": "category",
                "puntos_fidelidad": "Int32"
            },
            parse_dates=["fecha"]
        )

        print("Extracción realizada correctamente.")
        print("Registros obtenidos:", len(df))

        return df

    except FileNotFoundError:
        print("Error: No se encontró el archivo:", ruta_archivo)
        raise
