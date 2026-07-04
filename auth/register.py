from models.user import UserModel
from auth.password import PasswordManager
from utils.validator import validate_email, validate_password


class RegisterService:

    @staticmethod
    def register(full_name, email, password):
        """Register a new user. Returns (success, message) tuple."""
        if UserModel.email_exists(email):
            return False, "Email already registered"

        hashed_password = PasswordManager.hash_password(password)

        UserModel.create_user(
            full_name,
            email,
            hashed_password
        )

        return True, "Registration Successful"


def register_user(first_name, last_name, email, password, phone=None):
    """Register a new user (used by Flask routes)."""
    if not validate_email(email):
        return {"success": False, "message": "Invalid email address."}

    if not validate_password(password):
        return {"success": False, "message": "Password must be at least 8 characters."}

    full_name = f"{first_name} {last_name}".strip()
    success, message = RegisterService.register(full_name, email, password)
    return {"success": success, "message": message}
