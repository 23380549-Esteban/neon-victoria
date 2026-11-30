from django.contrib import admin
from .models import ProductoPlantilla, OpcionTamano, PedidoPersonalizado, OrdenCompra, ItemOrden

admin.site.register(ProductoPlantilla)
admin.site.register(OpcionTamano)
admin.site.register(PedidoPersonalizado)
admin.site.register(OrdenCompra)
admin.site.register(ItemOrden)