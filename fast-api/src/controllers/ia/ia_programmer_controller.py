from src.controllers.interfaces.ia_programmer_interface import IaProgrammerInterface
from src.errors.types.http_bad_request_error import HttpBadRequestError
from src.ia.drivers.interfaces.gemini_interface import GeminiInterface
from src.ia.prompts.prompt_programmer import PYTHON_EXPERT


class IaProgrammerController(IaProgrammerInterface):
    def __init__(self, gemini: GeminiInterface):
        self.__gemini = gemini

    async def ask(self, user_prompt: str) -> dict:
        self.__validate(user_prompt)
        response = await self.__ask_ia(user_prompt)
        return self.__format_response(response)

    def __validate(self, user_prompt: str) -> None:
        if not user_prompt or not user_prompt.strip():
            raise HttpBadRequestError("Prompt is required")

    async def __ask_ia(self, user_prompt: str) -> dict:
        prompt = PYTHON_EXPERT.format(user_prompt=user_prompt)
        return await self.__gemini.generate_content(prompt)

    def __format_response(self, response: dict) -> dict:
        candidates = response.get("candidates") or []
        if not candidates:
            raise ValueError("Gemini returned no candidates")

        parts = candidates[0].get("content", {}).get("parts") or []
        text = next(
            (part.get("text") for part in parts if part.get("text")),
            None,
        )
        if not text:
            raise ValueError("Gemini returned an empty response")

        return {
            "type": "IA",
            "count": 1,
            "attributes": {
                "response": text,
            },
        }

