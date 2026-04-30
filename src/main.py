
"""
Este modulo ccntiene la ejecucion del flujo de trabajo de extraccion, preprocesamiento y carga de datos
"""

from data.get_data import leer_datos
from data.load_data import exportar_csv
from process.process_data import ejecutar_pipeline_modelo_calsificacion_autocura

RUTA_BASE_PRUEBA = r"..\Base_prueba.csv"
RUTA_MODELO = "modelo_extratrees.pkl"
RUTA_SALIDA = r"..\Base_prueba_evaluado.csv"

def main():
    try:
        # 1. Leer datos
        df = leer_datos(RUTA_BASE_PRUEBA)
        if df is None:
            print("No se pudieron cargar los datos.")
            return

        # 2. Ejecutar pipeline
        resultado = ejecutar_pipeline_modelo_calsificacion_autocura(
            df=df,
            ruta_modelo=RUTA_MODELO
        )
        if resultado is None:
            print("Error en el pipeline.")
            return

        # 3. Exportar resultados
        exportar_csv(resultado, RUTA_SALIDA)

        print("Proceso finalizado correctamente.")

    except Exception as e:
        print(f"Error en la ejecución: {e}")


if __name__ == "__main__":
    main()