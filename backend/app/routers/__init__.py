from .items import router as items_router
from .categories import router as categories_router
from .suppliers import router as suppliers_router

__all__ = ["items_router", "categories_router", "suppliers_router"]