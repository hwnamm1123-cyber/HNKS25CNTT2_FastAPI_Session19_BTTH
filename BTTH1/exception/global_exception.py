from fastapi import FastAPI, status
from fastapi.requests import Request
from fastapi.responses import JSONResponse
from respond import FailResponse

def handler_global_exception(app:FastAPI):
    @app.exception_handler(Exception)
    def validate_exception_error(request: Request, exc: Exception):
        return JSONResponse(
            status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
            content= FailResponse(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                message="INTERNAL_SERVER_ERROR",
                error="Có lỗi đã xảy ra với server",
                request=request.url.path
            ).model_dump(mode="json")
        )