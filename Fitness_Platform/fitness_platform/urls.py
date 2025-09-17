from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
	path("admin/", admin.site.urls),
	path("", include("users.urls")),
	path("profiles/", include("profiles.urls")),
	path("posts/", include("posts.urls")),
	path("challenges/", include("challenges.urls")),
	path("chat/", include("chat.urls")),
	path("bot/", include("bot.urls")),
]

if settings.DEBUG:
	urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


