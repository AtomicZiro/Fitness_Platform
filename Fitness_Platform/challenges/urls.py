from django.urls import path
from . import views


urlpatterns = [
	path("", views.list_challenges, name="challenges-list"),
	path("<int:pk>/", views.challenge_detail, name="challenge-detail"),
	path("<int:pk>/submit/", views.submit_progress, name="challenge-submit"),
	path("create/", views.create_challenge, name="challenge-create"),
	path("<int:pk>/done/", views.mark_done, name="challenge-done"),
]
