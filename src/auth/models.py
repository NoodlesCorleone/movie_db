import uuid
from datetime import datetime
from sqlalchemy import Column
from sqlmodel import SQLModel, Field
import sqlalchemy.dialects.mysql as mysql
from typing import Optional


class User(SQLModel, table=True):
    __tablename__ = "user"
    uid: uuid.UUID = Field(
        sa_column=Column(
            # mysql.CHAR(36)要放在最前面
            mysql.CHAR(36),
            primary_key=True,
            index=True,
            nullable=False
        ),
        default_factory=uuid.uuid4
    )
    username: str
    email: str
    is_verified: bool = Field(default=False)
    password: str = Field(exclude=True)
    created_at: datetime = Field(sa_column=Column(mysql.TIMESTAMP), default_factory=datetime.now)
    updated_at: datetime = Field(sa_column=Column(mysql.TIMESTAMP, onupdate=datetime.now), default_factory=datetime.now)
    def __repr__(self):
        return f"<User: {self.username}>"