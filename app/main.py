from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from app.database import create_tables
from app.routers import projects, contact

app = FastAPI(title="Portfolio API")

create_tables()

# Mount static folder
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

app.include_router(projects.router)
app.include_router(contact.router)

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})