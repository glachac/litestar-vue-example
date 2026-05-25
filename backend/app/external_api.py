"""Example of calling an external REST API with httpx.

Routes should delegate I/O to dedicated modules like this one rather
than making HTTP calls inline.  This keeps route handlers focused on
request/response logic and makes the external call testable in isolation.
"""

from __future__ import annotations

import logging
import os

import httpx

logger = logging.getLogger(__name__)

BASE_URL: str = os.environ.get("JSON_PLACEHOLDER_API_URL", "NONE")
logger.info("Using JSON_PLACEHOLDER_API_URL: %s", BASE_URL)


async def fetch_todo(todo_id: int = 1) -> dict:
    """Fetch a single TODO item from JSONPlaceholder.

    Parameters
    ----------
    todo_id : int
        The TODO resource identifier (1-200).

    Returns
    -------
    dict
        The JSON body of the TODO resource.

    Raises
    ------
    httpx.HTTPStatusError
        If the upstream returns a non-2xx status.
    """
    logger.info("Fetching TODO %d from %s", todo_id, BASE_URL)
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{BASE_URL}/todos/{todo_id}")
        response.raise_for_status()
        return response.json()
