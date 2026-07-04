class Session:
    """Simple in-memory session for the desktop application."""

    current_user = None

    @classmethod
    def login(cls, user):
        """Store the logged-in user in the session."""
        cls.current_user = user

    @classmethod
    def logout(cls):
        """Clear the current session."""
        cls.current_user = None

    @classmethod
    def is_logged_in(cls):
        """Check whether a user is currently logged in."""
        return cls.current_user is not None

    @classmethod
    def get_user(cls):
        """Return the currently logged-in user (or None)."""
        return cls.current_user
