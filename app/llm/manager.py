from typing import Any
from app.llm.registry import registry


class ClientManager:
    async def generate(self, client_name: str, prompt: str) -> dict[str, Any]:
        client_cls = registry.get(client_name)
        client = client_cls()
        return await client.generate(prompt)
