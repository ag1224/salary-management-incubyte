from decimal import Decimal

from sqlalchemy import func
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.models.employee import Employee

_TWO_PLACES = Decimal("0.01")


def _decimal(value) -> Decimal:
    return Decimal(str(value or 0)).quantize(_TWO_PLACES)


class AnalyticsRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def avg_by_country(self) -> list[tuple[str, Decimal, int]]:
        result = await self.session.exec(
            select(
                Employee.country,
                func.avg(Employee.salary),
                func.count(Employee.id),
            ).group_by(Employee.country)
        )
        return [(row[0], _decimal(row[1]), row[2]) for row in result.all()]

    async def avg_by_department(self) -> list[tuple[str, Decimal]]:
        result = await self.session.exec(
            select(Employee.department, func.avg(Employee.salary)).group_by(
                Employee.department
            )
        )
        return [(row[0], _decimal(row[1])) for row in result.all()]

    async def global_stats(self) -> dict:
        result = await self.session.exec(
            select(
                func.sum(Employee.salary),
                func.avg(Employee.salary),
                func.min(Employee.salary),
                func.max(Employee.salary),
                func.count(Employee.id),
                func.percentile_cont(0.5).within_group(Employee.salary),
            )
        )
        row = result.one()
        return {
            "total_payroll": _decimal(row[0]),
            "avg_salary": _decimal(row[1]),
            "min_salary": _decimal(row[2]),
            "max_salary": _decimal(row[3]),
            "headcount": row[4] or 0,
            "median_salary": _decimal(row[5]),
        }

    async def headcount_by_country(self) -> list[tuple[str, int]]:
        result = await self.session.exec(
            select(Employee.country, func.count(Employee.id)).group_by(Employee.country)
        )
        return list(result.all())
