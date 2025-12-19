from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.core.errors import ClientNotFoundError, ProviderUnavailableError


def register_exception_handler(app: FastAPI) -> None:
    @app.exception_handler(ClientNotFoundError)
    async def client_not_found_handler(_: Request, exc: ClientNotFoundError):
        return JSONResponse(
            status_code=400,
            content={"error": str(exc), "available": exc.available},
        )

    @app.exception_handler(ProviderUnavailableError)
    async def provider_unavailable_handler(_: Request, exc: ProviderUnavailableError):
        return JSONResponse(
            status_code=503,
            content={"error": str(exc)},
        )
