from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float

from app.database.base import Base


class Startup(Base):

    __tablename__ = "startups"

    id = Column(Integer, primary_key=True)

    name = Column(String(100), nullable=False)

    industry = Column(String(100), nullable=False)

    capital = Column(Float, default=500000)

    valuation = Column(Float, default=1000000)

    customers = Column(Integer, default=0)