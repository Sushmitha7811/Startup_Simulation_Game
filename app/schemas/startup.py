from pydantic import BaseModel
from datetime import datetime


"""Without schema:
{
  "abc": 123
}
could hit the API.

With schema:
{
  "name": "MedAI",
  "industry": "Healthcare"
}
is enforced automatically.
Fast API validates for us and returns a 422 error if the request body doesn't match the schema."""

class StartupCreate(BaseModel):
    name: str
    industry: str


class StartupResponse(BaseModel):
    id: int
    name: str
    industry: str
    capital: float
    valuation: float
    customers: int
    status: str
    created_at: datetime

    model_config = {
        "from_attributes": True
    }

"""Why from_attributes=True?

Repository returns: Startup SQLAlchemy Object

FastAPI needs:
{
  "id": 1,
  "name": "MedAI"
}

This setting tells Pydantic:
Convert SQLAlchemy objects automatically
Pydantic converts ORM objects to JSON.
"""