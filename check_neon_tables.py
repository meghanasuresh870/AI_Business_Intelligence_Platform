from database.connection import get_engine
from sqlalchemy import text

engine = get_engine()

with engine.connect() as connection:
    result = connection.execute(
        text("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
            ORDER BY table_name;
        """)
    )

    print("NEON TABLES:")
    for row in result:
        print(row[0])