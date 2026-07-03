import uuid
from datetime import datetime
from sqlmodel import Field
from pydantic import BaseModel


class UserModel(BaseModel):
    uid:uuid.UUID
    username: str
    email: str
    is_verified: bool
    created_at: datetime
    updated_at: datetime


class UserCreateModel(BaseModel):
    username: str
    password: str
    email: str


class UserLoginModel(BaseModel):
    email: str = Field(max_length=40)
    password: str = Field(max_length=16)
