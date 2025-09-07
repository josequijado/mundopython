from django.shortcuts import render, get_object_or_404, redirect
from .models import Entrada, Categoria
from .forms import FormularioRegistro, ComentarioForm, ContactoForm
from django.contrib.auth import logout

# Vistas personalizadas de django-allauth
from allauth.account.views import LoginView, PasswordResetView


class AccesoPersonalizado(LoginView):
    template_name = 'registration/login.html'


class PasswordResetPersonalizado(PasswordResetView):
    template_name = 'registration/password_reset_form.html'


def inicio(r):
    return render(
        r, "blog/inicio.html", {"entradas": Entrada.objects.filter(estado="publicado")}
    )


def detalle_entrada(r, slug):
    entrada = get_object_or_404(Entrada, slug=slug, estado="publicado")

    # ➊ Filtra comentarios aprobados en Python
    comentarios_aprobados = entrada.comentarios.filter(aprobado=True)

    form = ComentarioForm(r.POST or None)
    if r.method == "POST" and form.is_valid():
        comentario = form.save(commit=False)
        comentario.autor = r.user
        comentario.entrada = entrada
        comentario.save()
        return redirect("detalle_entrada", slug=slug)

    return render(
        r,
        "blog/detalle_entrada.html",
        {
            "entrada": entrada,
            "comentarios": comentarios_aprobados,
            "form": form,
        },
    )


def categorias(r, slug):
    c = get_object_or_404(Categoria, slug=slug)
    return render(
        r,
        "blog/categoria.html",
        {"categoria": c, "entradas": c.entradas.filter(estado="publicado")},
    )


def registro(r):
    form = FormularioRegistro(r.POST or None)
    if r.method == "POST" and form.is_valid():
        u = form.save(commit=False)
        u.set_password(form.cleaned_data["password"])
        u.is_active = False
        u.save()
        return render(r, "blog/registro_completado.html")
    return render(r, "blog/registro.html", {"form": form})


def contacto(r):
    form = ContactoForm(r.POST or None, r.FILES or None)
    if r.method == "POST" and form.is_valid():
        return render(r, "blog/contacto_enviado.html")
    return render(r, "blog/contacto.html", {"form": form})


def logout_usuario(request):
    """Cierra sesión y vuelve a la portada."""
    logout(request)
    return redirect("inicio")   # usa name="inicio" en blog/urls.py
