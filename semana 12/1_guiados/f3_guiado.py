"""FILTRO 3 · GUIADO — Filtrar con UNA condición

PASOS
  1. Importe pandas y cargue el CSV en datos.
  2. Muestre la condición datos["Año"] >= 2010 sola. Observe: salen True y False.
  3. Use esa condición dentro de datos[...] y guárdela en desde_2010.
  4. Guarde en muchos_nacimientos los años con más de 80000 nacimientos.
  5. Muestre ambas tablas y cuántas filas tiene cada una.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py g3
"""

# Escriba TODO su código debajo de esta línea
import pandas as pd 

from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(RUTA) #Aqui leemos el archivo CSV y lo guardamos en la variable datos


filtro = datos["Año"] >= 2010#guardamos en filtro la condición de que el año sea mayor o igual a 2010
desde_2010 = datos[filtro]#guardamos en desde_2010 la tabla filtrada con la condición de que el año sea mayor o igual a 2010 
filtro = datos["Nacimientos"] > 80000#guardamos en filtro la condición de que los nacimientos sean mayores a 80000
muchos_nacimientos = datos[filtro]#guardamos en muchos_nacimientos la tabla filtrada con la condición de que los nacimientos sean mayores a 80000

print("tabla desde 2010:\n",desde_2010)
print("cantidad de filas desde 2010:",len(desde_2010))
print("tabla con muchos nacimientos:\n",muchos_nacimientos)
print("cantidad de filas con muchos nacimientos:",len(muchos_nacimientos))  
