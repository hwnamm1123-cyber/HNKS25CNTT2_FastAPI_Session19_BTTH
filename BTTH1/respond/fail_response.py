from .base_response import StandaradResponse

class FailResponse(StandaradResponse[None]):
    data: None  = None


    