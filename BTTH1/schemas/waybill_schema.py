from pydantic import BaseModel, ConfigDict, Field

class WaybillBase(BaseModel):
    tracking_number: str = Field(..., min_length=1)
    shipping_status: str = Field(..., min_length=1)
    package_id: int 
    
    
class WaybillBaseInput(WaybillBase):
    pass 

class WaybillBaseResponse(BaseModel):
    id: int
    tracking_number: str
    shipping_status: str
    package_id: int 
    
    model_config = ConfigDict(
        from_attributes=True,
        extra="forbid",
        str_strip_whitespace=True
    )
