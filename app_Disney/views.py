# app_Disney/views.py

from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto
from datetime import date # Importa date para el campo fecha_lanzamiento

def inicio_disneystore(request):
    return render(request, 'app_Disney/inicio.html')

def agregar_productos(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        categoria = request.POST['categoria']
        descripcion = request.POST['descripcion']
        precio = request.POST['precio']
        stock = request.POST['stock']
        # Usamos date.today() como valor por defecto si no se proporciona, o asumimos un campo de entrada de fecha
        fecha_lanzamiento = request.POST.get('fecha_lanzamiento', date.today())
        en_promocion = request.POST.get('en_promocion') == 'on' # Checkbox
        imagen = request.FILES.get('imagen') # Para manejar la carga de imágenes

        Producto.objects.create(
            nombre=nombre,
            categoria=categoria,
            descripcion=descripcion,
            precio=precio,
            stock=stock,
            fecha_lanzamiento=fecha_lanzamiento,
            en_promocion=en_promocion,
            imagen=imagen
        )
        return redirect('ver_productos')
    return render(request, 'app_Disney/productos/agregar_productos.html')

def ver_productos(request):
    productos = Producto.objects.all()
    return render(request, 'app_Disney/productos/ver_productos.html', {'productos': productos})

def actualizar_productos(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        producto.nombre = request.POST['nombre']
        producto.categoria = request.POST['categoria']
        producto.descripcion = request.POST['descripcion']
        producto.precio = request.POST['precio']
        producto.stock = request.POST['stock']
        producto.fecha_lanzamiento = request.POST.get('fecha_lanzamiento', producto.fecha_lanzamiento)
        producto.en_promocion = request.POST.get('en_promocion') == 'on'
        
        # Manejar la actualización de la imagen
        if 'imagen' in request.FILES:
            producto.imagen = request.FILES['imagen']

        producto.save()
        return redirect('ver_productos')
    return render(request, 'app_Disney/productos/actualizar_productos.html', {'producto': producto})
   


# En Django, la función de actualización se suele usar para "mostrar el formulario de edición"
# y "procesar el envío del formulario". El nombre `realizar_actualizacion_productos`
# podría ser redundante si `actualizar_productos` ya maneja ambos.
# Por simplicidad, unificaremos en `actualizar_productos` el mostrar el formulario y procesar la actualización.
# Si prefieres una función separada para procesar, podríamos hacer esto:
# def realizar_actualizacion_productos(request, pk):
#     producto = get_object_or_404(Producto, pk=pk)
#     if request.method == 'POST':
#         # Lógica de actualización
#         producto.save()
#         return redirect('ver_productos')
#     return redirect('actualizar_productos', pk=pk) # Redirige de vuelta al formulario si no es POST válido o para mostrarlo

def borrar_productos(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST': # Confirmación de borrado
        producto.delete()
        return redirect('ver_productos')
    return render(request, 'app_Disney/productos/borrar_productos.html', {'producto': producto})
