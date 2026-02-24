from datetime import datetime, timedelta, timezone
from typing import Annotated
import uvicorn
import jwt
from fastapi import Depends, FastAPI, HTTPException, Security, status, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import (OAuth2PasswordBearer, OAuth2PasswordRequestForm, SecurityScopes)
from jwt.exceptions import InvalidTokenError
from pwdlib import PasswordHash
from pydantic import BaseModel, ValidationError, EmailStr
import time
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

"""
FASTAPI CHALLENGE: THE SECURE NEWSROOM API

GOAL: 
Implement a multi-role system using JWT, OAuth2, and Scopes.

REQUIREMENTS:
1. DATA: 
   - Create a fake_users_db where each user has:
     'username', 'hashed_password', and 'scopes' (a list of strings).
   - Alice: ["me", "article:create"]
   - Bob: ["me", "article:create", "article:publish"]

2. AUTHENTICATION:
   - Create a 'create_access_token' function that encodes 'sub' and 'scopes'.
   - Create a '/token' route that verifies the user and returns the JWT.

3. AUTHORIZATION (The Bouncer):
   - Create a dependency 'get_current_user' that:
     a) Decodes the JWT using the SECRET_KEY.
     b) Uses 'security_scopes: SecurityScopes' to identify required scopes.
     c) Validates that the user's scopes in the token match the required scopes.
     d) Raises 401 Unauthorized with "WWW-Authenticate" header if validation fails.

4. ENDPOINTS:
   - GET "/users/me": Requires "me" scope.
   - POST "/submit": Requires "article:create" scope.
   - POST "/publish": Requires "article:publish" scope.

TOOLS TO USE:
- from fastapi import Security
- from fastapi.security import SecurityScopes, OAuth2PasswordBearer
- from jwt import decode, encode
"""


SECRET_KEY = "44e4aa9ae440b9215b61c7a9131e638c5b9cd61352dc539c927c614f0757cff8"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 10080

password_hash = PasswordHash.recommended()


fake_users_db = {
    "alice": {
        "username": "alice",
        "hashed_password": "$argon2id$v=19$m=65536,t=3,p=4$+nrnZ7uk3nnbv9VCYCSZZw$r79XsTpZJaJUZPWVwQDI+BKKQyzT6KXk5D/1zDlu7wY",
        "scopes": ["me", "article:create"]
    },
    "bob": {
        "username": "bob",
        "hashed_password": "$argon2id$v=19$m=65536,t=3,p=4$4/sCEdVg2qAdi8NGT/rDFA$rgWlGThjn5wKtNLOROtbEa3pbtc6YgHBp+XT9S2RN/c",
        "scopes": ["me", "article:create", "article:publish"]
    }
}

ouath2_scheme = OAuth2PasswordBearer(
    tokenUrl="token",
    scopes={"me": "Access to own profile", "article:create": "Permission to write new articles", "article:publish": 'Permission to set an article to "published" status'}
)

app = FastAPI()

origins = [
    "http://localhost.tiangolo.com",
    "https://localhost.tiangolo.com",
    "http://localhost",
    "http://localhost:8080",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
)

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
    

class User(BaseModel):
    username: str
    email: EmailStr | None = None
    scopes: list[str] = []

class ExtendedUser(User):
    hashed_password: str

class TokenData(BaseModel):
    username: str | None = None
    scopes: list[str] = []

class Token(BaseModel):
    access_token: str
    token_type: str

class News(BaseModel):
    title: str
    published_data: timedelta

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

def get_user(db, username: str):
    if username in db:
        user_dict = db[username]
        return ExtendedUser(**user_dict)
    
def authenticate_user(db, username: str, password: str):
    user = get_user(fake_users_db, username)
    if not user: 
        return False
    if not password_hash.verify(password, user.hashed_password):
        return False
    return user

def create_access_token(data: dict, expires: timedelta | None = None):
    to_encode = data.copy()
    if expires:
        expire = datetime.now(timezone.utc) + expires
    if not expires:
        expire = datetime.now(timezone.utc) + timedelta(minutes=1000)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_user(security_scopes: SecurityScopes, token: Annotated[str, Depends(ouath2_scheme)]):
    if security_scopes:
        authenticate_value = f'Bearer scope="{security_scopes.scope_str}"'
    else:
        authenticate_value = "Bearer" 
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-AUTHENTICATE": authenticate_value})
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        if username is None:
              raise credentials_exception
        scopes = payload.get("scopes")
        token_data = TokenData(username=username, scopes=scopes)
    except (InvalidTokenError, ValidationError):
        raise credentials_exception
    user = get_user(fake_users_db, username=token_data.username)
    if user is None:
        raise credentials_exception
    for scope in security_scopes.scopes:
        if scope not in token_data.scopes:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="NO PERMISSION for that!",
                headers={"WWW-AUTHENTICATE": authenticate_value},
                )
        return user

@app.post("/token")
async def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()]) -> Token:
    user = authenticate_user(fake_users_db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=400, detail="UNAUTHORISED USER")
    expire_time = timedelta(ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(data={"sub": user.username, "scopes": user.scopes}, expires=expire_time)
    return Token(access_token=access_token, token_type="bearer")

@app.get('/users/me', response_model=User)
async def read_own_items(current_user: Annotated[User, Security(get_current_user, scopes=["me"])]):
    return current_user

@app.post('/submit/')
async def submit_post(news: News, current_user: Annotated[User, Security(get_current_user, scopes=["article:create"])]):
    return news

@app.get('/publish/')
async def publish_post(is_approved: bool, current_user: Annotated[User, Security(get_current_user, scopes=["article:publish"])]):
    if is_approved: 
        return {"published": is_approved}
    if not is_approved:
        return {"published": is_approved}



