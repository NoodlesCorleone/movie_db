import uuid
from sqlalchemy.dialects import mysql
from datetime import datetime, date
from sqlmodel import SQLModel, Column, Field


# ORM类可以直接类名调用字段，这是非常特别之处
class Movie(SQLModel, table=True):
    __tablename__ = 'movies'
    uid: uuid.UUID = Field(
        sa_column=Column(
            mysql.CHAR(36),
            primary_key=True,
            index=True,
            nullable=False
        ),
        default_factory=uuid.uuid4,
    )
    movie_name: str
    director: str
    publisher: str
    publisher_date: date
    actor_count: int
    language: str
    created_at: datetime = Field(sa_column=Column(mysql.TIMESTAMP), default_factory=datetime.now)
    updated_at: datetime = Field(
        sa_column=Column(mysql.TIMESTAMP, onupdate=datetime.now),
        default_factory=datetime.now
    )

    def __repr__(self):
        return f'<Movie {self.movie_name}>'
