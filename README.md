# axs-api

Minimal open-source Python SDK for TicketAlgo **Live API**.

## Install

```bash
pip install .
```

## Quick start

```python
from ticketalgo_sdk import TicketAlgoClient

client = TicketAlgoClient(
    api_key="YOUR_API_KEY",
    base_url="https://ticketalgo.com",
)

result = client.live_check(
    url="https://www.ticketmaster.com/event/0A006377B1CC73E4",
    platform="ticketmaster",
)

print(result)
```

AXS example:

```python
from ticketalgo_sdk import TicketAlgoClient

client = TicketAlgoClient(
    api_key="YOUR_API_KEY",
    base_url="https://ticketalgo.com",
)

result = client.live_check(
    url="https://tix.axs.com/qUMxKgAAAAAPDLzXAgAAAACh%2Fv%2F%2F%2FwD%2F%2F%2F%2FBEX%2F%2F%2F%2F%2F%2F%2F%2F8%3d",
    platform="axs",
)

print(result)
```

## Available methods

- `live_check(url, platform)`
- `live_check_platform(platform, url)`
- `live_quota()`
- `live_history(page=1, per_page=20, platform=None, source=None)`
- `live_history_detail(log_id)`
- `live_stats(days=30, monitor_id=None)`
- `live_platforms()`

## Errors

SDK raises `TicketAlgoAPIError` for non-2xx responses.
