from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import PedidoPersonalizadoForm, OrdenCompraForm, RegistroUsuarioForm
from .models import ProductoPlantilla, OrdenCompra, ItemOrden, PedidoPersonalizado
from .forms import PedidoPersonalizadoForm, OrdenCompraForm
from .carrito import Carrito


def catalogo(request):
    # Trae todos los anuncios que estén activos
    productos = ProductoPlantilla.objects.filter(activo=True)
    return render(request, 'tienda_led/catalogo.html', {'productos': productos})


def cotizar_personalizado(request):
    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.info(request, 'Inicia sesión para enviar tu solicitud personalizada.')
            return redirect(f"/login/?next={request.path}")
        form = PedidoPersonalizadoForm(request.POST)
        if form.is_valid():
            pedido = form.save(commit=False)
            pedido.usuario = request.user
            pedido.save()
            messages.success(request, '¡Tu solicitud ha sido recibida! Te contactaremos pronto.')
            return redirect('mis_pedidos')
    else:
        form = PedidoPersonalizadoForm()
    return render(request, 'tienda_led/personalizado.html', {'form': form})


# Vistas para el carrito
def agregar_producto(request, producto_id):
    carrito = Carrito(request)
    producto = get_object_or_404(ProductoPlantilla, id=producto_id)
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


@login_required
def checkout(request):
    carrito_session = request.session.get('carrito', {})
    if not carrito_session:
        return redirect('catalogo')

    total = sum(float(item['precio']) * item['cantidad'] for item in carrito_session.values())

    if request.method == 'POST':
        form = OrdenCompraForm(request.POST)
        if form.is_valid():
            orden = form.save(commit=False)
            orden.usuario = request.user
            orden.total = total
            orden.save()

            for item in carrito_session.values():
                ItemOrden.objects.create(
                    orden=orden,
                    producto=item['nombre'],
                    cantidad=item['cantidad'],
                    precio=item['precio']
                )

            Carrito(request).limpiar()
            messages.success(request, '¡Pedido confirmado! Nos comunicaremos contigo para la entrega y pago.')
            return redirect('mis_pedidos')
    else:
        form = OrdenCompraForm()

    return render(request, 'tienda_led/checkout.html', {'form': form, 'total': total})


def registro(request):
    next_url = request.GET.get('next') or request.POST.get('next') or '/'
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)  # Inicia sesión automáticamente al registrarse
            return redirect(next_url)
    else:
        form = RegistroUsuarioForm()
    return render(request, 'tienda_led/registro.html', {'form': form, 'next': next_url})


@login_required
def mis_pedidos(request):
    ordenes = OrdenCompra.objects.filter(usuario=request.user).order_by('-id')
    personalizados = PedidoPersonalizado.objects.filter(usuario=request.user).order_by('-id')
    return render(request, 'tienda_led/mis_pedidos.html', {
        'ordenes': ordenes,
        'personalizados': personalizados,
    })
