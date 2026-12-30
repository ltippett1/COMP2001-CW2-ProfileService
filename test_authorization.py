from werkzeug.exceptions import HTTPException

from config import app
from models import UserProfile
from authorization import check_profile_access


with app.app_context():
    users = UserProfile.query.all()

    for user in users:
        print(
            f"UserID: {user.UserID}, "
            f"Username: {user.Username}, "
            f"Role: {user.Role}"
        )

    print("\nTesting permissions:")

    grace = UserProfile.query.filter_by(
        Email="grace@plymouth.ac.uk"
    ).one()

    tim = UserProfile.query.filter_by(
        Email="tim@plymouth.ac.uk"
    ).one()

    tests = [
        ("Grace accessing Tim", grace.Email, tim.UserID),
        ("Tim accessing himself", tim.Email, tim.UserID),
        ("Tim accessing Grace", tim.Email, grace.UserID)
    ]

    for description, email, target_id in tests:
        try:
            check_profile_access(email, target_id)
            print(f"{description}: Allowed")
        except HTTPException as error:
            print(f"{description}: Denied ({error.code})")