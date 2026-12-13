import pytest

from src.models.entities.users import Users

from .user_finder_controller import UserFinderController


class UserRepositoryMock:
    def __init__(self):
        self.data = {}

    async def get_user_by_name(self, user_name: str) -> list[Users]:
        self.data["user_name"] = user_name
        return [
            Users(user_name="FulanoDeTal", age=20, uf="SP"),
            Users(user_name="FulanoDeTal", age=28, uf="PR"),
        ]


@pytest.mark.asyncio
async def test_finder_users():
    repo = UserRepositoryMock()
    controller = UserFinderController(users_repository=repo)

    response = await controller.find_user_by_name(user_name="FulanoDeTal")

    assert response["type"] == "USERS"
    assert response["count"] == 2
    assert response["attributes"][0].user_name == "FulanoDeTal"
