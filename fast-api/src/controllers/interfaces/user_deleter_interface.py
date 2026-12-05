from abc import ABC, abstractmethod


class UserDeleterInterface(ABC):
    @abstractmethod
    async def delete_user(self, user_id: int) -> dict:
        pass
