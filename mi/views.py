from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def captain(request):
    return HttpResponse('<center><h1>Hardhik pandya</h1></center>')
def wisecaptain(request):
    return HttpResponse('<center><h1>Surya kumar yadavu</h1></center>')