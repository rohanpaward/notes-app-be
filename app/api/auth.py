from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.security import OAuth2PasswordRequestForm
import sqlalchemy as sa
from sqlalchemy.orm import selectinload

from app.db.session import get_session as get_db
from app.db.models import User
from app.schemas.schemas import UserCreate, UserOut, LoginRequest
from app.core.auth import hash_password, verify_password, create_access_token

router = APIRouter()

@router.post("/register", response_model=UserOut)
async def register(user: UserCreate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(sa.select(User).filter(User.user_email == user.user_email))
    existing_user = result.scalars().first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = User(
        user_name=user.user_name,
        user_email=user.user_email,
        password=hash_password(user.password)
    )
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)

    # Reload with notes eager loaded
    result = await db.execute(
        sa.select(User)
        .options(selectinload(User.notes))
        .filter(User.user_id == new_user.user_id)
    )
    user_with_notes = result.scalars().first()

    return UserOut.from_orm(user_with_notes)

@router.post("/login")
async def login(login_data: LoginRequest, db: AsyncSession = Depends(get_db)):
    result = await db.execute(sa.select(User).filter(User.user_email == login_data.username))
    user = result.scalars().first()
    if not user or not verify_password(login_data.password, user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    access_token = create_access_token(data={"sub": user.user_email})
    return {"access_token": access_token, "token_type": "bearer"}
