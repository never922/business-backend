"""Application models."""

import datetime
import enum

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class GitHubUserRole(str, enum.Enum):
    internal = "internal"
    external = "external"
    admin = "admin"


class GitHubUser(Base):
    __tablename__ = "github_users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    login: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    role: Mapped[GitHubUserRole] = mapped_column(
        Enum(GitHubUserRole, name="github_user_role"),
        nullable=False,
    )
    last_reacted: Mapped[datetime.datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.datetime.now(datetime.UTC),
    )

    reactions: Mapped["GitHubReactions"] = relationship(
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan",
        lazy="selectin",
    )


class GitHubReactions(Base):
    __tablename__ = "github_reactions"

    user_id: Mapped[int] = mapped_column(
        ForeignKey("github_users.id", ondelete="CASCADE"),
        primary_key=True,
    )

    plus_one: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    minus_one: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    laugh: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    confused: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    heart: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    hooray: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    rocket: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    eyes: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    user: Mapped[GitHubUser] = relationship(back_populates="reactions")