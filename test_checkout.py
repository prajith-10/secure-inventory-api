import requests # type: ignore

url = "http://127.0.0.1:5000/checkout"

# --- TEST 1: Successful Order ---
# We are ordering 2 Keyboards for User 1
print("--- TEST 1: Buying 2 Keyboards ---")
order_data = {
    "user_id": 1,
    "product_id": 1,
    "quantity": 2
}
response = requests.post(url, json=order_data)
print("Status Code:", response.status_code)
print("Response:", response.json())

# --- TEST 2: Out of Stock Order ---
# We are trying to buy 100 Keyboards (but we only have 13 left!)
print("\n--- TEST 2: Trying to buy 100 Keyboards ---")
bad_order_data = {
    "user_id": 1,
    "product_id": 1,
    "quantity": 100
}
response = requests.post(url, json=bad_order_data)
print("Status Code:", response.status_code)
print("Response:", response.json())