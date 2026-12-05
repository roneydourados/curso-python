import pytest

from src.errors.types.http_bad_request_error import HttpBadRequestError
from src.controllers.user.user_register_controller import UserRegisterController


class MockUserRepository:
    async def insert_user(self, user_info: dict) -> None:
        pass


@pytest.mark.asyncio
async def test_register_user():
    user_data = {
        "user_name": "john_doe",
        "age": 30,
        "uf": "SP",
    }
    controller = UserRegisterController(MockUserRepository())

    response = await controller.register_user(user_data)

    assert response["type"] == "USER"
    assert response["count"] == 1
    assert response["attributes"] == user_data


@pytest.mark.asyncio
async def test_register_user_without_age():
    user_data = {
        "user_name": "john_doe",
        "uf": "SP",
    }
    controller = UserRegisterController(MockUserRepository())

    with pytest.raises(HttpBadRequestError) as excinfo:
        await controller.register_user(user_data)

    assert str(excinfo.value) == "Age is required"


@pytest.mark.asyncio
async def test_register_user_with_invalid_uf():
    user_data = {
        "user_name": "john_doe",
        "age": 30,
        "uf": "XX",
    }
    controller = UserRegisterController(MockUserRepository())

    with pytest.raises(HttpBadRequestError) as excinfo:
        await controller.register_user(user_data)

    assert str(excinfo.value) == "UF is invalid"


@pytest.mark.asyncio
async def test_register_user_without_user_name():
    user_data = {
        "age": 30,
        "uf": "SP",
    }
    controller = UserRegisterController(MockUserRepository())

    with pytest.raises(HttpBadRequestError) as excinfo:
        await controller.register_user(user_data)

    assert str(excinfo.value) == "User name is required"
