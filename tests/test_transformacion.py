import unittest
import pandas as pd

from src.transformacion import transformar_datos


class TestTransformacion(unittest.TestCase):

    def test_limpieza_de_datos(self):

        df = pd.DataFrame({
            "id_transaccion": [1001, 1002, 1002, 1003],
            "fecha": pd.to_datetime([
                "2026-11-01",
                "2026-11-02",
                "2026-11-02",
                "2026-11-03"
            ]),
            "producto": ["Notebook", "Mouse", "Mouse", "Teclado"],
            "categoria": pd.Categorical([
                "Tecnologia", "Accesorios",
                "Accesorios", None
            ]),
            "monto": [100000, 18000, 18000, None],
            "puntos_fidelidad": [100, 18, 18, None]
        })

        resultado = transformar_datos(df)

        # Verificar eliminación de duplicados
        self.assertEqual(len(resultado), 3)

        # Verificar ausencia de valores nulos
        self.assertEqual(resultado.isnull().sum().sum(), 0)

        # Verificar imputación de valores faltantes
        self.assertEqual(resultado["monto"].iloc[2], 59000)
        self.assertEqual(resultado["puntos_fidelidad"].iloc[2], 0)

        # Verificar categoría faltante
        self.assertEqual(
            resultado["categoria"].iloc[2],
            "Sin categoría"
        )


if __name__ == "__main__":
    unittest.main()