import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment
from datetime import datetime

EXCEL_FILENAME = "reporte_objetos.xlsx"

def inicializa_excel(nombre_archivo):
    try:
        wb = openpyxl.load_workbook(nombre_archivo)
        ws = wb.active
    except FileNotFoundError:
        wb = Workbook()
        ws = wb.active
        ws.title = "Objetos detectados"
        # Encabezados
        encabezados = ["No.", "Fecha", "Hora", "Hu", "Color", "Estado", "Confiabilidad Hu", "Lote"]
        ws.append(encabezados)
        for col in range(1, len(encabezados)+1):
            ws.cell(row=1, column=col).font = Font(bold=True)
            ws.cell(row=1, column=col).alignment = Alignment(horizontal='center')
    return wb, ws

def agrega_objeto_excel(no, hu, color, estado, confiabilidad_hu, lote, nombre_archivo=EXCEL_FILENAME):
    wb, ws = inicializa_excel(nombre_archivo)

    # Fecha y hora actual
    ahora = datetime.now()
    fecha = ahora.strftime("%d-%m-%Y")
    hora = ahora.strftime("%H:%M:%S")

    fila = [no, fecha, hora, hu, color, estado, round(confiabilidad_hu,2), lote]
    ws.append(fila)
    wb.save(nombre_archivo)