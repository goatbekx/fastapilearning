from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

class Token(BaseModel):
    name: str
    description: str | None = None
    price: float
    supply: int
    is_scam: bool = True

@app.post("/createtoken/", response_model=Token, status_code=status.HTTP_201_CREATED, summary="Create an token", tags=['tokens'], response_description="Token created")
async def create_token(token: Token):
        """
    Create an token with all the information:

    - name: each item must have a name
    - description: a long description
    - price: required
    - supply: if the item doesn't have tax, you can omit this
    - is_scam: a set of unique tag strings for this item
    """
        return f"${token.name} was succesfully created!"