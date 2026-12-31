
from oportiva_ai.database.connection import engine
from sqlalchemy import text


def get_all_recruiters():
    query = text("""
        SELECT
    recruiter_id,
    company_id,
    first_name,
    last_name,
    full_name,
    email,
    linkedin_url,
    created_at,
    updated_at
FROM recruiters
ORDER BY recruiter_id
    """)

    with engine.connect() as connection:
        result = connection.execute(query)
        return result.mappings().all()

def create_recruiter(
    company_id,
    first_name,
    last_name,
    email=None,
    linkedin_url=None
):
    query = text("""
        INSERT INTO recruiters (
            company_id,
            first_name,
            last_name,
            full_name,
            email,
            linkedin_url
        )
        VALUES (
            :company_id,
            :first_name,
            :last_name,
            :full_name,
            :email,
            :linkedin_url
        )
        RETURNING recruiter_id
    """)

    full_name = f"{first_name.strip()} {last_name.strip()}"

    with engine.begin() as connection:
        result = connection.execute(
            query,
            {
                "company_id": company_id,
                "first_name": first_name,
                "last_name": last_name,
                "full_name": full_name,
                "email": email,
                "linkedin_url": linkedin_url
            }
        )

        return result.scalar_one()

def update_recruiter(
    recruiter_id,
    company_id,
    first_name,
    last_name,
    email=None,
    linkedin_url=None
):
    query = text("""
        UPDATE recruiters
        SET
            company_id = :company_id,
            first_name = :first_name,
            last_name = :last_name,
            full_name = :full_name,
            email = :email,
            linkedin_url = :linkedin_url,
            updated_at = CURRENT_TIMESTAMP
        WHERE recruiter_id = :recruiter_id
    """)

    full_name = f"{first_name.strip()} {last_name.strip()}"

    with engine.begin() as connection:
        result = connection.execute(
            query,
            {
                "recruiter_id": recruiter_id,
                "company_id": company_id,
                "first_name": first_name,
                "last_name": last_name,
                "full_name": full_name,
                "email": email,
                "linkedin_url": linkedin_url
            }
        )

        return result.rowcount

def delete_recruiter(recruiter_id):
    query = text("""
        DELETE FROM recruiters
        WHERE recruiter_id = :recruiter_id
    """)

    with engine.begin() as connection:
        result = connection.execute(
            query,
            {"recruiter_id": recruiter_id}
        )

        return result.rowcount
