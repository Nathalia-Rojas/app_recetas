# M6_AE3_ABPRO-Ejercicio grupal

Este proyecto es una aplicación web desarrollada con Django que permite a los usuarios explorar recetas de cocina.

## Desarrolladores

- Nathalia Rojas ([Nathalia-Rojas](https://github.com/Nathalia-Rojas))
- Hans Schiess ([schiesscl](https://github.com/schiesscl))
- Linwi Vargas ([Linwi-V](https://github.com/Linwi-V))

## Estructura del Proyecto

El proyecto está organizado de la siguiente manera:

```
app_recetas/
├── manage.py
├── media/
│   └── imgs/
├── myapp/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   │   ├── base.html
│   │   ├── contacto.html
│   │   ├── detalle_receta.html
│   │   ├── index.html
│   │   ├── mensaje_enviado.html
│   │   └── recetas.html
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
└── recetas/
    ├── settings.py
    ├── urls.py
    └── wsgi.py
```

## Características Implementadas

### Modelos

- Modelo `Receta` con campos para nombre, ingredientes, instrucciones e imagen

### Vistas

- Página de inicio con las últimas recetas
- Listado completo de recetas
- Detalle individual de cada receta
- Formulario de contacto
- Página de confirmación de mensaje enviado

### Templates

- Template base con navbar y footer
- Diseño responsivo usando Bootstrap
- Integración de FontAwesome para iconos

### Formularios

- Formulario de contacto con validación
- Manejo de mensajes de error/éxito

### Media

- Soporte para imágenes de recetas
- Almacenamiento en carpeta media/imgs/

## Tecnologías Utilizadas

- Django 5.2
- Bootstrap 5.3
- FontAwesome 6.4
- SQLite3

## Instalación

1. Crear entorno virtual:

```bash
python -m venv myenv
```

2. Activar entorno virtual:

```bash
myenv\Scripts\activate
```

3. Instalar dependencias:

```bash
pip install django Pillow
```

4. Realizar migraciones:

```bash
python manage.py migrate
```

5. Iniciar servidor:

```bash
python manage.py runserver
```

## Funcionalidades Principales

- Navegación entre páginas mediante navbar
- Visualización de recetas en formato de tarjetas
- Detalles completos de cada receta
- Formulario de contacto funcional
- Diseño responsive para diferentes dispositivos

## Notas Adicionales

- Las imágenes se almacenan en la carpeta media/imgs/
- El proyecto incluye manejo de errores básico
- Se implementó herencia de templates para mantener consistencia en el diseño
