from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
from src.controllers.interfaces.user_finder_by_name_interface import UserFinderByNameInterface
from src.errors.error_handler import error_handler


class UserFinderByNameView:
    def __init__(self, controller: UserFinderByNameInterface):
        self.__controller = controller

    async def handle_find_by_name(self, request: HttpRequest) -> HttpResponse:
        try:
            user_name = request.path_params["user_name"]
            response = await self.__controller.find_by_name(user_name)
            return HttpResponse(body=response, status_code=200)
        except Exception as e:
            raise error_handler(e)
