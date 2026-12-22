from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.db.session import get_db
from app.models.tg_user import TG_User
from app.schemas.tg_user import TGUserCreate, TGUserResponse

router = APIRouter()

@router.post("/", response_model=TGUserResponse)
async def create_tg_user(user_in: TGUserCreate, db: AsyncSession = Depends(get_db)):
    """
    Create a new Telegram User or return existing one.
    """
    # 1. Check if user already exists
    result = await db.execute(select(TG_User).where(TG_User.id == user_in.id))
    existing_user = result.scalars().first()
    
    if existing_user:
        # If user exists, we might want to update their info, 
        # but for now let's just return the existing user.
        return existing_user

    # 2. Create new user instance
    new_user = TG_User(
        id=user_in.id,
        UserName=user_in.UserName,
        FirstName=user_in.FirstName,
        LastName=user_in.LastName
    )
    
    # 3. Add to DB and commit
    db.add(new_user)
    try:
        await db.commit()
        await db.refresh(new_user)
        return new_user
    except Exception as e:
        await db.rollback()
        raise HTTPException(status_code=500, detail=str(e))