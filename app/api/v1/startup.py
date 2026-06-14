from fastapi import APIRouter
from fastapi import Depends

from app.schemas.startup import StartupCreate
from app.schemas.startup import StartupResponse

from app.services.startup_service import StartupService

from app.api.dependencies import (
    get_startup_service
)

router = APIRouter(
    prefix="/startups",
    tags=["Startups"]
)

@router.post(
    "",
    response_model=StartupResponse
)
def create_startup(
    request: StartupCreate,
    service: StartupService = Depends(
        get_startup_service
    )
):

    startup = service.create_startup(
        name=request.name,
        industry=request.industry
    )

    return startup

@router.get(
    "/id/{startup_id}",
    response_model=StartupResponse
)
def get_startup(
    startup_id: int,
    service: StartupService = Depends(
        get_startup_service
    )
):

    return service.get_startup(
        startup_id
    )

@router.get(
    "/name/{startup_name}",
    response_model=StartupResponse
)
def get_startup_by_name(
    startup_name: str,
    service: StartupService = Depends(
        get_startup_service
    )
):
    return service.get_startup_by_name(
        startup_name
    )

@router.get(
    "",
    response_model=list[StartupResponse]
)
def get_all_startups(
    service: StartupService = Depends(
        get_startup_service
    )
):

    return (
        service.get_all_startups()
    )