from django.shortcuts import render
from django.http import HttpResponse

def casa(request):
    return render(request, "./home.html")
def numero(request):
    return render(request, "./contacto.html")
# Create your views here.
