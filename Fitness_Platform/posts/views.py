from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Post


def feed(request):
	posts = Post.objects.select_related("user").all()[:100]
	return render(request, "posts/feed.html", {"posts": posts})


@login_required
def create_post(request):
	if request.method == "POST":
		title = request.POST.get("title", "").strip()
		content = request.POST.get("content", "")
		image = request.FILES.get("image")
		if title:
			Post.objects.create(user=request.user, title=title, content=content, image=image)
		return redirect("posts-feed")
	return render(request, "posts/create.html")


@login_required
def delete_post(request, pk: int):
	post = get_object_or_404(Post, pk=pk)
	if post.user != request.user:
		messages.error(request, "You can only delete your own posts.")
		return redirect("posts-feed")
	if request.method == "POST":
		post.delete()
		messages.success(request, "Post deleted.")
		return redirect("posts-feed")
	return render(request, "posts/delete.html", {"post": post})


def post_detail(request, pk: int):
	post = get_object_or_404(Post.objects.select_related("user"), pk=pk)
	return render(request, "posts/detail.html", {"post": post})
