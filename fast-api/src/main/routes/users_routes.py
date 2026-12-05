from fastapi import APIRouter
from fastapi.responses import JSONResponse
from src.main.composer.user_deleter_composer import user_deleter_composer
from src.main.composer.user_finder_by_name_composer import user_finder_by_name_composer
from src.main.composer.user_finder_composer import user_finder_composer
from src.main.composer.user_register_composer import user_register_composer
from src.main.composer.user_updater_composer import user_updater_composer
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


@users_routes.get("/users/{user_id}")
async def get_user_by_id(user_id: int):
    http_request = HttpRequest(path_params={"user_id": user_id})
    user_finder = user_finder_composer()
    http_response = await user_finder.handle_find_by_id(http_request)
    return JSONResponse(
        content=http_response.body,
        status_code=http_response.status_code
    )


@users_routes.put("/users/{user_id}")
async def atualizar(user_id: int, body: UserInput):
    http_request = HttpRequest(
        body=dict(body),
        path_params={"user_id": user_id},
    )
    user_updater = user_updater_composer()
    http_response = await user_updater.handle_update_user(http_request)
    return JSONResponse(
        content=http_response.body,
        status_code=http_response.status_code
    )


@users_routes.delete("/users/{user_id}")
async def deletar(user_id: int):
    http_request = HttpRequest(path_params={"user_id": user_id})
    user_deleter = user_deleter_composer()
    http_response = await user_deleter.handle_delete_user(http_request)
    return JSONResponse(
        content=http_response.body,
        status_code=http_response.status_code
    )
