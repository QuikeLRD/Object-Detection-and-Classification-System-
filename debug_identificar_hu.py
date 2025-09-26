import numpy as np
import scipy.io
import os
from momentos_hu_custom import calcular_momentos_hu

def load_hu_database_from_mat(rutaBD):
    archivos = [f for f in os.listdir(rutaBD) if f.endswith('.mat')]
    base = []
    for archivo in archivos:
        datos = scipy.io.loadmat(os.path.join(rutaBD, archivo))
        nombres = [k for k in datos.keys() if not k.startswith('__')]
        if nombres:
            momentosBD = np.array(datos[nombres[0]])
            # Solo acepta Nx7
            if momentosBD.shape[1] == 7:
                base.append((archivo.replace('.mat',''), momentosBD))
    return base

def identificar_hu_debug(mask, rutaBD):
    if np.sum(mask) == 0:
        print("Máscara vacía.") 
        return "sin_objeto", 0
    # Asegura binaria 0.0 y 1.0
    mask_bin = (mask > 127).astype(np.float64)
    momentosImagen = calcular_momentos_hu(mask_bin)
    print("\n[DEBUG] Momentos de la imagen actual:")
    print(momentosImagen)
    base = load_hu_database_from_mat(rutaBD)
    for nombre, momentosBD in base:
        print(f"\n[DEBUG] Base {nombre}: {momentosBD.shape} muestras")
        print(momentosBD)
    mejorDist = float('inf')
    mejorNombre = ''
    for nombre, momentosBD in base:
        for fila in momentosBD:
            dist = np.sum(np.abs(fila - momentosImagen))
            print(f"[DEBUG] Distancia a {nombre}: {dist}")
            if dist < mejorDist:
                mejorDist = dist
                mejorNombre = nombre
    porcentajeHU = max(0, 100 - mejorDist * 1000)
    porcentajeHU = round(porcentajeHU, 2)
    print(f"\n[DEBUG] Mejor nombre: {mejorNombre}, mejorDist: {mejorDist}, porcentaje: {porcentajeHU}\n")
    return mejorNombre, porcentajeHU