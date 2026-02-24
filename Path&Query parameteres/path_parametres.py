from fastapi import FastAPI
from enum import Enum

app = FastAPI()
# PATH PARAMETRES
@app.get('/prices/archive')
def archive():
    return {"data": "archive prices"}

@app.get('/prices/{id}')
def prices(id: int):
    return {'data': id }

# PRE-DEFINED PATH PARAMETRES
class Model(str, Enum):
    kolobok = 'kolobok'
    ohioman = 'ohioman'
    kingcrimson = 'kingcrimson'

@app.get('/models/{model_name}')
async def get_model(model_name: Model):
    if model_name is Model.kolobok:
        return {"model_name": model_name, "message": "sebalsya kolobok" }
    if model_name.value == "ohioman":
        return {"model_name": model_name, "message": "superjacked arman tsarukyan type guy"}
    
    return {"model_name": model_name, "message": "see the future"}