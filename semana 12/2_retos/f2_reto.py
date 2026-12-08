"""FILTRO 2 · RETO — Las defunciones
Cargue el CSV en datos y cree:

  tabla_defunciones      tabla con las columnas "Año" y "Defunciones"
  total_defunciones      suma de todas las defunciones
  promedio_defunciones   promedio
  max_defunciones        valor más alto
  min_defunciones        valor más bajo

Muestre los resultados con un mensaje claro para cada uno.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r2
"""

# Escriba TODO su código debajo de esta línea
import pandas as pd 

from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(RUTA) #Aqui leemos el archivo CSV y lo guardamos en la variable datos

filtro = ["Año", "Defunciones"]#guardamos en filtro las columnas "Año" y "Defunciones"
tabla_defunciones = datos[filtro]#guardamos en tabla_defunciones la tabla filtrada
total_defunciones = tabla_defunciones["Defunciones"].sum()#guardamos en total_defunciones la suma de todas las defunciones
promedio_defunciones = tabla_defunciones["Defunciones"].mean()#guardamos en promedio_defunciones el promedio de defunciones
max_defunciones = tabla_defunciones["Defunciones"].max()#guardamos en max_defunciones el valor más alto de defunciones
min_defunciones = tabla_defunciones["Defunciones"].min()#guardamos en min_defunciones el valor más bajo de defunciones 

print("tabla Ano y Defunciones:\n", tabla_defunciones)
print(f"total de defunciones: {total_defunciones}")
print(f"promedio de defunciones: {promedio_defunciones:.2f}")
print(f"máximo de defunciones: {max_defunciones}")
print(f"mínimo de defunciones: {min_defunciones}")  