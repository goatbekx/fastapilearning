from pydantic import BaseModel
from typing import Annotated
from fastapi import Body, FastAPI, Cookie, Header, Response

class Cookies(BaseModel):
    model_config = {"extra": "forbid"}
# YOU CAN ALSO TURN OFF EXTRA COOKIES AND HEADERS
    session_id: str
    fatebook_tracker: str | None = None
    googall_tracker: str | None = None                                                                                                                                  

class CommonHeaders(BaseModel):
    model_config = {"extra": "forbid"}

    host: str
    save_data: bool
    if_modified_since: str | None = None
    traceparent: str | None = None
    x_tag: list[str] = []