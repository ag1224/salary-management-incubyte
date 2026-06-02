from decimal import Decimal

from sqlalchemy import delete, func
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate, EmployeeUpdate


class EmployeeRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, data: EmployeeCreate) -> Employee:
        employee = Employee(**data.model_dump())
        self.session.add(employee)
        await self.session.flush()
        await self.session.refresh(employee)
        return employee

    async def get_by_id(self, employee_id: int) -> Employee | None:
        result = await self.session.exec(
            select(Employee).where(Employee.id == employee_id)
        )
        return result.first()

    async def get_by_email(self, email: str) -> Employee | None:
        result = await self.session.exec(select(Employee).where(Employee.email == email))
        return result.first()
