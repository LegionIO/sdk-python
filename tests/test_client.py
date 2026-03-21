"""Tests for LegionClient and AsyncLegionClient initialization."""

from __future__ import annotations

import httpx
import pytest
import respx

from legionio.client import LegionClient
from legionio.async_client import AsyncLegionClient
from legionio.auth import APIKeyAuth, BearerAuth


BASE_URL = "http://legion.test:4567"


def test_client_sets_api_key_auth():
    client = LegionClient(base_url=BASE_URL, api_key="my_key")
    assert isinstance(client._http.auth, APIKeyAuth)
    assert client._http.auth.api_key == "my_key"
    client.close()


def test_client_sets_bearer_auth():
    client = LegionClient(base_url=BASE_URL, token="my_token")
    assert isinstance(client._http.auth, BearerAuth)
    assert client._http.auth.token == "my_token"
    client.close()


def test_client_no_auth():
    client = LegionClient(base_url=BASE_URL)
    assert client._http.auth is None
    client.close()


def test_client_context_manager():
    with LegionClient(base_url=BASE_URL, api_key="k") as client:
        assert client._http is not None
    # After exit the transport should be closed (no assertion needed — just no exception)


def test_client_exposes_resources():
    from legionio.resources.tasks import TaskResource
    from legionio.resources.extensions import ExtensionResource
    from legionio.resources.health import HealthResource
    from legionio.resources.catalog import CatalogResource

    client = LegionClient(base_url=BASE_URL)
    assert isinstance(client.tasks, TaskResource)
    assert isinstance(client.extensions, ExtensionResource)
    assert isinstance(client.health, HealthResource)
    assert isinstance(client.catalog, CatalogResource)
    client.close()


@pytest.mark.asyncio
async def test_async_client_context_manager():
    async with AsyncLegionClient(base_url=BASE_URL, api_key="k") as client:
        assert client._http is not None
