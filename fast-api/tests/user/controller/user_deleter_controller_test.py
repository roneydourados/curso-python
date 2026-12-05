import pytest

from src.controllers.user.user_deleter_controller import UserDeleterController


class MockUserRepository:
    def __init__(self) -> None:
        self.delete_called_with = None

    async def delete_user(self, user_id: int) -> None:
        self.delete_called_with = user_id


@pytest.mark.asyncio
async def test_delete_user():
    mock_repository = MockUserRepository()
    controller = UserDeleterController(mock_repository)

    response = await controller.delete_user(1)

    assert mock_repository.delete_called_with == 1
    assert response["type"] == "USER"
    assert response["count"] == 1
    assert response["attributes"]["id"] == 1
