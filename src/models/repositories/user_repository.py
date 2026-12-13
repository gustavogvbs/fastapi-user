from sqlalchemy import delete, insert, select

from src.models.entities.users import Users
from src.models.settings.connection_handler import DBConnectionHandler

from .interfaces.user_repository import IUsersRepository


class UsersRepository(IUsersRepository):
    async def insert_users(self, user_infos: dict) -> None:
        async with DBConnectionHandler() as db:
            query = insert(Users).values(**user_infos)
            await db.session.execute(query)
            await db.session.commit()

    async def get_user_by_name(self, user_name: str) -> list[Users]:
        async with DBConnectionHandler() as db:
            query = select(Users).where(Users.user_name == user_name)

            result = await db.session.execute(query)
            users_list = result.scalars().all()

            return users_list

    async def delete_user(self, user_id: int) -> None:
        async with DBConnectionHandler() as db:
            query = delete(Users).where(Users.id == user_id)
            await db.session.execute(query)
            await db.session.commit()
