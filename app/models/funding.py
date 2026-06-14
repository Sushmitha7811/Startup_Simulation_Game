from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Float
from sqlalchemy import String
from sqlalchemy import ForeignKey

from app.database.base import Base

"""We don't want something like current_funding = 500000 inside startup.

We want history:
Seed Round
Series A
Series B

That's called an audit trail."""

class FundingRound(Base):

    __tablename__ = "funding_rounds"

    id = Column(Integer, primary_key=True)

    startup_id = Column(
        Integer,
        ForeignKey("startups.id"),
        nullable=False
    )

    round_name = Column(String(50))

    amount = Column(Float)

    valuation = Column(Float)