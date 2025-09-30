# myapp/signals.py
import time
import threading
import datetime
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User, Group

def now():
    return datetime.datetime.now().strftime("%H:%M:%S.%f")

@receiver(post_save, sender=User)
def slow_signal_handler(sender, instance, created, **kwargs):
    # handler that intentionally sleeps to show synchronous blocking
    if created:
        print(f"[{now()}] slow_signal_handler START (thread={threading.current_thread().name})")
        time.sleep(5)   # <-- long running
        print(f"[{now()}] slow_signal_handler END   (thread={threading.current_thread().name})")

@receiver(post_save, sender=User)
def thread_check_handler(sender, instance, created, **kwargs):
    if created:
        print(f"[{now()}] thread_check_handler running on thread: {threading.current_thread().name}")

@receiver(post_save, sender=User)
def create_group_handler(sender, instance, created, **kwargs):
    # create a Group as part of the signal to demonstrate transaction behavior
    if created:
        g = Group.objects.create(name=f"group_for_{instance.username}")
        print(f"[{now()}] create_group_handler created Group {g.name}")
