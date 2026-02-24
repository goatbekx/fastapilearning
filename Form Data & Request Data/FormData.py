from typing import Annotated

from fastapi import FastAPI, Form 

app = FastAPI()

@app.post("/login/")
async def login(password: Annotated[str, Form()], username: Annotated[str, Form()]):
    return f"Welcome back, {username}!"