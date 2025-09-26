import cv2
import numpy as np
import scipy.io
import os
from obtiene_firma import obtener_firma

nombre_clase = "Cuadrados"
directorio = f"BaseIMA/{nombre_clase}"
firma_dir = f"BaseFirma/{nombre_clase}"
os.makedirs(firma_dir, exist_ok=True)

archivos = sorted([f for f in os.listdir(directorio) if f.endswith('.jpg')])

for idx, archivo in enumerate(archivos):
    ruta = os.path.join(directorio, archivo)
    img = cv2.imread(ruta)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    binaria = (gray < 110).astype(np.uint8)
    firma = obtener_firma(binaria * 255)
    if firma is not None:
        scipy.io.savemat(os.path.join(firma_dir, f"{idx}.mat"), {'dis': firma})
        print(f"Firma guardada: {firma_dir}/{idx}.mat")
    else:
        print(f"No se pudo obtener firma para {archivo}")