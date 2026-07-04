import secrets
from datetime import datetime, timedelta


class TokenManager:
    """Generate and validate secure reset tokens."""

    @staticmethod
    def generate_token():
        """Generate a cryptographically secure random token."""
        return secrets.token_urlsafe(32)

    @staticmethod
    def get_token_expiry(minutes=15):
        """Return the expiry timestamp for a reset token."""
        return datetime.now() + timedelta(minutes=minutes)

    @staticmethod
    def is_token_valid(expires_at, used):
        """Check whether a reset token is still valid."""
        return not used and expires_at > datetime.now()


# ── Backward-compatible aliases (used by models/password_reset.py) ──
generate_reset_token = TokenManager.generate_token
get_token_expiry = TokenManager.get_token_expiry
is_token_valid = TokenManager.is_token_valid
