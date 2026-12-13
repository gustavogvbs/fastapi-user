from src.controllers.interfaces.user_deleter_controller import IUserDeleterController
from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
from src.views.interface.view_interface import ViewInterface


class UserDeleterView(ViewInterface):
    def __init__(self, controller: IUserDeleterController):
        self.__controller = controller

    async def handle(self, request: HttpRequest) -> HttpResponse:
        user_id = request.param["user_id"]
        body_response = await self.__controller.delete(user_id=user_id)

        return HttpResponse(body=body_response, status_code=204)
