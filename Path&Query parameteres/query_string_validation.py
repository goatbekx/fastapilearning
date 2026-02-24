from typing import Annotated
from fastapi import FastAPI, Query
from pydantic import AfterValidator

#QUERYPARAMETRES&STRINGVALIDATION

app = FastAPI()

@app.get('/items/')
async def read_items(q: Annotated[str | None, Query(max_length=100, min_length=10, title="ohioman", description="kolobok")] = None):
    results = {"item": "kolobok"}
    if q:
        results.update({"q": q})
    return results