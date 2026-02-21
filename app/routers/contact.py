from fastapi import APIRouter
from pydantic import BaseModel
from app.database import get_connection

router = APIRouter(prefix="/contact", tags=["Contact"])


class Contact(BaseModel):
    name: str
    email: str
    message: str


@router.post("/")
def send_message(contact: Contact):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO contact_messages (name, email, message)
        VALUES (?, ?, ?)
    """, (
        contact.name,
        contact.email,
        contact.message
    ))

    conn.commit()
    conn.close()

    return {"message": "Message sent successfully"}