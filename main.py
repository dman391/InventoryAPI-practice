from database import engine, Base
import models 
from fastapi import FastAPI
from routers import category_router

app = FastAPI(title = "Inventory Managment API")

app.include_router(category_router)

@app.get("/")
def read_root():
    return {"message" : "Welcome to the inventory mangment API"}

@app.get("/health")
def read_health():
    return {"status": "healthy"}

Base.metadata.create_all(engine)

