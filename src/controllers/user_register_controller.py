from src.errors.error_types.http_bad_request import HttpBadRequestError
from src.models.repositories.interfaces.user_repository import IUsersRepository

from .interfaces.user_register_controller import IUserRegisterController


class UserRegisterController(IUserRegisterController):
    def __init__(self, users_repository: IUsersRepository):
        self.__repository = users_repository

    async def register_user(self, user_data: dict) -> dict:
        self.__validator_user_data(user_data=user_data)
        await self.__registry_user(user_data=user_data)

        return self.__format_response(user_data=user_data)

    def __validator_user_data(self, user_data: dict) -> None:
        age = user_data["age"]
        uf = user_data["uf"].upper()

        if uf not in ["MG", "SP", "PR", "SC"]:
            raise HttpBadRequestError("Estado invalido para cadastro!")

        if age < 0 or age > 120:
            raise HttpBadRequestError("Idade invalida para cadastro!")

    async def __registry_user(self, user_data: dict) -> None:
        await self.__repository.insert_users(user_infos=user_data)

    def __format_response(self, user_data: dict):
        return {"type": "USERS", "count": 1, "attributes": user_data}
