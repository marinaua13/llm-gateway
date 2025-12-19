from typing import Protocol, Any


class LLMClient(Protocol):
    name: str

    async def generate(self, prompt: str) -> dict[str, Any]:
        ...
