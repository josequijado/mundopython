# En blog/views/contacto.py

from django.shortcuts import render, redirect
from django.core.mail import EmailMessage
from django.conf import settings
from django.contrib import messages
from blog.forms import ContactoForm

def contacto(request):
    if request.method == 'POST':
        # Pasamos el usuario al formulario para que sepa si está autenticado
        form = ContactoForm(request.POST, request.FILES, user=request.user)
        if form.is_valid():
            # SI EL USUARIO ESTÁ AUTENTICADO, IGNORAMOS LOS DATOS DEL FORMULARIO Y USAMOS LOS DE LA SESIÓN
            if request.user.is_authenticated:
                nombre = request.user.get_full_name() or request.user.username
                email = request.user.email
            else:
                nombre = form.cleaned_data['nombre']
                email = form.cleaned_data['email']
            
            asunto = form.cleaned_data['asunto']
            mensaje = form.cleaned_data['mensaje']
            adjunto = request.FILES.get('adjunto')

            cuerpo_email = f"De: {nombre} <{email}>\n\nMensaje:\n{mensaje}"

            try:
                email_obj = EmailMessage(
                    asunto,
                    cuerpo_email,
                    settings.DEFAULT_FROM_EMAIL,
                    ['jquijado@gmail.com'],
                    reply_to=[email]
                )
                
                if adjunto:
                    email_obj.attach(adjunto.name, adjunto.read(), adjunto.content_type)
                
                email_obj.send()
                messages.success(request, '¡Gracias por tu mensaje! Nos pondremos en contacto contigo pronto.')
                return redirect('contacto')

            except Exception as e:
                messages.error(request, f'Ha ocurrido un error al enviar el mensaje: {e}')

    else:
        # Pasamos el usuario al formulario para que sepa si debe rellenar y bloquear los campos
        form = ContactoForm(user=request.user)

    return render(request, "blog/contacto.html", {'form': form})
    