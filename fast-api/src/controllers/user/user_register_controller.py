from src.models.repositories.interfaces.user_repository import UserRepositoryInterface
from src.controllers.interfaces.user_register_interface import UserRegisterInterface
from src.errors.types.http_bad_request_error import HttpBadRequestError


class UserRegisterController(UserRegisterInterface):
    def __init__(self, user_repository: UserRepositoryInterface):
        self.__user_repository = user_repository

    async def register_user(self, user_data: dict) -> dict:
        try:
            self.__validate(user_data)
            await self.__register_user(user_data)
            return self.__format_response(user_data)
        except Exception as e:
            raise HttpBadRequestError(str(e))

    def __validate(self, user_data: dict) -> None:
        age = user_data.get("age")
        uf = user_data.get("uf")
        user_name = user_data.get("user_name")

        if age is None:
            raise HttpBadRequestError("Age is required")

        if uf not in ["SP", "RJ", "MG", "MS"]:
            raise HttpBadRequestError("UF is invalid")

        if user_name is None:
            raise HttpBadRequestError("User name is required")

    async def __register_user(self, user_data: dict) -> None:
        await self.__user_repository.insert_user(user_data)

    def __format_response(self, user_data: dict) -> dict:
        return {
            "type": "USER",
            "count": 1,
            "attributes": user_data,
        }
