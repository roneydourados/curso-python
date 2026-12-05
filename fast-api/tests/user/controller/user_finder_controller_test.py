import pytest

from src.controllers.user.user_finder_controller import UserFinderController


class MockUserRepository:
    async def get_user_by_id(self, user_id: int) -> dict | None:
        return {
            "id": 1,
            "user_name": "john_doe",
            "age": 30,
            "uf": "SP",
        }


class MockUserRepositoryNotFound:
    async def get_user_by_id(self, user_id: int) -> dict | None:
        return None


@pytest.mark.asyncio
async def test_find_by_id():
    controller = UserFinderController(MockUserRepository())

    response = await controller.find_by_id(1)

    assert response["type"] == "USER"
    assert response["count"] == 1
    assert response["attributes"]["id"] == 1
    assert response["attributes"]["user_name"] == "john_doe"
    assert response["attributes"]["age"] == 30
    assert response["attributes"]["uf"] == "SP"


@pytest.mark.asyncio
async def test_find_by_id_not_found():
    controller = UserFinderController(MockUserRepositoryNotFound())

    with pytest.raises(ValueError) as excinfo:
        await controller.find_by_id(999)

    assert str(excinfo.value) == "User not found"
