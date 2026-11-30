from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ProductoPlantilla
from .forms import PedidoPersonalizadoForm
from .carrito import Carrito
from django.shortcuts import get_object_or_404
from .forms import PedidoPersonalizadoForm, OrdenCompraForm
from .models import ProductoPlantilla, OrdenCompra, ItemOrden

def catalogo(request):
    # Trae todos los anuncios que estén activos
    productos = ProductoPlantilla.objects.filter(activo=True)
    return render(request, 'tienda_led/catalogo.html', {'productos': productos})

def cotizar_personalizado(request):
    if request.method == 'POST':
        form = PedidoPersonalizadoForm(request.POST)
        if form.is_valid():
            form.save() # Guarda el pedido en la base de datos
            messages.success(request, '¡Tu solicitud ha sido recibida! Te contactaremos pronto.')
            return redirect('catalogo')
    else:
        form = PedidoPersonalizadoForm()
    return render(request, 'tienda_led/personalizado.html', {'form': form})

# Nuevas vistas para el carrito 
def agregar_producto(request, producto_id):
    carrito = Carrito(request)
    producto = get_object_or_404(ProductoPlantilla, id=producto_id)
    # Recibe la cantidad del formulario, por defecto 1
    cantidad = int(request.POST.get('cantidad', 1)) if request.method == 'POST' else 1
    carrito.agregar(producto, cantidad)
    messages.success(request, f'{cantidad}x "{producto.nombre}" agregado al carrito.')
    return redirect('catalogo')

def eliminar_producto(request, producto_id):
    carrito = Carrito(request)
    carrito.eliminar(producto_id)
    messages.success(request, 'Producto eliminado del carrito.')
    return redirect('ver_carrito')

def ver_carrito(request):
    carrito_session = request.session.get('carrito', {})
    carrito_lista = []
    total = 0

    for key, item in carrito_session.items():
        precio = float(item['precio'])
        cantidad = item['cantidad']
        subtotal = precio * cantidad
        total += subtotal
        carrito_lista.append({
            'id': key, 
            'nombre': item['nombre'],
            'precio': precio,
            'cantidad': cantidad,
            'subtotal': subtotal
        })

    return render(request, 'tienda_led/ver_carrito.html', {'carrito_lista': carrito_lista, 'total': total})

def checkout(request):
    carrito_session = request.session.get('carrito', {})
    if not carrito_session:
        return redirect('catalogo')
        
    total = sum(float(item['precio']) * item['cantidad'] for item in carrito_session.values())
    
    if request.method == 'POST':
        form = OrdenCompraForm(request.POST)
        if form.is_valid():
            orden = form.save(commit=False)
            orden.total = total
            orden.save()
            
            for item in carrito_session.values():
                ItemOrden.objects.create(
                    orden=orden, producto=item['nombre'], cantidad=item['cantidad'], precio=item['precio']
                )
            
            Carrito(request).limpiar()
            messages.success(request, '¡Pedido confirmado! Nos comunicaremos contigo para la entrega y pago.')
            return redirect('catalogo')
    else:
        form = OrdenCompraForm()
        
    return render(request, 'tienda_led/checkout.html', {'form': form, 'total': total})