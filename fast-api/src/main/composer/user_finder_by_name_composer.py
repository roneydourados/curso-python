from src.models.repositories.user_repository import UserRepository
from src.controllers.user.user_finder_by_name_controller import UserFinderByNameController
from src.views.user.user_finder_by_name_view import UserFinderByNameView

def user_finder_by_name_composer() -> UserFinderByNameView:
    model = UserRepository()
    controller = UserFinderByNameController(model)
    view = UserFinderByNameView(controller)
    return view
