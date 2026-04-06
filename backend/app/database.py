import os
from motor.motor_asyncio import AsyncIOMotorClient
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    mongodb_url: str = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
    database_name: str = "railway_db"
    railradar_api_key: str = os.getenv("RAILRADAR_API_KEY", "rr_81d5lu06quye368h0h6fmfwe5lp9mn1b")
    railradar_api_url: str = "https://api.railradar.org/api/v1"

settings = Settings()

client = AsyncIOMotorClient(settings.mongodb_url)
db = client[settings.database_name]

def get_db():
    return db
