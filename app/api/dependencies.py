from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.repositories.startup_repository import StartupRepository
from app.repositories.event_repository import EventRepository
from app.services.startup_service import StartupService


def get_startup_service(
    db: Session = Depends(get_db)
):

    startup_repository = StartupRepository(db)
    event_repository = EventRepository(db)

    service = StartupService(startup_repository, event_repository)

    return service