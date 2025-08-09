"""Application configuration - root APIRouter.

Defines all FastAPI application endpoints.

Resources:
    1. https://fastapi.tiangolo.com/tutorial/bigger-applications

"""

from fastapi import APIRouter

from backend.api.v1.endpoints import llm, video, auth, admin, admin_legacy, health

root_api_router = APIRouter()

# Health check
root_api_router.include_router(health.router, prefix="/health", tags=["health"])

# Authentication
root_api_router.include_router(auth.router, prefix="/auth", tags=["auth"])

# Admin
root_api_router.include_router(admin.router, prefix="/admin", tags=["admin"])
root_api_router.include_router(admin_legacy.router, prefix="/admin-legacy", tags=["admin-legacy"])

# API v1
api_v1_router = APIRouter(prefix="/api/v1")
api_v1_router.include_router(video.router, prefix="/video", tags=["video"])
api_v1_router.include_router(llm.router, prefix="/llm", tags=["llm"])

root_api_router.include_router(api_v1_router)
