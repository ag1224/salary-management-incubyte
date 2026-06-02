import asyncio
import os
import random
from decimal import Decimal

from faker import Faker
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlmodel import SQLModel
from sqlmodel.ext.asyncio.session import AsyncSession

from app.config import settings
from app.models.employee import Employee
from app.repositories.employee_repo import EmployeeRepository

COUNTRY_CONFIG = {
    "US": {"currency": "USD", "salary_range": (60000, 200000)},
    "UK": {"currency": "GBP", "salary_range": (35000, 120000)},
    "IN": {"currency": "INR", "salary_range": (500000, 3000000)},
    "DE": {"currency": "EUR", "salary_range": (45000, 130000)},
    "AU": {"currency": "AUD", "salary_range": (55000, 150000)},
}

DEPARTMENTS = ["Engineering", "Sales", "Marketing", "HR", "Finance", "Operations"]
JOB_TITLES = {
    "Engineering": ["Software Engineer", "Senior Engineer", "Tech Lead", "QA Engineer"],
    "Sales": ["Account Executive", "Sales Manager", "SDR"],
    "Marketing": ["Marketing Manager", "Content Strategist", "SEO Specialist"],
    "HR": ["HR Manager", "Recruiter", "People Ops"],
    "Finance": ["Financial Analyst", "Controller", "Accountant"],
    "Operations": ["Operations Manager", "Project Manager", "Analyst"],
}


async def seed_employees(
    session: AsyncSession,
    *,
    count: int | None = None,
    truncate: bool = False,
) -> int:
    if count is None:
        count = int(os.getenv("SEED_COUNT", "10000"))

    repo = EmployeeRepository(session)
    if truncate:
        await repo.delete_all()

    existing = await repo.count_all()
    if existing >= count and not truncate:
        return existing

    fake = Faker()
    countries = list(COUNTRY_CONFIG.keys())
    batch: list[Employee] = []

    for i in range(count):
        country = random.choice(countries)
        config = COUNTRY_CONFIG[country]
        department = random.choice(DEPARTMENTS)
        low, high = config["salary_range"]
        salary = Decimal(str(random.randint(low, high)))
        employee = Employee(
            full_name=fake.name(),
            email=f"employee{i}@acme-{country.lower()}.com",
            country=country,
            department=department,
            job_title=random.choice(JOB_TITLES[department]),
            salary=salary,
            currency=config["currency"],
        )
        batch.append(employee)
        if len(batch) >= 500:
            session.add_all(batch)
            await session.flush()
            batch.clear()

    if batch:
        session.add_all(batch)
        await session.flush()

    return count


async def main():
    engine = create_async_engine(settings.database_url, echo=False)
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)

    session_factory = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
    async with session_factory() as session:
        count = await seed_employees(session, truncate=True)
        await session.commit()
        print(f"Seeded {count} employees")

    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
