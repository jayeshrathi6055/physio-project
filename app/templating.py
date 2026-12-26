"""Shared Jinja2 environment, imported by every router that renders HTML."""

from pathlib import Path

from fastapi.templating import Jinja2Templates

from app.config import load_site_config

BASE_DIR = Path(__file__).resolve().parent

templates = Jinja2Templates(directory=BASE_DIR / "templates")

# Every top-level key in config/site.json (site, doctor, faqs, ...) becomes a
# template global, so base.html and page templates can use them directly.
templates.env.globals.update(load_site_config())
