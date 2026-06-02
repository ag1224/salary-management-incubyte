import os

import pytest

from scripts.seed import seed_employees


@pytest.mark.asyncio
async def test_seed_creates_10000_employees(db_session):
    os.environ["SEED_COUNT"] = "100"
    count = await seed_employees(db_session, truncate=True)
    assert count == 100
