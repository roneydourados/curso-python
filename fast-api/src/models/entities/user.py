from sqlalchemy import Table, Column, Integer, String, DateTime

from src.models.settings.metadata import metadata

User = Table(
    "user",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("user_name", String, nullable=False),
    Column("age", Integer),
    Column("uf", String),
    Column("created_at", DateTime),
)