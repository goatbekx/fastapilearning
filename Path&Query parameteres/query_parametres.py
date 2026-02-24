from fastapi import FastAPI

app = FastAPI()
#Query parameter
# | None = None is for optional 
@app.get('/main')
def main(limit=10, published: bool = False, sort: str | None = None):
    if published:
        return {'data': f'{limit} published tokzens are available right now'}
    else:
        return {'data': f'{limit} tokens are available right now'}

@app.get('/prices/archive')
def archive():
    return {"data": "archive prices"}

@app.get('/prices/{id}')
def prices(id: int):
    return {'data': id }