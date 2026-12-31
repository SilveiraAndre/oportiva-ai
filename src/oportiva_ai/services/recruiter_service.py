
from oportiva_ai.repositories.recruiter_repository import (
    get_all_recruiters,
    create_recruiter,
    update_recruiter,
    delete_recruiter
)


def list_recruiters():
    return get_all_recruiters()


def register_recruiter(
    company_id,
    first_name,
    last_name,
    email=None,
    linkedin_url=None
):
    if not company_id:
        raise ValueError("Company ID is required.")

    if not first_name or not first_name.strip():
        raise ValueError("First name is required.")

    if not last_name or not last_name.strip():
        raise ValueError("Last name is required.")

    return create_recruiter(
        company_id=company_id,
        first_name=first_name.strip(),
        last_name=last_name.strip(),
        email=email,
        linkedin_url=linkedin_url
    )


def edit_recruiter(
    recruiter_id,
    company_id,
    first_name,
    last_name,
    email=None,
    linkedin_url=None
):
    if not recruiter_id:
        raise ValueError("Recruiter ID is required.")

    if not company_id:
        raise ValueError("Company ID is required.")

    if not first_name or not first_name.strip():
        raise ValueError("First name is required.")

    if not last_name or not last_name.strip():
        raise ValueError("Last name is required.")

    return update_recruiter(
        recruiter_id=recruiter_id,
        company_id=company_id,
        first_name=first_name.strip(),
        last_name=last_name.strip(),
        email=email,
        linkedin_url=linkedin_url
    )


def remove_recruiter(recruiter_id):
    if not recruiter_id:
        raise ValueError("Recruiter ID is required.")

    return delete_recruiter(recruiter_id)
