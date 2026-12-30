import os
import requests
from dotenv import load_dotenv

load_dotenv()

email = os.getenv("AUTH_EMAIL")
password = os.getenv("AUTH_PASSWORD")

user_id = 2

if not email or not password:
    print("Missing authentication test credentials")
else:
    response = requests.get(
        f"http://127.0.0.1:8000/api/profiles/{user_id}",
        auth=(email, password),
        timeout=15
    )

    print("Status code:", response.status_code)

    if response.status_code == 200:
        print("Administrator access successful")

        profiles = response.json()
        print("Number of profiles:", len(profiles))
    else:
        print("Request unsuccessful")