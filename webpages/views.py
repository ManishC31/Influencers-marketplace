from django.shortcuts import render, HttpResponse
from .models import Team

def home(request):
    return render(request, "webpages/home.html")


def about(request):
    teams = Team.objects.all()
    data = {
        'teams': teams
    }
    return render(request, "webpages/about.html", data)


def services(request):
    return render(request, "webpages/services.html")


def contact(request):
    return render(request, "webpages/contact.html")
