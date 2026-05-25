# Backend — Litestar API

```
backend/
├── app/
│   ├── main.py          # Litestar app factory, CORS, logging setup
│   ├── routes.py        # All API route handlers
│   └── external_api.py  # External HTTP client (JSONPlaceholder example)
├── Dockerfile
├── pyproject.toml
└── uv.lock
```

## How it works

### `main.py`

Creates the Litestar application and registers the router. This is the
entry point that `uvicorn` loads (`app.main:app`).

### `routes.py`

Every endpoint is a plain function decorated with `@get`, `@post`, etc.
They all live under the `/api` path prefix and return JSON (Python dicts
that Litestar serialises automatically).

| Endpoint | Method | Description |
|---|---|---|
| `/api/hello` | GET | Returns a simple greeting |
| `/api/word` | GET | Returns a random word |
| `/api/todo/{id}` | GET | Proxies JSONPlaceholder TODO items |
| `/api/submit-word` | POST | Echoes back a submitted word |
| `/api/states` | GET | Returns all 50 US states |

### `external_api.py`

A separate module for external HTTP calls. Keeping I/O in dedicated
modules keeps route handlers focused on request/response logic and
makes the external caller testable in isolation.

## Adding a new endpoint

1. Open `routes.py`.
2. Write a function with a decorator:

```python
@get("/api/items", sync_to_thread=False)
def list_items() -> list[dict[str, str]]:
    return [{"id": "1", "name": "Example"}]
```

3. Add the function to the `route_handlers` list at the bottom of the file.
4. Restart the server — the new endpoint is live at `/api/items`.

For async work (database queries, HTTP calls) omit `sync_to_thread=False`
and make the function `async def`.
