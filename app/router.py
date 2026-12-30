from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import service
from app.database import get_db
from app.schemas import ContactCreate, ContactResponse

router = APIRouter(prefix="/contacts", tags=["Contacts"])

DbSession = Annotated[Session, Depends(get_db)]


def get_contact_or_404(db: DbSession, contact_id: int):
    contact = service.find_contact(db, contact_id)
    if contact is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Contact not found")
    return contact


@router.post("", response_model=ContactResponse, status_code=status.HTTP_201_CREATED)
def create_contact(data: ContactCreate, db: DbSession):
    contact = service.create_contact(db, data)
    if contact is None:
        raise HTTPException(status.HTTP_409_CONFLICT, detail="Email already exists")
    return contact


@router.get("", response_model=list[ContactResponse])
def list_contacts(db: DbSession):
    return service.list_contacts(db)


@router.get("/{contact_id}", response_model=ContactResponse)
def find_contact(db: DbSession, contact_id: int):
    return get_contact_or_404(db, contact_id)


@router.put("/{contact_id}", response_model=ContactResponse)
def update_contact(db: DbSession, contact_id: int, data: ContactCreate):
    contact = get_contact_or_404(db, contact_id)
    contactUpdated = service.update_contact(db, contact, data)

    if contactUpdated is None:
        raise HTTPException(status.HTTP_409_CONFLICT, detail="Email already exists")

    return contactUpdated


@router.delete("/{contact_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_contact(db: DbSession, contact_id: int):
    contact = get_contact_or_404(db, contact_id)
    return service.delete_contact(db, contact)
