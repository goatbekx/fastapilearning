from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
from typing import Any

app = FastAPI()

class BaseUser(BaseModel):
    username: str
    email: EmailStr

class UserCreate(BaseUser):
    password: str

class UserDatabase(UserCreate):
    salary: float
    internal_id: int

@app.post('/register/', status_code=201, response_model=BaseUser, response_model_exclude_none=True)
def register(user: UserCreate) -> Any:
    user_in_db = UserDatabase(
        username=user.username,
        email=user.email,
        salary=5000.0,      # Secret data!
        internal_id=101     # Secret data!
    )

    return user_in_db