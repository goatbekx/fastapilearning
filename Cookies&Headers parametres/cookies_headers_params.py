from datetime import datetime, time, timedelta
from typing import Annotated
from uuid import UUID
from fastapi import Body, FastAPI, Cookie, Header, Response

#COOKIESANDHEADERPARAMETRES

KEY_PASSWORD = "kolobok"
app = FastAPI()

@app.get("/gatekeeper/")
async def login( X_API_Key: Annotated[str, Header()],
                session_id: Annotated[str | None, Cookie()] = None,
                bypass: bool = False):
    if X_API_Key  == KEY_PASSWORD or bypass == True:
        return {"access": "granted"}
    else: 
        return {"access": "denied",
                "session_id": session_id}