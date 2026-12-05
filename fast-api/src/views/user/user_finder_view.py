from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
from src.controllers.interfaces.user_finder_interface import UserFinderInterface


class UserFinderView:
    def __init__(self, controller: UserFinderInterface):
        self.__controller = controller

    async def handle_find_by_id(self, request: HttpRequest) -> HttpResponse:
        user_id = request.path_params["user_id"]
        response = await self.__controller.find_by_id(user_id)
        return HttpResponse(body=response, status_code=200)
