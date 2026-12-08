from abc import ABC, abstractmethod


class GeminiInterface(ABC):
    @abstractmethod
    async def generate_content(self, prompt: str) -> dict:
        pass
