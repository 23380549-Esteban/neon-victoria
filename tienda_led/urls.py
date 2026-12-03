from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.catalogo, name='catalogo'),
    path('personalizado/', views.cotizar_personalizado, name='cotizar_personalizado'),
    path('agregar/<int:producto_id>/', views.agregar_producto, name='agregar_carrito'),
    path('eliminar/<int:producto_id>/', views.eliminar_producto, name='eliminar_carrito'),
    path('carrito/', views.ver_carrito, name='ver_carrito'),
    path('checkout/', views.checkout, name='checkout'),
    path('login/', auth_views.LoginView.as_view(template_name='tienda_led/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('registro/', views.registro, name='registro'),
    path('mis-pedidos/', views.mis_pedidos, name='mis_pedidos'),
]