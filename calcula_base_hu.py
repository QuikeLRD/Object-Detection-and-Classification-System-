import cv2
import numpy as np
import scipy.io
import os
from momentos_hu_custom import calcular_momentos_hu

nombre_clase = "Cuadrados"  # clase a procesar
directorio = f"BaseIMA/{nombre_clase}"
archivos = sorted([f for f in os.listdir(directorio) if f.endswith('.jpg')])

hu_momentos = []

for archivo in archivos:
    ruta = os.path.join(directorio, archivo)
    img = cv2.imread(ruta)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # Umbral 
    binaria = (gray < 110).astype(np.float64)
    # Calcula momentos HU sobre binaria
    momentos = calcular_momentos_hu(binaria)
    hu_momentos.append(momentos)
    print(f"{archivo}: {momentos}")

hu_momentos = np.array(hu_momentos)  # Nx7, cada fila es una muestra

# Guarda en BaseHU con el nombre de la clase en singular
nombre_variable = nombre_clase[:-1].lower() if nombre_clase.endswith('s') else nombre_clase.lower()
scipy.io.savemat(f"BaseHU/{nombre_variable}.mat", {nombre_variable: hu_momentos})
print(f"Guardado: BaseHU/{nombre_variable}.mat")