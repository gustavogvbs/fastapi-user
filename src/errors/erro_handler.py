from fastapi import HTTPException

from .error_types.http_bad_request import HttpBadRequestError
from .error_types.http_not_found import HttpNotFoundError
from .error_types.http_unprocessable_entity import HttpUnprocessableEntityError


def handle_errors(error: Exception) -> HTTPException:
    if isinstance(error, (HttpBadRequestError, HttpNotFoundError, HttpUnprocessableEntityError)):
        return HTTPException(
            status_code=error.status_code,
            detail={"errors": [{"tittle": error.name, "detail": error.message}]},
        )

    return HTTPException(
        status_code=500, detail={"errors": [{"tittle": "Server Error", "detail": str(error)}]}
    )
