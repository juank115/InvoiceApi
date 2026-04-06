import pyodbc
from config import CADENA_CONEXION
from models.schemas import CrearFacturaDto, RespuestaFacturaDto
from repositories.iinvoice_repository import IFacturaRepository

class FacturaRepository(IFacturaRepository):

    def crear(self, dto: CrearFacturaDto) -> RespuestaFacturaDto:
        with pyodbc.connect(CADENA_CONEXION) as conexion:
            cursor = conexion.cursor()
            cursor.execute(
                "{CALL sp_CreateInvoice(?, ?, ?)}",
                dto.client_name, dto.amount, dto.description
            )
            fila = cursor.fetchone()
            return self._mapear(fila)

    def obtener_por_id(self, id: int) -> RespuestaFacturaDto | None:
        with pyodbc.connect(CADENA_CONEXION) as conexion:
            cursor = conexion.cursor()
            cursor.execute("{CALL sp_GetInvoiceById(?)}", id)
            fila = cursor.fetchone()
            if not fila:
                return None
            return self._mapear(fila)

    def buscar_por_cliente(self, nombre_cliente: str) -> list[RespuestaFacturaDto]:
        with pyodbc.connect(CADENA_CONEXION) as conexion:
            cursor = conexion.cursor()
            cursor.execute("{CALL sp_SearchInvoicesByClient(?)}", nombre_cliente)
            filas = cursor.fetchall()
            return [self._mapear(fila) for fila in filas]

    def _mapear(self, fila) -> RespuestaFacturaDto:
        return RespuestaFacturaDto(
            id=fila.Id,
            client_name=fila.ClientName,
            amount=fila.Amount,
            description=fila.Description,
            created_at=fila.CreatedAt
        )
