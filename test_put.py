import os
import requests
from dotenv import load_dotenv

load_dotenv()

email = os.getenv("AUTH_EMAIL")
password = os.getenv("AUTH_PASSWORD")

user_id = 2

updated_profile = {
    "Bio": "Testing authorised profile update"
}

if not email or not password:
    print("Missing authentication test credentials")
else:
    response = requests.put(
        f"http://127.0.0.1:8000/api/profiles/{user_id}",
        json=updated_profile,
        auth=(email, password),
        timeout=15
    )

    print("Status code:", response.status_code)

    if response.status_code == 403:
        print("Access correctly denied")
    else:
        print("Unexpected response")