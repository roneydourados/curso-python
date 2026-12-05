import pytest

from src.views.http_types.http_request import HttpRequest
from src.views.user.user_updater_view import UserUpdaterView


class MockUserUpdaterController:
    async def update_user(self, user_id: int, user_data: dict) -> dict:
        return {
            "type": "USER",
            "count": 1,
            "attributes": {
                "id": user_id,
                **user_data,
            },
        }


@pytest.mark.asyncio
async def test_handle_update_user():
    user_data = {
        "user_name": "johnny_doe",
        "age": 31,
        "uf": "RJ",
    }
    request = HttpRequest(body=user_data, path_params={"user_id": 1})
    view = UserUpdaterView(MockUserUpdaterController())

    response = await view.handle_update_user(request)

    assert response.status_code == 200
    assert response.body["type"] == "USER"
    assert response.body["count"] == 1
    assert response.body["attributes"]["id"] == 1
    assert response.body["attributes"]["user_name"] == "johnny_doe"
    assert response.body["attributes"]["age"] == 31
    assert response.body["attributes"]["uf"] == "RJ"
