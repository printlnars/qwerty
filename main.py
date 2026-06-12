from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from database import engine, Base, get_db
import crud
import schemas
from typing import List

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()

app = FastAPI(lifespan=lifespan)

@app.post("/users/", response_model=schemas.UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(user: schemas.UserCreate, db: AsyncSession = Depends(get_db)):
    return await crud.create_user(db=db, user=user)

@app.post("/events/", response_model=schemas.PassEventResponse, status_code=status.HTTP_201_CREATED)
async def create_event(event: schemas.PassEventCreate, db: AsyncSession = Depends(get_db)):
    db_user = await crud.get_user_by_id(db, user_id=event.user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return await crud.create_pass_event(db=db, event=event)

@app.get("/users/{user_id}/history", response_model=List[schemas.PassEventResponse])
async def get_user_history(user_id: int, db: AsyncSession = Depends(get_db)):
    db_user = await crud.get_user_by_id(db, user_id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return await crud.get_user_pass_history(db=db, user_id=user_id)
