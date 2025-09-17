from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Profile
from posts.models import Post
from challenges.models import Completion


def profile_detail(request, username: str):
	user = get_object_or_404(User, username=username)
	profile = getattr(user, "profile", None)
	posts = Post.objects.filter(user=user).order_by("-created_at")[:20]
	completions = Completion.objects.select_related("challenge").filter(user=user).order_by("-completed_at")[:20]
	return render(request, "profiles/detail.html", {"member": user, "profile": profile, "posts": posts, "completions": completions})


def leaderboard(request):
	profiles = Profile.objects.select_related("user").order_by("-total_points", "-total_workouts")[:50]
	return render(request, "profiles/leaderboard.html", {"profiles": profiles})


@login_required
def settings_view(request):
	user = request.user
	profile = getattr(user, "profile", None)
	if request.method == "POST":
		new_username = request.POST.get("username", "").strip()
		password = request.POST.get("password", "")
		avatar = request.FILES.get("avatar")
		# Username update
		if new_username and new_username != user.username:
			if User.objects.filter(username=new_username).exclude(pk=user.pk).exists():
				messages.error(request, "Username already taken.")
				return redirect("profile-settings")
			user.username = new_username
			user.save(update_fields=["username"])
		# Password update
		if password:
			user.set_password(password)
			user.save(update_fields=["password"])
			messages.success(request, "Password updated. Please log in again.")
		# Avatar update
		if profile and avatar:
			profile.avatar = avatar
			profile.save(update_fields=["avatar"])
		messages.success(request, "Profile updated.")
		return redirect("profile-detail", username=user.username)
	return render(request, "profiles/settings.html", {"profile": profile})
