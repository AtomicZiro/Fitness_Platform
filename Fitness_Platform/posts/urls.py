from django.urls import path
from . import views


urlpatterns = [
	path("", views.feed, name="posts-feed"),
	path("create/", views.create_post, name="posts-create"),
	path("<int:pk>/", views.post_detail, name="posts-detail"),
	path("<int:pk>/delete/", views.delete_post, name="posts-delete"),
]
