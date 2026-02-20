from .celery import app as celery_app

# Expose the Celery application as both `celery_app` and `celery` so the
# `celery` command-line tool can import the app using `-A electronic_shop`.
celery = celery_app

__all__ = ('celery_app', 'celery')