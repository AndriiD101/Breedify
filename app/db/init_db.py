from app.db.base import Base
from app.db.session import engine
from app.models.tg_user import TG_User  # Import models so they are registered

async def init_models():
    async with engine.begin() as conn:
        # This line says: "If a table doesn't exist, create it."
        await conn.run_sync(Base.metadata.create_all)