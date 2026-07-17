from pydantic import BaseModel, ConfigDict, Field
from schemas import PackageBaseResponse

class WarehouseBase(BaseModel):
    warehouse_name: str = Field(..., min_length=1)
    location: str = Field(..., min_length=1)
    
class WarehouseBaseInput(WarehouseBase):
    pass 

class WarehouseBaseResponse(BaseModel):
    id: int
    warehouse_name: str
    location: str
    packages: list[PackageBaseResponse]
    
    
    model_config = ConfigDict(
        from_attributes=True,
        extra="forbid",
        str_strip_whitespace=True
    )
    


