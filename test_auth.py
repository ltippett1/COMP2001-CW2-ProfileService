import os
from dotenv import load_dotenv

from authentication import authenticate_user

load_dotenv()

email = os.getenv("AUTH_EMAIL")
password = os.getenv("AUTH_PASSWORD")

if not email or not password:
    print("Missing authentication test credentials")
else:
    result = authenticate_user(email, password)

    if result is True:
        print("Authentication successful")
    else:
        print("Authentication failed")