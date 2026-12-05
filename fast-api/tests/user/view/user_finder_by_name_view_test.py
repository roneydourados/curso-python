import pytest

from src.views.http_types.http_request import HttpRequest
from src.views.user.user_finder_by_name_view import UserFinderByNameView


class MockUserFinderByNameController:
    async def find_by_name(self, user_name: str) -> dict:
        return {
            "type": "USER",
            "count": 2,
            "attributes": [
                {
                    "id": 1,
                    "user_name": "john_doe",
                    "age": 30,
                    "uf": "SP",
                },
                {
                    "id": 2,
                    "user_name": "johnny",
                    "age": 25,
                    "uf": "RJ",
                },
            ],
        }


@pytest.mark.asyncio
async def test_handle_find_by_name():
    request = HttpRequest(path_params={"user_name": "john"})
    view = UserFinderByNameView(MockUserFinderByNameController())

    response = await view.handle_find_by_name(request)

    assert response.status_code == 200
    assert response.body["type"] == "USER"
    assert response.body["count"] == 2
    assert response.body["attributes"][0]["user_name"] == "john_doe"
    assert response.body["attributes"][1]["user_name"] == "johnny"
