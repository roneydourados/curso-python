from src.models.repositories.interfaces.user_repository import UserRepositoryInterface
from src.controllers.interfaces.user_finder_by_name_interface import UserFinderByNameInterface


class UserFinderByNameController(UserFinderByNameInterface):
    def __init__(self, user_repository: UserRepositoryInterface):
        self.__user_repository = user_repository

    async def find_by_name(self, user_name: str) -> dict:
        users = await self.__find_users(user_name)
        return self.__format_response(users)

    async def __find_users(self, user_name: str) -> list[dict]:
        return await self.__user_repository.get_user_by_name(user_name)

    def __format_response(self, users: list[dict]) -> dict:
        return {
            "type": "USER",
            "count": len(users),
            "attributes": [
                {
                    "id": user["id"],
                    "user_name": user["user_name"],
                    "age": user["age"],
                    "uf": user["uf"],
                }
                for user in users
            ],
        }
