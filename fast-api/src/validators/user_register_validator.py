from pydantic import BaseModel, EmailStr, constr, Field

class UserInput(BaseModel):
    user_name: str = Field(..., min_length=1, max_length=50),
    age: int = Field(..., gt=0),
    uf: str = Field(..., min_length=2, max_length=2)