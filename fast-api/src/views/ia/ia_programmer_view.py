from src.controllers.interfaces.ia_programmer_interface import IaProgrammerInterface
from src.errors.error_handler import error_handler
from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse


class IaProgrammerView:
    def __init__(self, controller: IaProgrammerInterface):
        self.__controller = controller

    async def handle_ask(self, request: HttpRequest) -> HttpResponse:
        try:
            user_prompt = request.body["prompt"]
            response = await self.__controller.ask(user_prompt)
            return HttpResponse(body=response, status_code=200)
        except Exception as e:
            raise error_handler(e)
