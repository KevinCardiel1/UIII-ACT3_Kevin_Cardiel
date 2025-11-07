# app_Disney/urls.py

from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.inicio_disneystore, name='inicio_disneystore'),
    path('productos/agregar/', views.agregar_productos, name='agregar_productos'),
    path('productos/', views.ver_productos, name='ver_productos'),
    path('productos/actualizar/<int:pk>/', views.actualizar_productos, name='actualizar_productos'),
    path('productos/borrar/<int:pk>/', views.borrar_productos, name='borrar_productos'),
]

# Configuración para servir archivos de medios (imágenes) durante el desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)