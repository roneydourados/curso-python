from abc import ABC, abstractmethod


class UserUpdaterInterface(ABC):
    @abstractmethod
    async def update_user(self, user_id: int, user_data: dict) -> dict:
        pass
