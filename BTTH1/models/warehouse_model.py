from database import Base
from sqlalchemy import Integer, String
from sqlalchemy.orm import relationship, Mapped, mapped_column

class WarehouseModel(Base):
    __tablename__ = "warehouses"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    warehouse_name: Mapped[str] = mapped_column(String(50), nullable=False)
    location: Mapped[str] = mapped_column(String(255), nullable=False)
    
    packages = relationship("PackageModel", back_populates="warehouse")