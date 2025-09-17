from django.urls import path
from . import views


urlpatterns = [
	path("", views.page, name="bot-page"),
	path("reply/", views.reply, name="bot-reply"),
]
