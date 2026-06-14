from sqlalchemy.orm import Session

from app.models.startup import Startup


class StartupRepository:

    def __init__(self, db: Session):
        self.db = db

    def create_startup(
        self,
        name: str,
        industry: str
    ):
        
        startup = Startup(
            name=name,
            industry=industry
        )

        self.db.add(startup)

        self.db.commit()

        self.db.refresh(startup)

        return startup
    
    def get_startup(
        self,
        startup_id: int
    ):
        
        return (
            self.db.query(Startup)
            .filter(
                Startup.id == startup_id
            )
            .first()
        )
    
    def get_by_name(
        self,
        name: str
    ):
        return (
            self.db.query(Startup)
            .filter(Startup.name == name)
            .first()
        )
    
    def get_all_startups(self):

        return (
            self.db.query(Startup)
            .all()
        )