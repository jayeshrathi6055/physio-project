from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.exception_handlers import http_exception_handler
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.routes import api_router
from app.templating import templates

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="Physiologist Project")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
app.include_router(api_router)


@app.exception_handler(StarletteHTTPException)
async def not_found_page(request: Request, exc: StarletteHTTPException):
    """Show the branded 404 page for unknown URLs; everything else keeps FastAPI's default."""
    if exc.status_code == 404 and not request.url.path.startswith("/static"):
        return templates.TemplateResponse(request, "404.html", status_code=404)
    return await http_exception_handler(request, exc)
