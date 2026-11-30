from django import forms
from .models import PedidoPersonalizado
from .models import PedidoPersonalizado, OrdenCompra

class PedidoPersonalizadoForm(forms.ModelForm):
    class Meta:
        model = PedidoPersonalizado
        fields = ['nombre_cliente', 'telefono', 'correo', 'direccion', 'descripcion_diseno', 'tamano', 'colores_elegidos', 'tipo_acrilico', 'uso']
        widgets = {
            'descripcion_diseno': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Ej: Quiero que diga "Mis XV Años"...'}),
            'colores_elegidos': forms.TextInput(attrs={'placeholder': 'Ej: Rosa neón y Blanco frío'}),
            'direccion': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Calle, Número, Colonia. Ej: 17 Hidalgo...'})
        }

class OrdenCompraForm(forms.ModelForm):
    class Meta:
        model = OrdenCompra
        fields = ['nombre_cliente', 'telefono', 'direccion']
        widgets = {
            'direccion': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Calle, Número, Colonia, Referencias...'}),
        }