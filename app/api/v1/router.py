from fastapi import APIRouter
from app.api.v1.endpoints.llm import router as generate_router

router = APIRouter()
router.include_router(generate_router, tags=["LLM"])
