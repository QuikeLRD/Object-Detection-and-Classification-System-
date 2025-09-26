import cv2
import numpy as np
import scipy.io
import os

nombre_clase = "Cilindros"
directorio = f"BaseIMA/{nombre_clase}"
firma_dir = f"BaseFirma/{nombre_clase}"
os.makedirs(firma_dir, exist_ok=True)
archivos = sorted([f for f in os.listdir(directorio) if f.endswith('.jpg')])

for idx, archivo in enumerate(archivos):
    ruta = os.path.join(directorio, archivo)
    img = cv2.imread(ruta)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    binaria = (gray < 110).astype(np.uint8)

    # Contorno más grande
    contours, _ = cv2.findContours(binaria, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    if not contours:
        print(f"No se encontró contorno en {archivo}")
        continue
    cnt = max(contours, key=cv2.contourArea)

    # Centroide
    M = cv2.moments(cnt)
    cx = int(M['m10']/M['m00'])
    cy = int(M['m01']/M['m00'])

    # Firma: distancia del centroide a cada punto del contorno
    dis = [np.sqrt((cx-x[0][0])**2 + (cy-x[0][1])**2) for x in cnt]

    # Guardar
    scipy.io.savemat(os.path.join(firma_dir, f"{idx}.mat"), {'dis': np.array(dis)})
    print(f"Firma guardada: {firma_dir}/{idx}.mat")