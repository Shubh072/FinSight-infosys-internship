import re


def validate_email(email):
    """Check if the email format is valid."""
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return re.match(pattern, email) is not None


def validate_password(password):
    """Ensure password meets minimum length requirement."""
    return len(password) >= 8
