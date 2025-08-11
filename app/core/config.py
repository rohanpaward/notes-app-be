import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+asyncpg://postgres:2003R@localhost:5432/notesdb"
    JWT_SECRET_KEY: str = os.getenv("JWT_SECRET_KEY", "-gInQXtWumajPAqI9G9U6_K-bV_FpcMW1Yc_AWSkHEw")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days
    ALGORITHM: str = "HS256"  # Add this line

settings = Settings()
