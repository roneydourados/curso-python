from src.models.repositories.interfaces.user_repository import UserRepositoryInterface
from src.controllers.interfaces.user_finder_interface import UserFinderInterface


class UserFinderController(UserFinderInterface):
    def __init__(self, user_repository: UserRepositoryInterface):
        self.__user_repository = user_repository

    async def find_by_id(self, user_id: int) -> dict:
        user = await self.__find_user(user_id)
        return self.__format_response(user)

    async def __find_user(self, user_id: int) -> dict:
        user = await self.__user_repository.get_user_by_id(user_id)
        if user is None:
            raise ValueError("User not found")
        return user

    def __format_response(self, user: dict) -> dict:
        return {
            "type": "USER",
            "count": 1,
            "attributes": {
                "id": user["id"],
                "user_name": user["user_name"],
                "age": user["age"],
                "uf": user["uf"],
            },
        }
