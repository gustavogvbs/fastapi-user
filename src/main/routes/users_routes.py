from fastapi import APIRouter
from fastapi.responses import JSONResponse

from src.main.composers.user_deleter_composer import user_deleter_composer
from src.main.composers.user_finder_composer import user_finder_composer
from src.main.composers.user_register_composer import user_register_composer
from src.validators.create_user_validator import CreateUserRequest
from src.views.http_types.http_request import HttpRequest

users_routes = APIRouter(tags=["Users"])


@users_routes.post("/users")
async def create_user(body: CreateUserRequest):
    http_request = HttpRequest(body=body)

    view = user_register_composer()
    http_response = await view.handle(request=http_request)

    return JSONResponse(content=http_response.body, status_code=http_response.status_code)


@users_routes.get("/users/{user_name}")
async def find_user_by_name(user_name: str):
    http_request = HttpRequest(param={"user_name": user_name})

    view = user_finder_composer()
    http_response = await view.handle(request=http_request)

    return JSONResponse(content=http_response.body, status_code=http_response.status_code)


@users_routes.delete("/users/{user_id}")
async def delete_user(user_id: int):
    http_request = HttpRequest(param={"user_id": user_id})

    view = user_deleter_composer()
    http_response = await view.handle(request=http_request)

    return JSONResponse(content=http_response.body, status_code=http_response.status_code)
