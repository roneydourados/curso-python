from fastapi import APIRouter
from fastapi.responses import JSONResponse
from src.main.composer.user_finder_by_name_composer import user_finder_by_name_composer
from src.main.composer.user_register_composer import user_register_composer
from src.validators.user_register_validator import UserInput
from src.views.http_types.http_request import HttpRequest

users_routes = APIRouter(tags=["Usuários"])

@users_routes.post("/users")
async def criar(body: UserInput):
    http_request = HttpRequest(body=dict(body))
    user_register = user_register_composer()
    http_response = await user_register.handle_register_user(http_request)
    return JSONResponse(
        content=http_response.body,
        status_code=http_response.status_code
    )

@users_routes.get("/users/byname/{user_name}")
async def get_user_by_name(user_name: str):
    http_request = HttpRequest(path_params={"user_name": user_name})
    user_finder_by_name = user_finder_by_name_composer()
    http_response = await user_finder_by_name.handle_find_by_name(http_request)
    return JSONResponse(
        content=http_response.body,
        status_code=http_response.status_code
    )