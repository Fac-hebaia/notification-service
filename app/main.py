from fastapi import FastAPI
from app.models import FacturaRequest
from app.service.pdf_service import generar_pdf_factura
from fastapi import HTTPException
from fastapi.responses import FileResponse
import os
app = FastAPI()

@app.post("/generar-factura")
async def generar_factura(factura: FacturaRequest):
    try:
        # Generamos el PDF usando tu función
        ruta_archivo = generar_pdf_factura(factura)
        
        # Verificamos que el archivo realmente exista
        if not os.path.exists(ruta_archivo):
            raise HTTPException(status_code=500, detail="Error al generar el PDF")

        # Devolvemos el archivo listo para descargar
        return FileResponse(
            path=ruta_archivo,
            media_type="application/pdf",
            filename=f"factura_{factura.nombre_cliente.replace(' ', '_')}.pdf"
        )
    
    except Exception as e:
        return {"error": str(e)}

