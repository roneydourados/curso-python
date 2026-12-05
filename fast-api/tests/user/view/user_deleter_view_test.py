import pytest

from src.views.http_types.http_request import HttpRequest
from src.views.user.user_deleter_view import UserDeleterView


class MockUserDeleterController:
    def __init__(self) -> None:
        self.delete_called_with = None

    async def delete_user(self, user_id: int) -> dict:
        self.delete_called_with = user_id
        return {
            "type": "USER",
            "count": 1,
            "attributes": {
                "id": user_id,
            },
        }


@pytest.mark.asyncio
async def test_handle_delete_user():
    mock_controller = MockUserDeleterController()
    request = HttpRequest(path_params={"user_id": 1})
    view = UserDeleterView(mock_controller)

    response = await view.handle_delete_user(request)

    assert mock_controller.delete_called_with == 1
    assert response.status_code == 200
    assert response.body["type"] == "USER"
    assert response.body["count"] == 1
    assert response.body["attributes"]["id"] == 1
