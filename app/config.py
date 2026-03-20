from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # App
    app_name: str = "Task Manager API"
    debug: bool =False


    #Database
    database_url: str = "sqlite+aiosqlite:///./taskmanager.db"

    #Auth
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    class Config:
        env_file=".env"
        case_sensitive=False

settings=Settings()
