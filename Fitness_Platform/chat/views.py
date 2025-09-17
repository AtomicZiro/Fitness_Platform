from django.shortcuts import render, redirect
from django.utils import timezone
from datetime import timedelta
from .models import Message


def rooms(request):
	return redirect("/chat/global/")


def room(request, room_name: str):
	cutoff = timezone.now() - timedelta(hours=24)
	messages = Message.objects.filter(room="global", timestamp__gte=cutoff).select_related("user").order_by("timestamp")
	return render(request, "chat/room.html", {"room_name": "global", "history": messages})
