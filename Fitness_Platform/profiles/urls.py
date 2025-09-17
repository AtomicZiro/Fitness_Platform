from django.urls import path
from . import views


urlpatterns = [
	path("settings/me/", views.settings_view, name="profile-settings"),
	path("<str:username>/", views.profile_detail, name="profile-detail"),
	path("", views.leaderboard, name="leaderboard"),
]
