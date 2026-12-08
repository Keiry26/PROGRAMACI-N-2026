"""FILTRO 3 · RETO — Su propio año
Cargue el CSV en datos y cree:

  MI_ANIO              su año de nacimiento (número entre 1950 y 2024)
  desde_mi_anio        registros desde MI_ANIO en adelante (incluido)
  muchas_defunciones   registros con más de 25000 defunciones
  registro_2020        el registro del año 2020

Muestre cada tabla y su cantidad de filas.
RESULTADO ESPERADO: muchas_defunciones tiene 5 filas.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r3
"""

# Escriba TODO su código debajo de esta línea

import pandas as pd 

from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(RUTA) #Aqui leemos el archivo CSV y lo guardamos en la variable datos

mi_anio = 2004 # Cambie este valor a su año de nacimiento
filtro = datos["Año"] >= mi_anio #guardamos en filtro la condición de que el año sea mayor o igual a mi_anio
desde_mi_anio = datos[filtro] #guardamos en desde_mi_anio
filtro = datos["Defunciones"] > 25000 #guardamos en filtro la condición de que las defunciones sean mayores a 25000
muchas_defunciones = datos[filtro] #guardamos en muchas_defunciones
filtro = datos["Año"] == 2004 #guardamos en filtro la condición de que el año sea igual a 2004
registro_2004 = datos[filtro] #guardamos en registro_2004

print("tabla desde mi año:\n",desde_mi_anio)
print("cantidad de filas desde mi año:",len(desde_mi_anio))
print("_____________________________")
print("tabla con muchas defunciones:\n",muchas_defunciones)
print("cantidad de filas con muchas defunciones:",len(muchas_defunciones))
print("_____________________________")
print("registro del año 2004:\n",registro_2004) 
