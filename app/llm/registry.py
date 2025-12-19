from typing import Callable

from app.core.errors import ClientNotFoundError
from app.llm.interfaces import LLMClient


class ClientRegistry:
    def __init__(self) -> None:
        self._client: dict[str, type[LLMClient]] = {}

    def register(self, name: str, cls: type[LLMClient]) -> None:
        key = name.strip()
        if not key:
            raise ValueError("Client name must be non-empty")
        if key in self._client:
            raise ValueError(f"Client '{key}' is already registered")
        self._client[key] = cls

    def get(self, name: str) -> type[LLMClient]:
        key = name.strip()
        try:
            return self._client[key]
        except KeyError as e:
            raise ClientNotFoundError(key, self.list()) from e

    def list(self) -> list[str]:
        return sorted(self._client.keys())


registry = ClientRegistry()


def register(name: str) -> Callable[[type[LLMClient]], type[LLMClient]]:
    def decorator(cls: type[LLMClient]) -> type[LLMClient]:
        registry.register(name, cls)
        return cls
    return decorator
