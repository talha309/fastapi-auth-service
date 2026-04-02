import requests

BASE_URL = "http://127.0.0.1:8000"

def test_root():
    print("Testing root...")
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"Status: {response.status_code}, Body: {response.json()}")
    except Exception as e:
        print(f"Error: {e}")

def test_signup():
    print("\nTesting signup...")
    try:
        payload = {"email": "new_user_123@gmail.com", "password": "password123"}
        response = requests.post(f"{BASE_URL}/auth/signup", json=payload)
        print(f"Status: {response.status_code}, Body: {response.json()}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_root()
    test_signup()
