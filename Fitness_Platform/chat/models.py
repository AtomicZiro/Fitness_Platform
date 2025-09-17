from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Message(models.Model):
	room = models.CharField(max_length=100)
	user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
	content = models.TextField()
	timestamp = models.DateTimeField(default=timezone.now)

	class Meta:
		ordering = ["timestamp"]
