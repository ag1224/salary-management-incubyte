from decimal import Decimal

from pydantic import BaseModel


class CountryAnalytics(BaseModel):
    country: str
    avg_salary: Decimal
    headcount: int


class DepartmentAnalytics(BaseModel):
    department: str
    avg_salary: Decimal


class AnalyticsSummary(BaseModel):
    total_payroll: Decimal
    avg_salary: Decimal
    median_salary: Decimal
    min_salary: Decimal
    max_salary: Decimal
    headcount: int
