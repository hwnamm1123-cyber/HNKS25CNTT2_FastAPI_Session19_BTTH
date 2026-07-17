from fastapi import FastAPI, HTTPException
from fastapi.requests import Request
from fastapi.responses import JSONResponse
from respond import FailResponse
from typing import cast

def handler_http_exception(app:FastAPI):
    @app.exception_handler(HTTPException)
    def http_exception_error(request: Request, exc: HTTPException):
        if isinstance(exc.detail, dict):
            detail = cast(dict[str, str], exc.detail)
            message = detail["message"]
            error = detail["error"]
        else:
            message = exc.detail
            error = "Có lỗi xảy ra"
        return JSONResponse(
            status_code= exc.status_code,
            content= FailResponse(
                status_code=exc.status_code,
                message=message,
                error=error,
                request=request.url.path
            ).model_dump(mode="json")
        )