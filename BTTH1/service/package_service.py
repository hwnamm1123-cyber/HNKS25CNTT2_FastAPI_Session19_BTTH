from models import PackageModel, WarehouseModel
from sqlalchemy.orm import Session
from schemas import PackageBaseInput
from collections.abc import Callable

duplicate_package_code: Callable[[Session, int, str], PackageModel | None] = (
    lambda the_data, package_id, package_code: the_data.query(PackageModel)
    .filter(
        PackageModel.package_code == package_code,
        PackageModel.id != package_id,
    )
    .first()
)
find_the_warehouse: Callable[[Session, int], WarehouseModel | None] = (
    lambda the_data, warehouse_id: the_data.query(WarehouseModel)
    .filter(
        WarehouseModel.id == warehouse_id
    )
    .first()
    )

def path_package(id_package: int, update_data: PackageBaseInput, db: Session):
    the_package_to_update = (
        db.query(PackageModel).filter(PackageModel.id == id_package).first()
    )
    if not the_package_to_update:
        return None
    
    if not find_the_warehouse(db, update_data.warehouse_id):
        return "NOT FOUND WAREHOUSE ID"
    if duplicate_package_code(db, id_package, update_data.package_code):
        return "DUPLICATE PACKAGE_CODE"
    for key, value in update_data.model_dump(exclude_unset=True).items():
        setattr(the_package_to_update, key, value)

    db.commit()
    db.refresh(the_package_to_update)
    return the_package_to_update
