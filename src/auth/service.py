from sqlalchemy.ext.asyncio import AsyncSession
from .models import User
from .schemas import UserCreateModel
from sqlmodel import select
from .utils import generate_password_hash


class UserService():
    async def get_user_by_email(self, email:str,session: AsyncSession):
        stmt = select(User).where(User.email == email)
        result = await session.execute(stmt)
        return result.scalars().one_or_none()

    async def user_exists(self, email:str,session: AsyncSession):
        user = await self.get_user_by_email(email,session)
        return user

    async def create_user(self, user_data:UserCreateModel, session: AsyncSession):
        user_data_dict = user_data.model_dump()
        new_user = User(**user_data_dict)
        new_user.password = generate_password_hash(new_user.password)
        session.add(new_user)
        await session.commit()
        return new_user