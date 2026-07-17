from database import Base
from sqlalchemy import Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship, Mapped, mapped_column

class PackageModel(Base):
    __tablename__ = "packages"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    package_code: Mapped[str] = mapped_column(String(50),unique=True, nullable=False)
    weight: Mapped[float] = mapped_column(Float(precision=2), nullable=False)
    warehouse_id: Mapped[int] = mapped_column(Integer, ForeignKey("warehouses.id"), nullable=False)
    
    warehouse = relationship("WarehouseModel", back_populates="packages")
    waybill = relationship("WaybillModel", back_populates="package", uselist=False)