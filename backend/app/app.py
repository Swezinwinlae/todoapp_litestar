from uuid import UUID
from advanced_alchemy import service
from advanced_alchemy.exceptions import NotFoundError
from advanced_alchemy.extensions.litestar import (
    SQLAlchemyAsyncConfig,
    SQLAlchemyPlugin,
    providers,
)
from litestar import Controller, Litestar, Request, Response, delete, get, patch, post
from litestar.config.cors import CORSConfig
from typing import Literal

import app.models as m
from app.database import DATABASE_URL
from app.schemas import TodoSchema, TodoCreateSchema, TodoUpdateSchema
from app.services import TodoService
from app.repository import ToDoRepo

sqlalchemy_config = SQLAlchemyAsyncConfig(
    connection_string=DATABASE_URL,
    create_all=True,
)

cors_config = CORSConfig(
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def not_found_handler(_: Request, exc: NotFoundError) -> Response:
    return Response({"detail": str(exc)}, status_code=404)


class TodoController(Controller):
    path = "/todos"
    dependencies = providers.create_service_dependencies(
        TodoService,
        key="todo_service",
    )

    @get()
    async def get_todos(self, todo_service: TodoService) -> list[m.TodoModel]:
        return list(await todo_service.list())

    @post()
    async def add_todo(
        self, todo_service: TodoService, data: TodoCreateSchema
    ) -> m.TodoModel:
        return await todo_service.create(data.model_dump(), auto_commit=True)

    @patch("/{todo_id: uuid}")
    async def update_todo(
        self, todo_service: TodoService, todo_id: UUID, data: TodoUpdateSchema
    ) -> m.TodoModel:
        todo = await todo_service.get(todo_id) 
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(todo, key, value)
        return await todo_service.update(todo, auto_commit=True)

    @delete(status_code=200)
    async def delete_todos_by_status(
        self,
        todo_service: TodoService,
        status: Literal["all", "completed", "active"] = "all",
    ) -> dict[str, str]:
        filters = {
            "all": {},
            "completed": {"completed": True},
            "active": {"completed": False},
        }[status]
        todos = await todo_service.list(**filters)
        if todos:
            await todo_service.delete_many([t.id for t in todos], auto_commit=True)
        return {"message": f"Deleted {len(todos)} todo(s) successfully"}

    @delete("/{todo_id: uuid}", status_code=200)
    async def delete_todo(
        self, todo_service: TodoService, todo_id: UUID
    ) -> dict[str, str]:
        await todo_service.delete(todo_id, auto_commit=True)
        return {"message": "Todo deleted successfully"}

app = Litestar(
    route_handlers=[TodoController],
    plugins=[SQLAlchemyPlugin(config=sqlalchemy_config)],
    cors_config=cors_config,
    exception_handlers={NotFoundError: not_found_handler},
)
