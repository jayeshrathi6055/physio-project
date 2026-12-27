from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from app.templating import templates

router = APIRouter(tags=["pages"])


@router.get("/", response_class=HTMLResponse, name="home")
async def home(request: Request):
    return templates.TemplateResponse(request, "index.html", {"active_page": "home"})


@router.get("/about", response_class=HTMLResponse, name="about")
async def about(request: Request):
    return templates.TemplateResponse(request, "about.html", {"active_page": "about"})


@router.get("/services", response_class=HTMLResponse, name="services")
async def services(request: Request):
    return templates.TemplateResponse(request, "treatments.html", {"active_page": "services"})


@router.get("/online-consultation", response_class=HTMLResponse, name="online_consultation")
async def online_consultation(request: Request):
    return templates.TemplateResponse(
        request, "online_consultation.html", {"active_page": "online"}
    )
