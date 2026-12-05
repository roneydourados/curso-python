from src.models.repositories.interfaces.user_repository import UserRepositoryInterface
from src.controllers.interfaces.user_deleter_interface import UserDeleterInterface


class UserDeleterController(UserDeleterInterface):
    def __init__(self, user_repository: UserRepositoryInterface):
        self.__user_repository = user_repository

    async def delete_user(self, user_id: int) -> dict:
        await self.__delete_user(user_id)
        return self.__format_response(user_id)

    async def __delete_user(self, user_id: int) -> None:
        await self.__user_repository.delete_user(user_id)

    def __format_response(self, user_id: int) -> dict:
        return {
            "type": "USER",
            "count": 1,
            "attributes": {
                "id": user_id,
            },
        }
