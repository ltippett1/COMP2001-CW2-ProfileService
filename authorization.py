from flask import abort
from models import UserProfile

def check_profile_access(authenticated_email, target_user_id):
    current_user = UserProfile.query.filter(
        UserProfile.Email == authenticated_email
    ).one_or_none()

    if current_user is None:
        abort(403, "Authenticated user profile not found")

    if current_user.Role == 'Admin':
        return True

    if current_user.UserID == target_user_id:
        return True

    abort(403, "You don't have permission to access this profile")