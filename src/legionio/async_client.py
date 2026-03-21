"""AsyncLegionClient — async entry point for the LegionIO Python SDK."""

from __future__ import annotations

from typing import Any

import httpx

from legionio.auth import APIKeyAuth, BearerAuth
from legionio.resources.catalog import AsyncCatalogResource
from legionio.resources.extensions import AsyncExtensionResource
from legionio.resources.health import AsyncHealthResource
from legionio.resources.tasks import AsyncTaskResource


_DEFAULT_BASE_URL = "http://localhost:4567"
_DEFAULT_TIMEOUT = 30.0


class AsyncLegionClient:
    """Async client for the LegionIO REST API.

    Usage::

        async with AsyncLegionClient(base_url="http://legion.internal:4567", api_key="...") as client:
            tasks = await client.tasks.list(status="running")
            health = await client.health.check()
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

        self._http = httpx.AsyncClient(
            base_url=base_url,
            auth=auth,
            timeout=timeout,
            headers=default_headers,
            **httpx_kwargs,
        )

        self.tasks = AsyncTaskResource(self._http)
        self.extensions = AsyncExtensionResource(self._http)
        self.health = AsyncHealthResource(self._http)
        self.catalog = AsyncCatalogResource(self._http)

    async def __aenter__(self) -> "AsyncLegionClient":
        return self

    async def __aexit__(self, *args: Any) -> None:
        await self.aclose()

    async def aclose(self) -> None:
        """Close the underlying async HTTP connection pool."""
        await self._http.aclose()
