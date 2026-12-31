
from oportiva_ai.repositories.company_repository import (
    get_all_companies,
    update_company,
    delete_company
)


def test_get_all_companies():
    companies = get_all_companies()

    assert isinstance(companies, list)


def test_create_company(created_company):
    assert created_company["company_name"] == "Company Created By Test"


def test_update_company(test_company):
    affected_rows = update_company(
        company_id=test_company["company_id"],
        company_name="Updated Company",
        website="https://updatedcompany.com",
        country="United Kingdom",
        linkedin_url="https://www.linkedin.com/company/updatedcompany"
    )

    assert affected_rows == 1


def test_delete_company(test_company):
    affected_rows = delete_company(
        test_company["company_id"]
    )

    assert affected_rows == 1
