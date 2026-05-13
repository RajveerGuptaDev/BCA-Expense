from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Use SQLite for demo/development - no server needed!
    # For PostgreSQL, change to: "postgresql://postgres:password@localhost:5432/expense_tracker"
    DATABASE_URL: str = "sqlite:///./expense_tracker.db"
    SECRET_KEY: str = "your-secret-key-change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    class Config:
        env_file = ".env"

settings = Settings()
