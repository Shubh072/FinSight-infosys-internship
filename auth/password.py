import bcrypt


class PasswordManager:

    @staticmethod
    def hash_password(password):
        """Hash a plain-text password using bcrypt."""
        hashed = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        )
        return hashed.decode("utf-8")

    @staticmethod
    def verify_password(password, hashed):
        """Verify a plain-text password against its hash."""
        return bcrypt.checkpw(
            password.encode("utf-8"),
            hashed.encode("utf-8")
        )
