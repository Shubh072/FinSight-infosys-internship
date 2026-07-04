from models.user import UserModel
from models.password_reset import create_reset_token
from auth.email_service import EmailService
from utils.validator import validate_email


def request_password_reset(email):
    """
    Initiate a password reset for the given email.

    Flow:
      1. Validate email format
      2. Look up user in database
      3. Generate a secure reset token (15-min expiry)
      4. Store token in password_reset_tokens table
      5. Send reset email via Gmail SMTP
    """
    if not validate_email(email):
        return {"success": False, "message": "Invalid email address."}

    user = UserModel.get_user_by_email(email)
    if not user:
        # Don't reveal whether the email exists (security best practice)
        return {
            "success": True,
            "message": "If that email exists, a reset link has been sent.",
        }

    # Generate and store the token
    token = create_reset_token(user["id"])

    # Send the reset email
    email_sent, email_msg = EmailService.send_password_reset_email(
        to_email=email,
        user_name=user["full_name"],
        token=token,
    )

    if email_sent:
        return {
            "success": True,
            "message": "A password reset link has been sent to your email.",
            "token": token,  # For local dev/testing only – remove in production
        }
    else:
        return {
            "success": False,
            "message": f"Token created but email failed: {email_msg}",
            "token": token,  # Still return token so user isn't locked out
        }
