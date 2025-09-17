from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Challenge, Progress, Completion
from django.utils import timezone


def list_challenges(request):
	challenges = Challenge.objects.all().order_by("-start_date")
	return render(request, "challenges/list.html", {"challenges": challenges})


def challenge_detail(request, pk: int):
	challenge = get_object_or_404(Challenge, pk=pk)
	progress = None
	completed = False
	if request.user.is_authenticated:
		progress = Progress.objects.filter(user=request.user, challenge=challenge).order_by("-created_at")[:20]
		completed = Completion.objects.filter(user=request.user, challenge=challenge).exists()
	return render(request, "challenges/detail.html", {"challenge": challenge, "progress": progress, "completed": completed})


@login_required
def submit_progress(request, pk: int):
	challenge = get_object_or_404(Challenge, pk=pk)
	if request.method == "POST":
		value = float(request.POST.get("value", 0) or 0)
		unit = request.POST.get("unit", "reps")
		Progress.objects.create(user=request.user, challenge=challenge, value=value, unit=unit)
		# Simple points update
		profile = getattr(request.user, "profile", None)
		if profile:
			profile.total_points += challenge.points_reward
			profile.total_workouts += 1
			profile.save(update_fields=["total_points", "total_workouts"])
		return redirect("challenge-detail", pk=pk)
	return render(request, "challenges/submit.html", {"challenge": challenge})


@login_required
def create_challenge(request):
	if request.method == "POST":
		name = request.POST.get("name", "").strip()
		description = request.POST.get("description", "")
		start_date = request.POST.get("start_date")
		end_date = request.POST.get("end_date")
		points_reward = int(request.POST.get("points_reward", 0) or 0)
		if name and start_date and end_date:
			challenge = Challenge.objects.create(
				name=name,
				description=description,
				start_date=start_date,
				end_date=end_date,
				points_reward=points_reward,
				creator=request.user,
			)
			return redirect("challenge-detail", pk=challenge.pk)
	return render(request, "challenges/create.html")


@login_required
def mark_done(request, pk: int):
	challenge = get_object_or_404(Challenge, pk=pk)
	Completion.objects.get_or_create(user=request.user, challenge=challenge)
	return redirect("challenge-detail", pk=pk)
