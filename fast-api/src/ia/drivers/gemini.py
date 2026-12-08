from os import getenv
from pathlib import Path

import httpx
from dotenv import load_dotenv

from src.ia.drivers.interfaces.gemini_interface import GeminiInterface

load_dotenv(Path(__file__).resolve().parents[3] / ".env")


class Gemini(GeminiInterface):
    def __init__(self, model: str = "gemini-3.5-flash-lite"):
        self.api_key = getenv("GEMINI_API_KEY")
        self.model = model
        self.endpoint = (
            "https://generativelanguage.googleapis.com/v1beta/"
            f"models/{model}:generateContent"
        )

    async def generate_content(self, prompt: str) -> dict:
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY is not configured")

        headers = {
            "Content-Type": "application/json",
            "X-goog-api-key": self.api_key,
        }

        payload = {
            "contents": [
                {
                    "parts": [
                        {"text": prompt},
                    ]
                }
            ]
        }

        async with httpx.AsyncClient() as client:
            response = await client.post(
                self.endpoint,
                headers=headers,
                json=payload,
                timeout=60.0,
            )
            response.raise_for_status()
            return response.json()
