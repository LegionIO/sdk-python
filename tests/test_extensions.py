"""Tests for ExtensionResource."""

from __future__ import annotations

import pytest
import httpx

from legionio.exceptions import ExtensionNotFoundError, ServerError
from legionio.models import Extension
from tests.conftest import BASE_URL, EXTENSION_PAYLOAD


def test_extensions_list(client, mock_api):
    mock_api.get("/api/extensions").mock(
        return_value=httpx.Response(200, json=[EXTENSION_PAYLOAD])
    )
    extensions = client.extensions.list()
    assert len(extensions) == 1
    assert isinstance(extensions[0], Extension)
    assert extensions[0].name == "lex-http"
    assert extensions[0].version == "0.3.0"


def test_extensions_list_wrapped_response(client, mock_api):
    mock_api.get("/api/extensions").mock(
        return_value=httpx.Response(200, json={"extensions": [EXTENSION_PAYLOAD]})
    )
    extensions = client.extensions.list()
    assert len(extensions) == 1
    assert extensions[0].status == "loaded"


def test_extensions_invoke(client, mock_api):
    result_payload = {"status": 200, "body": "hello"}
    mock_api.post("/api/extensions/lex-http/invoke").mock(
        return_value=httpx.Response(200, json=result_payload)
    )
    result = client.extensions.invoke(
        extension="lex-http",
        runner="request",
        method="get",
        params={"url": "https://example.com"},
    )
    assert result["status"] == 200
    assert result["body"] == "hello"


def test_extensions_invoke_not_found(client, mock_api):
    mock_api.post("/api/extensions/lex-missing/invoke").mock(
        return_value=httpx.Response(404, json={"error": "extension not found"})
    )
    with pytest.raises(ExtensionNotFoundError):
        client.extensions.invoke("lex-missing", "runner", "method", {})


def test_extensions_invoke_server_error(client, mock_api):
    mock_api.post("/api/extensions/lex-http/invoke").mock(
        return_value=httpx.Response(500, json={"error": "internal server error"})
    )
    with pytest.raises(ServerError):
        client.extensions.invoke("lex-http", "request", "get", {})
