import pytest

from .user_deleter_controller import UserDeleterController


class UserRepositoryMock:
    def __init__(self):
        self.data = {}

    async def delete_user(self, user_id: int) -> None:
        self.data["user_id"] = user_id


@pytest.mark.asyncio
async def test_delete_user():
    repo = UserRepositoryMock()
    controller = UserDeleterController(users_repository=repo)

    response = await controller.delete(user_id=1)

    assert response["type"] == "USERS"
    assert response["count"] == 1
