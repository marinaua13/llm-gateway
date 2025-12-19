import os
from dotenv import load_dotenv


load_dotenv()


class Settings:

    APP_ENV = os.getenv('APP_ENV', "local").strip().lower()

    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
    OPEN_API_KEY = os.getenv('OPEN_API_KEY')

    GEMINI_API_BASE_URL: str = os.getenv(
        "GEMINI_API_BASE_URL",
        "https://generativelanguage.googleapis.com/v1beta",
    )
    GEMINI_MODEL: str = os.getenv(
        "GEMINI_MODEL",
        "gemini-2.5-flash",
    )


settings = Settings()
