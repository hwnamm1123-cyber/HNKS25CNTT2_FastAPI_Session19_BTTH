from pydantic import BaseModel, ConfigDict, Field

class PackageBase(BaseModel):
    package_code: str = Field(..., min_length=1)
    weight: float = Field(..., gt=0)
    warehouse_id: int = Field(...)
    
class PackageBaseInput(PackageBase):
    pass 

class PackageBaseResponse(BaseModel):
    id: int
    package_code: str
    weight: float
    warehouse_id: int
    
    model_config = ConfigDict(
        from_attributes=True,
        extra="forbid",
        str_strip_whitespace=True
    )
