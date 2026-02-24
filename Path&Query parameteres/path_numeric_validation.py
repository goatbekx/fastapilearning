from typing import Annotated
from fastapi import FastAPI, Query, Path
from pydantic import AfterValidator
import random

# PATH PARAMETRES & NUMERIC VALIDATION

app = FastAPI()

@app.get('/items/{item_id}')
async def get_item(item_id: Annotated[int, Path(title="ID of the item", ge=1, le=1488)],
                   q: str | None = None,
                   size: Annotated[float | None, Query(ge=0, le=10.5)] = None):
    return item_id