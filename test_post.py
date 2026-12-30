import os
import requests
from dotenv import load_dotenv

load_dotenv()

email = os.getenv("AUTH_EMAIL")
password = os.getenv("AUTH_PASSWORD")

invalid_profile = {
    "Username": "TemporaryProfileTest"
}

if not email or not password:
    print("Missing authentication test credentials")
else:
    response = requests.post(
        "http://127.0.0.1:8000/api/profiles",
        json=invalid_profile,
        auth=(email, password),
        timeout=15
    )

    print("Status code:", response.status_code)
    print("Response:", response.text)