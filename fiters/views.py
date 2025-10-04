from django.shortcuts import render
from django.http import HttpResponse


def index(request):
    return render(request, 'fiters/gaga.html')


def about(request):
    return HttpResponse(request, 'fiters/about.html')