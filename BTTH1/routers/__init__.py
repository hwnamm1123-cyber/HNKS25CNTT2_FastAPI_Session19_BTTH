from .warehouses_router import router as WareRouter
from .package_router import router as PackRouter
from .waybill_router import router as WayRouter
__all__ = ["WareRouter", "PackRouter", "WayRouter"]