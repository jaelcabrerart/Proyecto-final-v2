Proyecto final para la materia Programación III

Consta de un sistema de clasificación basado en redes neuronales para determinar la potabilidad del agua. El programa procesa un dataset proveniente de lecturas de sensores de calidad hídrica (evaluando variables como sulfatos, sólidos y carbono orgánico). Utilizando este conjunto de datos, el sistema entrena un modelo de aprendizaje automático capaz de analizar las métricas en conjunto y emitir una predicción precisa sobre si el agua es segura para su consumo.

Requerimientos especiales del sistema:

- Se requiere, rigurosamente, la versión 3.11.0 de python

Pasos para ejecutar el sistema:
1.- Crear entorno virtual con el siguiente comando: py -3.11 -m venv ./tfvenv

2.- Activar el entorno virtual con la instrucción source tf-venv/Scripts/activate

3.- Instala las dependencias que se encuentran en
 el archivo requirements.txt con el comando: pip install -r requirements.txt