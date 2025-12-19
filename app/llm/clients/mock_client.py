from typing import Any
from app.llm.registry import register


@register("mock")
class MockLLMClient:
    name = "mock"

    async def generate(self, prompt: str) -> dict[str, Any]:
        return {
            "provider": "mock",
            "output": f"Mock response for: {prompt}"
        }
