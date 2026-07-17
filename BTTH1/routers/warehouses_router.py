from fastapi import APIRouter, status, HTTPException
from fastapi.requests import Request
from database import database
from schemas import WarehouseBaseInput, WarehouseBaseResponse
from service import create_new_data_warehouse, get_detail
from respond import SuccessfullResponse, StandaradResponse

router = APIRouter(
    prefix="/warehouses",
    tags=["Warehouses"]
)

@router.post("/",response_model=StandaradResponse[WarehouseBaseResponse], status_code=status.HTTP_201_CREATED)
def create_new_warehouse(request: Request,new_warehouse: WarehouseBaseInput, db:database):
    return SuccessfullResponse(
        status_code=status.HTTP_201_CREATED,
        message="Thêm Thành công !",
        data=create_new_data_warehouse(new_warehouse, db),
        request=request.url.path
    )
    
@router.get("/{warehouse_id}", response_model=StandaradResponse[WarehouseBaseResponse], status_code=status.HTTP_200_OK)
def get_detail_warehouse(request: Request,warehouse_id: int, db:database):
    check = get_detail(warehouse_id, db)
    if check is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "message": "Không tìm thấy mã vận đó !",
                "error": "NOT FOUND THIS WAREHOUSE ID !"
            }
        )
    return SuccessfullResponse(
        status_code=status.HTTP_200_OK,
        message="Chi tiết nhà kho",
        data=check,
        request=request.url.path 
    )