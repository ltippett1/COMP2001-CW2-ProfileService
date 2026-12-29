from config import app
from models import UserProfile

with app.app_context():
    try:
        users = UserProfile.query.all()

        for user in users:
            print(
                user.UserID,
                user.Username,
                user.FirstName,
                user.LastName
            )

    except Exception as e:
        print("Error retrieving users:", e)