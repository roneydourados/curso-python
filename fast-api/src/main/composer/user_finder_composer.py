from src.models.repositories.user_repository import UserRepository
from src.controllers.user.user_finder_controller import UserFinderController
from src.views.user.user_finder_view import UserFinderView

def user_finder_composer() -> UserFinderView:
    model = UserRepository()
    controller = UserFinderController(model)
    view = UserFinderView(controller)
    return view
