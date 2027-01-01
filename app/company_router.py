from fastapi import APIRouter, HTTPException, status

from app import service
from app.dependencies import DbSession, get_company_or_404
from app.schemas import CompanyCreate, CompanyResponse, ContactResponse

router = APIRouter(prefix="/companies", tags=["Companies"])


@router.post("", response_model=CompanyResponse, status_code=status.HTTP_201_CREATED)
def company_create(db: DbSession, data: CompanyCreate):
    company = service.create_company(db, data)

    if company is None:
        raise HTTPException(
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


@router.put("/{company_id}", response_model=CompanyResponse)
def update_company(db: DbSession, company_id: int, data: CompanyCreate):
    company_data = get_company_or_404(db, company_id)
    company = service.update_company(db, company_data, data)

    if company is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="Company already exists"
        )
    return company


@router.get("/{company_id}/contacts", response_model=list[ContactResponse])
def get_company_contacts(db: DbSession, company_id: int):
    company = get_company_or_404(db, company_id)
    return company.contacts
