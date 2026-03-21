"""Tests for TaskResource."""

from __future__ import annotations

import pytest
import respx
import httpx

from legionio.exceptions import TaskNotFoundError, AuthenticationError
from legionio.models import Task
from tests.conftest import BASE_URL, TASK_PAYLOAD


def test_tasks_list(client, mock_api):
    mock_api.get("/api/tasks").mock(return_value=httpx.Response(200, json=[TASK_PAYLOAD]))
    tasks = client.tasks.list()
    assert len(tasks) == 1
    assert isinstance(tasks[0], Task)
    assert tasks[0].id == "task-abc-123"
    assert tasks[0].status == "running"


def test_tasks_list_with_status_filter(client, mock_api):
    mock_api.get("/api/tasks").mock(return_value=httpx.Response(200, json=[TASK_PAYLOAD]))
    tasks = client.tasks.list(status="running")
    assert tasks[0].extension == "lex-http"


def test_tasks_get(client, mock_api):
    mock_api.get("/api/tasks/task-abc-123").mock(
        return_value=httpx.Response(200, json=TASK_PAYLOAD)
    )
    task = client.tasks.get("task-abc-123")
    assert task.id == "task-abc-123"
    assert task.runner == "request"


def test_tasks_submit(client, mock_api):
    created = {**TASK_PAYLOAD, "status": "pending"}
    mock_api.post("/api/tasks").mock(return_value=httpx.Response(201, json=created))
    task = client.tasks.submit(
        extension="lex-http",
        runner="request",
        method="get",
        params={"url": "https://example.com"},
    )
    assert task.status == "pending"
    assert task.extension == "lex-http"


def test_tasks_cancel(client, mock_api):
    cancelled = {**TASK_PAYLOAD, "status": "cancelled"}
    mock_api.delete("/api/tasks/task-abc-123").mock(
        return_value=httpx.Response(200, json=cancelled)
    )
    task = client.tasks.cancel("task-abc-123")
    assert task.status == "cancelled"


def test_tasks_get_not_found(client, mock_api):
    mock_api.get("/api/tasks/missing").mock(
        return_value=httpx.Response(404, json={"error": "task not found"})
    )
    with pytest.raises(TaskNotFoundError):
        client.tasks.get("missing")


def test_tasks_list_auth_error(client, mock_api):
    mock_api.get("/api/tasks").mock(
        return_value=httpx.Response(401, json={"error": "unauthorized"})
    )
    with pytest.raises(AuthenticationError):
        client.tasks.list()
