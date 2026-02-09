from fastapi import FastAPI, HTTPException, Query, status, Request
from . import schemas, database
from typing import Annotated
from sqlmodel import select
import time

TokenPublic, TokenCreate, TokenUpdate, Token = schemas.TokenPublic, schemas.TokenCreate, schemas.TokenUpdate, schemas.Token
dbsession = database.SessionDep
app = FastAPI()

@app.middleware("http")
async def traffic_monitor(request: Request, call_next):
    start = time.perf_counter()
    # 2. Capture Request Info (Method, Path, User-Agent)
    method = request.method
    path = request.url.path
    user_agent = request.headers.get("user-agent", "Unknown Device")

    response = await call_next(request)

    process_time = time.perf_counter() - start
    
    print(f"--- LOG: {method}{path}")
    print(f'Device: {user_agent}')

    if process_time > 0.01:
        print(f"⚠️ SLOW PROCESS TIME: {process_time:.4f}s")
    else:
        print(f"✅ Fast Response: {process_time:.4f}s")
    return response

@app.on_event('startup')
def startup():
    database.create_db_and_tables()

@app.post("/create", response_model=TokenPublic)
def createToken(token: TokenCreate, session: dbsession):
    token_db = Token.model_validate(token)
    session.add(token_db)
    session.commit()
    session.refresh(token_db)
    return token_db

@app.get("/tokens/", response_model=list[TokenPublic])
def showTokens(
    session: dbsession,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100,
): 
    tokens = session.exec(select(Token).offset(offset=offset).limit(limit)).all()
    return tokens

@app.get("/tokens/{token_id}", response_model=TokenPublic)
def showToken(token_id: int, session: dbsession):
    token = session.get(Token, token_id)
    if not token:
        raise HTTPException(status_code=404, detail="Token is not found")
    return token

@app.patch("/tokens/{token_id}", response_model=TokenPublic)
async def update_token(token_id: int, token: TokenUpdate, session: dbsession):
    token_db = session.get(Token, token_id)
    if not token_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Token is not found")
    token_data = token.model_dump(exclude_unset=True)
    token_db.sqlmodel_update(token_data)
    session.add(token_db)
    session.commit()
    session.refresh(token_db)
    return token_db

@app.delete('/tokens/{token_id}')
def deleteToken(token_id: int, session: dbsession):
    token = session.get(Token, token_id)
    if not token:
        raise HTTPException(status_code=404, detail="Token is not found")
    session.delete(token)
    session.commit()
    return {"deleted": True}