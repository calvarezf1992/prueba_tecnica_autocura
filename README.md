# prueba_tecnica_autocura
Este repositorio contiene la documentación del desarrollo de la prueba técnica en Bancolombia para el cargo de Científico de datos.

## Descripcion

El presente repositorio aborda un modelo de clasificacion binaria denominado Modelo de predicción de Auto-Cura, cuyo objetivo es estimar la probabilidad de que un cliente “normalice” su cartera (pague su obligación en mora antes de 15 dias calendario posterior a la fecha de vencimiento) sin necesidad de realizar gestión ya sea comercial o digital a través de sms o email.

**Descripcion Archivos con Solucion del caso de negocio**

- *Documentacion solucion Modelo Auto-Cura.pdf* -> este archivo contiene una descripcion del caso de negocio, definicion de variables objetivos, descripcion corta de los analisis descriptivos y finalmente como se estructuro la solucion

- *Base_prueba_evaluado.csv* contine el resultado final de la ejecucion del modelo seleccionado para la solucion de este caso de negocio con la probabildidad

**Ejecucion de la solución**

Se trabajo sobre el archivo *00. Analisis de Variables y modelado.ipynb* el cual contiene análisis descriptivos, preprocesamiento y transformación de las variables del dataset, analisis de modelos y selección de modelo final se encuentran en el notebook.

Adicional se implementó un pipeline modular que incluye (carpeta src):

1. Lectura de datos  
2. Transformación y codificación  
3. Estandarización de variables numéricas  
4. Predicción utilizando modelo serializado (.pkl)  

El modelo es cargado desde un archivo modelo_extratrees.pkl que contiene:
- Modelo entrenado  
- Estructura de variables utilizada

 El resultado final corresponde al dataset original con la adición de una nueva columna:

- probabilidad: Probabilidad estimada de auto-cura
  
