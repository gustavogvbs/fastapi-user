from src.controllers.user_deleter_controller import UserDeleterController
from src.errors.erro_handler import handle_errors
from src.models.repositories.user_repository import UsersRepository
from src.views.user_deleter_view import UserDeleterView


def user_deleter_composer():
    try:
        model = UsersRepository()
        controller = UserDeleterController(model)
        view = UserDeleterView(controller)

        return view
    except Exception as exception:
        handle_errors(exception)
        raise
