from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routes import api_router

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="Physiologist Project")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
app.include_router(api_router)
