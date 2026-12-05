from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
from src.controllers.interfaces.user_updater_interface import UserUpdaterInterface
from src.errors.error_handler import error_handler


class UserUpdaterView:
    def __init__(self, controller: UserUpdaterInterface):
        self.__controller = controller

    async def handle_update_user(self, request: HttpRequest) -> HttpResponse:
        try:
            user_id = request.path_params["user_id"]
            user_data = request.body
            response = await self.__controller.update_user(user_id, user_data)
            return HttpResponse(body=response, status_code=200)
        except Exception as e:
            raise error_handler(e)
