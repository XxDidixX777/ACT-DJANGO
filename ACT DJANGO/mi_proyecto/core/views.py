from django.http import HttpResponse  
from django.shortcuts import render

def pruebas(request):
    return HttpResponse("<h1>Bienvenido a Django desde unitecnar</h1>")
    
def template_index(request):
    return render(request, "index.html")

def home(request):
    return render(request, "index.html")