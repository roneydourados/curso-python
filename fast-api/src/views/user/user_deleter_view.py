from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
from src.controllers.interfaces.user_deleter_interface import UserDeleterInterface


class UserDeleterView:
    def __init__(self, controller: UserDeleterInterface):
        self.__controller = controller

    async def handle_delete_user(self, request: HttpRequest) -> HttpResponse:
        user_id = request.path_params["user_id"]
        response = await self.__controller.delete_user(user_id)
        return HttpResponse(body=response, status_code=200)
