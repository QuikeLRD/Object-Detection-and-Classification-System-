# -*- coding: utf-8 -*-
"""
Created on Fri Sep 26 12:16:00 2025

@author: enriq
"""

import cv2

def main():
    # abre camara
    cap = cv2.VideoCapture(1)
    if not cap.isOpened():
        print("No se pudo abrir la cámara, prueba con otro índice (por ejemplo, 0).")
        return

    print("Presiona ESC para salir.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("No se pudo leer el frame de la cámara.")
            break

        cv2.imshow("Vista de cámara", frame)
        # Salir con ESC (código 27)
        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
    
    