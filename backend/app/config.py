from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

ENV_FILE = Path(__file__).parents[1] / ".env"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=ENV_FILE)

    gemini_api_key: SecretStr
    gemini_model: str = "gemini-3.1-flash-lite"
    database_url: str = "postgresql://bank:bank@127.0.0.1:5433/bank"
