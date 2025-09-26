import cv2
import numpy as np
from skimage import morphology

def detect_color(img_bgr):
    # 1. Convertir a escala de grises
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    # 2. Umbral fijo
    _, mask = cv2.threshold(gray, 110, 255, cv2.THRESH_BINARY_INV)

    # 3. Eliminar bordes (10 px)
    mask[:, :10] = 0
    mask[:, -11:] = 0
    mask[:10, :] = 0
    mask[-11:, :] = 0

    # 4. Eliminar objetos pequeños
    mask_bool = mask.astype(bool)
    mask_bool = morphology.remove_small_objects(mask_bool, min_size=500)
    mask = (mask_bool * 255).astype(np.uint8)

    # 5. Encontrar contornos y buscar centroide
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    detected = False
    cx = cy = 0

    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area < 500:
            continue
        M = cv2.moments(cnt)
        if M["m00"] == 0:
            continue
        cx = int(M["m10"] / M["m00"])
        cy = int(M["m01"] / M["m00"])
        detected = True
        break

    color_name = "No definido"
    if detected:
        hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
        # Ventana 3x3 alrededor del centroide
        x0 = max(cx - 1, 0)
        y0 = max(cy - 1, 0)
        x1 = min(cx + 2, img_bgr.shape[1])
        y1 = min(cy + 2, img_bgr.shape[0])
        window = hsv[y0:y1, x0:x1]
        H = window[:, :, 0].mean() / 179.0
        S = window[:, :, 1].mean() / 255.0
        V = window[:, :, 2].mean() / 255.0

        if V < 0.2:
            color_name = "Negro"
        elif H < 0.05 or H > 0.75:
            color_name = "Rojo"
        elif 0.25 <= H < 0.60:
            color_name = "Verde"
        else:
            color_name = "Otro"

    return color_name, mask, cx, cy, detected

def main():
    cap = cv2.VideoCapture(1)
    if not cap.isOpened():
        print("No se pudo abrir la cámara.")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        color, mask, cx, cy, detected = detect_color(frame)
        out = frame.copy()
        if detected:
            cv2.circle(out, (cx, cy), 10, (0, 0, 255), 2)
            cv2.putText(out, color, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)
        else:
            cv2.putText(out, "Sin objeto", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)

        cv2.imshow("Vista", out)
        cv2.imshow("Mascara", mask)
        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()