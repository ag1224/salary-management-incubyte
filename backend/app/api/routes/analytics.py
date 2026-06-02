from fastapi import APIRouter, Depends
from sqlmodel.ext.asyncio.session import AsyncSession

from app.db import get_session
from app.schemas.analytics import (
    AnalyticsSummary,
    CountryAnalytics,
    DepartmentAnalytics,
)
from app.services.analytics_service import AnalyticsService

router = APIRouter(prefix="/api/analytics", tags=["analytics"])


def get_analytics_service(session: AsyncSession = Depends(get_session)) -> AnalyticsService:
    return AnalyticsService(session)


@router.get("/summary", response_model=AnalyticsSummary)
async def analytics_summary(service: AnalyticsService = Depends(get_analytics_service)):
    return await service.summary()


@router.get("/by-country", response_model=list[CountryAnalytics])
async def analytics_by_country(
    service: AnalyticsService = Depends(get_analytics_service),
):
    return await service.avg_by_country()


@router.get("/by-department", response_model=list[DepartmentAnalytics])
async def analytics_by_department(
    service: AnalyticsService = Depends(get_analytics_service),
):
    return await service.avg_by_department()
