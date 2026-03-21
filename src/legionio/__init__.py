"""legionio — Python SDK for the LegionIO async job engine."""

from legionio.async_client import AsyncLegionClient
from legionio.auth import APIKeyAuth, BearerAuth
from legionio.client import LegionClient
from legionio.exceptions import (
    AuthenticationError,
    ExtensionNotFoundError,
    LegionError,
    ServerError,
    TaskNotFoundError,
)
from legionio.models import Extension, HealthStatus, Task, Worker

__version__ = "0.1.0"

__all__ = [
    "__version__",
    # Clients
    "LegionClient",
    "AsyncLegionClient",
    # Auth
    "APIKeyAuth",
    "BearerAuth",
    # Models
    "Task",
    "Extension",
    "Worker",
    "HealthStatus",
    # Exceptions
    "LegionError",
    "AuthenticationError",
    "TaskNotFoundError",
    "ExtensionNotFoundError",
    "ServerError",
]
