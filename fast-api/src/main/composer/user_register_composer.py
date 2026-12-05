from src.models.repositories.user_repository import UserRepository
from src.controllers.user.user_register_controller import UserRegisterController
from src.views.user.user_register_view import UserRegisterView

def user_register_composer() -> UserRegisterView:
    model = UserRepository()
    controller = UserRegisterController(model)
    view = UserRegisterView(controller)
    return view