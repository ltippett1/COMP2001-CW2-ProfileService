from flask import abort, make_response

from config import db
from models import UserProfile, UserActivity, user_profiles_schema, user_profile_schema
from datetime import datetime, timezone

from flask import g
from authentication import require_authentication
from authorization import check_profile_access

@require_authentication
def read_all():
    current_user = UserProfile.query.filter(
        UserProfile.Email == g.authenticated_email
    ).one_or_none()

    if current_user is None:
        abort(403, "Authenticated user profile not found")

    if current_user.Role != "Admin":
        abort(403, "Administrator access required")

    users = UserProfile.query.all()
    return user_profiles_schema.dump(users)

@require_authentication
def read_one(UserID):
    check_profile_access(g.authenticated_email, UserID)
    
    user = UserProfile.query.filter(
        UserProfile.UserID == UserID
    ).one_or_none()

    if user is not None:
        return user_profile_schema.dump(user)
    else:
        abort(404, f"User with ID {UserID} not found")

@require_authentication
def create(profile):
    username = profile.get("Username")

    if not username:
        abort(400, "Username is required")

    existing_user = UserProfile.query.filter(
        UserProfile.Username == username
    ).one_or_none()

    if existing_user is not None:
        abort(409, f"User with the username {username} already exists")

    authenticated_email = g.authenticated_email

    existing_email = UserProfile.query.filter(
        UserProfile.Email == authenticated_email
    ).one_or_none()

    if existing_email is not None:
        abort(409, "A profile already exists for this email")

    profile["Email"] = authenticated_email

    new_user = user_profile_schema.load(
        profile,
        session=db.session
    )

    new_user.Role = "User"

    db.session.add(new_user)
    db.session.commit()

    return user_profile_schema.dump(new_user), 201

@require_authentication
def update(UserID, profile):
    check_profile_access(g.authenticated_email, UserID)

    allowed_fields = {
        "Username",
        "FirstName",
        "LastName",
        "Bio",
        "LocationID"
    }

    invalid_fields = set(profile.keys()) - allowed_fields

    if invalid_fields:
        abort(400, "The request contains fields that can't be updated")

    existing_user = UserProfile.query.filter(
        UserProfile.UserID == UserID
    ).one_or_none()

    if existing_user:

        #Check for duplicate usernames
        new_username = profile.get("Username")

        if new_username and new_username != existing_user.Username:
            duplicate_user = UserProfile.query.filter(
                UserProfile.Username == new_username,
                UserProfile.UserID != UserID
            ).one_or_none()

            if duplicate_user is not None:
                abort(409, "Username already exists")
                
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
        existing_user.LocationID = profile.get(
            "LocationID", existing_user.LocationID
        )

        existing_user.AccountUpdated = datetime.now(timezone.utc)
        db.session.commit()
        
        return user_profile_schema.dump(existing_user), 200

    else:
        abort(404, f"User with ID {UserID} not found")

@require_authentication
def delete(UserID):
    check_profile_access(g.authenticated_email, UserID)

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