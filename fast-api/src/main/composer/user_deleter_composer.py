from src.models.repositories.user_repository import UserRepository
from src.controllers.user.user_deleter_controller import UserDeleterController
from src.views.user.user_deleter_view import UserDeleterView

def user_deleter_composer() -> UserDeleterView:
    model = UserRepository()
    controller = UserDeleterController(model)
    view = UserDeleterView(controller)
    return view
