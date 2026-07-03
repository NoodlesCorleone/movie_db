# crud操作
from sqlalchemy.ext.asyncio import AsyncSession
from .models import Movie
from sqlmodel import select, desc
from .schemas import MovieUpdateModel, MovieCreateModel


class MovieService:
    async def get_all_movies(self, session: AsyncSession):
        stmt = select(Movie).order_by(desc(Movie.created_at))
        results = await session.execute(stmt)
        return results.scalars().all()

    async def get_movie(self, session: AsyncSession, movie_uid: str):
        stmt = select(Movie).where(Movie.uid == movie_uid)
        results = await session.execute(stmt)
        # scalars是将 包含对象的元组 变成 纯对象列表
        return results.scalars().one_or_none()

    async def create_movie(self, session: AsyncSession, movie_data: MovieCreateModel):
        new_movie_data = Movie(**movie_data.model_dump())
        session.add(new_movie_data)
        await session.commit()
        await session.refresh(new_movie_data)
        return new_movie_data

    async def update_movie(self, session: AsyncSession, movie_uid: str, update_data: MovieUpdateModel):
        movie_to_update = await self.get_movie(session, movie_uid)
        if movie_to_update is not None:
            update_data_dict = update_data.model_dump()
            for key, value in update_data_dict.items():
                # 等价于movie_to_update.key = value
                setattr(movie_to_update, key, value)
            # 创建对象movie_to_update的时候orm有追踪能力
            await session.commit()  # 必须写
            await session.refresh(movie_to_update)
            return movie_to_update
        else:
            return None

    async def delete_movie(self, session: AsyncSession, movie_uid: str):
        movie_to_delete = await self.get_movie(session, movie_uid)
        if movie_to_delete is not None:
            await session.delete(movie_to_delete)
            await session.commit()
            # 删除后绝对不能用refresh
            # await session.refresh(movie_to_delete)
            return {'message': 'Movie successfully deleted'}
        else:
            return None
