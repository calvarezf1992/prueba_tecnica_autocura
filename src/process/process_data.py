
"""
Este modulo contiene funciones y la declaracion de variables para el preprocesamiento del dataset
"""

import joblib

from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import LabelEncoder


#### LISTAMOS COLUMNAS A ELIMINAR #######

col_constante = ['cp_inicial_menos_saldo', 'cp_cuotas_falta', 'cp_nro_cuota', 'cp_valor_inicial', 'cp_cuota_sobre_saldo',
                 'cp_saldo_sobre_inicial', 'cp_esta_cuota_otro', 'cp_porc_valorcuot_ing', 'cp_saldo', 'cp_cuota_sobre_inicial', 
                 'cp_porc_saldo_ing', 'cp_valor_cuota', 'banca_completa', 'segmentoestructural', 'subsegmentoestructural','gsm_mejor_gestion_3m', 'gsm_prom_dias_gest']


col_redundates = ['max_mes_anterior','dh_val_entradas','cpc_sum_proc_deuda','gsm_mejor_gestion','dh_val_salidas', 'pc_vi_no_rotativos_entidad', 'cpc_nro_cuota_tdc', 'pc_transaccional',
                  'pc_gasto_familiar','pc_ingreso_rutina_con_techo','pc_ingreso_por_rutina','pc_ind_ajustado']


####### LISTAMOS VARIABLES QUE APARENTAR SER NUMERICAS PERO SON CATEGORICAS O BOOLEANAS #####


col_categorica = ['mejor_gestion', 'nro_gestiones', 'gestiones_eficaces',  'gestiones_prod', 'cluster_recod']
col_booleana = ['pcons_tarjeta_de_credito', 'pcons_vehiculos_sufi']


######### LISTAMOS LAS VARAIBLES A EXCLUIR DE LA ESTANDARIZACION DE LOS DATOS ########

col_excluir = ['llave', 'anhomes_ciclo', 'y_auto_cura']


############### FUNCIONES DEL MODELO ###########################

# Funion para eliminar las columnas
def eliminar_columnas(df, columnas):
    """
    esta funcion elimina columnas específicas de un DataFrame.

    Args:
        df (pd.DataFrame): DataFrame original.
        columnas (list): Lista de columnas a eliminar.

    Returns:
        pd.DataFrame: DataFrame sin las columnas especificadas.
    """
    try:
        df = df.drop(columns=columnas, errors='ignore')
        return df

    except Exception as e:
        print(f"Error al eliminar columnas: {e}")
        return df

# Funcion para convertir variables numreicas en categoricas
def convertir_numericas_a_categoricas(df, columnas):
    """
    Esta funcion convierte columnas numericas entregaas en una lista a tipo object (categoricas).
    
    Args:
        df: DataFrame original
        columnas: lista de columnas a convertir
    
    Returns:
        DataFrame con columnas convertidas
    """

    df = df.copy()

    for col in columnas:
        if col in df.columns:
            df[col] = df[col].astype('object')
        else:
            print(f"La columna '{col}' no existe en el DataFrame")

    return df


# funcion para estandarizar las variables numericas 

def estandarizar_numericas(df, excluir=None):
    """
    esta funcion toma variables numericas (tpo de datos -> float64 e int64) excluyendo columnas específicas.

    Args:
        df (pd.DataFrame): DataFrame original
        excluir (list): columnas que no se deben escalar (ej: target, llaves, periodos)

    Returns:
        pd.DataFrame: DataFrame con variables numéricas estandarizadas

    """
    if excluir is None:
        excluir = []

    try:
        # 1. Seleccionar variables numericas
        col_numericas = df.select_dtypes(include=['float64', 'int64']).columns

        # 2. filtrar columnas que pueden ser numericas pero no se van a estandarizar
        col_numericas_escalar = [col for col in col_numericas if col not in excluir]

        # 3. Inicializar scaler
        scaler = StandardScaler()

        # 4. Ajustar y transformar
        df[col_numericas_escalar] = scaler.fit_transform(df[col_numericas_escalar])

        print(f"Variables estandarizadas: {len(col_numericas_escalar)}")
        print(f"Shape final: {df.shape}")

        return df

    except Exception as e:
        print(f"Error en estandarización: {e}")
        return df
    
