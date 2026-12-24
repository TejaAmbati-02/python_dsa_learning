# pip install "fastapi[standard]"
# fastapi dev main.py
# fastapi --help


from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional


class Item(BaseModel):
    name: str
    price: int
    tax : Optional[float] = None

app = FastAPI()


@app.get("/")
async def read_items():
    return {"message": "Hello, World!"}


@app.get("/message")
async def read_root():
    return {"message": "Hello, World!"}

@app.get("/name")
async def read_name():
    return {"message": "Teja!"}



@app.get("/items/{item_name}")
async def get_items(item_name : str, company: str|None = None):
    return {"item_name": item_name, "Company": company}



@app.get("/items")
async def all_items(skip:int = 1, limit:int=10):
    dummy_data = [
        {'name':"lap1", 'price': 100},
        {'name':"lap2", 'price': 200, "tax": 10.10},
        {'name':"lap3", 'price': 200},
        {'name':"lap4", 'price': 200, "offer": 20},
    ]

    dummy_data = dummy_data[skip: skip + limit]
    return [Item(**item) for item in dummy_data]