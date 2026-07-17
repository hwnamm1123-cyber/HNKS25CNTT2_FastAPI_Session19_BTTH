from database import Base
from sqlalchemy import Integer, String, ForeignKey
from sqlalchemy.orm import relationship, Mapped, mapped_column

class WaybillModel(Base):
    __tablename__ = "waybills"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    tracking_number: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    shipping_status: Mapped[str] = mapped_column(String(50), nullable=False)
    package_id: Mapped[int] = mapped_column(Integer, ForeignKey("packages.id"), unique=True)
    package = relationship("PackageModel", back_populates="waybill")