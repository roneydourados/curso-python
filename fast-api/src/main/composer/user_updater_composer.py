from src.models.repositories.user_repository import UserRepository
from src.controllers.user.user_updater_controller import UserUpdaterController
from src.views.user.user_updater_view import UserUpdaterView

def user_updater_composer() -> UserUpdaterView:
    model = UserRepository()
    controller = UserUpdaterController(model)
    view = UserUpdaterView(controller)
    return view
