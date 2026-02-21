from fastapi import APIRouter
from pydantic import BaseModel
from app.database import get_connection

router = APIRouter(prefix="/projects", tags=["Projects"])

class Project(BaseModel):
    title: str
    description: str
    tech_stack: str = None
    github_link: str = None
    live_link: str = None


@router.post("/")
def create_project(project: Project):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO projects (title, description, tech_stack, github_link, live_link)
        VALUES (?, ?, ?, ?, ?)
    """, (
        project.title,
        project.description,
        project.tech_stack,
        project.github_link,
        project.live_link
    ))

    conn.commit()
    conn.close()

    return {"message": "Project added successfully"}


@router.get("/")
def get_projects():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM projects")
    rows = cursor.fetchall()

    conn.close()

    return [dict(row) for row in rows]