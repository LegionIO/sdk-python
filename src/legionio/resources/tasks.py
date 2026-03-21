"""TaskResource — CRUD operations on LegionIO tasks."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from legionio.exceptions import _raise_for_status
from legionio.models import Task

if TYPE_CHECKING:
    import httpx


class TaskResource:
    """Sync resource for ``/api/tasks``."""

    def __init__(self, client: "httpx.Client") -> None:
        self._client = client

    def list(
        self,
        status: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> list[Task]:
        """Return a list of tasks, optionally filtered by *status*."""
        params: dict[str, Any] = {"limit": limit, "offset": offset}
        if status is not None:
            params["status"] = status
        response = self._client.get("/api/tasks", params=params)
        _raise_for_status(response)
        data = response.json()
        items = data if isinstance(data, list) else data.get("tasks", data.get("data", []))
        return [Task.model_validate(item) for item in items]

    def get(self, task_id: str) -> Task:
        """Fetch a single task by *task_id*."""
        response = self._client.get(f"/api/tasks/{task_id}")
        _raise_for_status(response)
        return Task.model_validate(response.json())

    def submit(
        self,
        extension: str,
        runner: str,
        method: str,
        params: dict[str, Any] | None = None,
    ) -> Task:
        """Submit a new task for async execution."""
        payload = {
            "extension": extension,
            "runner": runner,
            "method": method,
            "params": params or {},
        }
        response = self._client.post("/api/tasks", json=payload)
        _raise_for_status(response)
        return Task.model_validate(response.json())

    def cancel(self, task_id: str) -> Task:
        """Cancel a pending or running task by *task_id*."""
        response = self._client.delete(f"/api/tasks/{task_id}")
        _raise_for_status(response)
        return Task.model_validate(response.json())


class AsyncTaskResource:
    """Async resource for ``/api/tasks``."""

    def __init__(self, client: "httpx.AsyncClient") -> None:
        self._client = client

    async def list(
        self,
        status: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> list[Task]:
        params: dict[str, Any] = {"limit": limit, "offset": offset}
        if status is not None:
            params["status"] = status
        response = await self._client.get("/api/tasks", params=params)
        _raise_for_status(response)
        data = response.json()
        items = data if isinstance(data, list) else data.get("tasks", data.get("data", []))
        return [Task.model_validate(item) for item in items]

    async def get(self, task_id: str) -> Task:
        response = await self._client.get(f"/api/tasks/{task_id}")
        _raise_for_status(response)
        return Task.model_validate(response.json())

    async def submit(
        self,
        extension: str,
        runner: str,
        method: str,
        params: dict[str, Any] | None = None,
    ) -> Task:
        payload = {
            "extension": extension,
            "runner": runner,
            "method": method,
            "params": params or {},
        }
        response = await self._client.post("/api/tasks", json=payload)
        _raise_for_status(response)
        return Task.model_validate(response.json())

    async def cancel(self, task_id: str) -> Task:
        response = await self._client.delete(f"/api/tasks/{task_id}")
        _raise_for_status(response)
        return Task.model_validate(response.json())
