from src.models.repositories.interfaces.user_repository import IUsersRepository

from .interfaces.user_deleter_controller import IUserDeleterController


class UserDeleterController(IUserDeleterController):
    def __init__(self, users_repository: IUsersRepository):
        self.__repository = users_repository

    async def delete(self, user_id: int) -> dict:
        await self.__repository.delete_user(user_id)

        return {
            "type": "USERS",
            "count": 1,
        }
