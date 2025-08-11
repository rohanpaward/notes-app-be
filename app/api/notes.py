from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
from datetime import datetime

from app.db.session import get_session as get_db
from app.schemas.schemas import NoteCreate, NoteOut, NoteUpdate, NoteUpdateResponse
from app.db.models import Note, User
from app.core.auth import get_current_user

router = APIRouter()

@router.post("/add", response_model=NoteOut, status_code=status.HTTP_201_CREATED)
async def create_note(
    note_in: NoteCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    new_note = Note(
        note_title=note_in.note_title,
        note_content=note_in.note_content,
        user_id=current_user.user_id,
        created_on=datetime.utcnow(),
        last_update=datetime.utcnow(),
    )
    db.add(new_note)
    await db.commit()
    await db.refresh(new_note)
    return new_note


@router.get("/", response_model=List[NoteOut])
async def get_notes(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(Note)
        .where(Note.user_id == current_user.user_id)
        .order_by(Note.created_on.desc())
    )
    notes = result.scalars().all()
    return notes


@router.get("/{note_id}", response_model=NoteOut)
async def get_note(
    note_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(Note)
        .where(Note.note_id == note_id, Note.user_id == current_user.user_id)
    )
    note = result.scalar_one_or_none()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@router.put("/{note_id}", response_model=NoteUpdateResponse)
async def update_note(
    note_id: int,
    note_in: NoteUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(Note)
        .where(Note.note_id == note_id, Note.user_id == current_user.user_id)
    )
    note = result.scalar_one_or_none()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    note.note_title = note_in.note_title
    note.note_content = note_in.note_content
    note.last_update = datetime.utcnow()

    db.add(note)
    await db.commit()
    await db.refresh(note)
    return {"message": "Note updated successfully", "note": note}


@router.delete("/{note_id}", status_code=status.HTTP_200_OK)
async def delete_note(
    note_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(Note)
        .where(Note.note_id == note_id, Note.user_id == current_user.user_id)
    )
    note = result.scalar_one_or_none()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    await db.delete(note)
    await db.commit()
    return {"message": "Note deleted successfully"}

