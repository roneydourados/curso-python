from sqlalchemy import insert, select, update, delete
from src.models.entities.user import User
from src.models.settings.database_connection_handler import DBConnectionHandler


class UserRepository:
    @staticmethod
    async def insert_user(user_info: dict):
        async with DBConnectionHandler() as db:
            new_user = insert(User).values(**user_info)
            await db.session.execute(new_user)
            await db.session.commit()

    @staticmethod
    async def get_user_by_name(user_name: str) -> list[dict]:
        async with DBConnectionHandler() as db:
            query = (
                select(User)
                  .where(User.c.user_name.like(f"%{user_name}%"))
            )
            result = await db.session.execute(query)
            rows = result.fetchall()
            user_list = [dict(row._mapping) for row in rows]
            return user_list

    @staticmethod
    async def get_user_by_id(user_id: int) -> dict | None:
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

    @staticmethod
    async def update_user(user_id: int, user_info: dict):
        async with DBConnectionHandler() as db:
            query = (
                update(User)
                  .where(User.c.id == user_id)
                  .values(**user_info)
            )
            await db.session.execute(query)
            await db.session.commit()

    @staticmethod
    async def delete_user(user_id: int):
        async with DBConnectionHandler() as db:
            query = (
                delete(User)
                  .where(User.c.id == user_id)
            )
            await db.session.execute(query)
            await db.session.commit()
