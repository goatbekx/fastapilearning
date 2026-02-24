from typing import Annotated, Literal
from fastapi import FastAPI, Query, Path, Body
from pydantic import AfterValidator, BaseModel, Field

#BODYNESTEDMODELS

app = FastAPI()

class Product(BaseModel):
    name: str = Field(min_length=1, max_length=188)
    price: float = Field(ge=0.5)

class Delivery(BaseModel):
    courier_name: str
    address: str

class Order(BaseModel):
    order_id: int = Field(ge=0)
    items: list[Product] 
    tags: list[str] | None = None
    delivery_info: Delivery


@app.post("/orders/create")
async def create_order(order: Order):
    return f"Order #{order.order_id} is succesfuly created. Click here to see the delivery info"