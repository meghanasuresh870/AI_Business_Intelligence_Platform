from sqlalchemy import text

from connection import get_engine


engine = get_engine()


with engine.begin() as connection:

    # Create test company
    company_result = connection.execute(
        text("""
            INSERT INTO companies (company_name)
            VALUES (:company_name)
            RETURNING company_id
        """),
        {
            "company_name": "Demo Retail Company"
        }
    )

    company_id = company_result.scalar()

    # Create test user
    connection.execute(
        text("""
            INSERT INTO users (
                company_id,
                full_name,
                email,
                password_hash,
                role
            )
            VALUES (
                :company_id,
                :full_name,
                :email,
                :password_hash,
                :role
            )
        """),
        {
            "company_id": company_id,
            "full_name": "Demo Analyst",
            "email": "demo@example.com",
            "password_hash": "temporary_password",
            "role": "analyst"
        }
    )


print("Test company and user created successfully!")