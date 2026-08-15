import streamlit as st

from utils.auth import create_user, login_user


# =========================================================
# LOGIN
# =========================================================

def show_login():

    st.title("🔐 Welcome Back")

    st.caption(
        "Login to access your personal business analytics workspace."
    )

    email = st.text_input(
        "Email",
        key="login_email"
    )

    password = st.text_input(
        "Password",
        type="password",
        key="login_password"
    )

    if st.button(
        "Login",
        use_container_width=True
    ):

        if not email:
            st.warning("Please enter your email.")
            return

        if not password:
            st.warning("Please enter your password.")
            return

        user = login_user(
            email=email,
            password=password
        )

        if user:

            st.session_state["logged_in"] = True

            st.session_state["user_id"] = user["user_id"]

            st.session_state["company_id"] = user.get(
                "company_id"
            )

            st.session_state["full_name"] = user["full_name"]

            st.session_state["email"] = user["email"]

            st.session_state["role"] = user.get(
                "role"
            )

            st.session_state["user_type"] = user.get(
                "user_type",
                "Other"
            )

            st.success(
                "Login successful!"
            )

            st.rerun()

        else:

            st.error(
                "Invalid email or password."
            )


# =========================================================
# SIGN UP
# =========================================================

def show_signup():

    st.title("📝 Create Your Account")

    st.caption(
        "Create an account and upload your own datasets."
    )

    # -----------------------------------------------------
    # PERSONAL DETAILS
    # -----------------------------------------------------

    full_name = st.text_input(
        "Full Name",
        key="signup_name"
    )

    email = st.text_input(
        "Email",
        key="signup_email"
    )

    # -----------------------------------------------------
    # USER TYPE
    # -----------------------------------------------------

    user_type = st.selectbox(
        "Who are you?",
        [
            "Student",
            "Data Analyst",
            "Business User",
            "Professional",
            "Researcher",
            "Other"
        ],
        key="signup_user_type"
    )

    # -----------------------------------------------------
    # OPTIONAL ORGANIZATION
    # -----------------------------------------------------

    company_name = st.text_input(
        "Company / Organization (Optional)",
        key="signup_company",
        placeholder="Enter if applicable"
    )

    st.caption(
        "Students and individual users can leave this blank."
    )

    # -----------------------------------------------------
    # PASSWORD
    # -----------------------------------------------------

    password = st.text_input(
        "Password",
        type="password",
        key="signup_password"
    )

    confirm_password = st.text_input(
        "Confirm Password",
        type="password",
        key="signup_confirm_password"
    )

    # -----------------------------------------------------
    # ROLE
    # -----------------------------------------------------

    role = st.selectbox(
        "Access Role",
        [
            "admin",
            "manager",
            "analyst"
        ],
        key="signup_role"
    )

    # -----------------------------------------------------
    # CREATE ACCOUNT
    # -----------------------------------------------------

    if st.button(
        "Create Account",
        use_container_width=True
    ):

        if not full_name:
            st.warning(
                "Please enter your name."
            )
            return

        if not email:
            st.warning(
                "Please enter your email."
            )
            return

        if not password:
            st.warning(
                "Please enter a password."
            )
            return

        if password != confirm_password:
            st.error(
                "Passwords do not match."
            )
            return

        success, message = create_user(
            company_name=company_name.strip()
            if company_name
            else None,

            full_name=full_name.strip(),

            email=email.strip(),

            password=password,

            role=role,

            user_type=user_type
        )

        if success:

            st.success(
                message
            )

            st.info(
                "Your account has been created. "
                "You can now login and upload your own dataset."
            )

        else:

            st.error(
                message
            )


# =========================================================
# LOGOUT
# =========================================================

def logout():

    for key in [
        "logged_in",
        "user_id",
        "company_id",
        "full_name",
        "email",
        "role",
        "user_type"
    ]:

        st.session_state.pop(
            key,
            None
        )

    st.rerun()