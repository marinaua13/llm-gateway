class AppError(Exception):
    pass


class ClientNotFoundError(AppError):
    def __init__(self, name: str, available: list[str]) -> None:
        self.name = name
        self.available = available
        super().__init__(f"Uknown client '{name}'")


class ProviderUnavailableError(AppError):
    def __init__(self, provider: str, reason: str = "unavailable") -> None:
        self.provider = provider
        super().__init__(f"{provider} is {reason}")
