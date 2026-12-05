import pytest

from src.controllers.user.user_finder_by_name_controller import UserFinderByNameController


class MockUserRepository:
    async def get_user_by_name(self, user_name: str) -> list[dict]:
        return [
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
        ]


class MockUserRepositoryEmpty:
    async def get_user_by_name(self, user_name: str) -> list[dict]:
        return []


@pytest.mark.asyncio
async def test_find_by_name():
    controller = UserFinderByNameController(MockUserRepository())

    response = await controller.find_by_name("john")

    assert response["type"] == "USER"
    assert response["count"] == 2
    assert response["attributes"][0]["user_name"] == "john_doe"
    assert response["attributes"][1]["user_name"] == "johnny"
    assert response["attributes"][0]["id"] == 1
    assert response["attributes"][1]["uf"] == "RJ"


@pytest.mark.asyncio
async def test_find_by_name_empty():
    controller = UserFinderByNameController(MockUserRepositoryEmpty())

    response = await controller.find_by_name("unknown")

    assert response["type"] == "USER"
    assert response["count"] == 0
    assert response["attributes"] == []
