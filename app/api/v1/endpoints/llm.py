from fastapi import APIRouter

from app.llm.manager import ClientManager
from app.schemas.requests import GenerateRequest
from app.schemas.responses import GenerateResponse

router = APIRouter()
manager = ClientManager()


@router.post("/generate", response_model=GenerateResponse)
async def generate(input_data: GenerateRequest) -> GenerateResponse:
    data = await manager.generate(input_data.client, input_data.prompt)
    return GenerateResponse(result=data)
