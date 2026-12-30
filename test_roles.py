from config import app
from models import UserProfile

with app.app_context():
    users = UserProfile.query.all()

    for user in users:
        print(
            "UserID:", user.UserID,
            "Username:", user.Username,
            "Role:", user.Role
        )