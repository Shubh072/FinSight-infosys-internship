from database.db import Database
from auth.token import TokenManager
from config import RESET_TOKEN_EXPIRY_MINUTES


def create_reset_token(user_id, expiry_minutes=None):
    """Create a password reset token for a user and store it in the database."""
    if expiry_minutes is None:
        expiry_minutes = RESET_TOKEN_EXPIRY_MINUTES

    token = TokenManager.generate_token()
    expires_at = TokenManager.get_token_expiry(minutes=expiry_minutes)

    conn = Database.get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO password_reset_tokens (user_id, token, expires_at) VALUES (%s, %s, %s)",
        (user_id, token, expires_at),
    )
    conn.commit()
    cursor.close()
    conn.close()

    return token


def get_token_record(token):
    """Fetch a reset token record from the database."""
    conn = Database.get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        "SELECT user_id, expires_at, used FROM password_reset_tokens WHERE token = %s",
        (token,),
    )
    record = cursor.fetchone()
    cursor.close()
    conn.close()

    return record


def mark_token_used(token):
    """Mark a reset token as used so it cannot be reused."""
    conn = Database.get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE password_reset_tokens SET used = 1 WHERE token = %s",
        (token,),
    )
    conn.commit()
    cursor.close()
    conn.close()
