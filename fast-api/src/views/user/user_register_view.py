from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
from src.controllers.interfaces.user_register_interface import UserRegisterInterface
from src.errors.error_handler import error_handler


class UserRegisterView:
    def __init__(self, controller: UserRegisterInterface):
        self.__controller = controller

    async def handle_register_user(self, request: HttpRequest) -> HttpResponse:
        try:
            user_data = request.body
            response = await self.__controller.register_user(user_data)
            return HttpResponse(body=response, status_code=201)
        except Exception as e:
            raise error_handler(e)