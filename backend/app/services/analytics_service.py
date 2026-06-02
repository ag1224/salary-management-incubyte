from sqlmodel.ext.asyncio.session import AsyncSession

from app.repositories.analytics_repo import AnalyticsRepository
from app.schemas.analytics import (
    AnalyticsSummary,
    CountryAnalytics,
    DepartmentAnalytics,
)


class AnalyticsService:
    def __init__(self, session: AsyncSession):
        self.repo = AnalyticsRepository(session)

    async def avg_by_country(self) -> list[CountryAnalytics]:
        rows = await self.repo.avg_by_country()
        return [
            CountryAnalytics(country=r[0], avg_salary=r[1], headcount=r[2]) for r in rows
        ]

    async def avg_by_department(self) -> list[DepartmentAnalytics]:
        rows = await self.repo.avg_by_department()
        return [DepartmentAnalytics(department=r[0], avg_salary=r[1]) for r in rows]

    async def summary(self) -> AnalyticsSummary:
        stats = await self.repo.global_stats()
        return AnalyticsSummary(**stats)

    async def headcount_by_country(self) -> list[CountryAnalytics]:
        rows = await self.repo.headcount_by_country()
        avg_rows = {r.country: r.avg_salary for r in await self.avg_by_country()}
        return [
            CountryAnalytics(
                country=country,
                avg_salary=avg_rows.get(country, 0),
                headcount=count,
            )
            for country, count in rows
        ]
