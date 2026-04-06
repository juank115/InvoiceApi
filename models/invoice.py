from dataclasses import dataclass
from datetime import datetime

@dataclass
class Factura:
    id: int
    nombre_cliente: str
    monto: float
    descripcion: str
    creado_en: datetime
