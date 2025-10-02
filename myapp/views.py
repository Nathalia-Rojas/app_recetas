from django.shortcuts import render, get_object_or_404, redirect
from .models import Receta
from .forms import ContactoForm  
from django.contrib import messages

def index(request):
    recetas = Receta.objects.all().order_by('-id')[:5]  # Las últimas 5 reccetas
    return render(request, 'index.html', {'recetas': recetas})

def detalle_receta(request, receta_id): #manejo de excepciones
    receta = get_object_or_404(Receta, pk=receta_id)
    return render(request, 'receta_detalle.html', {'receta': receta})

def contacto(request):
    if request.method == 'POST':
        form = ContactoForm(request.POST)
        if form.is_valid():
            return redirect('mensaje_enviado')  #redirección a página de éxito
        else:
            messages.warning(request, 'Por favor completa todos los campos.')
    else:
        form = ContactoForm()
    return render(request, 'contacto.html', {'form': form})
 
def recetas(request):
    recetas = Receta.objects.all()
    return render(request, 'recetas.html', {'recetas': recetas})

def mensaje_enviado(request):
    return render(request, 'mensaje_enviado.html')


