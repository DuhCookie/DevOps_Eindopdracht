from typing import Union
from fastapi import FastAPI
from app.directors.router import router as directors_router

app = FastAPI()

app.include_router(directors_router)

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}