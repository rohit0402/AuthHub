from app.core.celery_app import celery_app
from app.core.email import send_email_verification

@celery_app.task(queue="emails")
def send_email_verification_task(email:str,verification_link:str):
    send_email_verification(email,verification_link)