from django.db import models
from django.contrib.auth.models import User


class Challenge(models.Model):
	name = models.CharField(max_length=200)
	description = models.TextField(blank=True)
	start_date = models.DateField()
	end_date = models.DateField()
	points_reward = models.PositiveIntegerField(default=0)
	creator = models.ForeignKey(User, on_delete=models.CASCADE, related_name="created_challenges", null=True, blank=True)

	def __str__(self) -> str:
		return self.name


class Progress(models.Model):
	user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="progress_entries")
	challenge = models.ForeignKey(Challenge, on_delete=models.CASCADE, related_name="progress")
	value = models.FloatField(default=0.0)
	unit = models.CharField(max_length=50, default="reps")
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ["-created_at"]
		unique_together = ("user", "challenge", "created_at")

	def __str__(self) -> str:
		return f"{self.user.username} - {self.challenge.name}: {self.value} {self.unit}"


class Completion(models.Model):
	user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="challenge_completions")
	challenge = models.ForeignKey(Challenge, on_delete=models.CASCADE, related_name="completions")
	completed_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		unique_together = ("user", "challenge")

	def __str__(self) -> str:
		return f"{self.user.username} completed {self.challenge.name}"
