import requests

# --- 1. Register a new user ---
print("--- Registering Admin User ---")
register_url = "http://127.0.0.1:5000/register"
user_data = {
    "username": "prajith_admin",
    "password": "MySecurePassword123"
}
response = requests.post(register_url, json=user_data)
print("Status Code:", response.status_code)
print("Response:", response.json())

# --- 2. Login to get the Token ---
print("\n--- Logging In ---")
login_url = "http://127.0.0.1:5000/login"
login_data = {
    "username": "prajith_admin",
    "password": "MySecurePassword123"
}
response = requests.post(login_url, json=login_data)
print("Status Code:", response.status_code)

# Save the token for the next step!
if response.status_code == 200:
    token = response.json().get('token')
    print("Login Successful! Here is your JWT Token:")
    print(token[:50] + "... (truncated for safety)")
else:
    print("Login failed:", response.json())