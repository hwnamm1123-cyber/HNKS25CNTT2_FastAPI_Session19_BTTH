from fastapi import APIRouter, status, HTTPException
from fastapi.requests import Request
from database import database
from service import delete_a_waybill
# from respond import SuccessfullResponse, StandaradResponse

router = APIRouter(
    prefix="/waybills",
    tags=["Waybills"]
)

@router.delete("/{waybill_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_hard_waybill(request: Request, waybill_id: int, db: database):
    check = delete_a_waybill(waybill_id, db)
    if check == "NOT FOUND WAYBILL ID":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "message": "Không tìm thấy mã Waybill !",
                "error": "NOT FOUND WAYBILL ID !"
            }
        )
    return 