"""Shared Jinja2 environment, imported by every router that renders HTML."""

from pathlib import Path
from urllib.parse import quote

from fastapi.templating import Jinja2Templates

from app.config import load_site_config

BASE_DIR = Path(__file__).resolve().parent

templates = Jinja2Templates(directory=BASE_DIR / "templates")

# Every top-level key in config/site.json (site, doctor, faqs, ...) becomes a
# template global, so base.html and page templates can use them directly.
templates.env.globals.update(load_site_config())


_site = load_site_config()


def wa_link(message: str = "") -> str:
    """Build a wa.me chat link for the clinic's WhatsApp number.

    With no message, a default "book a physiotherapy appointment" greeting is prefilled.
    Usage in templates: {{ wa_link() }} or {{ wa_link("Hi, I have a question") }}
    """
    number = "".join(ch for ch in _site["site"]["whatsapp"] if ch.isdigit())
    text = message or f"Hi {_site['doctor']['short_name']}, I'd like to book a physiotherapy appointment."
    return f"https://wa.me/{number}?text={quote(text)}"


templates.env.globals["wa_link"] = wa_link
