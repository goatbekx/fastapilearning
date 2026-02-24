from typing import Annotated, Any
from fastapi import Body, FastAPI, Cookie, Header, Response,status
from pydantic import BaseModel


app = FastAPI()

class UserIn(BaseModel): 
    username: str
    password: str
    email: str
    full_name: str

class UserOut(BaseModel):
    username: str
    email: str
    full_name: str

@app.post("/createuser/", status_code=status.HTTP_201_CREATED, response_model=UserOut)
def create_user(user: UserIn) -> Any:
    return user