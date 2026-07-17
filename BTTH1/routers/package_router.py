from fastapi import APIRouter, status, HTTPException
from fastapi.requests import Request
from database import database
from schemas import PackageBaseInput, PackageBaseResponse
from service import path_package
from respond import SuccessfullResponse, StandaradResponse

router = APIRouter(
    prefix="/packages",
    tags=["Packages"]
)

@router.patch("/{package_id}", response_model=StandaradResponse[PackageBaseResponse], status_code=status.HTTP_202_ACCEPTED)
def update_package(request: Request,package_id:int , package_to_update: PackageBaseInput, db: database):
    check = path_package(package_id, package_to_update, db)
    if check is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "message": "Không tìm thấy mã sản phẩm đó !",
                "error": "NOT FOUND THIS PACKAGE ID !"
            }
        )
    if check == "NOT FOUND WAREHOUSE ID":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "message": "Warehouse không tồn tại !",
                "error": "NOT FOUND WAREHOUSE ID"
            }
        )
    if check == "DUPLICATE PACKAGE_CODE":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "message": "Package code đã bị trùng !",
                "error": "DUPLICATE PACKAGE_CODE"
            }
        )
    return SuccessfullResponse(
        status_code=status.HTTP_202_ACCEPTED,
        message="Cập nhật thành công !",
        data= check,
        request=request.url.path
    )