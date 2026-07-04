from models.password_reset import get_token_record, mark_token_used
from models.user import UserModel
from auth.token import TokenManager
from auth.password import PasswordManager
from utils.validator import validate_password


def reset_password(token, new_password):
    """Reset a user's password using a valid reset token.

    Flow:
      1. Validate new password length
      2. Look up token in database
      3. Check token expiry and used status
      4. Hash new password with bcrypt
      5. Update users table
      6. Mark token as used (prevent reuse)
    """
    if not validate_password(new_password):
        return {
            "success": False,
            "message": "Password must be at least 8 characters.",
        }

    record = get_token_record(token)
    if not record:
        return {"success": False, "message": "Invalid or expired reset token."}

    if not TokenManager.is_token_valid(record["expires_at"], record["used"]):
        return {"success": False, "message": "Reset token has expired or already been used."}

    hashed = PasswordManager.hash_password(new_password)
    UserModel.update_password(record["user_id"], hashed)
    mark_token_used(token)

    return {"success": True, "message": "Password has been reset successfully."}
