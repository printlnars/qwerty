from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
import models
import schemas

async def create_user(db: AsyncSession, user: schemas.UserCreate):
    db_user = models.User(full_name=user.full_name)
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user

async def get_user_by_id(db: AsyncSession, user_id: int):
    result = await db.execute(select(models.User).filter(models.User.id == user_id))
    return result.scalars().first()

async def create_pass_event(db: AsyncSession, event: schemas.PassEventCreate):
    db_event = models.PassEvent(
        user_id=event.user_id,
        direction=event.direction
    )
    db.add(db_event)
    await db.commit()
    await db.refresh(db_event)
    return db_event

async def get_user_pass_history(db: AsyncSession, user_id: int):
    result = await db.execute(
        select(models.PassEvent)
        .filter(models.PassEvent.user_id == user_id)
        .order_by(models.PassEvent.timestamp.asc())
    )
    return result.scalars().all()
