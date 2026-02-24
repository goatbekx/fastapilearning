from typing import Annotated
from fastapi import FastAPI, Query
from pydantic import AfterValidator
import random

#CUSTOMVALIDATION

app = FastAPI()

data = {
    "imbd-tt9362722": "Spider-Man: Across the Spider-Verse",
    "imbd-tt4154796": "Avengers: Endgame",
    "isbn-9798998971181": "THE SIMPLE PATH"
}

def filterdata(id: str):
    if not id.startswith("imbd-", "isbn-"):
        raise ValueError('Invalid ID format, it must start with "isbn-" or "imdb-"')
    return id

@app.get('/items/')
async def read_item(id: Annotated[str | None,  AfterValidator(filterdata)] = None):
    if id:
        item = data.get(id)
    else:
        id, item = random.choice(list(data.items()))
        return {"id": id, "name": item}