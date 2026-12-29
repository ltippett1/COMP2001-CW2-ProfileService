from flask import abort, make_response

from config import db
from models import UserProfile, UserActivity, user_profiles_schema, user_profile_schema
from datetime import datetime, timezone

def read_all():
    users = UserProfile.query.all()
    return user_profiles_schema.dump(users)

def read_one(UserID):
    user = UserProfile.query.filter(
        UserProfile.UserID == UserID
    ).one_or_none()

    if user is not None:
        return user_profile_schema.dump(user)
    else:
        abort(404, f"User with ID {UserID} not found")

def create(profile):
    username = profile.get("Username")

    if not username:
        abort(400, "Username is required")

    existing_user = UserProfile.query.filter(
        UserProfile.Username == username
    ).one_or_none()

    if existing_user is None:
        new_user = user_profile_schema.load(
            profile,
            session=db.session
        )

        db.session.add(new_user)
        db.session.commit()

        return user_profile_schema.dump(new_user), 201

    else:
        abort(409, f"User with username {username} already exists")

def update(UserID, profile):
    existing_user = UserProfile.query.filter(
        UserProfile.UserID == UserID
    ).one_or_none()

    if existing_user:
        existing_user.Username = profile.get(
            "Username", existing_user.Username
        )
        existing_user.FirstName = profile.get(
            "FirstName", existing_user.FirstName
        )
        existing_user.LastName = profile.get(
            "LastName", existing_user.LastName
        )
        existing_user.Bio = profile.get(
            "Bio", existing_user.Bio
        )
        existing_user.Email = profile.get(
            "Email", existing_user.Email
        )
        existing_user.LocationID = profile.get(
            "LocationID", existing_user.LocationID
        )

        existing_user.AccountUpdated = datetime.now(timezone.utc)
        db.session.commit()
        
        return user_profile_schema.dump(existing_user), 200

    else:
        abort(404, f"User with ID {UserID} not found")

def delete(UserID):
    existing_user = UserProfile.query.filter(
        UserProfile.UserID == UserID
    ).one_or_none()

    if existing_user is None:
        abort(404, f"User with ID {UserID} not found")

    UserActivity.query.filter(
        UserActivity.UserID == UserID
    ).delete()

    db.session.delete(existing_user)
    db.session.commit()

    return make_response(
        f"User with ID {UserID} successfully deleted",
        200
    )