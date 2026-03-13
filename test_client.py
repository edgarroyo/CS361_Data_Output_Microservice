import requests

BASE_URL = "http://127.0.0.1:5002"


def print_response(label, response):
    print(f"\n--- {label} ---")
    print("Status Code:", response.status_code)
    try:
        print("JSON Response:", response.json())
    except Exception:
        print("Raw Response:", response.text)


def test_valid_request():
    payload = {
        "numbers": [10, 20.5, 30, 42],
        "label": "Weekly Expenses",
        "category": "Budget"
    }
    response = requests.post(f"{BASE_URL}/format", json=payload)
    print_response("Valid Request", response)


def test_missing_numbers():
    payload = {
        "label": "Weekly Expenses"
    }
    response = requests.post(f"{BASE_URL}/format", json=payload)
    print_response("Missing 'numbers' Key", response)


def test_invalid_numbers_type():
    payload = {
        "numbers": "10, 20, 30"
    }
    response = requests.post(f"{BASE_URL}/format", json=payload)
    print_response("Invalid 'numbers' Type", response)


def test_non_numeric_list():
    payload = {
        "numbers": [10, "twenty", 30]
    }
    response = requests.post(f"{BASE_URL}/format", json=payload)
    print_response("Non-Numeric List", response)


def test_non_json_body():
    response = requests.post(
        f"{BASE_URL}/format",
        data="not json",
        headers={"Content-Type": "text/plain"}
    )
    print_response("Non-JSON Body", response)


if __name__ == "__main__":
    test_valid_request()
    test_missing_numbers()
    test_invalid_numbers_type()
    test_non_numeric_list()
    test_non_json_body()