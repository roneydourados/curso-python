from sqlalchemy import insert, select, update, delete
from src.models.entities.user import User
from src.models.settings.database_connection_handler import DBConnectionHandler

from .interfaces.user_repository import UserRepositoryInterface


class UserRepository(UserRepositoryInterface):
    async def insert_user(self, user_info: dict):
        async with DBConnectionHandler() as db:
            new_user = insert(User).values(**user_info)
            await db.session.execute(new_user)
            await db.session.commit()

    async def get_user_by_name(self, user_name: str) -> list[dict]:
        async with DBConnectionHandler() as db:
            query = (
                select(User)
                  .where(User.c.user_name.ilike(f"%{user_name}%"))
            )
            result = await db.session.execute(query)
            rows = result.fetchall()
            user_list = [dict(row._mapping) for row in rows]
            return user_list

    async def get_user_by_id(self, user_id: int) -> dict | None:
        async with DBConnectionHandler() as db:
            query = (
                select(User)
                  .where(User.c.id == user_id)
            )
            result = await db.session.execute(query)
            row = result.fetchone()
            if row:
                return dict(row._mapping)
            return None

    async def update_user(self, user_id: int, user_info: dict):
        async with DBConnectionHandler() as db:
            query = (
                update(User)
                  .where(User.c.id == user_id)
                  .values(**user_info)
            )
            await db.session.execute(query)
            await db.session.commit()

    async def delete_user(self, user_id: int):
        async with DBConnectionHandler() as db:
            query = (
                delete(User)
                  .where(User.c.id == user_id)
            )
            await db.session.execute(query)
            await db.session.commit()
