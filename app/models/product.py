from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import ForeignKey

from app.database.base import Base


class Product(Base):

    __tablename__ = "products"

    id = Column(Integer, primary_key=True)

    startup_id = Column(
        Integer,
        ForeignKey("startups.id"),
        nullable=False
    )

    name = Column(String(100))

    stage = Column(String(50), default="IDEA")