from decimal import Decimal

from sqlalchemy.exc import IntegrityError
from sqlmodel.ext.asyncio.session import AsyncSession

from app.exceptions import DuplicateEmailError, EmployeeNotFound, ValidationError
from app.repositories.employee_repo import EmployeeRepository
from app.schemas.employee import (
    EmployeeCreate,
    EmployeeListResponse,
    EmployeeResponse,
    EmployeeUpdate,
)


class EmployeeService:
    def __init__(self, session: AsyncSession):
        self.repo = EmployeeRepository(session)
        self.session = session

    async def create(self, data: EmployeeCreate) -> EmployeeResponse:
        if data.salary < 0:
            raise ValidationError("Salary must be non-negative")
        existing = await self.repo.get_by_email(data.email)
        if existing:
            raise DuplicateEmailError(f"Email {data.email} already exists")
        try:
            employee = await self.repo.create(data)
        except IntegrityError as exc:
            raise DuplicateEmailError(f"Email {data.email} already exists") from exc
        return EmployeeResponse.model_validate(employee)

    async def get_by_id(self, employee_id: int) -> EmployeeResponse:
        employee = await self.repo.get_by_id(employee_id)
        if not employee:
            raise EmployeeNotFound(f"Employee {employee_id} not found")
        return EmployeeResponse.model_validate(employee)

    async def update(self, employee_id: int, data: EmployeeUpdate) -> EmployeeResponse:
        employee = await self.repo.get_by_id(employee_id)
        if not employee:
            raise EmployeeNotFound(f"Employee {employee_id} not found")
        if data.salary is not None and data.salary < 0:
            raise ValidationError("Salary must be non-negative")
        if data.email:
            existing = await self.repo.get_by_email(data.email)
            if existing and existing.id != employee_id:
                raise DuplicateEmailError(f"Email {data.email} already exists")
        try:
            updated = await self.repo.update(employee, data)
        except IntegrityError as exc:
            raise DuplicateEmailError("Email already exists") from exc
        return EmployeeResponse.model_validate(updated)

    async def delete(self, employee_id: int) -> None:
        employee = await self.repo.get_by_id(employee_id)
        if not employee:
            raise EmployeeNotFound(f"Employee {employee_id} not found")
        await self.repo.delete(employee)

    async def list_employees(
        self,
        *,
        page: int = 1,
        page_size: int = 50,
        search: str | None = None,
        country: str | None = None,
        department: str | None = None,
        min_salary: Decimal | None = None,
        max_salary: Decimal | None = None,
    ) -> EmployeeListResponse:
        items, total = await self.repo.list_employees(
            page=page,
            page_size=page_size,
            search=search,
            country=country,
            department=department,
            min_salary=min_salary,
            max_salary=max_salary,
        )
        return EmployeeListResponse(
            items=[EmployeeResponse.model_validate(e) for e in items],
            total=total,
            page=page,
            page_size=page_size,
        )
