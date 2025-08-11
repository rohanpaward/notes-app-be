from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

class NoteBase(BaseModel):
    note_title: str
    note_content: Optional[str] = None

class NoteCreate(NoteBase):
    pass

class NoteUpdate(NoteBase):
    pass  # only fields to update, no message here

class NoteOut(NoteBase):
    note_id: int
    last_update: datetime
    created_on: datetime

    class Config:
        from_attributes = True

# New response model for update success with message and note data
class NoteUpdateResponse(BaseModel):
    message: str
    note: NoteOut

class UserBase(BaseModel):
    user_name: str
    user_email: EmailStr

class UserCreate(UserBase):
    password: str

class UserOut(UserBase):
    user_id: int
    last_update: datetime
    create_on: datetime
    notes: List[NoteOut] = []

    class Config:
        from_attributes = True

class LoginRequest(BaseModel):
    username: EmailStr
    password: str
