from typing import Annotated, Literal
from fastapi import FastAPI, Query, Path
from pydantic import AfterValidator, BaseModel, Field

# QUERY PARAMETRES MODELS PYDANTIC

app = FastAPI()

class TokenParams(BaseModel):
    maxsupply: int = Field(1000000000, ge=10000, le=100000000000)
    price: float = Field(10000, ge=0.00005, le=100000)
    tokeninfo: Literal["dumped", "pumped"] = "dumped"
    tags: list[str] = []

@app.get('/items/')
async def read_items(tokenparams: Annotated[TokenParams, Query()]):
    return tokenparams