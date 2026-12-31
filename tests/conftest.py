
import pytest

from oportiva_ai.repositories.company_repository import (
    create_company,
    get_all_companies,
    delete_company
)

from oportiva_ai.repositories.recruiter_repository import (
    create_recruiter,
    delete_recruiter
)
from oportiva_ai.repositories.vacancy_repository import (
    create_vacancy,
    delete_vacancy
)

@pytest.fixture
def test_company():
    company_id = create_company(
        company_name="Fixture Test Company",
        country="United Kingdom"
    )

    companies = get_all_companies()
    company = next(
        c for c in companies
        if c["company_id"] == company_id
    )

    yield company

    delete_company(company_id)


@pytest.fixture
def created_company():
    company_id = create_company(
        company_name="Company Created By Test",
        country="United Kingdom"
    )

    companies = get_all_companies()
    company = next(
        c for c in companies
        if c["company_id"] == company_id
    )

    yield company

    delete_company(company_id)


@pytest.fixture
def test_recruiter(test_company):
    recruiter_id = create_recruiter(
        company_id=test_company["company_id"],
        first_name="John",
        last_name="Smith",
        email="john.smith@example.com",
        linkedin_url=None
    )

    recruiter = {
        "recruiter_id": recruiter_id,
        "company_id": test_company["company_id"],
        "first_name": "John",
        "last_name": "Smith",
        "email": "john.smith@example.com",
        "linkedin_url": None
    }

    yield recruiter

    delete_recruiter(recruiter_id)

@pytest.fixture
def test_vacancy(test_company, test_recruiter):
    vacancy_id = create_vacancy(
        company_id=test_company["company_id"],
        recruiter_id=test_recruiter["recruiter_id"],
        job_title="Data Analyst",
        model="Remote",
        level="Senior",
        salary=50000,
        linkedin_url="https://www.linkedin.com/jobs/view/123456",
        url="https://example.com/jobs/data-analyst"
    )

    vacancy = {
        "vacancy_id": vacancy_id,
        "company_id": test_company["company_id"],
        "recruiter_id": test_recruiter["recruiter_id"],
        "job_title": "Data Analyst",
        "model": "Remote",
        "level": "Senior",
        "salary": 50000,
        "linkedin_url": "https://www.linkedin.com/jobs/view/123456",
        "url": "https://example.com/jobs/data-analyst"
    }

    yield vacancy

    delete_vacancy(vacancy_id)