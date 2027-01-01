from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class CompanyCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    name: str = Field(min_length=1, max_length=255)


class CompanyResponse(BaseModel):
    id: int
    name: str


class ContactCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    first_name: str = Field(min_length=1, max_length=100)
    last_name: str | None = Field(default=None, max_length=100)
    phone: str | None = Field(default=None, max_length=20)
    email: EmailStr
    company_id: int | None = Field(default=None)


class ContactResponse(BaseModel):
    id: int
    first_name: str
    last_name: str | None
    phone: str | None
    email: EmailStr
    created_at: datetime
    company_id: int | None
    company_name: str | None


class ContactList(BaseModel):
    items: list[ContactResponse]
    total: int
