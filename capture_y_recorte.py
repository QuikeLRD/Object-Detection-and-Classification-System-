import cv2
import os
import numpy as np

# --- Configuración
nombre_clase = "Cuadrados"  #Nombre figura.
directorio = f"BaseIMA/{nombre_clase}"
os.makedirs(directorio, exist_ok=True)

# --- Captura
cap = cv2.VideoCapture(1)
if not cap.isOpened():
    print("No se pudo abrir la cámara")
    exit()

print("Presiona 's' para guardar imagen, 'q' para salir.")

while True:
    ret, img = cap.read()
    if not ret:
        print("No se pudo leer imagen")
        break

    # Mostrar imagen de cámara
    cv2.imshow("Vista camara", img)

    # Generar y mostrar la máscara binaria
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, mask = cv2.threshold(gray, 110, 255, cv2.THRESH_BINARY_INV)
    cv2.imshow("Mascara binaria", mask)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('s'):  # Guardar imagen
        files = os.listdir(directorio)
        idx = len([f for f in files if f.endswith('.jpg')])
        ruta = os.path.join(directorio, f"{idx}.jpg")
        cv2.imwrite(ruta, img)
        print(f"Imagen guardada: {ruta}")
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()