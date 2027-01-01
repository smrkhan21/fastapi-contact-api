from fastapi import APIRouter, HTTPException, status

from app import service
from app.dependencies import DbSession
from app.schemas import CompanyCreate, CompanyResponse

router = APIRouter(prefix="/company", tags=["Companies"])


def get_company_or_404(db: DbSession, company_id: int):
    company = service.find_company(db, company_id)

    if company is None:
        return HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Company not found"
        )

    return company


@router.post("", response_model=CompanyResponse, status_code=status.HTTP_201_CREATED)
def company_create(db: DbSession, data: CompanyCreate):
    company = service.create_company(db, data)

    if company is None:
        return HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="Company already exists"
        )
    return company


@router.get("", response_model=list[CompanyResponse])
def list_company(db: DbSession):
    companies = service.list_company(db)
    return companies


@router.get("/{company_id}", response_model=CompanyResponse)
def get_company(db: DbSession, company_id: int):
    company = get_company_or_404(db, company_id)
    return company


@router.get("/{company_id}", response_model=CompanyResponse)
def update_company(db: DbSession, company_id: int, data: CompanyCreate):
    company_data = get_company_or_404(db, company_id)
    company = service.update_company(db, company_data, data)

    if company is None:
        return HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="Company already exists"
        )
    return company


@router.get("/{company_id}/contacts")
def get_company_contacts(db: DbSession, company_id: int):
    contacts = service.get_company_with_contacts(db, company_id)
    if contacts is None:
        return HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Company not found"
        )
    return contacts
