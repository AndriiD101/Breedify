from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Breedify"
    # sqlite+aiosqlite:///./{file_name} means "use the async sqlite driver in the current folder"
    DATABASE_URL: str = "sqlite+aiosqlite:///./breedify.db"

    class Config:
        env_file = ".env"

settings = Settings()