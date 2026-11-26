import requests

url = "http://127.0.0.1:5000/products"

# Add a product to the database
product_data = {
    "name": "Mechanical Keyboard",
    "price": 2500,
    "stock": 15
}

response = requests.post(url, json=product_data)
print("Status Code:", response.status_code)
print("Response:", response.json())