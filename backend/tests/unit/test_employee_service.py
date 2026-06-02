from decimal import Decimal

import pytest

from app.exceptions import DuplicateEmailError, EmployeeNotFound, ValidationError
from app.schemas.employee import EmployeeCreate, EmployeeUpdate
from app.services.employee_service import EmployeeService


def _employee_data(**overrides):
    base = {
        "full_name": "Jane Doe",
        "email": "jane@acme.com",
        "country": "US",
        "department": "Engineering",
        "job_title": "Software Engineer",
        "salary": Decimal("120000.00"),
        "currency": "USD",
    }
    base.update(overrides)
    return EmployeeCreate(**base)


@pytest.mark.asyncio
async def test_create_employee_persists(db_session):
    service = EmployeeService(db_session)
    result = await service.create(_employee_data())
    assert result.id is not None
    assert result.email == "jane@acme.com"


@pytest.mark.asyncio
async def test_get_employee_by_id_returns_record(db_session):
    service = EmployeeService(db_session)
    created = await service.create(_employee_data())
    fetched = await service.get_by_id(created.id)
    assert fetched.id == created.id
    assert fetched.full_name == "Jane Doe"


@pytest.mark.asyncio
async def test_get_employee_by_id_not_found_raises(db_session):
    service = EmployeeService(db_session)
    with pytest.raises(EmployeeNotFound):
        await service.get_by_id(99999)


@pytest.mark.asyncio
async def test_create_employee_rejects_duplicate_email(db_session):
    service = EmployeeService(db_session)
    await service.create(_employee_data())
    with pytest.raises(DuplicateEmailError):
        await service.create(_employee_data(email="jane@acme.com"))


def test_create_employee_rejects_negative_salary():
    import pydantic

    with pytest.raises(pydantic.ValidationError):
        _employee_data(salary=Decimal("-1"))


@pytest.mark.asyncio
async def test_update_employee_salary(db_session):
    service = EmployeeService(db_session)
    created = await service.create(_employee_data())
    updated = await service.update(
        created.id, EmployeeUpdate(salary=Decimal("150000.00"))
    )
    assert updated.salary == Decimal("150000.00")


@pytest.mark.asyncio
async def test_delete_employee(db_session):
    service = EmployeeService(db_session)
    created = await service.create(_employee_data(email="delete@acme.com"))
    await service.delete(created.id)
    with pytest.raises(EmployeeNotFound):
        await service.get_by_id(created.id)
