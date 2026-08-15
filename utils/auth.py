import bcrypt
from sqlalchemy import text

from database.connection import get_engine


engine = get_engine()


# =========================================================
# PASSWORD HASHING
# =========================================================

def hash_password(password):
    """
    Convert plain password into a secure bcrypt hash.
    """

    password_bytes = password.encode("utf-8")

    hashed = bcrypt.hashpw(
        password_bytes,
        bcrypt.gensalt()
    )

    return hashed.decode("utf-8")


# =========================================================
# PASSWORD VERIFICATION
# =========================================================

def verify_password(password, password_hash):
    """
    Check whether entered password matches stored hash.
    """

    password_bytes = password.encode("utf-8")
    hash_bytes = password_hash.encode("utf-8")

    return bcrypt.checkpw(
        password_bytes,
        hash_bytes
    )


# =========================================================
# CREATE USER
# =========================================================

def create_user(
    company_name=None,
    full_name=None,
    email=None,
    password=None,
    role="analyst",
    user_type="Other"
):
    """
    Create a new user.

    Company/Organization is optional.
    This allows students and individual users
    to create accounts without a company.
    """

    password_hash = hash_password(password)

    with engine.begin() as connection:

        # -------------------------------------------------
        # Check whether email already exists
        # -------------------------------------------------

        existing_user = connection.execute(
            text("""
                SELECT user_id
                FROM users
                WHERE email = :email
            """),
            {
                "email": email
            }
        ).fetchone()

        if existing_user:

            return False, "Email already registered."

        # -------------------------------------------------
        # Create company only when provided
        # -------------------------------------------------

        company_id = None

        if company_name:

            company_result = connection.execute(
                text("""
                    INSERT INTO companies (
                        company_name
                    )
                    VALUES (
                        :company_name
                    )
                    RETURNING company_id
                """),
                {
                    "company_name": company_name
                }
            )

            company_id = company_result.scalar()

        # -------------------------------------------------
        # Create user
        # -------------------------------------------------

        connection.execute(
            text("""
                INSERT INTO users (
                    company_id,
                    full_name,
                    email,
                    password_hash,
                    role,
                    user_type
                )
                VALUES (
                    :company_id,
                    :full_name,
                    :email,
                    :password_hash,
                    :role,
                    :user_type
                )
            """),
            {
                "company_id": company_id,
                "full_name": full_name,
                "email": email,
                "password_hash": password_hash,
                "role": role,
                "user_type": user_type
            }
        )

    return True, "Account created successfully."


# =========================================================
# LOGIN USER
# =========================================================

def login_user(email, password):
    """
    Authenticate an existing user.
    """

    with engine.connect() as connection:

        user = connection.execute(
            text("""
                SELECT
                    user_id,
                    company_id,
                    full_name,
                    email,
                    password_hash,
                    role,
                    user_type
                FROM users
                WHERE email = :email
            """),
            {
                "email": email
            }
        ).mappings().fetchone()

    if not user:

        return None

    # -----------------------------------------------------
    # Verify password
    # -----------------------------------------------------

    if not verify_password(
        password,
        user["password_hash"]
    ):

        return None

    # -----------------------------------------------------
    # Return authenticated user information
    # -----------------------------------------------------

    return {
        "user_id": user["user_id"],
        "company_id": user["company_id"],
        "full_name": user["full_name"],
        "email": user["email"],
        "role": user["role"],
        "user_type": user["user_type"]
    }