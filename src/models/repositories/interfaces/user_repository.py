from abc import ABC, abstractmethod

from src.models.entities.users import Users


class IUsersRepository(ABC):
    @abstractmethod
    async def insert_users(self, user_infos: dict) -> None:
        pass

    @abstractmethod
    async def get_user_by_name(self, user_name: str) -> list[Users]:
        pass

    @abstractmethod
    async def delete_user(self, user_id: int) -> None:
        pass
