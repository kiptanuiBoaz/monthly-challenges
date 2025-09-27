from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect
from django.urls import reverse
from django.template.loader import render_to_string
from django.shortcuts import render

monthly_challenges = {
    "january": "Eat more porridge",
    "february": "Walk for at least 20 minutes a day",
    "march": "Learn Django",
    "april": "Learn React",
    "may": "Learn Vue",
    "june": "Learn Angular",
    "july": "Learn Svelte",
    "august": "Learn Flask",
    "september": "Learn FastAPI",
    "october": "Learn Docker",
    "november": "Learn Kubernetes",
    "december": "Learn AWS",
}


def index(request):
    months = list(monthly_challenges.keys())

    return render(request, "challenges/index.html", {"months": months})


# Create your views here.
def monthly_challenge_by_number(request, month):
    months = list(monthly_challenges.keys())

    if month > len(months):
        return HttpResponseNotFound("This month is not supported")
    forward_month = months[month - 1]

    redirect_path = reverse("month-challenge", args=[forward_month])
    return HttpResponseRedirect(redirect_path)


def monthly_challenge(request, month):

    print(f"Requested month: {month}")
    print(monthly_challenges.keys())

    try:
        month_challenge = monthly_challenges[month]

        return render(
            request,
            "challenges/challenge.html",
            {"text": month_challenge, "month": month.capitalize()},
        )
    except KeyError:
        return HttpResponse(render_to_string("404.html"), status=404)
