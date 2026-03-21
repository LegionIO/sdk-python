"""HealthResource — liveness and readiness checks."""

from __future__ import annotations

from typing import TYPE_CHECKING

from legionio.exceptions import _raise_for_status
from legionio.models import HealthStatus

if TYPE_CHECKING:
    import httpx


class HealthResource:
    """Sync resource for ``/api/health``."""

    def __init__(self, client: "httpx.Client") -> None:
        self._client = client

    def check(self) -> HealthStatus:
        """Return the full health status including subsystem details."""
        response = self._client.get("/api/health")
        _raise_for_status(response)
        return HealthStatus.model_validate(response.json())

    def ready(self) -> bool:
        """Return ``True`` if LegionIO reports itself ready to serve traffic."""
        try:
            response = self._client.get("/api/health/ready")
            return response.status_code == 200
        except Exception:
            return False


class AsyncHealthResource:
    """Async resource for ``/api/health``."""

    def __init__(self, client: "httpx.AsyncClient") -> None:
        self._client = client

    async def check(self) -> HealthStatus:
        response = await self._client.get("/api/health")
        _raise_for_status(response)
        return HealthStatus.model_validate(response.json())

    async def ready(self) -> bool:
        try:
            response = await self._client.get("/api/health/ready")
            return response.status_code == 200
        except Exception:
            return False
