from fastapi import APIRouter, HTTPException, status
from models.schemas import CrearFacturaDto, RespuestaFacturaDto
from repositories.invoice_repository import FacturaRepository

router = APIRouter(prefix="/invoice", tags=["Facturas"])
repositorio = FacturaRepository()

@router.get("/search", response_model=list[RespuestaFacturaDto])
def buscar_por_cliente(client: str):
    if not client.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El parámetro 'client' es requerido."
        )
    return repositorio.buscar_por_cliente(client)

@router.post("", response_model=RespuestaFacturaDto, status_code=status.HTTP_201_CREATED)
def crear_factura(dto: CrearFacturaDto):
    if not dto.client_name.strip() or dto.amount <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El nombre del cliente y un monto positivo son requeridos."
        )
    return repositorio.crear(dto)

@router.get("/{id}", response_model=RespuestaFacturaDto)
def obtener_por_id(id: int):
    factura = repositorio.obtener_por_id(id)
    if not factura:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Factura {id} no encontrada."
        )
    return factura
