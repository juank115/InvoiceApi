from pydantic import BaseModel
from datetime import datetime

class CrearFacturaDto(BaseModel):
    client_name: str
    amount: float
    description: str

class RespuestaFacturaDto(BaseModel):
    id: int
    client_name: str
    amount: float
    description: str
    created_at: datetime
