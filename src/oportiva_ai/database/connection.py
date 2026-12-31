import os

from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()

database_url = os.getenv("DATABASE_URL")

if not database_url:
    raise ValueError("DATABASE_URL environment variable is not configured.")

engine = create_engine(
    database_url,
    pool_pre_ping=True
)