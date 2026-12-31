import requests
from functools import wraps
from flask import request, abort, g

AUTH_URL = "https://web.socem.plymouth.ac.uk/COMP2001/auth/api/users"


def authenticate_user(email, password):
    credentials = {
        "email": email,
        "password": password
    }

    try:
        response = requests.post(
            AUTH_URL,
            json=credentials,
            timeout=10
        )

        if response.status_code != 200:
            return False

        result = response.json()

        if (
            isinstance(result, list)
            and len(result) == 2
            and result[0] == "Verified"
            and result[1] == "True"
        ):
            return True

        return False

    except (requests.exceptions.RequestException, ValueError):
        return False

def require_authentication(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        auth = request.authorization

        if auth is None or not auth.username or not auth.password:
            abort(401, "Authenication credentials required")

        email = auth.username
        password = auth.password

        if not authenticate_user(email, password):
            abort(401, "Invaild authenitcation credentials")

        g.authenticated_email = email

        return func(*args, **kwargs)

    return wrapper

def basic_auth(username, password, required_scopes=None):
    if authenticate_user(username, password):
        return {
            "active": True,
            "sub": username
        }

    return None