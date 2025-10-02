from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),  # Página de inicio
    path('recetas/', views.recetas, name='recetas'),  # Lista de recetas
    path('recetas/<int:receta_id>/', views.detalle_receta, name='detalle_receta'),  # Detalle de receta
    path('contacto/', views.contacto, name='contacto'), # Página de contacto
    path('mensaje-enviado/', views.mensaje_enviado, name='mensaje_enviado'), # Página de mensaje enviado
]


