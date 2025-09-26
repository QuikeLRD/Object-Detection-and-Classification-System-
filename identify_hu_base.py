import numpy as np
import scipy.io
import os
from momentos_hu_custom import calcular_momentos_hu

def load_hu_database_from_mat(rutaBD):
    archivos = [f for f in os.listdir(rutaBD) if f.endswith('.mat')]
    print("[DEBUG] Archivos encontrados en BaseHU:", archivos)
    base = []
    for archivo in archivos:
        datos = scipy.io.loadmat(os.path.join(rutaBD, archivo))
        nombres = [k for k in datos.keys() if not k.startswith('__')]
        print(f"[DEBUG] {archivo} variables:", nombres)
        if nombres:
            momentosBD = np.array(datos[nombres[0]])
            print(f"[DEBUG] {archivo} shape:", momentosBD.shape)
            if momentosBD.shape[1] == 7:
                base.append((archivo.replace('.mat',''), momentosBD))
            else:
                print(f"[DEBUG] {archivo} ignorado por shape {momentosBD.shape}")
    return base

def identificar_hu(mask, rutaBD):
    if np.sum(mask) == 0:
        return "sin_objeto", 0
    mask_bin = (mask > 127).astype(np.float64)
    momentosImagen = calcular_momentos_hu(mask_bin)
    base = load_hu_database_from_mat(rutaBD)
    if not base:  # Si la base está vacía
        return "sin_objeto", 0
    mejorDist = float('inf')
    mejorNombre = ''
    for nombre, momentosBD in base:
        for fila in momentosBD:
            dist = np.sum(np.abs(fila - momentosImagen))
            if dist < mejorDist:
                mejorDist = dist
                mejorNombre = nombre
    porcentajeHU = max(0, 100 - mejorDist * 1000)
    porcentajeHU = round(porcentajeHU, 2)
    return mejorNombre, porcentajeHU