from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import LETTER
import os

# Esta funcion esta lograda con ayuda de inteligencia artificial

def generar_pdf_factura(datos):
    nombre_archivo = f"factura_{datos.nombre_cliente.replace(' ', '_')}.pdf"
    ruta_archivo = os.path.join("temp", nombre_archivo)
    os.makedirs("temp", exist_ok=True)

    c = canvas.Canvas(ruta_archivo, pagesize=LETTER)
    ancho_pagina, alto_pagina = LETTER

    # 1. DIBUJAR LOGO (Arriba a la izquierda)
    ruta_logo = r"C:\Users\DeepC\Desktop\notification-service\app\service\imagen.png"
    try:
        # x=100, y=alto-80
        c.drawImage(ruta_logo, 100, alto_pagina - 80, width=50, height=50, mask='auto')
    except Exception as e:
        print(f"Error cargando imagen: {e}")

    # 2. TÍTULO (Al lado del logo)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(160, alto_pagina - 60, "REPORTE DE VENTA - MARKETPLACE")
    
    # 3. DATOS DEL CLIENTE (Bajamos un poco más la 'y')
    y_actual = alto_pagina - 110 # Espacio para que no pise el logo
    c.setFont("Helvetica", 12)
    c.drawString(100, y_actual, f"Cliente: {datos.nombre_cliente}")
    y_actual -= 20
    c.drawString(100, y_actual, f"Email: {datos.email_cliente}")
    
    y_actual -= 10
    c.line(100, y_actual, 500, y_actual) # Línea divisoria

    # 4. TABLA DE PRODUCTOS
    y_actual -= 25
    c.setFont("Helvetica-Bold", 12)
    c.drawString(100, y_actual, "Producto")
    c.drawString(300, y_actual, "Cant.")
    c.drawString(400, y_actual, "Precio")
    
    c.setFont("Helvetica", 12)
    for item in datos.items:
        y_actual -= 20
        c.drawString(100, y_actual, item.nombre)
        c.drawString(300, y_actual, str(item.cantidad))
        c.drawString(400, y_actual, f"${item.precio}")

    # 5. TOTAL
    y_actual -= 30
    c.line(100, y_actual + 10, 500, y_actual + 10)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(100, y_actual, f"TOTAL FINAL: ${datos.monto_total}")

    # FINALIZACIÓN
    c.save()
    return ruta_archivo