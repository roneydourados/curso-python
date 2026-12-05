from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
from src.controllers.interfaces.user_deleter_interface import UserDeleterInterface
from src.errors.error_handler import error_handler


class UserDeleterView:
    def __init__(self, controller: UserDeleterInterface):
        self.__controller = controller

    async def handle_delete_user(self, request: HttpRequest) -> HttpResponse:
        try:
            user_id = request.path_params["user_id"]
            response = await self.__controller.delete_user(user_id)
            return HttpResponse(body=response, status_code=200)
        except Exception as e:
            raise error_handler(e)
