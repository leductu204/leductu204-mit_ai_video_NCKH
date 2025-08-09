"""Application configuration - root APIRouter.

Defines all FastAPI application endpoints.

Resources:
    1. https://fastapi.tiangolo.com/tutorial/bigger-applications

"""

from fastapi import APIRouter

from app.controllers.v1 import llm, video
from app.controllers import auth_controller_db as auth_controller, admin_controller

root_api_router = APIRouter()
# Authentication
root_api_router.include_router(auth_controller.router)
# Admin
root_api_router.include_router(admin_controller.router)
# v1
root_api_router.include_router(video.router)
root_api_router.include_router(llm.router)
