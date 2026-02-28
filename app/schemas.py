from enum import Enum # Allows defining fixed choices
from pydantic import BaseModel, Field # Check the explanation down
from typing import Optional

class IssueStatus(str, Enum): # the parameters mean: it behaves like a string but only allows defined values
    open = "open"
    in_progress = "in_progress"
    closed = "closed"

class IssuePriority(str, Enum): # the parameters mean: it behaves like a string but only allows defined values
    low = "low"
    medium = "medium"
    high = "high"

class IssueCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=5, max_length=1000)
    priority: IssuePriority = IssuePriority.medium # Default medium

class IssueUpdate(BaseModel):
    title: Optional[str] = Field(default=None, max_length=100)
    description: Optional[str] = Field(default=None, max_length=1000)
    priority: Optional[IssuePriority] = None
    status: Optional[IssueStatus] = None

class IssueOut(BaseModel): # Used for response (what the client recieves)
    id: str
    title: str
    description: str
    priority: IssuePriority
    status: IssueStatus

# === PYDANTIC === : 
# FastAPI uses it for - data validation. - type checking. - automatic documentation. - Parsing JSON -> python
# Every class that inherits from BaseModel becomes: - a request validator. - a response serializer. - automatically shown in swagger
# Field: adds validation rules, if they are broken fastAPI returns 422 error automatically

# === TYPING ===:
# in the title example: it means this field can be either a string or none
# Used in updates because not all fields are required
