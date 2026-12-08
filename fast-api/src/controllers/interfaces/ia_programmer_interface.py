from abc import ABC, abstractmethod


class IaProgrammerInterface(ABC):
    @abstractmethod
    async def ask(self, user_prompt: str) -> dict:
        pass
