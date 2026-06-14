from app.repositories.startup_repository import StartupRepository
from app.repositories.event_repository import EventRepository
from fastapi import HTTPException

class StartupService:

    def __init__(
        self,
        startup_repository: StartupRepository,
        event_repository: EventRepository
    ):
        self.startup_repository = startup_repository
        self.event_repository = event_repository

    def create_startup(
        self,
        name: str,
        industry: str
    ):

        existing_startup = (
            self.startup_repository.get_by_name(name)
        )

        if existing_startup:
            raise HTTPException(
                status_code=400,
                detail="Startup name already exists"
            )

        startup = self.startup_repository.create_startup(
            name=name,
            industry=industry
        )

        self.event_repository.create_event(
            startup_id=startup.id,
            event_type="STARTUP_CREATED",
            description=f"{name} startup created"
        )

        return startup
        
    def get_startup(
        self,
        startup_id: int
    ):
        
        startup = self.startup_repository.get_startup(
            startup_id
        )

        if not startup:
            raise HTTPException(
                status_code=404,
                detail="Startup not found"
            )

        return startup
    
    def get_startup_by_name(
        self,
        name: str
    ):
        startup = self.repository.get_by_name(name)

        if not startup:
            raise HTTPException(
                status_code=404,
                detail="Startup not found"
            )

        return startup
    
    def get_all_startups(self):

        return (
        self.startup_repository
        .get_all_startups()
    )