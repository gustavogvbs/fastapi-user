from src.controllers.user_finder_controller import UserFinderController
from src.errors.erro_handler import handle_errors
from src.models.repositories.user_repository import UsersRepository
from src.views.user_finder_view import UserFinderView


def user_finder_composer():
    try:
        model = UsersRepository()
        controller = UserFinderController(model)
        view = UserFinderView(controller)

        return view
    except Exception as exception:
        handle_errors(exception)
        raise
