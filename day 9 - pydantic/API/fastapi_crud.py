from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Define Item model
class Item(BaseModel):
    name: str
    price: float

# Temporary  storage
items = {}

# CREATE
@app.post("/items/")
async def create_item(item: Item):
    item_id = len(items) + 1
    items[item_id] = item
    return {"id": item_id, "item": item}

# READ