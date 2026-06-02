from decimal import Decimal

import pytest


@pytest.mark.asyncio
async def test_api_create_employee(client):
    payload = {
        "full_name": "Jane Doe",
        "email": "api.jane@acme.com",
        "country": "US",
        "department": "Engineering",
        "job_title": "Software Engineer",
        "salary": "120000.00",
        "currency": "USD",
    }
    response = await client.post("/api/employees", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "api.jane@acme.com"
    assert "id" in data


@pytest.mark.asyncio
async def test_api_get_employee(client):
    payload = {
        "full_name": "John Smith",
        "email": "api.john@acme.com",
        "country": "UK",
        "department": "Sales",
        "job_title": "Account Executive",
        "salary": "90000.00",
        "currency": "GBP",
    }
    created = await client.post("/api/employees", json=payload)
    employee_id = created.json()["id"]
    response = await client.get(f"/api/employees/{employee_id}")
    assert response.status_code == 200
    assert response.json()["full_name"] == "John Smith"


@pytest.mark.asyncio
async def test_api_get_employee_not_found(client):
    response = await client.get("/api/employees/99999")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_api_update_employee(client):
    payload = {
        "full_name": "Update Me",
        "email": "api.update@acme.com",
        "country": "US",
        "department": "HR",
        "job_title": "Manager",
        "salary": "70000.00",
        "currency": "USD",
    }
    created = await client.post("/api/employees", json=payload)
    employee_id = created.json()["id"]
    response = await client.put(
        f"/api/employees/{employee_id}",
        json={"salary": "85000.00"},
    )
    assert response.status_code == 200
    assert Decimal(response.json()["salary"]) == Decimal("85000.00")


@pytest.mark.asyncio
async def test_api_delete_employee(client):
    payload = {
        "full_name": "Delete Me",
        "email": "api.delete@acme.com",
        "country": "DE",
        "department": "Finance",
        "job_title": "Analyst",
        "salary": "65000.00",
        "currency": "EUR",
    }
    created = await client.post("/api/employees", json=payload)
    employee_id = created.json()["id"]
    response = await client.delete(f"/api/employees/{employee_id}")
    assert response.status_code == 204
    get_response = await client.get(f"/api/employees/{employee_id}")
    assert get_response.status_code == 404


@pytest.mark.asyncio
async def test_api_list_employees(client):
    for i in range(3):
        await client.post(
            "/api/employees",
            json={
                "full_name": f"List Emp {i}",
                "email": f"api.list{i}@acme.com",
                "country": "US",
                "department": "Engineering",
                "job_title": "Dev",
                "salary": "100000.00",
                "currency": "USD",
            },
        )
    response = await client.get("/api/employees?page=1&page_size=2")
    assert response.status_code == 200
    data = response.json()
    assert len(data["items"]) == 2
    assert data["total"] >= 3


@pytest.mark.asyncio
async def test_api_list_employees_with_filters(client):
    await client.post(
        "/api/employees",
        json={
            "full_name": "Filter Target",
            "email": "api.filter@acme.com",
            "country": "AU",
            "department": "Marketing",
            "job_title": "Lead",
            "salary": "95000.00",
            "currency": "AUD",
        },
    )
    response = await client.get(
        "/api/employees?search=Filter&country=AU&department=Marketing"
    )
    assert response.status_code == 200
    assert response.json()["total"] >= 1


@pytest.mark.asyncio
async def test_api_cors_headers(client):
    response = await client.options(
        "/api/employees",
        headers={
            "Origin": "http://localhost:5173",
            "Access-Control-Request-Method": "GET",
        },
    )
    assert response.status_code in (200, 204)
