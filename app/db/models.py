import sqlalchemy as sa
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"

    user_id = sa.Column(sa.Integer, primary_key=True, autoincrement=True)
    user_name = sa.Column(sa.String, nullable=False)
    user_email = sa.Column(sa.String, unique=True, nullable=False)
    password = sa.Column(sa.String, nullable=False)
    last_update = sa.Column(sa.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    create_on = sa.Column(sa.DateTime, default=datetime.utcnow)

    notes = relationship("Note", back_populates="user")


class Note(Base):
    __tablename__ = "notes"

    note_id = sa.Column(sa.Integer, primary_key=True, autoincrement=True)
    note_title = sa.Column(sa.String, nullable=False)
    note_content = sa.Column(sa.Text)
    last_update = sa.Column(sa.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_on = sa.Column(sa.DateTime, default=datetime.utcnow)

    user_id = sa.Column(sa.Integer, sa.ForeignKey("users.user_id"), nullable=False)
    user = relationship("User", back_populates="notes")
