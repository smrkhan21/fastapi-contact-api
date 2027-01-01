from typing import Annotated

from fastapi import APIRouter, HTTPException, Query, status

from app import service
from app.dependencies import DbSession, get_company_or_404
from app.schemas import ContactCreate, ContactList, ContactResponse

router = APIRouter(prefix="/contacts", tags=["Contacts"])


def get_contact_or_404(db: DbSession, contact_id: int):
    contact = service.find_contact(db, contact_id)
    if contact is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Contact not found")
    return contact


@router.post("", response_model=ContactResponse, status_code=status.HTTP_201_CREATED)
def create_contact(data: ContactCreate, db: DbSession):
    if data.company_id is not None:
        get_company_or_404(db, company_id=data.company_id)
    contact = service.create_contact(db, data)
    if contact is None:
        raise HTTPException(status.HTTP_409_CONFLICT, detail="Email already exists")
    return contact


@router.get("", response_model=ContactList)
def list_contacts(
    db: DbSession,
    company_id: int | None = None,
    search: str | None = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
):
    return service.list_contacts(db, company_id, search, limit, offset)


@router.get("/{contact_id}", response_model=ContactResponse)
def find_contact(db: DbSession, contact_id: int):
    return get_contact_or_404(db, contact_id)


@router.put("/{contact_id}", response_model=ContactResponse)
def update_contact(db: DbSession, contact_id: int, data: ContactCreate):
    if data.company_id is not None:
        get_company_or_404(db, company_id=data.company_id)
    contact = get_contact_or_404(db, contact_id)
    contact_updated = service.update_contact(db, contact, data)

    if contact_updated is None:
        raise HTTPException(status.HTTP_409_CONFLICT, detail="Email already exists")

    return contact_updated


@router.delete("/{contact_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_contact(db: DbSession, contact_id: int):
    contact = get_contact_or_404(db, contact_id)
    return service.delete_contact(db, contact)
