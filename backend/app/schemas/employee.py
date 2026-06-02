from datetime import datetime
from decimal import Decimal

from pydantic import ConfigDict, EmailStr, Field
from sqlmodel import SQLModel


class EmployeeCreate(SQLModel):
    full_name: str = Field(min_length=1, max_length=200)
    email: EmailStr
    country: str = Field(min_length=2, max_length=2)
    department: str = Field(min_length=1, max_length=100)
    job_title: str = Field(min_length=1, max_length=150)
    salary: Decimal = Field(ge=0)
    currency: str = Field(min_length=3, max_length=3)


class EmployeeUpdate(SQLModel):
    full_name: str | None = Field(default=None, min_length=1, max_length=200)
    email: EmailStr | None = None
    country: str | None = Field(default=None, min_length=2, max_length=2)
    department: str | None = Field(default=None, min_length=1, max_length=100)
    job_title: str | None = Field(default=None, min_length=1, max_length=150)
    salary: Decimal | None = Field(default=None, ge=0)
    currency: str | None = Field(default=None, min_length=3, max_length=3)


class EmployeeResponse(SQLModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    full_name: str
    email: str
    country: str
    department: str
    job_title: str
    salary: Decimal
    currency: str
    created_at: datetime
    updated_at: datetime


class EmployeeListResponse(SQLModel):
    items: list[EmployeeResponse]
    total: int
    page: int
    page_size: int
