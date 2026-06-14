from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import ForeignKey
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from app.database.base import Base

"""Every action becomes an event.

Example:
Created Startup
Hired Engineer
Raised Funding
Product Went Viral"""

class GameEvent(Base):

    __tablename__ = "game_events"

    id = Column(Integer, primary_key=True)

    startup_id = Column(
        Integer,
        ForeignKey("startups.id"),
        nullable=False
    )

    event_type = Column(String(50))

    description = Column(String(500))

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )