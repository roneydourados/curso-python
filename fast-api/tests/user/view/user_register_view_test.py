import pytest

from src.views.http_types.http_request import HttpRequest
from src.views.user.user_register_view import UserRegisterView


class MockUserRegisterController:
    async def register_user(self, user_data: dict) -> dict:
        return {
            "type": "USER",
            "count": 1,
            "attributes": user_data,
        }


@pytest.mark.asyncio
async def test_handle_register_user():
    user_data = {
        "user_name": "john_doe",
        "age": 30,
        "uf": "SP",
    }
    request = HttpRequest(body=user_data)
    view = UserRegisterView(MockUserRegisterController())

    response = await view.handle_register_user(request)

    assert response.status_code == 201
    assert response.body["type"] == "USER"
    assert response.body["count"] == 1
    assert response.body["attributes"] == user_data
