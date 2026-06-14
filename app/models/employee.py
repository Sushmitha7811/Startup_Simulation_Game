from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import ForeignKey
from sqlalchemy import Float

from app.database.base import Base


class Employee(Base):

    __tablename__ = "employees"

    id = Column(Integer, primary_key=True)

    startup_id = Column(
        Integer,
        ForeignKey("startups.id"),
        nullable=False
    )

    name = Column(String(100), nullable=False)

    role = Column(String(50), nullable=False)

    salary = Column(Float, nullable=False)