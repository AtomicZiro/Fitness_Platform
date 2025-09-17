from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages


def home(request):
	return render(request, "home.html")


def signup_view(request):
	if request.method == "POST":
		username = request.POST.get("username", "").strip()
		password = request.POST.get("password", "")
		if not username or not password:
			messages.error(request, "Username and password are required.")
			return redirect("signup")
		if User.objects.filter(username=username).exists():
			messages.error(request, "Username already taken.")
			return redirect("signup")
		user = User.objects.create_user(username=username, password=password)
		login(request, user)
		return redirect("profile-detail", username=username)
	return render(request, "users/signup.html")


def login_view(request):
	if request.method == "POST":
		username = request.POST.get("username", "").strip()
		password = request.POST.get("password", "")
		user = authenticate(request, username=username, password=password)
		if user is not None:
			login(request, user)
			return redirect("profile-detail", username=username)
		messages.error(request, "Invalid credentials.")
		return redirect("login")
	return render(request, "users/login.html")


def logout_view(request):
	logout(request)
	return redirect("home")
