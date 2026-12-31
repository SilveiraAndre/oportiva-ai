
from oportiva_ai.repositories.company_repository import (
    get_all_companies,
    create_company,
    update_company,
    delete_company
)


def list_companies():
    return get_all_companies()


def register_company(
    company_name,
    website=None,
    country=None,
    linkedin_url=None
):
    if not company_name or not company_name.strip():
        raise ValueError("Company name is required.")

    return create_company(
        company_name=company_name.strip(),
        website=website,
        country=country,
        linkedin_url=linkedin_url
    )


def edit_company(
    company_id,
    company_name,
    website=None,
    country=None,
    linkedin_url=None
):
    if not company_id:
        raise ValueError("Company ID is required.")

    if not company_name or not company_name.strip():
        raise ValueError("Company name is required.")

    return update_company(
        company_id=company_id,
        company_name=company_name.strip(),
        website=website,
        country=country,
        linkedin_url=linkedin_url
    )


def remove_company(company_id):
    if not company_id:
        raise ValueError("Company ID is required.")

    return delete_company(company_id)
