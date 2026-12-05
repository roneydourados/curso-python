from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
from src.controllers.interfaces.user_finder_by_name_interface import UserFinderByNameInterface


class UserFinderByNameView:
    def __init__(self, controller: UserFinderByNameInterface):
        self.__controller = controller

    async def handle_find_by_name(self, request: HttpRequest) -> HttpResponse:
        user_name = request.path_params["user_name"]
        response = await self.__controller.find_by_name(user_name)
        return HttpResponse(body=response, status_code=200)
