# sdk-python: LegionIO Python REST API Client

**Repository Level 3 Documentation**
- **Parent**: `/Users/miverso2/rubymine/legion/CLAUDE.md`

## Purpose

Python REST API client for the LegionIO async job engine. Provides synchronous (`LegionClient`) and asynchronous (`AsyncLegionClient`) wrappers around the LegionIO REST API. This is distinct from `legion-sdk-python` (the AMQP wire protocol SDK for Python workers) — this package is an API client, not a worker runtime.

**GitHub**: https://github.com/LegionIO/sdk-python
**PyPI**: `legionio`
**Version**: 0.1.0
**License**: MIT
**Python**: >= 3.10

## Architecture

```
sdk-python/
├── pyproject.toml
└── src/
    └── legionio/
        ├── __init__.py          # LegionClient, AsyncLegionClient exports
        ├── client.py            # Sync client (httpx)
        ├── async_client.py      # Async client (httpx AsyncClient)
        ├── resources/
        │   ├── tasks.py         # list(), get(), submit(), cancel()
        │   ├── extensions.py    # list(), invoke()
        │   ├── health.py        # check(), ready()
        │   └── catalog.py       # list(), get()
        └── models.py            # Pydantic response models
```

## Key Design Patterns

- **Authentication**: API key (`X-API-Key` header) or Bearer JWT (`Authorization` header)
- **Sync vs async**: `LegionClient` uses `httpx` synchronously; `AsyncLegionClient` uses `async with` context manager
- **Pydantic models**: All responses are typed via Pydantic v2 models

## Relationship to legion-sdk-python

| Package | Purpose |
|---------|---------|
| `sdk-python/` (`legionio`) | REST API client — queries/commands a running LegionIO instance |
| `legion-sdk-python/` (`legion-sdk`) | AMQP worker SDK — Python process participates in the RabbitMQ queue |

Use `sdk-python` to interact with an existing LegionIO cluster from Python code.
Use `legion-sdk-python` to write Python workers that consume tasks from RabbitMQ.

## Development

```bash
pip install -e ".[dev]"
pytest
```

## Dependencies

| Package | Purpose |
|---------|---------|
| `httpx >= 0.27` | HTTP client (sync + async) |
| `pydantic >= 2.0` | Response model validation |

---

**Maintained By**: Matthew Iverson (@Esity)
