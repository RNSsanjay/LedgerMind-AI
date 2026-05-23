"""MongoDB connection helpers."""

from django.conf import settings
from pymongo import MongoClient


def get_mongo_client() -> MongoClient:
    return MongoClient(settings.MONGODB_URI)


def check_mongodb_connection() -> dict:
    client = get_mongo_client()
    client.admin.command("ping")
    db = client[settings.MONGODB_DB_NAME]
    return {
        "ok": True,
        "database": settings.MONGODB_DB_NAME,
        "collections": db.list_collection_names(),
    }
