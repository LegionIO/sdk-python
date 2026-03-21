"""LegionIO SDK exceptions."""

from __future__ import annotations

from typing import Any


class LegionError(Exception):
    """Base exception for all LegionIO SDK errors."""

    def __init__(
        self,
        message: str,
        status_code: int | None = None,
        response: Any = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.response = response

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(message={self.message!r}, status_code={self.status_code!r})"


class AuthenticationError(LegionError):
    """Raised when authentication fails (401 / 403)."""


class TaskNotFoundError(LegionError):
    """Raised when a requested task does not exist (404)."""


class ExtensionNotFoundError(LegionError):
    """Raised when a requested extension does not exist (404)."""


class ServerError(LegionError):
    """Raised on 5xx responses from the LegionIO API."""


def _raise_for_status(response: Any) -> None:
    """Inspect an httpx response and raise an appropriate SDK exception."""
    status = response.status_code

    if status < 400:
        return

    try:
        body = response.json()
        message = body.get("error") or body.get("message") or response.text
    except Exception:
        message = response.text or f"HTTP {status}"

    if status == 401 or status == 403:
        raise AuthenticationError(message, status_code=status, response=response)

    if status == 404:
        # Attempt to distinguish task vs extension from the URL path.
        path = str(response.url) if hasattr(response, "url") else ""
        if "/tasks/" in path:
            raise TaskNotFoundError(message, status_code=status, response=response)
        if "/extensions/" in path:
            raise ExtensionNotFoundError(message, status_code=status, response=response)
        raise LegionError(message, status_code=status, response=response)

    if status >= 500:
        raise ServerError(message, status_code=status, response=response)

    raise LegionError(message, status_code=status, response=response)
