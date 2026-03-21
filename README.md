# legionio Python SDK

Python client for the [LegionIO](https://github.com/LegionIO) async job engine REST API.

## Installation

```bash
pip install legionio
```

For development:

```bash
pip install "legionio[dev]"
```

## Quick Start

```python
from legionio import LegionClient

client = LegionClient(
    base_url="http://legion.internal:4567",
    api_key="legion_ak_..."
)

# List running tasks
tasks = client.tasks.list(status="running")

# Submit a task
task = client.tasks.submit(
    extension="lex-http",
    runner="request",
    method="get",
    params={"url": "https://example.com"}
)

# Check health
health = client.health.check()
print(health.status)
```

## Async Usage

```python
import asyncio
from legionio import AsyncLegionClient

async def main():
    async with AsyncLegionClient(base_url="http://legion.internal:4567", api_key="...") as client:
        tasks = await client.tasks.list()
        print(tasks)

asyncio.run(main())
```

## Authentication

```python
# API key (service-to-service)
client = LegionClient(base_url=url, api_key="legion_ak_...")

# Bearer JWT (enterprise / human auth)
client = LegionClient(base_url=url, token="eyJ...")
```

## Resources

| Resource | Methods |
|---|---|
| `client.tasks` | `list()`, `get()`, `submit()`, `cancel()` |
| `client.extensions` | `list()`, `invoke()` |
| `client.health` | `check()`, `ready()` |
| `client.catalog` | `list()`, `get()` |

## Requirements

- Python 3.10+
- `httpx >= 0.27`
- `pydantic >= 2.0`

## License

MIT
