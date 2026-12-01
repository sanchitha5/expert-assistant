
from motor.motor_asyncio import AsyncIOMotorClient

from app.core.config import settings

client = AsyncIOMotorClient(settings.MONGODB_URI)

db = client[settings.MONGODB_DB_NAME]


async def check_database_connection():
    await client.admin.command("ping")
    return True


async def close_database_connection():
    client.close()
