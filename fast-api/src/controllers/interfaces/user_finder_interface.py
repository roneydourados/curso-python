from abc import ABC, abstractmethod


class UserFinderInterface(ABC):
    @abstractmethod
    async def find_by_id(self, user_id: int) -> dict:
        pass
