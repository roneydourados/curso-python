from abc import ABC, abstractmethod


class UserFinderByNameInterface(ABC):
    @abstractmethod
    async def find_by_name(self, user_name: str) -> dict:
        pass
