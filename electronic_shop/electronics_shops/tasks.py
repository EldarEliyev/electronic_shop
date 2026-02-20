from celery import shared_task
from django.core.mail import send_mail

@shared_task
def send_created_device_email(device_name):
    
    send_mail(
        subject="New Device Created",
        message=f"A new device {device_name} has been created in your electronics shops app.",
        from_email="eldar6251@gmail.com",
        recipient_list=["eldar6251@gmail.com"],
        fail_silently=False,
)