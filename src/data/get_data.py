"""
Este modulo permite leer los datos de entrada para el modelo
"""

import pandas as pd

def leer_datos(ruta_archivo):
    """
    esta funcion lee una base de datos desde un archivo CSV.

    Args:
        ruta_archivo (str): Ruta del archivo CSV.

    Returns:
        pd.DataFrame: DataFrame con los datos cargados.
    """
    try:
        df = pd.read_csv(ruta_archivo)
        print(f"Datos cargados correctamente. Shape: {df.shape}")
        return df

    except FileNotFoundError:
        print("Error: el archivo no existe en la ruta especificada.")
        return None

    except Exception as e:
        print(f"Error al leer el archivo: {e}")
        return None