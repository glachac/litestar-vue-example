from __future__ import annotations
import random
from litestar import Router, get, post
from litestar.params import Body
from litestar.enums import RequestEncodingType
from typing import Annotated

from .external_api import fetch_todo

WORDS = ["python", "litestar", "vue", "typescript", "tailwind"]


@get("/api/hello", sync_to_thread=False)
def hello() -> dict[str, str]:
    return {"message": "Hello from Litestar + Vue!"}


@get("/api/word", sync_to_thread=False)
def get_word() -> dict[str, str]:
    return {"word": random.choice(WORDS)}


@get("/api/todo/{todo_id:int}")
async def get_todo(todo_id: int = 1) -> dict:
    return await fetch_todo(todo_id)


@post("/api/submit-word", sync_to_thread=False)
def submit_word(
    data: Annotated[dict[str, str], Body(media_type=RequestEncodingType.JSON)],
) -> dict[str, str]:
    return {"word": data.get("word", ""), "status": "received"}


US_STATES = [
    {"abbr": "AL", "name": "Alabama"}, {"abbr": "AK", "name": "Alaska"},
    {"abbr": "AZ", "name": "Arizona"}, {"abbr": "AR", "name": "Arkansas"},
    {"abbr": "CA", "name": "California"}, {"abbr": "CO", "name": "Colorado"},
    {"abbr": "CT", "name": "Connecticut"}, {"abbr": "DE", "name": "Delaware"},
    {"abbr": "FL", "name": "Florida"}, {"abbr": "GA", "name": "Georgia"},
    {"abbr": "HI", "name": "Hawaii"}, {"abbr": "ID", "name": "Idaho"},
    {"abbr": "IL", "name": "Illinois"}, {"abbr": "IN", "name": "Indiana"},
    {"abbr": "IA", "name": "Iowa"}, {"abbr": "KS", "name": "Kansas"},
    {"abbr": "KY", "name": "Kentucky"}, {"abbr": "LA", "name": "Louisiana"},
    {"abbr": "ME", "name": "Maine"}, {"abbr": "MD", "name": "Maryland"},
    {"abbr": "MA", "name": "Massachusetts"}, {"abbr": "MI", "name": "Michigan"},
    {"abbr": "MN", "name": "Minnesota"}, {"abbr": "MS", "name": "Mississippi"},
    {"abbr": "MO", "name": "Missouri"}, {"abbr": "MT", "name": "Montana"},
    {"abbr": "NE", "name": "Nebraska"}, {"abbr": "NV", "name": "Nevada"},
    {"abbr": "NH", "name": "New Hampshire"}, {"abbr": "NJ", "name": "New Jersey"},
    {"abbr": "NM", "name": "New Mexico"}, {"abbr": "NY", "name": "New York"},
    {"abbr": "NC", "name": "North Carolina"}, {"abbr": "ND", "name": "North Dakota"},
    {"abbr": "OH", "name": "Ohio"}, {"abbr": "OK", "name": "Oklahoma"},
    {"abbr": "OR", "name": "Oregon"}, {"abbr": "PA", "name": "Pennsylvania"},
    {"abbr": "RI", "name": "Rhode Island"}, {"abbr": "SC", "name": "South Carolina"},
    {"abbr": "SD", "name": "South Dakota"}, {"abbr": "TN", "name": "Tennessee"},
    {"abbr": "TX", "name": "Texas"}, {"abbr": "UT", "name": "Utah"},
    {"abbr": "VT", "name": "Vermont"}, {"abbr": "VA", "name": "Virginia"},
    {"abbr": "WA", "name": "Washington"}, {"abbr": "WV", "name": "West Virginia"},
    {"abbr": "WI", "name": "Wisconsin"}, {"abbr": "WY", "name": "Wyoming"},
]


@get("/api/states", sync_to_thread=False)
def list_states() -> list[dict[str, str]]:
    return US_STATES


routes = Router(
    path="/",
    route_handlers=[hello, get_word, get_todo, submit_word, list_states],
)
