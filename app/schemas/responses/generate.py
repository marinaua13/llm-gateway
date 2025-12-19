from pydantic import BaseModel


class GenerateResponse(BaseModel):
    result: dict
