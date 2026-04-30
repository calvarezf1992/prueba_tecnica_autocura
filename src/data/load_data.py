"""
Este modulo permite cargar los datos de salida del modelo
"""

import pandas as pd

def exportar_csv(df, ruta_salida, index=False, encoding='utf-8-sig'):
    """
    Exporta un DataFrame a CSV manteniendo el formato.

    Args:
        df (pd.DataFrame): DataFrame final (con predicciones)
        ruta_salida (str): ruta donde guardar el archivo
        index (bool): si incluir índice (default: False)
        encoding (str): encoding del archivo (default: utf-8-sig para Excel)

    Returns:
        None
    """
    try:
        df.to_csv(ruta_salida, index=index, encoding=encoding)

        print("Archivo exportado correctamente")
        print(f"Ruta: {ruta_salida}")
        print(f"Shape: {df.shape}")

    except Exception as e:
        print(f"Error al exportar CSV: {e}")