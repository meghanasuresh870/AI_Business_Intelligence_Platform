from sqlalchemy import create_engine
from urllib.parse import quote_plus


DB_USER = "postgres"
DB_PASSWORD = "Megha@20"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "ai_business_intelligence"


encoded_password = quote_plus(DB_PASSWORD)


DATABASE_URL = (
    f"postgresql+psycopg2://"
    f"{DB_USER}:{encoded_password}@"
    f"{DB_HOST}:{DB_PORT}/{DB_NAME}"
)


engine = create_engine(DATABASE_URL)


def get_engine():
    return engine