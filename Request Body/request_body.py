from fastapi import FastAPI
from pydantic import BaseModel, Field
app = FastAPI()

#REQUESTBODY
class Token(BaseModel):
    name: str = Field(min_length=2, title="NAME OF THE TOKEN") # BODY FIELDS
    starting_price: float
    liquidity: int = Field(ge=1000000, le=10000000000000)
    description: str | None = None
    is_scam: bool

@app.post('/createtoken')
def create_token(token: Token):
    token_dict = token.model_dump() #turns it to a python directory

    if token.description is not None:
        new_liquidity = token.liquidity + 100
        token_dict['liquidity'] = new_liquidity
    return token_dict