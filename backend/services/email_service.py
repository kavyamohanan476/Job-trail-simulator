import logging
import os
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_PATH = os.path.join(BACKEND_DIR, ".env")

_last_email_error = None


def get_sendgrid_config():
    load_dotenv(dotenv_path=ENV_PATH, override=True)
    api_key = os.getenv("SENDGRID_API_KEY")
    from_email = os.getenv("FROM_EMAIL", "noreply@jobtrailsimulator.com")
    return api_key, from_email


def get_last_email_error():
    return _last_email_error


async def send_reset_email(to_email: str, reset_link: str):
    """
    Sends a password reset email using SendGrid.
    """
    global _last_email_error
    _last_email_error = None

    SENDGRID_API_KEY, FROM_EMAIL = get_sendgrid_config()

    if not SENDGRID_API_KEY or "YOUR_SENDGRID" in SENDGRID_API_KEY:
        _last_email_error = "missing_key"
        logger.error("SendGrid API key is not configured.")
        return False

    message = Mail(
        from_email=FROM_EMAIL,
        to_emails=to_email,
        subject='Reset Your JOB TRAIL SIMULATOR Password',
        html_content=f'''
            <div style="font-family: sans-serif; max-width: 600px; margin: 0 auto; padding: 20px; border: 1px solid #eee; border-radius: 10px;">
                <h2 style="color: #2563eb;">JOB TRAIL SIMULATOR Password Reset</h2>
                <p>Hello,</p>
                <p>We received a request to reset your password for your JOB TRAIL SIMULATOR account. Click the button below to proceed:</p>
                <div style="text-align: center; margin: 30px 0;">
                    <a href="{reset_link}" style="background-color: #2563eb; color: white; padding: 12px 24px; text-decoration: none; border-radius: 6px; font-weight: bold;">Reset Password</a>
                </div>
                <p>If you did not request this, you can safely ignore this email.</p>
                <p>Best regards,<br>The JOB TRAIL SIMULATOR Team</p>
                <hr style="border: none; border-top: 1px solid #eee; margin-top: 20px;">
                <p style="font-size: 12px; color: #666;">If the button doesn't work, copy and paste this link into your browser:<br>{reset_link}</p>
            </div>
        '''
    )
    try:
        sg = SendGridAPIClient(SENDGRID_API_KEY)
        response = sg.send(message)
        logger.info("Password reset email sent (status=%s).", response.status_code)
        return True
    except Exception as e:
        err_str = str(e)
        if "401" in err_str or "Unauthorized" in err_str:
            _last_email_error = "401"
        elif "403" in err_str or "Forbidden" in err_str:
            _last_email_error = "403"
        else:
            _last_email_error = "send_failed"
        logger.error("Failed to send password reset email via SendGrid (code=%s).", _last_email_error)
        return False
