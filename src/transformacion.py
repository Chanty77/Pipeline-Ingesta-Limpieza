
import pandas as pd


def transformar_datos(df):
    """
    Limpia y transforma el DataFrame:
    - Normaliza nombres de columnas.
    - Elimina registros duplicados.
    - Gestiona valores nulos.
    """

    # 1. Normalizar nombres de columnas
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # 2. Eliminar registros duplicados
    duplicados = df.duplicated(subset=["id_transaccion"]).sum()
    df = df.drop_duplicates(
        subset=["id_transaccion"],
        keep="first"
    )

    # 3. Gestionar valores nulos
    df["monto"] = df["monto"].fillna(df["monto"].median())

    df["puntos_fidelidad"] = (
        df["puntos_fidelidad"].fillna(0)
    )

    df["categoria"] = (
    df["categoria"]
    .cat.add_categories(["Sin categoría"])
    .fillna("Sin categoría")
)

    print("Transformación realizada correctamente.")
    print("Duplicados eliminados:", duplicados)
    print("Valores nulos restantes:", df.isnull().sum().sum())

    return df
