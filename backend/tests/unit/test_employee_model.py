from decimal import Decimal

from app.models.employee import Employee


def test_employee_model_has_required_fields():
    employee = Employee(
        full_name="Jane Doe",
        email="jane@acme.com",
        country="US",
        department="Engineering",
        job_title="Software Engineer",
        salary=Decimal("120000.00"),
        currency="USD",
    )
    assert employee.full_name == "Jane Doe"
    assert employee.email == "jane@acme.com"
    assert employee.country == "US"
    assert employee.department == "Engineering"
    assert employee.job_title == "Software Engineer"
    assert employee.salary == Decimal("120000.00")
    assert employee.currency == "USD"
