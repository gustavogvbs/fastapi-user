import pytest

from .user_repository import UsersRepository


@pytest.mark.asyncio
@pytest.mark.skip(reason="Insert in DB - Integration Test")
async def test_insert_user():
    new_user = {"user_name": "NewUser", "age": 99, "uf": "SP"}

    repo = UsersRepository()
    await repo.insert_users(new_user)


@pytest.mark.asyncio
@pytest.mark.skip(reason="Get in DB - Integration Test")
async def test_get_user_by_name():
    repo = UsersRepository()
    response = await repo.get_user_by_name("NewUser")

    assert response[0].user_name == "NewUser"


@pytest.mark.asyncio
@pytest.mark.skip(reason="Delete in DB - Integration Test")
async def test_delete_user():
    repo = UsersRepository()
    await repo.delete_user(1)
