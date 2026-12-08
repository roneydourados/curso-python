from fastapi import APIRouter
from fastapi.responses import JSONResponse

from src.main.composer.ia_programmer_composer import ia_programmer_composer
from src.validators.ia_programmer_validator import IaProgrammerInput
from src.views.http_types.http_request import HttpRequest

ia_routes = APIRouter(tags=["IA"])


@ia_routes.post("/ia/programmer")
async def ask_programmer(body: IaProgrammerInput):
    http_request = HttpRequest(body=dict(body))
    ia_programmer = ia_programmer_composer()
    http_response = await ia_programmer.handle_ask(http_request)
    return JSONResponse(
        content=http_response.body,
        status_code=http_response.status_code,
    )
