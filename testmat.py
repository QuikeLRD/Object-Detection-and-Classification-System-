import scipy.io
from momentos_hu_custom import calcular_momentos_hu
import cv2

img = cv2.imread('imagen_prueba.png', 0) 
momentos_img = calcular_momentos_hu(img)
print("Momentos imagen:", momentos_img)

data = scipy.io.loadmat('BaseHU/rectangulos.mat')
momentos_base = data['rectangulos']
print("Momentos base:", momentos_base)      