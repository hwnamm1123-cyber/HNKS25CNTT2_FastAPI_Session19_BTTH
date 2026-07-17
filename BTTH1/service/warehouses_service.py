from models import WarehouseModel 
from sqlalchemy.orm import Session, joinedload
from schemas import WarehouseBaseInput

def create_new_data_warehouse(new_ware: WarehouseBaseInput,db:Session):
    new_data = WarehouseModel(
        warehouse_name = new_ware.warehouse_name,
        location = new_ware.location
    )
    
    db.add(new_data)
    db.commit()
    db.refresh(new_data)
    return new_data
    

def get_detail(id_warehouse: int, db: Session):
    the_detail = db.query(WarehouseModel).options(joinedload(WarehouseModel.packages)).filter(WarehouseModel.id == id_warehouse).first()
    
    if not the_detail:
        return None 
    return the_detail 
    