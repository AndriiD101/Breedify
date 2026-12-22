from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.db.init_db import init_models
# Import the new router
from app.api import tg_users 

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_models()
    yield

app = FastAPI(title="Breedify API", lifespan=lifespan)

# Register the router
# prefix="/tg-users" means all endpoints in that file will start with /tg-users
# tags=["Telegram Users"] groups them nicely in the documentation
app.include_router(tg_users.router, prefix="/tg-users", tags=["Telegram Users"])

@app.get("/")
async def root():
    return {"message": "Welcome to Breedify API"}