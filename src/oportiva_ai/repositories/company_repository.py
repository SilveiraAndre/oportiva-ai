from oportiva_ai.database.connection import engine
from sqlalchemy import text

def get_all_companies():
    with engine.connect() as connection:
        result = connection.execute(text("select * from companies"))
        companies = result.mappings().all()
        return companies



def create_company(
    company_name,
    website=None,
    country=None,
    linkedin_url=None
):
    query = text("""
        INSERT INTO companies (
            company_name,
            website,
            country,
            linkedin_url
        )
        VALUES (
            :company_name,
            :website,
            :country,
            :linkedin_url
        )
        RETURNING company_id
    """)

    with engine.begin() as connection:
        result = connection.execute(
            query,
            {
                "company_name": company_name,
                "website": website,
                "country": country,
                "linkedin_url": linkedin_url
            }
        )

        return result.scalar_one()



def update_company(
    company_id,
    company_name,
    website=None,
    country=None,
    linkedin_url=None
):
    query = text("""
        UPDATE companies
        SET
            company_name = :company_name,
            website = :website,
            country = :country,
            linkedin_url = :linkedin_url,
            updated_at = CURRENT_TIMESTAMP
        WHERE company_id = :company_id
    """)

    with engine.begin() as connection:
        result = connection.execute(
            query,
            {
                "company_id": company_id,
                "company_name": company_name,
                "website": website,
                "country": country,
                "linkedin_url": linkedin_url
            }
        )

        return result.rowcount




def delete_company(company_id):
    query = text("""
        DELETE FROM companies
        WHERE company_id = :company_id
    """)

    with engine.begin() as connection:
        result = connection.execute(
            query,
            {"company_id": company_id}
        )

        return result.rowcount        