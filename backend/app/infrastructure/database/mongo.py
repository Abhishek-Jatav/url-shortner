from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings

class MongoDB:

    client: AsyncIOMotorClient = None
    db = None

mongodb = MongoDB()


async def connect_to_mongo():
    mongodb.client = AsyncIOMotorClient(settings.MONGODB_URI)
    mongodb.db = mongodb.client[settings.DATABASE_NAME]

    # Create TTL index for expires_at
    await mongodb.db["links"].create_index(
        "expires_at",
        expireAfterSeconds=0
    )

    print("Connected to MongoDB")


async def close_mongo_connection():
    mongodb.client.close()
    print("MongoDB connection closed")