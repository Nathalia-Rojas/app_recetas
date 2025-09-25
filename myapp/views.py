from django.shortcuts import render

# Create your views here.
from .models import Receta

def recetas(request):
    recetas = Receta.objects.all()
    return render(request, 'recetas.html', {'recetas': recetas})

def index(request):
    return render(request, 'index.html')

