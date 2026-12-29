from google import genai
from google.genai.errors import APIError
from google.genai.types import GenerateContentConfig

from app.config import Settings

INSTRUCTIONS = """You help bank support staff. Answer briefly, in the language of the message.
Private data was replaced with placeholders like [PERSON_1] or [CARD_1].
Copy placeholders exactly as written, and never guess what they stand for."""


class AIUnavailableError(Exception):
    pass


def ask_gemini(message: str) -> str:
    settings = Settings()
    client = genai.Client(api_key=settings.gemini_api_key.get_secret_value())
    try:
        response = client.models.generate_content(
            model=settings.gemini_model,
            contents=message,
            config=GenerateContentConfig(system_instruction=INSTRUCTIONS),
        )
    except APIError as error:
        raise AIUnavailableError from error
    return response.text or ""
