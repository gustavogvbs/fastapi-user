from src.controllers.interfaces.user_finder_controller import IUserFinderController
from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
from src.views.interface.view_interface import ViewInterface


class UserFinderView(ViewInterface):
    def __init__(self, controller: IUserFinderController):
        self.__controller = controller

    async def handle(self, request: HttpRequest) -> HttpResponse:
        user_name = request.param["user_name"]
        body_response = await self.__controller.find_user_by_name(user_name=user_name)

        return HttpResponse(body=body_response, status_code=200)
