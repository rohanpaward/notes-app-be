from fastapi import APIRouter
from app.api import auth, notes  # import auth and notes routers

api_router = APIRouter()

@api_router.get("/", tags=["root"])
async def root():
    return {"message": "Welcome to Notes App API"}

api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(notes.router, prefix="/notes", tags=["notes"])
