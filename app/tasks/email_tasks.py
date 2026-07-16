from app.core.celery_app import celery_app
from app.core.email import send_email_verification,send_reset_password_email
from app.core.logging_config import logger

@celery_app.task(queue="emails",autoretry_for=(Exception,),retry_backoff=True,retry_kwargs={"max_retries":3})
def send_email_verification_task(email:str,verification_link:str):
    try:
        logger.info("Sending verification email to %s", email)
        send_email_verification(email, verification_link)
        logger.info("Verification email sent to %s", email)
    except Exception:
        logger.exception("Failed to send verification email to %s", email)
        raise

@celery_app.task(queue="emails",autoretry_for=(Exception,),retry_backoff=True,retry_kwargs={"max_retries":3})
def send_reset_password_email_task(email:str,reset_password_link:str):
    try:
        logger.info("Sending password reset link to %s",email)
        send_reset_password_email(email,reset_password_link)
        logger.info(" password reset link sent to %s",email)
    except Exception:
        logger.exception("Failed to send password reset link to %s",email)
        raise