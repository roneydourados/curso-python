from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from src.models.repositories.user_repository import UserRepository


class MockDBConnectionHandler:
    def __init__(self) -> None:
        self.session = AsyncMock()

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        pass


@pytest.mark.asyncio
async def test_insert_user():
    mock_connection = MockDBConnectionHandler()
    repo = UserRepository()

    user_info = {
        "user_name": "john_doe",
        "age": 30,
        "uf": "SP",
    }

    with patch(
        "src.models.repositories.user_repository.DBConnectionHandler",
        return_value=mock_connection,
    ):
        await repo.insert_user(user_info)

    mock_connection.session.execute.assert_awaited_once()
    mock_connection.session.commit.assert_awaited_once()


@pytest.mark.asyncio
async def test_get_user_by_name():
    mock_connection = MockDBConnectionHandler()
    repo = UserRepository()

    mock_row = MagicMock()
    mock_row._mapping = {
        "id": 1,
        "user_name": "john_doe",
        "age": 30,
        "uf": "SP",
    }
    mock_result = MagicMock()
    mock_result.fetchall.return_value = [mock_row]
    mock_connection.session.execute = AsyncMock(return_value=mock_result)

    with patch(
        "src.models.repositories.user_repository.DBConnectionHandler",
        return_value=mock_connection,
    ):
        response = await repo.get_user_by_name("john")

    mock_connection.session.execute.assert_awaited_once()
    assert len(response) == 1
    assert response[0]["user_name"] == "john_doe"


@pytest.mark.asyncio
async def test_get_user_by_id():
    mock_connection = MockDBConnectionHandler()
    repo = UserRepository()

    mock_row = MagicMock()
    mock_row._mapping = {
        "id": 1,
        "user_name": "john_doe",
        "age": 30,
        "uf": "SP",
    }
    mock_result = MagicMock()
    mock_result.fetchone.return_value = mock_row
    mock_connection.session.execute = AsyncMock(return_value=mock_result)

    with patch(
        "src.models.repositories.user_repository.DBConnectionHandler",
        return_value=mock_connection,
    ):
        response = await repo.get_user_by_id(1)

    mock_connection.session.execute.assert_awaited_once()
    assert response["id"] == 1
    assert response["user_name"] == "john_doe"


@pytest.mark.asyncio
async def test_get_user_by_id_not_found():
    mock_connection = MockDBConnectionHandler()
    repo = UserRepository()

    mock_result = MagicMock()
    mock_result.fetchone.return_value = None
    mock_connection.session.execute = AsyncMock(return_value=mock_result)

    with patch(
        "src.models.repositories.user_repository.DBConnectionHandler",
        return_value=mock_connection,
    ):
        response = await repo.get_user_by_id(999)

    mock_connection.session.execute.assert_awaited_once()
    assert response is None


@pytest.mark.asyncio
async def test_update_user():
    mock_connection = MockDBConnectionHandler()
    repo = UserRepository()

    user_info = {
        "user_name": "johnny_doe",
        "age": 31,
        "uf": "RJ",
    }

    with patch(
        "src.models.repositories.user_repository.DBConnectionHandler",
        return_value=mock_connection,
    ):
        await repo.update_user(1, user_info)

    mock_connection.session.execute.assert_awaited_once()
    mock_connection.session.commit.assert_awaited_once()


@pytest.mark.asyncio
async def test_delete_user():
    mock_connection = MockDBConnectionHandler()
    repo = UserRepository()

    with patch(
        "src.models.repositories.user_repository.DBConnectionHandler",
        return_value=mock_connection,
    ):
        await repo.delete_user(1)

    mock_connection.session.execute.assert_awaited_once()
    mock_connection.session.commit.assert_awaited_once()
