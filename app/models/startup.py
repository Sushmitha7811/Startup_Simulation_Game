from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from app.database.base import Base


class Startup(Base):

    __tablename__ = "startups"

    id = Column(Integer, primary_key=True)

    name = Column(String(100), nullable=False)

    industry = Column(String(100), nullable=False)

    capital = Column(Float, default=500000)

    valuation = Column(Float, default=1000000)

    customers = Column(Integer, default=0)

    #Instead of deleting startups, we change status.
    #This is a common enterprise pattern called soft state management.
    status = Column(String(50), default="ACTIVE")

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )