from pydantic import BaseModel, EmailStr

class item(BaseModel):
    nombre: str
    precio: float
    cantidad:int

class FacturaRequest(BaseModel):
    nombre_cliente: str
    email_cliente: EmailStr
    items: list[item]
    monto_total: float