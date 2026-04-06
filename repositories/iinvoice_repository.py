from abc import ABC, abstractmethod
from models.schemas import CrearFacturaDto, RespuestaFacturaDto

class IFacturaRepository(ABC):

    @abstractmethod
    def crear(self, dto: CrearFacturaDto) -> RespuestaFacturaDto:
        pass

    @abstractmethod
    def obtener_por_id(self, id: int) -> RespuestaFacturaDto | None:
        pass

    @abstractmethod
    def buscar_por_cliente(self, nombre_cliente: str) -> list[RespuestaFacturaDto]:
        pass
