from sqlalchemy import func, or_, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload

from app.models import Company, Contact
from app.schemas import CompanyCreate, ContactCreate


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


def list_contacts(
    db: Session, company_id: int | None, search: str | None, limit: int, offset: int
):
    filters = []
    if company_id is not None:
        filters.append(Contact.company_id == company_id)
    if search is not None:
        pattern = f"%{search}%"
        filters.append(
            or_(Contact.first_name.ilike(pattern), Contact.email.ilike(pattern))
        )
    total = db.scalar(select(func.count(Contact.id)).where(*filters))
    query = (
        select(Contact)
        .options(selectinload(Contact.company))
        .where(*filters)
        .order_by(Contact.id)
        .limit(limit)
        .offset(offset)
    )
    contacts = db.scalars(query).all()
    return {"items": contacts, "total": total}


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
    db.commit()


def create_company(db: Session, data: CompanyCreate):
    company = Company(**data.model_dump())
    db.add(company)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        return None
    db.refresh(company)
    return company


def list_company(db: Session):
    companies = select(Company).order_by(Company.id)
    return db.scalars(companies).all()


def find_company(db: Session, company_id: int):
    return db.get(Company, company_id)


def update_company(db: Session, company: Company, data: CompanyCreate):
    for field, value in data.model_dump().items():
        setattr(company, field, value)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        return None
    db.refresh(company)
    return company
