import pytest

from src.views.http_types.http_request import HttpRequest
from src.views.user.user_finder_view import UserFinderView


class MockUserFinderController:
    async def find_by_id(self, user_id: int) -> dict:
        return {
            "type": "USER",
            "count": 1,
            "attributes": {
                "id": user_id,
                "user_name": "john_doe",
                "age": 30,
                "uf": "SP",
            },
        }


@pytest.mark.asyncio
async def test_handle_find_by_id():
    request = HttpRequest(path_params={"user_id": 1})
    view = UserFinderView(MockUserFinderController())

    response = await view.handle_find_by_id(request)

    assert response.status_code == 200
    assert response.body["type"] == "USER"
    assert response.body["count"] == 1
    assert response.body["attributes"]["id"] == 1
    assert response.body["attributes"]["user_name"] == "john_doe"
