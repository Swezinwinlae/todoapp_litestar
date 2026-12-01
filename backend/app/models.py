import enum
from advanced_alchemy.extensions.litestar import base
from advanced_alchemy.base import UUIDAuditBase
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column


class PriorityEnum(str, enum.Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class TodoModel(UUIDAuditBase):
    __tablename__ = "todos"

    title: Mapped[str] = mapped_column(String(100))
    description: Mapped[str | None] = mapped_column(String(200))
    completed: Mapped[bool] = mapped_column(default=False)
    priority: Mapped[PriorityEnum] = mapped_column(default=PriorityEnum.MEDIUM)