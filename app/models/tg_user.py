from sqlalchemy import Column, Integer, String
from app.db.base import Base
from pydantic import BaseModel
from typing import Optional


class TG_User(Base):
    __tablename__ = "TG_Users"
    
    id = Column(Integer, primary_key=True, index=True)
    UserName = Column(String, unique=True, index=True)
    FirstName = Column(String)
    LastName = Column(String)


# This defines the data we expect to RECEIVE from the bot
class TGUserCreate(BaseModel):
    id: int  # We expect the Telegram ID here
    UserName: Optional[str] = None
    FirstName: Optional[str] = None
    LastName: Optional[str] = None

# This defines the data we RETURN to the client (response)
class TGUserResponse(BaseModel):
    id: int
    UserName: Optional[str]
    
    class Config:
        from_attributes = True # Allows Pydantic to read from SQLAlchemy models