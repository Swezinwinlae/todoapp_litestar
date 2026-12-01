from uuid import UUID
from pydantic import BaseModel
from .models import PriorityEnum

class TodoSchema(BaseModel):
    id: UUID
    title: str
    description: str | None
    completed: bool
    priority: PriorityEnum

class TodoCreateSchema(BaseModel):
    title: str
    description: str | None = None
    completed: bool = False
    priority: PriorityEnum = PriorityEnum.MEDIUM

class TodoUpdateSchema(BaseModel):
    title: str | None = None
    description: str | None = None
    completed: bool | None = None
    priority: PriorityEnum | None = None