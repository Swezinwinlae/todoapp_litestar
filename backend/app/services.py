from advanced_alchemy.extensions.litestar import service
from .repository import ToDoRepo
from .models import TodoModel

class TodoService(service.SQLAlchemyAsyncRepositoryService[TodoModel]):
    repository_type = ToDoRepo