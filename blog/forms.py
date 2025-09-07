from django import forms
from allauth.account.forms import SignupForm, LoginForm
from allauth.account.forms import ResetPasswordForm
from .models import Entrada, Comentario, Perfil
from django.utils.translation import gettext_lazy as _

class FormularioRegistro(SignupForm):
    # TOMAMOS CONTROL EXPLÍCITO DE TODOS LOS CAMPOS
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput())
    password2 = forms.CharField(widget=forms.PasswordInput())
    
    # AÑADIMOS NUESTROS CAMPOS PERSONALIZADOS
    nickname = forms.CharField(max_length=50)
    username = forms.CharField(max_length=150, required=False)
    comentario_publico = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={"rows": 4})
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Aplicamos la clase .form-control a todos los campos
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'

    def clean_nickname(self):
        nickname = self.cleaned_data.get("nickname")
        if Perfil.objects.filter(nickname__iexact=nickname).exists():
            raise forms.ValidationError(_("Ese apodo ya está en uso. Por favor, elige otro."))
        return nickname

    def save(self, request):
        # Usamos el método `save` de la clase padre (SignupForm) para la lógica de registro
        user = super(FormularioRegistro, self).save(request)
        user.username = self.cleaned_data.get('username', '')
        Perfil.objects.create(
            usuario=user,
            nickname=self.cleaned_data.get("nickname"),
            comentario_publico=self.cleaned_data.get("comentario_publico"),
        )
        user.save()
        return user

class FormularioAcceso(LoginForm):
    # Ya NO sobreescribimos el campo password aquí.
    # Dejamos que allauth lo cree por defecto.

    def __init__(self, *args, **kwargs):
        # Primero, dejamos que LoginForm construya todos sus campos, 
        # incluyendo el password con su help_text por defecto.
        super().__init__(*args, **kwargs)
        
        # AHORA, una vez que el campo ya existe, lo modificamos para 
        # quitarle el help_text. Esta es la clave.
        if 'password' in self.fields:
            self.fields['password'].help_text = None
        
        # Y finalmente, aplicamos nuestro bucle de estilos como siempre.
        for field in self.fields.values():
            if not isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs['class'] = 'form-control'

class FormularioPasswordReset(ResetPasswordForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Su única responsabilidad es añadir la clase .form-control
        if 'email' in self.fields:
            self.fields['email'].widget.attrs['class'] = 'form-control'

class ContactoForm(forms.Form):
    nombre = forms.CharField(required=True, max_length=100)
    email = forms.EmailField(required=True)
    asunto = forms.CharField(required=True, max_length=200)
    mensaje = forms.CharField(required=True, min_length=20, max_length=1000, widget=forms.Textarea)
    adjunto = forms.FileField(required=False)

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if not isinstance(field.widget, forms.FileInput):
                field.widget.attrs['class'] = 'form-control'
        self.fields['adjunto'].widget.attrs['id'] = 'id_adjunto_personalizado'
        if user and user.is_authenticated:
            self.fields['nombre'].initial = user.get_full_name() or user.username
            self.fields['email'].initial = user.email
            self.fields['nombre'].widget.attrs['readonly'] = True
            self.fields['email'].widget.attrs['readonly'] = True

class EntradaForm(forms.ModelForm):
    class Meta:
        model = Entrada
        fields = ("titulo", "contenido", "categoria", "etiquetas")

class ComentarioForm(forms.ModelForm):
    class Meta:
        model = Comentario
        fields = ("texto",)

