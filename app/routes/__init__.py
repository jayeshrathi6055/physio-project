from fastapi import APIRouter

from app.routes import pages

# Add new routers here; main.py includes this single combined router.
api_router = APIRouter()
api_router.include_router(pages.router)

__all__ = ["api_router"]
