import scipy.io
import numpy as np
import os
from obtiene_firma import obtener_firma

def identificar_por_firma(mask, ruta_firmas, THRESH_RATIO=0.4):
    firma = obtener_firma(mask)
    if firma is None:
        return "sin firma", 0

    archivos = [f for f in os.listdir(ruta_firmas) if f.endswith('.mat')]
    mejor_dist = float('inf')
    for archivo in archivos:
        datos = scipy.io.loadmat(os.path.join(ruta_firmas, archivo))
        base_firma = np.array(datos['dis']).flatten()
        min_len = min(len(firma), len(base_firma))
        if min_len < 10:
            continue
        firma_res = np.interp(np.linspace(0, len(firma), min_len, endpoint=False), np.arange(len(firma)), firma)
        base_res = np.interp(np.linspace(0, len(base_firma), min_len, endpoint=False), np.arange(len(base_firma)), base_firma)
        dist = np.linalg.norm(firma_res - base_res)
        print(f"[DEBUG] Distancia a {archivo}: {dist}, media firma: {np.mean(firma_res):.2f}")
        if dist < mejor_dist:
            mejor_dist = dist

    print(f"[DEBUG] Mejor distancia: {mejor_dist}, umbral: {THRESH_RATIO * np.mean(firma):.2f}")
    if mejor_dist < THRESH_RATIO * np.mean(firma):
        return "en buen estado", max(0, 100 - mejor_dist * 100)
    else:
        return "dañado", max(0, 100 - mejor_dist * 100)