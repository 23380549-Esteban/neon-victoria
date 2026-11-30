from django.urls import path
from . import views

urlpatterns = [
    path('', views.catalogo, name='catalogo'),
    path('personalizado/', views.cotizar_personalizado, name='cotizar_personalizado'),
    path('agregar/<int:producto_id>/', views.agregar_producto, name='agregar_carrito'),
    path('eliminar/<int:producto_id>/', views.eliminar_producto, name='eliminar_carrito'),
    path('carrito/', views.ver_carrito, name='ver_carrito'),
    path('checkout/', views.checkout, name='checkout'),
]