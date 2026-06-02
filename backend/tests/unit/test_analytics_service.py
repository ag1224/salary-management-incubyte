from decimal import Decimal

import pytest

from app.schemas.employee import EmployeeCreate
from app.services.analytics_service import AnalyticsService
from app.services.employee_service import EmployeeService


async def _seed_analytics_data(db_session):
    service = EmployeeService(db_session)
    employees = [
        ("US", "Engineering", Decimal("100000"), "USD"),
        ("US", "Sales", Decimal("80000"), "USD"),
        ("UK", "Engineering", Decimal("70000"), "GBP"),
        ("IN", "Engineering", Decimal("1500000"), "INR"),
    ]
    for i, (country, dept, salary, currency) in enumerate(employees):
        await service.create(
            EmployeeCreate(
                full_name=f"Emp {i}",
                email=f"analytics{i}@acme.com",
                country=country,
                department=dept,
                job_title="Engineer",
                salary=salary,
                currency=currency,
            )
        )


@pytest.mark.asyncio
async def test_avg_salary_by_country(db_session):
    await _seed_analytics_data(db_session)
    service = AnalyticsService(db_session)
    result = await service.avg_by_country()
    countries = {r.country: r for r in result}
    assert "US" in countries
    assert countries["US"].headcount == 2


@pytest.mark.asyncio
async def test_avg_salary_by_department(db_session):
    await _seed_analytics_data(db_session)
    service = AnalyticsService(db_session)
    result = await service.avg_by_department()
    departments = {r.department for r in result}
    assert "Engineering" in departments
    assert "Sales" in departments


@pytest.mark.asyncio
async def test_salary_stats_global(db_session):
    await _seed_analytics_data(db_session)
    service = AnalyticsService(db_session)
    summary = await service.summary()
    assert summary.headcount == 4
    assert summary.total_payroll > 0
    assert summary.min_salary <= summary.max_salary
    assert summary.median_salary > 0


@pytest.mark.asyncio
async def test_headcount_by_country(db_session):
    await _seed_analytics_data(db_session)
    service = AnalyticsService(db_session)
    result = await service.headcount_by_country()
    us = next(r for r in result if r.country == "US")
    assert us.headcount == 2
