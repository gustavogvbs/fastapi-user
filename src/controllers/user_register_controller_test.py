import pytest

from src.errors.error_types.http_bad_request import HttpBadRequestError

from .user_register_controller import UserRegisterController


class UserRepositoryMock:
    def __init__(self):
        self.data = {}

    async def insert_users(self, user_infos: dict):
        self.data["user_data"] = user_infos


@pytest.mark.asyncio
async def test_register_user():
    repo = UserRepositoryMock()
    controller = UserRegisterController(users_repository=repo)
    user_data = {"user_name": "NewUser", "age": 99, "uf": "SP"}

    response = await controller.register_user(user_data=user_data)

    assert response["type"] == "USERS"
    assert response["count"] == 1
    assert response["attributes"]["user_name"] == "NewUser"


@pytest.mark.asyncio
async def test_register_user_with_age_error():
    repo = UserRepositoryMock()
    controller = UserRegisterController(users_repository=repo)
    user_data = {"user_name": "NewUser", "age": 121, "uf": "SP"}

    with pytest.raises(HttpBadRequestError, match="Idade invalida para cadastro!"):
        await controller.register_user(user_data=user_data)


@pytest.mark.asyncio
async def test_register_user_with_uf_error():
    repo = UserRepositoryMock()
    controller = UserRegisterController(users_repository=repo)
    user_data = {"user_name": "NewUser", "age": 18, "uf": "BA"}

    with pytest.raises(HttpBadRequestError, match="Estado invalido para cadastro!"):
        await controller.register_user(user_data=user_data)
