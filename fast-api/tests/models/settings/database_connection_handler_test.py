import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.settings.database_connection_handler import DBConnectionHandler


@pytest.mark.asyncio
async def test_create_database_session():
    db_connection_handler = DBConnectionHandler()

    assert db_connection_handler.session is None

    async with db_connection_handler as db:
        assert db.session is not None
        assert isinstance(db.session, AsyncSession)
