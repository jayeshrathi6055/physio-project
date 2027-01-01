"""robots.txt and sitemap.xml, generated from the app's own routes and site.json."""

from xml.sax.saxutils import escape

from fastapi import APIRouter, Request
from fastapi.responses import PlainTextResponse, Response

from app.templating import templates

router = APIRouter(tags=["seo"], include_in_schema=False)

# Named routes that belong in the sitemap (see app/routes/pages.py).
_STATIC_PAGES = ["home", "about", "services", "online_consultation", "contact"]


def _base_url(request: Request) -> str:
    """Public site URL: `site.url` from site.json if set, else detected from the request.

    Detection is correct behind Railway's HTTPS proxy because uvicorn runs with
    --proxy-headers (see railway.json).
    """
    configured = (templates.env.globals["site"].get("url") or "").strip()
    return (configured or str(request.base_url)).rstrip("/")


@router.get("/robots.txt", response_class=PlainTextResponse)
async def robots(request: Request):
    lines = ["User-agent: *", "Allow: /", "", f"Sitemap: {_base_url(request)}/sitemap.xml", ""]
    return PlainTextResponse("\n".join(lines))


@router.get("/sitemap.xml")
async def sitemap(request: Request):
    app = request.app
    paths = [app.url_path_for(name) for name in _STATIC_PAGES]
    paths += [
        app.url_path_for("service_detail", slug=t["slug"])
        for t in templates.env.globals["treatments"]
    ]
    base = _base_url(request)
    urls = "\n".join(f"  <url><loc>{escape(base + p)}</loc></url>" for p in paths)
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{urls}\n"
        "</urlset>\n"
    )
    return Response(xml, media_type="application/xml")
