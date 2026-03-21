"""CatalogResource — browse the LegionIO extension catalog."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from legionio.exceptions import _raise_for_status

if TYPE_CHECKING:
    import httpx


class CatalogResource:
    """Sync resource for ``/api/catalog``."""

    def __init__(self, client: "httpx.Client") -> None:
        self._client = client

    def list(self) -> list[dict[str, Any]]:
        """Return all catalog entries."""
        response = self._client.get("/api/catalog")
        _raise_for_status(response)
        data = response.json()
        return data if isinstance(data, list) else data.get("catalog", data.get("data", []))

    def get(self, name: str) -> dict[str, Any]:
        """Return a single catalog entry by *name*."""
        response = self._client.get(f"/api/catalog/{name}")
        _raise_for_status(response)
        return response.json()


class AsyncCatalogResource:
    """Async resource for ``/api/catalog``."""

    def __init__(self, client: "httpx.AsyncClient") -> None:
        self._client = client

    async def list(self) -> list[dict[str, Any]]:
        response = await self._client.get("/api/catalog")
        _raise_for_status(response)
        data = response.json()
        return data if isinstance(data, list) else data.get("catalog", data.get("data", []))

    async def get(self, name: str) -> dict[str, Any]:
        response = await self._client.get(f"/api/catalog/{name}")
        _raise_for_status(response)
        return response.json()
