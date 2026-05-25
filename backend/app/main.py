import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s",
    force=True,
)

from litestar import Litestar
from litestar.config.cors import CORSConfig
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

from .routes import routes

app = Litestar(
    route_handlers=[routes],
    cors_config=CORSConfig(
        allow_origins=["http://localhost:5173", "http://farscape.lachac.com:5173"],
        allow_methods=["*"],
        allow_headers=["*"],
    )
)
