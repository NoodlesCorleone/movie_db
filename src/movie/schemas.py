# 前后端数据格式
# 前后端接口的「数据契约」
# 前端传给后端什么格式、后端返回给前端什么格式
from pydantic import BaseModel
from datetime import datetime, date
import uuid


class MOVIE(BaseModel):
    uid: uuid.UUID
    movie_name: str
    director: str
    publisher: str
    publisher_date: date
    actor_count: int
    language: str
    created_at: datetime
    updated_at: datetime


class MovieCreateModel(BaseModel):
    movie_name: str
    director: str
    publisher: str
    publisher_date: date
    actor_count: int
    language: str


class MovieUpdateModel(BaseModel):
    movie_name: str
    director: str
    publisher: str
    actor_count: int
    language: str
