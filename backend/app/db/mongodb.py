"""Backward-compatible MongoDB exports."""

from app.db.database import close_mongo_connection, connect_to_mongo, get_database, mongodb

__all__ = ["close_mongo_connection", "connect_to_mongo", "get_database", "mongodb"]
