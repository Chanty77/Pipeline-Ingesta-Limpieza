
from pathlib import Path


def cargar_datos(df, ruta_salida):
    """
    Guarda el DataFrame procesado en formato Parquet.
    """

    ruta_salida = Path(ruta_salida)

    # Crear carpeta de salida si no existe
    ruta_salida.parent.mkdir(parents=True, exist_ok=True)

    # Exportar a Parquet
    df.to_parquet(
        ruta_salida,
        engine="pyarrow",
        index=False,
        compression="snappy"
    )

    print("Carga realizada correctamente.")
    print("Archivo generado:", ruta_salida)
    print("Registros exportados:", len(df))
