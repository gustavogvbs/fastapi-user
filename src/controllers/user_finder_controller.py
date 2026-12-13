from src.models.repositories.interfaces.user_repository import IUsersRepository

from .interfaces.user_finder_controller import IUserFinderController


class UserFinderController(IUserFinderController):
    def __init__(self, users_repository: IUsersRepository):
        self.__repository = users_repository

    async def find_user_by_name(self, user_name: str) -> dict:
        users = await self.__repository.get_user_by_name(user_name=user_name)
        return self.__format_response(user_list=users)

    def __format_response(self, user_list: list):
        return {"type": "USERS", "count": len(user_list), "attributes": user_list}
