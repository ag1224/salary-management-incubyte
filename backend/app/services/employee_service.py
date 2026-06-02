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

