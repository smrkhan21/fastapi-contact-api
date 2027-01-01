from typing import Annotated

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import service
from app.database import get_db

DbSession = Annotated[Session, Depends(get_db)]


def get_company_or_404(db: DbSession, company_id: int):
    company = service.find_company(db, company_id)

    if company is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Company not found"
        )

    return company
