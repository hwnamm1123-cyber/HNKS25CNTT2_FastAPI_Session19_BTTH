from fastapi import FastAPI, status
from fastapi.exceptions import RequestValidationError
from fastapi.requests import Request
from fastapi.responses import JSONResponse
from respond import FailResponse
from typing import cast

def handler_validate_exception(app:FastAPI):
    @app.exception_handler(RequestValidationError)
    def validate_exception_error(request: Request, exc: RequestValidationError):
        error = cast(list[dict[str, str]], exc.errors())
        return JSONResponse(
            status_code= status.HTTP_422_UNPROCESSABLE_CONTENT,
            content= FailResponse(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                message="UNPROCESSABLE_CONTENT",
                error=error,
                request=request.url.path
            ).model_dump(mode="json")
        )