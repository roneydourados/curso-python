from abc import ABC, abstractclassmethod
class UserRepositoryInterface(ABC):
    @abstractclassmethod
    async def insert_user(self, user_info: dict):
        pass

    @abstractclassmethod
    async def get_user_by_name(self, user_name: str) -> list[dict]:
        pass

    @abstractclassmethod
    async def get_user_by_id(self, user_id: int) -> dict | None:
        pass

    @abstractclassmethod
    async def update_user(self, user_id: int, user_info: dict):
        pass

    @abstractclassmethod
    async def delete_user(self, user_id: int):
        pass
