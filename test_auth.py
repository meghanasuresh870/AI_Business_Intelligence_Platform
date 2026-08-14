from utils.auth import create_user, login_user


# -----------------------------------
# TEST SIGNUP
# -----------------------------------

success, message = create_user(
    company_name="Test Analytics Company",
    full_name="Test User",
    email="testuser@example.com",
    password="Test@12345",
    role="analyst"
)

print("SIGNUP:")
print(success)
print(message)


# -----------------------------------
# TEST LOGIN
# -----------------------------------

user = login_user(
    email="testuser@example.com",
    password="Test@12345"
)

print("\nLOGIN:")

if user:
    print("Login successful!")
    print(user)

else:
    print("Login failed!")