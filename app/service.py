from sqlalchemy.orm import Session

from app.models import Contact
from app.schemas import ContactCreate


def create_contact(db: Session, data: ContactCreate):
    contact = Contact(**data.model_dump())
    db.add(contact)
    db.commit()
    db.refresh(contact)
    return contact
