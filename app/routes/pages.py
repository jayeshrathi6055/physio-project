from fastapi import APIRouter, HTTPException, Request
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


@router.get("/services/{slug}", response_class=HTMLResponse, name="service_detail")
async def service_detail(request: Request, slug: str):
    treatment = next((t for t in templates.env.globals["treatments"] if t["slug"] == slug), None)
    if treatment is None:
        raise HTTPException(status_code=404, detail="Treatment not found")
    return templates.TemplateResponse(
        request, "service_detail.html", {"active_page": "services", "t": treatment}
    )


@router.get("/contact", response_class=HTMLResponse, name="contact")
async def contact(request: Request):
    return templates.TemplateResponse(request, "contact.html", {"active_page": "contact"})
