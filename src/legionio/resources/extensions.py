"""ExtensionResource — list and invoke LegionIO extensions."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from legionio.exceptions import _raise_for_status
from legionio.models import Extension

if TYPE_CHECKING:
    import httpx


class ExtensionResource:
    """Sync resource for ``/api/extensions``."""

    def __init__(self, client: "httpx.Client") -> None:
        self._client = client

    def list(self) -> list[Extension]:
        """Return all loaded extensions."""
        response = self._client.get("/api/extensions")
        _raise_for_status(response)
        data = response.json()
        items = data if isinstance(data, list) else data.get("extensions", data.get("data", []))
        return [Extension.model_validate(item) for item in items]

    def invoke(
        self,
        extension: str,
        runner: str,
        method: str,
        params: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Invoke an extension runner method synchronously and return the raw result."""
        payload = {
            "runner": runner,
            "method": method,
            "params": params or {},
        }
        response = self._client.post(f"/api/extensions/{extension}/invoke", json=payload)
        _raise_for_status(response)
        return response.json()


class AsyncExtensionResource:
    """Async resource for ``/api/extensions``."""

    def __init__(self, client: "httpx.AsyncClient") -> None:
        self._client = client

    async def list(self) -> list[Extension]:
        response = await self._client.get("/api/extensions")
        _raise_for_status(response)
        data = response.json()
        items = data if isinstance(data, list) else data.get("extensions", data.get("data", []))
        return [Extension.model_validate(item) for item in items]

    async def invoke(
        self,
        extension: str,
        runner: str,
        method: str,
        params: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        payload = {
            "runner": runner,
            "method": method,
            "params": params or {},
        }
        response = await self._client.post(f"/api/extensions/{extension}/invoke", json=payload)
        _raise_for_status(response)
        return response.json()
