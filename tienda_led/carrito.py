class Carrito:
    def __init__(self, request):
        self.request = request
        self.session = request.session
        carrito = self.session.get('carrito')
        if not carrito:
            carrito = self.session['carrito'] = {}
        self.carrito = carrito

    def agregar(self, producto, cantidad=1):
        id_producto = str(producto.id)
        if id_producto not in self.carrito.keys():
            self.carrito[id_producto] = {
                'producto_id': producto.id,
                'nombre': producto.nombre,
                'precio': str(producto.precio),
                'cantidad': cantidad,
            }
        else:
            self.carrito[id_producto]['cantidad'] += cantidad
        self.guardar()

    def eliminar(self, producto_id):
        id_producto = str(producto_id)
        if id_producto in self.carrito:
            del self.carrito[id_producto]
            self.guardar()

    def limpiar(self):
        self.session['carrito'] = {}
        self.guardar()

    def guardar(self):
        self.session.modified = True