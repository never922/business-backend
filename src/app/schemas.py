import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models import GitHubUserRole


class GitHubReactionsBase(BaseModel):
    plus_one: int = Field(default=0, ge=0)
    minus_one: int = Field(default=0, ge=0)
    laugh: int = Field(default=0, ge=0)
    confused: int = Field(default=0, ge=0)
    heart: int = Field(default=0, ge=0)
    hooray: int = Field(default=0, ge=0)
    rocket: int = Field(default=0, ge=0)
    eyes: int = Field(default=0, ge=0)


class GitHubReactionsCreate(GitHubReactionsBase):
    pass


class GitHubReactionsUpdate(GitHubReactionsBase):
    pass


class GitHubReactionsRead(GitHubReactionsBase):
    model_config = ConfigDict(from_attributes=True)


class GitHubUserCreate(BaseModel):
    id: int = Field(..., gt=0)
    login: str = Field(..., min_length=1, max_length=255)
    role: GitHubUserRole
    last_reacted: datetime.datetime
    reactions: GitHubReactionsCreate


class GitHubUserUpdate(BaseModel):
    login: str = Field(..., min_length=1, max_length=255)
    role: GitHubUserRole
    last_reacted: datetime.datetime
    reactions: GitHubReactionsUpdate


class GitHubUserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    login: str
    role: GitHubUserRole
    last_reacted: datetime.datetime
    reactions: GitHubReactionsRead