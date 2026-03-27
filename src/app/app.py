"""FastAPI application entrypoint."""

import logging
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import Base, engine, get_db
from app.models import GitHubReactions, GitHubUser
from app.schemas import (
    GitHubUserCreate,
    GitHubUserRead,
    GitHubUserUpdate,
)


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

logger = logging.getLogger(__name__)



@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    logger.info("Database tables ensured")
    yield


app = FastAPI(lifespan=lifespan)


# Health check
@app.get("/")
async def root():
    return {"status": "ok"}


# List users

@app.get("/users", response_model=list[GitHubUserRead])
async def list_users(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(GitHubUser))
    users = result.scalars().all()
    return users


# Get user

@app.get("/users/{user_id}", response_model=GitHubUserRead)
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    user = await db.get(GitHubUser, user_id)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user


# Create user

@app.post("/users", response_model=GitHubUserRead, status_code=status.HTTP_201_CREATED)
async def create_user(data: GitHubUserCreate, db: AsyncSession = Depends(get_db)):

    user = GitHubUser(
        id=data.id,
        login=data.login,
        role=data.role,
        last_reacted=data.last_reacted,
    )

    reactions = GitHubReactions(
        user=user,
        plus_one=data.reactions.plus_one,
        minus_one=data.reactions.minus_one,
        laugh=data.reactions.laugh,
        confused=data.reactions.confused,
        heart=data.reactions.heart,
        hooray=data.reactions.hooray,
        rocket=data.reactions.rocket,
        eyes=data.reactions.eyes,
    )

    db.add(user)
    db.add(reactions)

    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=409, detail="User already exists")

    await db.refresh(user)

    logger.info("User created: %s", user.login)

    return user


# Update user

@app.put("/users/{user_id}", response_model=GitHubUserRead)
async def update_user(
    user_id: int,
    data: GitHubUserUpdate,
    db: AsyncSession = Depends(get_db),
):
    user = await db.get(GitHubUser, user_id)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.login = data.login
    user.role = data.role
    user.last_reacted = data.last_reacted

    reactions = user.reactions

    reactions.plus_one = data.reactions.plus_one
    reactions.minus_one = data.reactions.minus_one
    reactions.laugh = data.reactions.laugh
    reactions.confused = data.reactions.confused
    reactions.heart = data.reactions.heart
    reactions.hooray = data.reactions.hooray
    reactions.rocket = data.reactions.rocket
    reactions.eyes = data.reactions.eyes

    await db.commit()
    await db.refresh(user)

    logger.info("User updated: %s", user.login)

    return user


# Delete user

@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int, db: AsyncSession = Depends(get_db)):

    user = await db.get(GitHubUser, user_id)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    await db.delete(user)
    await db.commit()

    logger.info("User deleted: %s", user.login)