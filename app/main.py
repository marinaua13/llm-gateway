from fastapi import FastAPI
from app.api.router import api_router
from app.core.config import settings
from app.core.handlers import register_exception_handler
from app.llm.clients._autodiscover import autodiscover_clients


def create_app() -> FastAPI:
    autodiscover_clients()

    app = FastAPI(title="LLM Gateway", version="1.0.0")
    register_exception_handler(app)
    app.include_router(api_router, prefix="/api")

    @app.get("/health")
    async def health() -> dict:
        return {"status": "ok", "env": settings.APP_ENV}

    return app


app = create_app()
