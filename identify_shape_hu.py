import cv2
import numpy as np

HU_DB = {
    "rectangulo": np.array([0.18, 0.005, 0.00022, 0.00010, 0.000001, 0.00003, 0.00000001]),
    "cilindro":   np.array([0.16, 0.002, 0.00015, 0.00007, 0.0000005, 0.00002, 0.000000005]),
    "triangulo":  np.array([0.21, 0.008, 0.00030, 0.00013, 0.000002, 0.00006, 0.00000003])
}

def compute_hu(mask):
    # Encuentra el mayor contorno en la máscara
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return None
    cnt = max(contours, key=cv2.contourArea)
    moments = cv2.moments(cnt)
    hu = cv2.HuMoments(moments).flatten()
    # Para robustez, se convierte a log-escala
    hu_log = -np.sign(hu) * np.log10(np.abs(hu) + 1e-10)
    return hu_log

def match_shape(hu_vec, hu_db=HU_DB):
    if hu_vec is None:
        return "desconocido", 0
    best_name = "desconocido"
    best_score = float('inf')
    for name, ref in hu_db.items():
        
        ref_log = -np.sign(ref) * np.log10(np.abs(ref) + 1e-10)
        dist = np.linalg.norm(hu_vec - ref_log)
        if dist < best_score:
            best_score = dist
            best_name = name
    
    porcentaje = max(0, 100 - best_score * 20)
    return best_name, porcentaje


def main():
    import detect_color_test  
    cap = cv2.VideoCapture(1)
    if not cap.isOpened():
        print("No se pudo abrir la cámara.")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        color, mask, cx, cy, detected = detect_color_test.detect_color(frame)
        forma, porc = "desconocido", 0
        if detected:
            hu = compute_hu(mask)
            forma, porc = match_shape(hu)
        out = frame.copy()
        if detected:
            cv2.circle(out, (cx, cy), 10, (0, 0, 255), 2)
            texto = f"{color} | {forma} ({porc:.1f}%)"
            cv2.putText(out, texto, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)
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