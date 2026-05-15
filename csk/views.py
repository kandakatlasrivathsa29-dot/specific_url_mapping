from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def captain(request):
    return HttpResponse('<center><h1>DHONI</h1></center>')
def wisecaptain(reuest):
    return HttpResponse('<center><h1>jaddu</h1></center>')