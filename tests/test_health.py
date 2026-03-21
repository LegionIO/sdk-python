"""Tests for HealthResource."""

from __future__ import annotations

import pytest
import httpx

from legionio.exceptions import ServerError
from legionio.models import HealthStatus
from tests.conftest import BASE_URL, HEALTH_PAYLOAD


def test_health_check_ok(client, mock_api):
    mock_api.get("/api/health").mock(return_value=httpx.Response(200, json=HEALTH_PAYLOAD))
    health = client.health.check()
    assert isinstance(health, HealthStatus)
    assert health.status == "ok"
    assert "transport" in health.subsystems


def test_health_check_degraded(client, mock_api):
    degraded = {
        "status": "degraded",
        "subsystems": {
            "transport": {"status": "ok"},
            "cache": {"status": "degraded", "message": "redis timeout"},
        },
    }
    mock_api.get("/api/health").mock(return_value=httpx.Response(200, json=degraded))
    health = client.health.check()
    assert health.status == "degraded"


def test_health_ready_true(client, mock_api):
    mock_api.get("/api/health/ready").mock(return_value=httpx.Response(200, json={"ready": True}))
    assert client.health.ready() is True


def test_health_ready_false_on_503(client, mock_api):
    mock_api.get("/api/health/ready").mock(return_value=httpx.Response(503, json={"ready": False}))
    assert client.health.ready() is False


def test_health_ready_false_on_network_error(client, mock_api):
    mock_api.get("/api/health/ready").mock(side_effect=httpx.ConnectError("unreachable"))
    assert client.health.ready() is False
