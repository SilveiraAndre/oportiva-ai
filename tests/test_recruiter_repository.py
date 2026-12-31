
from oportiva_ai.repositories.recruiter_repository import (
    get_all_recruiters,
    create_recruiter,
    update_recruiter,
    delete_recruiter
)


def test_get_all_recruiters():
    recruiters = get_all_recruiters()
    assert isinstance(recruiters, list)


def test_create_recruiter(test_company):
    recruiter_id = create_recruiter(
        company_id=test_company["company_id"],
        first_name="Jane",
        last_name="Doe",
        email="jane.doe@example.com"
    )

    assert isinstance(recruiter_id, int)

    delete_recruiter(recruiter_id)


def test_update_recruiter(test_recruiter):
    affected_rows = update_recruiter(
        recruiter_id=test_recruiter["recruiter_id"],
        company_id=test_recruiter["company_id"],
        first_name="John",
        last_name="Updated",
        email="john.updated@example.com",
        linkedin_url=None
    )

    assert affected_rows == 1


def test_delete_recruiter(test_recruiter):
    affected_rows = delete_recruiter(
        test_recruiter["recruiter_id"]
    )

    assert affected_rows == 1
