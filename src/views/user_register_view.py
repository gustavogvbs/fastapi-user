from src.controllers.interfaces.user_register_controller import IUserRegisterController
from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
from src.views.interface.view_interface import ViewInterface


class UserRegisterView(ViewInterface):
    def __init__(self, controller: IUserRegisterController):
        self.__controller = controller

    async def handle(self, request: HttpRequest) -> HttpResponse:
        user_data = request.body
        body_response = await self.__controller.register_user(user_data=user_data)

        return HttpResponse(body=body_response, status_code=201)
