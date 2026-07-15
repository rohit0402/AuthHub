from celery import Celery

#creating celery application with application name "auth-service",broker where tasks stored, backend where
#results are stored
celery_app=Celery(
    "auth-service",
    broker="redis://redis:6379/0",
    backend="redis://redis:6379/0",
    include=["app.tasks.email_tasks"]
)

celery_app.conf.task_routes={
    "app.tasks.email_tasks.*":{"queue":"emails"}
}