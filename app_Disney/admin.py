# app_Disney/admin.py

from django.contrib import admin
from .models import Producto, Cliente, Pedido

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'precio', 'stock', 'en_promocion', 'fecha_lanzamiento')
    list_filter = ('categoria', 'en_promocion', 'fecha_lanzamiento')
    search_fields = ('nombre', 'descripcion', 'categoria')
    ordering = ('nombre',) # Ordenar por nombre por defecto

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'apellido', 'correo', 'telefono', 'fecha_registro', 'puntos_disney')
    list_filter = ('fecha_registro',)
    search_fields = ('nombre', 'apellido', 'correo', 'telefono')

@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'fecha_pedido', 'estado', 'total', 'metodo_pago')
    list_filter = ('estado', 'metodo_pago', 'fecha_pedido')
    search_fields = ('cliente__nombre', 'cliente__apellido', 'estado')
    date_hierarchy = 'fecha_pedido'
    raw_id_fields = ('cliente',) # Permite buscar cliente por ID
    filter_horizontal = ('productos',) # Mejora la interfaz para ManyToMany