from email.message import EmailMessage
import smtplib
from app.core.config import settings


def send_email_verification(email:str,verification_link:str):
    msg=EmailMessage()
    msg["subject"]="verify your email"
    msg["from"]=settings.SMTP_EMAIL
    msg["to"]=email
    msg.set_content(f"""
Hello,

Thank you for registering.

Please verify your email by clicking the link below:

{verification_link}

If you did not create this account, please ignore this email.
""")
    with smtplib.SMTP(settings.SMTP_HOST,settings.SMTP_PORT) as server:
        server.starttls()
        server.login(settings.SMTP_EMAIL,settings.SMTP_PASSWORD)
        server.send_message(msg)
    
def send_reset_password_email(email:str,reset_password_link:str):
    msg=EmailMessage()
    msg["subject"]="Reset your password"
    msg["from"]=settings.SMTP_EMAIL
    msg["to"]=email
    msg.set_content(f"""
                    
Hello,

We received a request to reset your password.

Click the link below:

{reset_password_link}

If you didn't request this, ignore this email.

                    """)