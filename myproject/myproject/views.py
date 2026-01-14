# from django.http import HttpResponse
from django.shortcuts import render

def homepage(request):
    # return HttpResponse(" Hello World! I am home page ")
    return render(request,'home.html')

def about(request):
    return render(request, 'about.html')
    # return HttpResponse(" I am about Page ")