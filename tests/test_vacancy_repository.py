
from oportiva_ai.repositories.vacancy_repository import (
    get_all_vacancies,
    create_vacancy,
    update_vacancy,
    delete_vacancy
)


def test_get_all_vacancies():
    vacancies = get_all_vacancies()

    assert isinstance(vacancies, list)


def test_create_vacancy(test_company):
    vacancy_id = create_vacancy(
        company_id=test_company["company_id"],
        job_title="Python Developer",
        model="Hybrid",
        level="Junior",
        salary=35000
    )

    assert isinstance(vacancy_id, int)

    delete_vacancy(vacancy_id)


def test_update_vacancy(test_vacancy):
    affected_rows = update_vacancy(
        vacancy_id=test_vacancy["vacancy_id"],
        company_id=test_vacancy["company_id"],
        recruiter_id=test_vacancy["recruiter_id"],
        job_title="Senior Data Engineer",
        model="Remote",
        level="Senior",
        salary=60000,
        linkedin_url="https://www.linkedin.com/jobs/view/654321",
        url="https://example.com/jobs/data-engineer"
    )

    assert affected_rows == 1


def test_delete_vacancy(test_vacancy):
    affected_rows = delete_vacancy(
        test_vacancy["vacancy_id"]
    )

    assert affected_rows == 1
