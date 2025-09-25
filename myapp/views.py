from django.shortcuts import render

# Create your views here.
from .models import Receta

from django.shortcuts import get_object_or_404

def detalle_receta(request, receta_id):
    receta = get_object_or_404(Receta, id=receta_id)
    return render(request, 'detalle_receta.html', {'receta': receta})

def recetas(request):
    recetas = Receta.objects.all()
    return render(request, 'recetas.html', {'recetas': recetas})

def index(request):
    recetas = Receta.objects.all().order_by('-id')[:6]  # Las 6 últimas
    return render(request, 'index.html', {'recetas': recetas})

def contacto(request):
    return render(request, 'contacto.html')


