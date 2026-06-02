import pytest


@pytest.mark.asyncio
async def test_api_analytics_summary(client):
    await client.post(
        "/api/employees",
        json={
            "full_name": "Analytics One",
            "email": "analytics.api1@acme.com",
            "country": "US",
            "department": "Engineering",
            "job_title": "Dev",
            "salary": "100000.00",
            "currency": "USD",
        },
    )
    response = await client.get("/api/analytics/summary")
    assert response.status_code == 200
    data = response.json()
    assert data["headcount"] >= 1
    assert "total_payroll" in data


@pytest.mark.asyncio
async def test_api_analytics_by_country(client):
    response = await client.get("/api/analytics/by-country")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


@pytest.mark.asyncio
async def test_api_analytics_by_department(client):
    response = await client.get("/api/analytics/by-department")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
