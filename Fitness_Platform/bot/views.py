from django.http import JsonResponse
from django.shortcuts import render


SAMPLE_TIPS = [
	"Stay hydrated and aim for 2-3 liters of water daily.",
	"Consistency beats intensity. Do a little every day.",
	"Prioritize sleep: 7-9 hours helps recovery and performance.",
	"Warm up before workouts and cool down after.",
]


def page(request):
	return render(request, "bot/page.html")


def reply(request):
	q = (request.GET.get("q") or "").lower()
	if not q:
		return JsonResponse({"answer": "Ask me about workouts, nutrition, or challenges!"})
	if "challenge" in q:
		return JsonResponse({"answer": "Join a weekly steps challenge and aim for 70k steps!"})
	if "diet" in q or "nutrition" in q:
		return JsonResponse({"answer": "Balance protein, carbs, and healthy fats. Try 20g protein per meal."})
	return JsonResponse({"answer": SAMPLE_TIPS[hash(q) % len(SAMPLE_TIPS)]})
