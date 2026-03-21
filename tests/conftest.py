"""Shared fixtures for LegionIO SDK tests."""

from __future__ import annotations

import pytest
import respx
import httpx

from legionio.client import LegionClient
from legionio.async_client import AsyncLegionClient


BASE_URL = "http://legion.test:4567"
API_KEY = "legion_ak_test_key"


@pytest.fixture
def mock_api():
    """Activate respx mock router for the test base URL."""
    with respx.mock(base_url=BASE_URL, assert_all_called=False) as router:
        yield router


@pytest.fixture
def client(mock_api):
    """Synchronous LegionClient pointed at the mock server."""
    with LegionClient(base_url=BASE_URL, api_key=API_KEY) as c:
        yield c


@pytest.fixture
async def async_client(mock_api):
    """Async LegionClient pointed at the mock server."""
    async with AsyncLegionClient(base_url=BASE_URL, api_key=API_KEY) as c:
        yield c


# ---------------------------------------------------------------------------
# Canned response payloads
# ---------------------------------------------------------------------------

TASK_PAYLOAD = {
    "id": "task-abc-123",
    "status": "running",
    "extension": "lex-http",
    "runner": "request",
    "method": "get",
    "params": {"url": "https://example.com"},
    "result": None,
    "created_at": "2026-03-21T09:00:00Z",
    "updated_at": "2026-03-21T09:00:01Z",
}

EXTENSION_PAYLOAD = {
    "name": "lex-http",
    "version": "0.3.0",
    "status": "loaded",
    "runners": ["request", "download"],
}

HEALTH_PAYLOAD = {
    "status": "ok",
    "subsystems": {
        "transport": {"status": "ok"},
        "cache": {"status": "ok"},
        "data": {"status": "ok"},
    },
}

CATALOG_PAYLOAD = {
    "name": "lex-http",
    "description": "HTTP request runner",
    "version": "0.3.0",
}
