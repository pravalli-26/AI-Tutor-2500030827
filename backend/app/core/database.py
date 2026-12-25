from pymongo import MongoClient
from app.core.config import settings

client = MongoClient(settings.MONGODB_URL)

database = client[settings.DATABASE_NAME]

users_collection = database["users"]
conversations_collection = database["conversations"]

try:
    client.admin.command("ping")
    print("MongoDB Connected Successfully!")
except Exception as e:
    print("MongoDB Connection Failed:", e)


def get_database():
    return database