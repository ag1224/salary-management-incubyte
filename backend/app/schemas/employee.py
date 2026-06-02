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
