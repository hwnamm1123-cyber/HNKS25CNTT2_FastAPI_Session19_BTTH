from .base_response import StandaradResponse, T
from typing import Generic, Any

class SuccessfullResponse(StandaradResponse[T], Generic[T]):
    error: Any  = None


    
