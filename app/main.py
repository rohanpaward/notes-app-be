from fastapi import FastAPI
from app.api import api_router

app = FastAPI()

# @app.get("/")
# async def root():
#     return {"message": "Welcome to Notes App API"}

app.include_router(api_router)