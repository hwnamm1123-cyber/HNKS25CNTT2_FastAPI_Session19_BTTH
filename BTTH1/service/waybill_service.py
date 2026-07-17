from models import WaybillModel 
from sqlalchemy.orm import Session

def delete_a_waybill(waybill_id: int, db: Session):
    the_delete_waybill = db.query(WaybillModel).filter(WaybillModel.id == waybill_id).first()
    if not the_delete_waybill:
        return "NOT FOUND WAYBILL ID"
    db.delete(the_delete_waybill)
    db.commit()
    return True 