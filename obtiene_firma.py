import numpy as np
import cv2
import scipy.io
import os

def obtener_firma(mask):
    # Encuentra contorno más grande
    contours, _ = cv2.findContours(mask.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    if not contours:
        return None
    cnt = max(contours, key=cv2.contourArea)
    # Centroide
    M = cv2.moments(cnt)
    if M['m00'] == 0:
        return None
    cx = int(M['m10']/M['m00'])
    cy = int(M['m01']/M['m00'])
    # Firma: distancia del centroide a cada punto del contorno
    firma = np.array([np.sqrt((cx-p[0][0])**2 + (cy-p[0][1])**2) for p in cnt])
    return firma