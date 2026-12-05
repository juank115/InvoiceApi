import secrets

from fastapi import Request, status
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from config import API_KEY

PUBLIC_PATHS = {"/docs", "/docs/oauth2-redirect", "/openapi.json", "/redoc"}


class ApiKeyMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next):
        if request.url.path in PUBLIC_PATHS:
            return await call_next(request)

        clave = request.headers.get("X-API-Key")

        if not clave:
            return JSONResponse(
                status_code=status.HTTP_401_UNAUTHORIZED,
                content={"error": "API Key no proporcionada."}
            )

        if not secrets.compare_digest(clave.encode(), API_KEY.encode()):
            return JSONResponse(
                status_code=status.HTTP_403_FORBIDDEN,
                content={"error": "API Key inválida."}
            )

        return await call_next(request)
