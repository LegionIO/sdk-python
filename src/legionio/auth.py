"""Authentication helpers for the LegionIO SDK.

Implements the httpx Auth protocol so instances can be passed directly
to ``httpx.Client(auth=...)``.
"""

from __future__ import annotations

from typing import Generator

import httpx


class APIKeyAuth(httpx.Auth):
    """Authenticate using an ``X-API-Key`` header (service-to-service)."""

    def __init__(self, api_key: str) -> None:
        self.api_key = api_key

    def auth_flow(
        self, request: httpx.Request
    ) -> Generator[httpx.Request, httpx.Response, None]:
        request.headers["X-API-Key"] = self.api_key
        yield request


class BearerAuth(httpx.Auth):
    """Authenticate using an ``Authorization: Bearer <token>`` header."""

    def __init__(self, token: str) -> None:
        self.token = token

    def auth_flow(
        self, request: httpx.Request
    ) -> Generator[httpx.Request, httpx.Response, None]:
        request.headers["Authorization"] = f"Bearer {self.token}"
        yield request
