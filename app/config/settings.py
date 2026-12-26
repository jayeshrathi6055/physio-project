"""Loads site content from ``site.json`` so it can be edited without touching code."""

import json
from functools import lru_cache
from pathlib import Path
from typing import Any

CONFIG_DIR = Path(__file__).resolve().parent
SITE_CONFIG_PATH = CONFIG_DIR / "site.json"


@lru_cache(maxsize=1)
def load_site_config() -> dict[str, Any]:
    """Return the parsed contents of ``site.json`` (cached after the first read)."""
    with SITE_CONFIG_PATH.open(encoding="utf-8") as f:
        return json.load(f)
