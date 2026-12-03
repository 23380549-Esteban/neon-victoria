from django import forms
from .models import PedidoPersonalizado
from .models import PedidoPersonalizado, OrdenCompra
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

User = get_user_model()


class RegistroUsuarioForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username',)
        labels = {
            'username': 'Nombre de usuario',
        }
        help_texts = {
            'username': 'Obligatorio. 150 caracteres o menos. Solo letras, dígitos y @/./+/-/_',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].label = 'Contraseña'
        self.fields['password1'].help_text = (
            '<ul>'
            '<li>Tu contraseña no puede parecerse demasiado a tu información personal.</li>'
            '<li>Debe contener al menos 8 caracteres.</li>'
            '<li>No puede ser una contraseña de uso muy común.</li>'
            '<li>No puede ser completamente numérica.</li>'
            '</ul>'
        )
        self.fields['password2'].label = 'Confirmar contraseña'
        self.fields['password2'].help_text = 'Ingresa la misma contraseña que antes, para verificar.'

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