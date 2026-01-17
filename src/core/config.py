from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    env: str = "local"
    debug: bool = True
    host: str = "0.0.0.0"
    port: int = 8000
    
    # Atlassian
    atlassian_url: str = ""
    atlassian_username: str = ""
    atlassian_api_token: str = ""
    
    # Slack
    slack_bot_token: str = ""
    slack_app_token: str = ""
    slack_signing_secret: str = ""
    
    # Google
    google_project_id: str = ""
    google_location: str = ""

    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()
