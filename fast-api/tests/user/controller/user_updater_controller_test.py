import pytest

from src.errors.types.http_bad_request_error import HttpBadRequestError
from src.controllers.user.user_updater_controller import UserUpdaterController


class MockUserRepository:
    async def update_user(self, user_id: int, user_info: dict) -> None:
        pass


@pytest.mark.asyncio
async def test_update_user():
    user_id = 1
    user_data = {
        "user_name": "johnny_doe",
        "age": 31,
        "uf": "RJ",
    }
    controller = UserUpdaterController(MockUserRepository())

    response = await controller.update_user(user_id, user_data)

    assert response["type"] == "USER"
    assert response["count"] == 1
    assert response["attributes"]["id"] == user_id
    assert response["attributes"]["user_name"] == "johnny_doe"
    assert response["attributes"]["age"] == 31
    assert response["attributes"]["uf"] == "RJ"


@pytest.mark.asyncio
async def test_update_user_without_age():
    user_data = {
        "user_name": "johnny_doe",
        "uf": "RJ",
    }
    controller = UserUpdaterController(MockUserRepository())

    with pytest.raises(HttpBadRequestError) as excinfo:
        await controller.update_user(1, user_data)

    assert str(excinfo.value) == "Age is required"


@pytest.mark.asyncio
async def test_update_user_with_invalid_uf():
    user_data = {
        "user_name": "johnny_doe",
        "age": 31,
        "uf": "XX",
    }
    controller = UserUpdaterController(MockUserRepository())

    with pytest.raises(HttpBadRequestError) as excinfo:
        await controller.update_user(1, user_data)

    assert str(excinfo.value) == "UF is invalid"


@pytest.mark.asyncio
async def test_update_user_without_user_name():
    user_data = {
        "age": 31,
        "uf": "RJ",
    }
    controller = UserUpdaterController(MockUserRepository())

    with pytest.raises(HttpBadRequestError) as excinfo:
        await controller.update_user(1, user_data)

    assert str(excinfo.value) == "User name is required"
