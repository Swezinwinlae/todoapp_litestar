from advanced_alchemy.repository import SQLAlchemyAsyncRepository
from litestar.plugins.sqlalchemy import base, repository
from .models import TodoModel


class ToDoRepo(repository.SQLAlchemyAsyncRepository[TodoModel]):
    model_type = TodoModel