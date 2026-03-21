"""Pydantic v2 models for LegionIO API responses."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class Task(BaseModel):
    """Represents a LegionIO task."""

    id: str
    status: str
    extension: str
    runner: str
    method: str
    params: dict[str, Any] = Field(default_factory=dict)
    result: Any = None
    created_at: datetime | None = None
    updated_at: datetime | None = None

    model_config = {"populate_by_name": True, "extra": "allow"}


class Extension(BaseModel):
    """Represents a loaded LegionIO extension (LEX gem)."""

    name: str
    version: str
    status: str
    runners: list[str] = Field(default_factory=list)

    model_config = {"populate_by_name": True, "extra": "allow"}


class Worker(BaseModel):
    """Represents a LegionIO worker node."""

    id: str
    name: str
    status: str
    extensions: list[str] = Field(default_factory=list)
    uptime: int | None = None  # seconds

    model_config = {"populate_by_name": True, "extra": "allow"}


class SubsystemStatus(BaseModel):
    """Status of a single LegionIO subsystem."""

    status: str
    message: str | None = None

    model_config = {"populate_by_name": True, "extra": "allow"}


class HealthStatus(BaseModel):
    """Top-level health response from ``GET /api/health``."""

    status: str
    subsystems: dict[str, SubsystemStatus | str] = Field(default_factory=dict)

    model_config = {"populate_by_name": True, "extra": "allow"}
