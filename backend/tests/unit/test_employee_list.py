from decimal import Decimal

import pytest

from app.schemas.employee import EmployeeCreate
from app.services.employee_service import EmployeeService


def _employee(i: int, **overrides):
    base = {
        "full_name": f"Employee {i}",
        "email": f"emp{i}@acme.com",
        "country": "US" if i % 2 == 0 else "UK",
        "department": "Engineering" if i % 3 == 0 else "Sales",
        "job_title": "Engineer",
        "salary": Decimal(str(50000 + i * 1000)),
        "currency": "USD" if i % 2 == 0 else "GBP",
    }
    base.update(overrides)
    return EmployeeCreate(**base)


async def _seed_employees(db_session, count: int):
    service = EmployeeService(db_session)
    for i in range(count):
        await service.create(_employee(i))


@pytest.mark.asyncio
async def test_list_employees_returns_page_of_50(db_session):
    await _seed_employees(db_session, 60)
    service = EmployeeService(db_session)
    result = await service.list_employees(page=1, page_size=50)
    assert len(result.items) == 50


@pytest.mark.asyncio
async def test_list_employees_total_count(db_session):
    await _seed_employees(db_session, 25)
    service = EmployeeService(db_session)
    result = await service.list_employees(page=1, page_size=50)
    assert result.total == 25
    assert result.page == 1
    assert result.page_size == 50


@pytest.mark.asyncio
async def test_search_employees_by_name_partial_match(db_session):
    service = EmployeeService(db_session)
    await service.create(
        _employee(0, full_name="Alice Johnson", email="alice@acme.com")
    )
    await service.create(_employee(1, full_name="Bob Smith", email="bob@acme.com"))
    result = await service.list_employees(search="alice")
    assert result.total == 1
    assert "Alice" in result.items[0].full_name


@pytest.mark.asyncio
async def test_filter_employees_by_country(db_session):
    service = EmployeeService(db_session)
    await service.create(_employee(0, country="US", email="us@acme.com"))
    await service.create(_employee(1, country="UK", email="uk@acme.com"))
    result = await service.list_employees(country="US")
    assert result.total == 1
    assert result.items[0].country == "US"


@pytest.mark.asyncio
async def test_filter_employees_by_department(db_session):
    service = EmployeeService(db_session)
    await service.create(
        _employee(0, department="Engineering", email="eng@acme.com")
    )
    await service.create(_employee(1, department="Sales", email="sales@acme.com"))
    result = await service.list_employees(department="Engineering")
    assert result.total == 1
    assert result.items[0].department == "Engineering"


@pytest.mark.asyncio
async def test_filter_employees_by_salary_range(db_session):
    service = EmployeeService(db_session)
    await service.create(
        _employee(0, salary=Decimal("40000"), email="low@acme.com")
    )
    await service.create(
        _employee(1, salary=Decimal("90000"), email="high@acme.com")
    )
    result = await service.list_employees(
        min_salary=Decimal("50000"), max_salary=Decimal("100000")
    )
    assert result.total == 1
    assert result.items[0].email == "high@acme.com"


@pytest.mark.asyncio
async def test_list_employees_combined_filters(db_session):
    service = EmployeeService(db_session)
    await service.create(
        _employee(
            0,
            full_name="Alice US Eng",
            country="US",
            department="Engineering",
            salary=Decimal("80000"),
            email="match@acme.com",
        )
    )
    await service.create(
        _employee(1, full_name="Bob UK Sales", country="UK", email="nomatch@acme.com")
    )
    result = await service.list_employees(
        search="Alice",
        country="US",
        department="Engineering",
        min_salary=Decimal("70000"),
        max_salary=Decimal("90000"),
    )
    assert result.total == 1
    assert result.items[0].email == "match@acme.com"
