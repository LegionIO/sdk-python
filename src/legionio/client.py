"""LegionClient — synchronous entry point for the LegionIO Python SDK."""

from __future__ import annotations

from typing import Any

import httpx

from legionio.auth import APIKeyAuth, BearerAuth
from legionio.resources.catalog import CatalogResource
from legionio.resources.extensions import ExtensionResource
from legionio.resources.health import HealthResource
from legionio.resources.tasks import TaskResource


_DEFAULT_BASE_URL = "http://localhost:4567"
_DEFAULT_TIMEOUT = 30.0


class LegionClient:
    """Synchronous client for the LegionIO REST API.

    Usage::

        client = LegionClient(base_url="http://legion.internal:4567", api_key="legion_ak_...")
        tasks = client.tasks.list(status="running")
        health = client.health.check()
    """

    def __init__(
        self,
        base_url: str = _DEFAULT_BASE_URL,
        api_key: str | None = None,
        token: str | None = None,
        timeout: float = _DEFAULT_TIMEOUT,
        headers: dict[str, Any] | None = None,
        **httpx_kwargs: Any,
    ) -> None:
        auth: httpx.Auth | None = None
        if api_key:
            auth = APIKeyAuth(api_key)
        elif token:
            auth = BearerAuth(token)

        default_headers = {"Accept": "application/json", "Content-Type": "application/json"}
        if headers:
            default_headers.update(headers)

        self._http = httpx.Client(
            base_url=base_url,
            auth=auth,
            timeout=timeout,
            headers=default_headers,
            **httpx_kwargs,
        )

        self.tasks = TaskResource(self._http)
        self.extensions = ExtensionResource(self._http)
        self.health = HealthResource(self._http)
        self.catalog = CatalogResource(self._http)

    # Context manager support
    def __enter__(self) -> "LegionClient":
        return self

    def __exit__(self, *args: Any) -> None:
        self.close()

    def close(self) -> None:
        """Close the underlying HTTP connection pool."""
        self._http.close()
