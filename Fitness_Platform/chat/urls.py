from django.urls import path
from . import views


urlpatterns = [
	path("", views.rooms, name="chat-rooms"),
	path("<str:room_name>/", views.room, name="chat-room"),
]
