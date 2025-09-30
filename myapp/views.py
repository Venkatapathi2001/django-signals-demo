from django.shortcuts import render
# myapp/views.py
import time, datetime, threading
from django.http import JsonResponse
from django.contrib.auth.models import User

def create_user_view(request):
    username = f"webuser_{int(time.time())}"
    user = User.objects.create(username=username)
    return JsonResponse({
        "status": "User created",
        "username": username,
        "thread": threading.current_thread().name,
        "time": datetime.datetime.now().strftime("%H:%M:%S.%f")
    })

# Create your views here.
