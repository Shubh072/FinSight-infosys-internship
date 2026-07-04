import smtplib
import ssl
from email.message import EmailMessage
from config import EMAIL_ADDRESS, EMAIL_PASSWORD, SMTP_HOST, SMTP_PORT, APP_NAME, APP_URL


class EmailService:
    """Reusable email service – sends plain-text and HTML emails via Gmail SMTP."""

    @staticmethod
    def send_email(to_email, subject, text_body, html_body=None):
        """
        Send an email using Gmail SMTP (SSL / port 465).

        Args:
            to_email  – recipient address
            subject   – email subject line
            text_body – plain-text fallback
            html_body – optional HTML version (preferred by email clients)

        Returns:
            (success: bool, message: str)
        """
        try:
            msg = EmailMessage()
            msg["From"] = f"{APP_NAME} <{EMAIL_ADDRESS}>"
            msg["To"] = to_email
            msg["Subject"] = subject

            msg.set_content(text_body)

            if html_body:
                msg.add_alternative(html_body, subtype="html")

            # Connect via SSL (port 465)
            context = ssl.create_default_context()
            with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, context=context) as server:
                server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
                server.send_message(msg)

            return True, "Email sent successfully."

        except smtplib.SMTPAuthenticationError:
            return False, "SMTP authentication failed. Check your App Password."
        except smtplib.SMTPException as e:
            return False, f"SMTP error: {e}"
        except Exception as e:
            return False, f"Failed to send email: {e}"

    # ──────────────────────────────────────────────────────────
    #  Pre-built email templates
    # ──────────────────────────────────────────────────────────

    @classmethod
    def send_password_reset_email(cls, to_email, user_name, token):
        """Send a password-reset email with a secure token link."""
        reset_link = f"{APP_URL}/reset-password?token={token}"

        subject = f"Reset Your Password – {APP_NAME}"

        text_body = (
            f"Hello {user_name},\n\n"
            f"We received a request to reset your password.\n\n"
            f"Click the link below:\n{reset_link}\n\n"
            f"This link expires in 15 minutes.\n\n"
            f"If you didn't request this, ignore this email.\n\n"
            f"— {APP_NAME}"
        )

        html_body = f"""\
<html>
<body style="font-family: 'Segoe UI', Arial, sans-serif; background-color: #F8FAFC; padding: 40px;">
  <div style="max-width: 520px; margin: 0 auto; background: #FFFFFF; border-radius: 12px;
              box-shadow: 0 2px 8px rgba(0,0,0,0.08); padding: 36px;">

    <h2 style="color: #2563EB; margin-top: 0;">{APP_NAME}</h2>

    <p style="color: #1E293B; font-size: 16px;">Hello <b>{user_name}</b>,</p>
    <p style="color: #475569; font-size: 14px;">
      We received a request to reset your password. Click the button below:
    </p>

    <div style="text-align: center; margin: 28px 0;">
      <a href="{reset_link}"
         style="background-color: #2563EB; color: white; text-decoration: none;
                padding: 14px 32px; border-radius: 8px; font-size: 15px; font-weight: bold;">
        Reset Password
      </a>
    </div>

    <p style="color: #94A3B8; font-size: 12px;">
      This link expires in <b>15 minutes</b>.<br>
      If you didn't request this, you can safely ignore this email.
    </p>

    <hr style="border: none; border-top: 1px solid #E2E8F0; margin: 24px 0;">
    <p style="color: #CBD5E1; font-size: 11px; text-align: center;">
      &copy; 2026 {APP_NAME}. All rights reserved.
    </p>
  </div>
</body>
</html>"""

        return cls.send_email(to_email, subject, text_body, html_body)

    @classmethod
    def send_welcome_email(cls, to_email, user_name):
        """Send a welcome email after registration."""
        subject = f"Welcome to {APP_NAME}!"

        text_body = (
            f"Hello {user_name},\n\n"
            f"Welcome to {APP_NAME}! Your account has been created successfully.\n\n"
            f"You can now log in at: {APP_URL}\n\n"
            f"— {APP_NAME}"
        )

        html_body = f"""\
<html>
<body style="font-family: 'Segoe UI', Arial, sans-serif; background-color: #F8FAFC; padding: 40px;">
  <div style="max-width: 520px; margin: 0 auto; background: #FFFFFF; border-radius: 12px;
              box-shadow: 0 2px 8px rgba(0,0,0,0.08); padding: 36px;">

    <h2 style="color: #2563EB; margin-top: 0;">Welcome to {APP_NAME}!</h2>

    <p style="color: #1E293B; font-size: 16px;">Hello <b>{user_name}</b>,</p>
    <p style="color: #475569; font-size: 14px;">
      Your account has been created successfully. You can now log in and start
      managing your finances securely.
    </p>

    <div style="text-align: center; margin: 28px 0;">
      <a href="{APP_URL}"
         style="background-color: #2563EB; color: white; text-decoration: none;
                padding: 14px 32px; border-radius: 8px; font-size: 15px; font-weight: bold;">
        Log In Now
      </a>
    </div>

    <hr style="border: none; border-top: 1px solid #E2E8F0; margin: 24px 0;">
    <p style="color: #CBD5E1; font-size: 11px; text-align: center;">
      &copy; 2026 {APP_NAME}. All rights reserved.
    </p>
  </div>
</body>
</html>"""

        return cls.send_email(to_email, subject, text_body, html_body)
