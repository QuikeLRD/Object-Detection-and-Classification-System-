import numpy as np
import cv2
import os
from datetime import datetime
from detect_color_test import detect_color
from identify_hu_base import identificar_hu
from identificar_firma import identificar_por_firma
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, Alignment

EXCEL_FILENAME = "reporte_objetos.xlsx"

def traducir_estado(estado):
    if "buen" in estado:
        return "Estado: bueno"
    elif "dañ" in estado:
        return "Estado: malo"
    elif "sin" in estado:
        return "Estado: desconocido"
    else:
        return f"Estado: {estado}"

def inicializa_excel(nombre_archivo):
    try:
        wb = load_workbook(nombre_archivo)
        ws = wb.active
    except FileNotFoundError:
        wb = Workbook()
        ws = wb.active
        ws.title = "Objetos detectados"
        encabezados = ["No.", "Fecha", "Hora", "Hu", "Color", "Estado", "Confiabilidad Hu", "Lote"]
        ws.append(encabezados)
        for col in range(1, len(encabezados)+1):
            ws.cell(row=1, column=col).font = Font(bold=True)
            ws.cell(row=1, column=col).alignment = Alignment(horizontal='center')
    return wb, ws

def agrega_objeto_excel(no, hu, color, estado, confiabilidad_hu, lote, nombre_archivo=EXCEL_FILENAME):
    wb, ws = inicializa_excel(nombre_archivo)
    ahora = datetime.now()
    fecha = ahora.strftime("%d-%m-%Y")
    hora = ahora.strftime("%H:%M:%S")
    fila = [no, fecha, hora, hu, color, estado, round(confiabilidad_hu,2), lote]
    ws.append(fila)
    wb.save(nombre_archivo)

def main():
    cap = cv2.VideoCapture(1)
    if not cap.isOpened():
        print("No se pudo abrir la cámara.")
        return

    lote_actual = "Lote 1"
    objeto_id = 1
    last_object = None  # Para comparar la última detección
    last_time = datetime.now()

    MIN_SECONDS_BETWEEN_REPORTS = 6 
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        color, mask, cx, cy, detected = detect_color(frame)
        nombreFigura, porcentajeHU = "desconocido", 0
        estado, porcentaje_firma = "sin estado", 0

        if detected:
            nombreFigura, porcentajeHU = identificar_hu(mask, 'BaseHU/')
            ruta_firmas = f'BaseFirma/{nombreFigura.capitalize()}s'
            if os.path.exists(ruta_firmas):
                estado, porcentaje_firma = identificar_por_firma(mask, ruta_firmas)
            else:
                estado, porcentaje_firma = "sin base", 0

        estado_mostrar = traducir_estado(estado)

        if detected:
            texto1 = f"{color} | {nombreFigura} ({porcentajeHU:.1f}%)"
            cv2.circle(frame, (cx, cy), 10, (0, 0, 255), 2)
        else:
            texto1 = f"{color} | sin objeto"
        texto2 = estado_mostrar

        cv2.putText(frame, texto1, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)
        cv2.putText(frame, texto2, (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)
        cv2.imshow("Vista", frame)
        cv2.imshow("Mascara", mask)

        # Lógica para evitar duplicados
        current_object = (nombreFigura, color, estado_mostrar)
        now = datetime.now()
        delta_seconds = (now - last_time).total_seconds()

        # Solo guarda si cambió el objeto, o pasaron 5seg
        if detected and (current_object != last_object or delta_seconds > MIN_SECONDS_BETWEEN_REPORTS):
            agrega_objeto_excel(objeto_id, nombreFigura, color, estado_mostrar.replace("Estado: ",""), porcentajeHU, lote_actual)
            objeto_id += 1
            last_object = current_object
            last_time = now

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()