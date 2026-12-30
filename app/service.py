from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import Contact
from app.schemas import ContactCreate


def create_contact(db: Session, data: ContactCreate):
    contact = Contact(**data.model_dump())
    db.add(contact)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        return None
    db.refresh(contact)
    return contact


def list_contacts(db: Session):
    query = select(Contact).order_by(Contact.id)
    return db.scalars(query).all()


def find_contact(db: Session, contact_id: int):
    return db.get(Contact, contact_id)


def update_contact(db: Session, contact: Contact, data: ContactCreate):
    for field, value in data.model_dump().items():
        setattr(contact, field, value)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        return None
    db.refresh(contact)
    return contact


def delete_contact(db: Session, contact: Contact):
    db.delete(contact)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
