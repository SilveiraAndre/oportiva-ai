
from oportiva_ai.database.connection import engine
from sqlalchemy import text


def get_all_vacancies():
    query = text("""
        SELECT
            vacancy_id,
            company_id,
            recruiter_id,
            job_title,
            model,
            level,
            salary,
            linkedin_url,
            url,
            created_at,
            updated_at
        FROM vacancies
        ORDER BY vacancy_id
    """)

    with engine.connect() as connection:
        result = connection.execute(query)
        return result.mappings().all()


def create_vacancy(
    company_id,
    job_title,
    recruiter_id=None,
    model=None,
    level=None,
    salary=None,
    linkedin_url=None,
    url=None
):
    query = text("""
        INSERT INTO vacancies (
            company_id,
            recruiter_id,
            job_title,
            model,
            level,
            salary,
            linkedin_url,
            url
        )
        VALUES (
            :company_id,
            :recruiter_id,
            :job_title,
            :model,
            :level,
            :salary,
            :linkedin_url,
            :url
        )
        RETURNING vacancy_id
    """)

    with engine.begin() as connection:
        result = connection.execute(
            query,
            {
                "company_id": company_id,
                "recruiter_id": recruiter_id,
                "job_title": job_title,
                "model": model,
                "level": level,
                "salary": salary,
                "linkedin_url": linkedin_url,
                "url": url
            }
        )

        return result.scalar_one()


def update_vacancy(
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
    query = text("""
        UPDATE vacancies
        SET
            company_id = :company_id,
            recruiter_id = :recruiter_id,
            job_title = :job_title,
            model = :model,
            level = :level,
            salary = :salary,
            linkedin_url = :linkedin_url,
            url = :url,
            updated_at = CURRENT_TIMESTAMP
        WHERE vacancy_id = :vacancy_id
    """)

    with engine.begin() as connection:
        result = connection.execute(
            query,
            {
                "vacancy_id": vacancy_id,
                "company_id": company_id,
                "recruiter_id": recruiter_id,
                "job_title": job_title,
                "model": model,
                "level": level,
                "salary": salary,
                "linkedin_url": linkedin_url,
                "url": url
            }
        )

        return result.rowcount


def delete_vacancy(vacancy_id):
    query = text("""
        DELETE FROM vacancies
        WHERE vacancy_id = :vacancy_id
    """)

    with engine.begin() as connection:
        result = connection.execute(
            query,
            {"vacancy_id": vacancy_id}
        )

        return result.rowcount
