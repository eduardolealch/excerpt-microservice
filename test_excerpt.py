import requests

BASE_URL = "http://127.0.0.1:5003"


print("===== TEST 1: Long text =====")

data = {
    "text": "Today I learned about microservices and how different programs can communicate.",
    "max_length": 30
}

response = requests.post(BASE_URL + "/excerpt", json=data)

print("Status Code:", response.status_code)
print("Response:", response.json())


print("\n===== TEST 2: Short text =====")

data = {
    "text": "Short journal entry",
    "max_length": 30
}

response = requests.post(BASE_URL + "/excerpt", json=data)

print("Status Code:", response.status_code)
print("Response:", response.json())

print("\n===== TEST 3: Invalid max_length =====")

data = {
    "text": "Test entry",
    "max_length": -5
}

response = requests.post(BASE_URL + "/excerpt", json=data)

print("Status Code:", response.status_code)
print("Response:", response.json())