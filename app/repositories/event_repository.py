from sqlalchemy.orm import Session

from app.models.event import GameEvent


class EventRepository:

    def __init__(
        self,
        db: Session
    ):
        self.db = db

    def create_event(
        self,
        startup_id: int,
        event_type: str,
        description: str
    ):

        event = GameEvent(
            startup_id=startup_id,
            event_type=event_type,
            description=description
        )

        self.db.add(event)

        self.db.commit()

        self.db.refresh(event)

        return event