# funcion para estandarizar variables categoricas
    
def aplicar_label_encoding(df, columnas):
    """
    estafuncion utiliza Label-Encoding para estandarizar una lista de columnas categoricas.

    Args:
        df (pd.DataFrame): DataFrame original
        columnas (list): columnas categoricas a transformar

    Returns:
        df (pd.DataFrame): DataFrame transformado
    """
    encoders = {}

    try:
        for col in columnas:
            le = LabelEncoder()
            df[col] = df[col].astype(str)
            df[col] = le.fit_transform(df[col])
            encoders[col] = le

        print(f"Columnas codificadas: {len(columnas)}")
        return df

    except Exception as e:
        print(f"Error en label encoding: {e}")
        return df
    
##### funcion para predecir el modelo 

def predecir_modelo_autocura(df_original, df_modelo, ruta_modelo, columnas_eliminar=['y_auto_cura', 'llave', 'anhomes_ciclo']):
    """
    estafuncion carga un modelo ExtraTreesClassifier desde un .pkl y genera probabilidades  sobre df_modelo,
    devolviendo la data original + probabilidad del modelo autocura.

    Args:
        df_original (pd.DataFrame): datos originales sin transformar
        df_modelo (pd.DataFrame): datos transformados para el modelo
        ruta_modelo (str): ruta del modelo .pkl
        columnas_eliminar (list): columnas a eliminar antes de predecir

    Returns:
        pd.DataFrame
    """

    try:
        data_original = df_original.copy()
        X = df_modelo.copy()

        # 1. Cargar modelo - el modelo esta guardado en un archivo .pkl
        data_model = joblib.load(ruta_modelo)

        if isinstance(data_model, dict):
            modelo = data_model["model"]
            columnas_modelo = data_model.get("columns", None)
        else:
            modelo = data_model
            columnas_modelo = None

        # 2. Eliminar columnas no usadas
        if columnas_eliminar is not None:
            X = X.drop(columns=columnas_eliminar, errors='ignore')

        # 3. Alinear columnas dado que estamos prediciendo con un modelo ya entrenado
        if columnas_modelo is not None:
            X = X.reindex(columns=columnas_modelo, fill_value=0)

        # 4. prediccion
        y_proba = modelo.predict_proba(X)[:, 1]

        # 5. agregar columna de probabiliad 
        data_original['probabilidad'] = y_proba


        print("#######################################################")
        print("prediccion del modelo auto cura realizada correctamente")
        print("#######################################################")
        print(f"Shape final: {data_original.shape}")

        return data_original

    except Exception as e:
        print(f"Error en predicción: {e}")
        return None
    
    
    
##### funcion orquestadora del procesamiento
def ejecutar_pipeline_modelo_calsificacion_autocura(df, ruta_modelo):
    """
    Ejecuta todo el flujo manteniendo los datos originales intactos.

    Returns:
        pd.DataFrame
    """

    try:
        print("Inicio auto-cura")

        # 1. Separar datos
        df_original = df.copy()   # para output
        data = df.copy()          # para modelo

        # 2. Eliminar columnas
        columnas_eliminar_total = col_constante + col_redundates
        data = eliminar_columnas(data, columnas_eliminar_total)

        print("Columnas eliminadas")

        # 3. Convertir a categóricas
        data = convertir_numericas_a_categoricas(data, col_categorica)

        print("Variables convertidas a categóricas")

        # 4. Encoding
        data = aplicar_label_encoding(data, col_categorica)

        print("Encoding aplicado")

        # 5. Estandarización
        data = estandarizar_numericas(data, excluir=col_excluir)

        print("Estandarización aplicada")

        # 6. Predicción (usando ambos dataframes)
        resultado = predecir_modelo_autocura(
            df_original=df_original,
            df_modelo=data,
            ruta_modelo=ruta_modelo,
            columnas_eliminar=['y_auto_cura', 'llave', 'anhomes_ciclo']
        )

        print("Modelo auto-cura ejecutado correctamente")

        return resultado

    except Exception as e:
        print(f"Error en ejecución: {e}")
        return None