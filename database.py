import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")
DB_NAME = os.getenv("DB_NAME", "database_health_monitor")

client = MongoClient(
    MONGODB_URI,
    serverSelectionTimeoutMS=10000
)

db = client[DB_NAME]


def test_connection():
    try:
        client.admin.command("ping")
        print("MongoDB connection successful!")
        print("Database:", DB_NAME)
        return True

    except Exception as error:
        print("MongoDB connection failed!")
        print("Error:", error)
        return False