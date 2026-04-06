from fastapi import FastAPI
from middleware.api_key import ApiKeyMiddleware
from routers.invoice import router as factura_router

app = FastAPI(
    title="API de Facturas",
    version="1.0",
    description="WTW Prueba Técnica — API REST para gestión de facturas"
)

app.add_middleware(ApiKeyMiddleware)
app.include_router(factura_router)
