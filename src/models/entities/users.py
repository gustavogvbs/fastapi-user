from sqlalchemy import Column, DateTime, Integer, String, Table

from src.models.settings.metadata import metadata

Users = Table(
    "users",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("user_name", String, nullable=True),
    Column("age", Integer),
    Column("uf", String(2)),
    Column("created_at", DateTime),
)
