from src.models.repositories.interfaces.user_repository import UserRepositoryInterface
from src.controllers.interfaces.user_updater_interface import UserUpdaterInterface
from src.errors.types.http_bad_request_error import HttpBadRequestError


class UserUpdaterController(UserUpdaterInterface):
    def __init__(self, user_repository: UserRepositoryInterface):
        self.__user_repository = user_repository

    async def update_user(self, user_id: int, user_data: dict) -> dict:
        try:
            self.__validate(user_data)
            await self.__update_user(user_id, user_data)
            return self.__format_response(user_id, user_data)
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

    async def __update_user(self, user_id: int, user_data: dict) -> None:
        await self.__user_repository.update_user(user_id, user_data)

    def __format_response(self, user_id: int, user_data: dict) -> dict:
        return {
            "type": "USER",
            "count": 1,
            "attributes": {
                "id": user_id,
                **user_data,
            },
        }
