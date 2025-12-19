import os
import httpx

from app.core.config import settings
from app.core.errors import ProviderUnavailableError
from app.llm.registry import register


GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"


@register("gemini")
class GeminiClient:
    name = "Gemini Client"

    async def generate(self, prompt: str) -> dict:
        if not settings.GEMINI_API_KEY:
            raise ProviderUnavailableError(
                "gemini",
                "API key is missing"
            )

        url = (
            f"{settings.GEMINI_API_BASE_URL}"
            f"/models/{settings.GEMINI_MODEL}: generateContent"
        )

        payload = {
            "contents": [
                {
                    "parts": [{"text": prompt}]
                }
            ]
        }

        try:
            async with httpx.AsyncClient(timeout=20.0) as client:
                resp = await client.post(
                    GEMINI_URL,
                    params={"key": settings.GEMINI_API_KEY},
                    json=payload,
                )
                resp.raise_for_status()
                data = resp.json()

        except httpx.HTTPStatusError as e:
            raise ProviderUnavailableError(
                "gemini",
                f"HTTP {e.response.status_code}"
            ) from e
        except httpx.RequestError as e:
            raise ProviderUnavailableError(
                "gemini",
                f"network error"
            ) from e

        text = ""
        try:
            text = data["contents"][0]["parts"][0]["text"]
        except Exception:
            pass

        return {
            "provider": "gemini",
            "text": text,
            "raw": data,
        }
