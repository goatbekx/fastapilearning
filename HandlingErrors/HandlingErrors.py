from fastapi import FastAPI, HTTPException

app = FastAPI()

items = {1: "Puss in Boots"}

@app.get("/movies/{item_id}")
async def read_item_header(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=467, detail="Kolobok type", headers={"K-Error": "There goes my error"})
    return {"item": items[item_id]}