from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils.text import slugify
from blog.models import Categoria, Entrada
import random


class Command(BaseCommand):
    def handle(self, *a, **k):
        categorias = [
            "Tutoriales",
            "Noticias",
            "Eventos",
            "Librerías",
            "Buenas prácticas",
            "Web",
            "Datos",
            "Ciencia",
            "AI",
            "Automatización",
            "Entrevistas",
            "Casos de uso",
        ]
        cats = []
        for n in categorias:
            cat, _ = Categoria.objects.get_or_create(nombre=n, slug=slugify(n))
            cats.append(cat)
        admin, created = User.objects.get_or_create(
            username="admin", email="jquijado@gmail.com"
        )
        if created:
            admin.set_password("Gdf6yZrZUN9x")
            admin.is_staff = admin.is_superuser = True
            admin.save()
        for i in range(1, 21):
            u, _ = User.objects.get_or_create(
                username=f"usuario{i}", email=f"usuario{i}@ejemplo.com"
            )
            u.set_password("Contraseña1!")
            u.save()
        users = list(User.objects.filter(is_superuser=False))
        for i in range(1, 101):
            Entrada.objects.get_or_create(
                titulo=f"Entrada de prueba {i}",
                contenido="Contenido de ejemplo en español.",
                categoria=random.choice(cats),
                autor=random.choice(users),
                estado="publicado",
                etiquetas="python,demo",
            )
        self.stdout.write(self.style.SUCCESS("Datos de prueba creados"))
