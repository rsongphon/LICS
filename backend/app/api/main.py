from fastapi import APIRouter

from app.api.routes import devices, experiments, items, login, private, users, utils, deployments, builder, runner
from app.core.config import settings

api_router = APIRouter()
api_router.include_router(login.router, tags=["login"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(utils.router, prefix="/utils", tags=["utils"])
api_router.include_router(items.router, prefix="/items", tags=["items"])
api_router.include_router(experiments.router, prefix="/experiments", tags=["experiments"])
api_router.include_router(devices.router, prefix="/devices", tags=["devices"])
api_router.include_router(deployments.router, prefix="/deployments", tags=["deployments"])
api_router.include_router(builder.router, prefix="/builder", tags=["builder"])
api_router.include_router(runner.router, prefix="/runner", tags=["runner"])


if settings.ENVIRONMENT == "local":
    api_router.include_router(private.router)
