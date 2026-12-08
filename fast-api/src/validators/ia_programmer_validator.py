from pydantic import BaseModel, Field


class IaProgrammerInput(BaseModel):
    prompt: str = Field(..., min_length=1)
