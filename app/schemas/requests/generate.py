from pydantic import BaseModel, Field


class GenerateRequest(BaseModel):
    client: str = Field(..., min_length=1)
    prompt: str = Field(..., min_length=1)
