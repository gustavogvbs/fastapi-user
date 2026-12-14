from src.controllers.user_register_controller import UserRegisterController
from src.errors.erro_handler import handle_errors
from src.models.repositories.user_repository import UsersRepository
from src.views.user_register_view import UserRegisterView


def user_register_composer():
    try:
        model = UsersRepository()
        controller = UserRegisterController(model)
        view = UserRegisterView(controller)

        return view
    except Exception as exception:
        handle_errors(exception)
        raise
