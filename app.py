from config import app
from models import UserProfile, Activity, UserActivity


with app.app_context():
    try:
        results = (
            UserActivity.query
            .join(UserProfile, UserActivity.UserID == UserProfile.UserID)
            .join(Activity, UserActivity.ActivityID == Activity.ActivityID)
            .with_entities(UserProfile.Username, Activity.ActivityName)
            .all()
        )

        for username, activity_name in results:
            print(username, "-", activity_name)

    except Exception as e:
        print("Error retrieving activities:", e)