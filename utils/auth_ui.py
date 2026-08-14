import streamlit as st

from utils.auth import create_user, login_user


def show_login():

    st.title("🔐 Login")

    email = st.text_input(
        "Email",
        key="login_email"
    )

    password = st.text_input(
        "Password",
        type="password",
        key="login_password"
    )

    if st.button("Login", use_container_width=True):

        if not email or not password:
            st.warning("Please enter email and password.")
            return

        user = login_user(
            email=email,
            password=password
        )

        if user:

            st.session_state["logged_in"] = True
            st.session_state["user_id"] = user["user_id"]
            st.session_state["company_id"] = user["company_id"]
            st.session_state["full_name"] = user["full_name"]
            st.session_state["email"] = user["email"]
            st.session_state["role"] = user["role"]

            st.success("Login successful!")

            st.rerun()

        else:

            st.error(
                "Invalid email or password."
            )


def show_signup():

    st.title("📝 Create Account")

    company_name = st.text_input(
        "Company Name",
        key="signup_company"
    )

    full_name = st.text_input(
        "Full Name",
        key="signup_name"
    )

    email = st.text_input(
        "Email",
        key="signup_email"
    )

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

    role = st.selectbox(
        "Role",
        [
            "admin",
            "manager",
            "analyst"
        ],
        key="signup_role"
    )

    if st.button(
        "Create Account",
        use_container_width=True
    ):

        if not company_name:
            st.warning("Please enter company name.")
            return

        if not full_name:
            st.warning("Please enter your name.")
            return

        if not email:
            st.warning("Please enter email.")
            return

        if not password:
            st.warning("Please enter password.")
            return

        if password != confirm_password:
            st.error("Passwords do not match.")
            return

        success, message = create_user(
            company_name=company_name,
            full_name=full_name,
            email=email,
            password=password,
            role=role
        )

        if success:

            st.success(message)
            st.info("You can now login.")

        else:

            st.error(message)
def logout():

    for key in [
        "logged_in",
        "user_id",
        "company_id",
        "full_name",
        "email",
        "role"
    ]:
        st.session_state.pop(
            key,
            None
        )

    st.rerun()