from models.user import UserModel
from auth.password import PasswordManager
from auth.session import Session


class LoginService:

    @staticmethod
    def login(email, password):
        """Authenticate a user with email and password.
        Returns (success, message) tuple.
        """
        user = UserModel.get_user_by_email(email)

        if user is None:
            return False, "Email not registered"

        if not PasswordManager.verify_password(password, user["password"]):
            return False, "Incorrect Password"

        Session.login(user)

        return True, "Login Successful"
