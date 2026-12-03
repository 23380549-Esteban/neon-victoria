from django.db import models
from django.contrib.auth.models import User

# 1. MODELO PARA LOS ANUNCIOS PREESTABLECIDOS 
class ProductoPlantilla(models.Model):
    nombre = models.CharField(max_length=150, help_text="Ej: Letrero OPEN")
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    imagen = models.ImageField(upload_to='plantillas/', null=True, blank=True)
    activo = models.BooleanField(default=True, help_text="Desmarca para ocultarlo de la tienda")
    
    def __str__(self):
        return self.nombre

# 2. MODELO PARA LOS TAMAÑOS PERSONALIZADOS
class OpcionTamano(models.Model):
    nombre = models.CharField(max_length=50, help_text="Ej: Chico, Mediano, Grande")
    medidas = models.CharField(max_length=50, help_text="Ej: 40 x 25 cm")
    precio_base = models.DecimalField(max_digits=10, decimal_places=2)
    max_colores = models.IntegerField(help_text="Límite de colores permitidos (ej. 2 para chico)")
    def __str__(self):
        return f"{self.nombre} ({self.medidas}) - ${self.precio_base}"

# 3. MODELO PARA RECOGER EL PEDIDO DEL CLIENTE
class PedidoPersonalizado(models.Model):
    # Opciones desplegables
    OPCIONES_ACRILICO = [
        ('Transparente', 'Transparente'),
        ('Negro', 'Negro'),
        ('Blanco', 'Blanco'),
    ]
    OPCIONES_USO = [
        ('Interior', 'Interior'),
        ('Exterior', 'Exterior'),
    ]

    # Datos del cliente 
    nombre_cliente = models.CharField(max_length=150)
    telefono = models.CharField(max_length=20)
    correo = models.EmailField()
    direccion = models.CharField(max_length=250, default="Ciudad Victoria, Tamaulipas", help_text="Dirección de entrega (Solo envíos locales)")
    
    # Detalles del diseño
    descripcion_diseno = models.TextField(help_text="Descripción de lo que quiere el cliente")
    tamano = models.ForeignKey(OpcionTamano, on_delete=models.PROTECT, help_text="Selección de tamaño")
    colores_elegidos = models.CharField(max_length=200, help_text="Colores solicitados por el cliente")
    
    # Especificaciones
    tipo_acrilico = models.CharField(max_length=50, choices=OPCIONES_ACRILICO, default='Transparente')
    uso = models.CharField(max_length=20, choices=OPCIONES_USO, default='Interior')
    enchufe = models.CharField(max_length=50, default='Estándar México/US (Tipo A/B)')
    voltaje = models.CharField(max_length=50, default='12V con adaptador a 110V')

    # Seguimiento interno
    fecha_pedido = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=50, default='Pendiente', help_text="Ej: Pendiente, Pagado, En Producción, Entregado")

    usuario = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"Pedido Personalizado - {self.nombre_cliente} ({self.fecha_pedido.strftime('%d/%m/%Y')})"
    
class OrdenCompra(models.Model):
    nombre_cliente = models.CharField(max_length=150)
    telefono = models.CharField(max_length=20)
    direccion = models.TextField(help_text="Dirección de entrega en Ciudad Victoria")
    total = models.DecimalField(max_digits=10, decimal_places=2)
    fecha = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=50, default='Pendiente de Entrega')
    usuario = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"Orden #{self.id} - {self.nombre_cliente}"

class ItemOrden(models.Model):
    orden = models.ForeignKey(OrdenCompra, on_delete=models.CASCADE)
    producto = models.CharField(max_length=150)
    cantidad = models.IntegerField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)