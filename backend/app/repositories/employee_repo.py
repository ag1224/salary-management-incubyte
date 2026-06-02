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

    async def update(self, employee: Employee, data: EmployeeUpdate) -> Employee:
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(employee, field, value)
        await self.session.flush()
        await self.session.refresh(employee)
        return employee

    async def delete(self, employee: Employee) -> None:
        await self.session.delete(employee)
        await self.session.flush()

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
    ) -> tuple[list[Employee], int]:
        query = select(Employee)
        count_query = select(func.count()).select_from(Employee)

        filters = []
        if search:
            filters.append(Employee.full_name.ilike(f"%{search}%"))
        if country:
            filters.append(Employee.country == country)
        if department:
            filters.append(Employee.department == department)
        if min_salary is not None:
            filters.append(Employee.salary >= min_salary)
        if max_salary is not None:
            filters.append(Employee.salary <= max_salary)

        for f in filters:
            query = query.where(f)
            count_query = count_query.where(f)

        total_result = await self.session.exec(count_query)
        total = total_result.one()

        offset = (page - 1) * page_size
        query = query.order_by(Employee.id).offset(offset).limit(page_size)
        result = await self.session.exec(query)
        items = list(result.all())
        return items, total

    async def count_all(self) -> int:
        result = await self.session.exec(select(func.count()).select_from(Employee))
        return result.one()

    async def delete_all(self) -> None:
        await self.session.exec(delete(Employee))
        await self.session.flush()
