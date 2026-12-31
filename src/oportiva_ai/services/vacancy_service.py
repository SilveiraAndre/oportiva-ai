
from oportiva_ai.repositories.vacancy_repository import (
    get_all_vacancies,
    create_vacancy,
    update_vacancy,
    delete_vacancy
)


def list_vacancies():
    return get_all_vacancies()


def register_vacancy(
    company_id,
    job_title,
    recruiter_id=None,
    model=None,
    level=None,
    salary=None,
    linkedin_url=None,
    url=None
):
    if not company_id:
        raise ValueError("Company ID is required.")

    if not job_title or not job_title.strip():
        raise ValueError("Job title is required.")

    if salary is not None and salary < 0:
        raise ValueError("Salary cannot be negative.")

    return create_vacancy(
        company_id=company_id,
        recruiter_id=recruiter_id,
        job_title=job_title.strip(),
        model=model,
        level=level,
        salary=salary,
        linkedin_url=linkedin_url,
        url=url
    )


def edit_vacancy(
    vacancy_id,
    company_id,
    job_title,
    recruiter_id=None,
    model=None,
    level=None,
    salary=None,
    linkedin_url=None,
    url=None
):
    if not vacancy_id:
        raise ValueError("Vacancy ID is required.")

    if not company_id:
        raise ValueError("Company ID is required.")

    if not job_title or not job_title.strip():
        raise ValueError("Job title is required.")

    if salary is not None and salary < 0:
        raise ValueError("Salary cannot be negative.")

    return update_vacancy(
        vacancy_id=vacancy_id,
        company_id=company_id,
        recruiter_id=recruiter_id,
        job_title=job_title.strip(),
        model=model,
        level=level,
        salary=salary,
        linkedin_url=linkedin_url,
        url=url
    )


def remove_vacancy(vacancy_id):
    if not vacancy_id:
        raise ValueError("Vacancy ID is required.")

    return delete_vacancy(vacancy_id)
