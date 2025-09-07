from django.db import models
from django.utils.text import slugify
from django.conf import settings  # IMPORTANTE: Usar settings.AUTH_USER_MODEL
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):
    email = models.EmailField(unique=True)

    ADMIN = "admin"
    REGISTRADO = "registrado"

    TIPOS_USUARIO = [
        (ADMIN, "Administrador"),
        (REGISTRADO, "Usuario registrado"),
    ]

    tipo_usuario = models.CharField(
        max_length=20,
        choices=TIPOS_USUARIO,
        default=REGISTRADO,
    )

    class Meta:
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"

class Categoria(models.Model):
    nombre = models.CharField("Nombre", max_length=100, unique=True)
    slug = models.SlugField("Slug", max_length=120, unique=True, blank=True)

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ["nombre"]

    def save(self, *a, **k):
        if not self.slug:
            self.slug = slugify(self.nombre)
        super().save(*a, **k)

    def __str__(self):
        return self.nombre


class Perfil(models.Model):
    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,  # ← Aquí
        on_delete=models.CASCADE,
        related_name="perfil"
    )
    nickname = models.CharField("Apodo", max_length=50, unique=True)
    comentario_publico = models.TextField("Comentario público", blank=True)

    def __str__(self):
        return self.nickname

    class Meta:
        verbose_name = "Perfil"
        verbose_name_plural = "Perfiles"


class Entrada(models.Model):
    #BORRADOR, PUBLICADO = "borrador", "publicado"
    #ESTADOS = [(BORRADOR, "Borrador"), (PUBLICADO, "Publicado")]
    titulo = models.CharField("Título", max_length=200)
    contenido = models.TextField("Contenido")
    categoria = models.ForeignKey(
        Categoria, on_delete=models.PROTECT, related_name="entradas"
    )
    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # ← Aquí
        on_delete=models.CASCADE,
        related_name="entradas"
    )
    etiquetas = models.CharField("Etiquetas", max_length=200, blank=True)
    slug = models.SlugField("Slug", max_length=220, unique=True, blank=True)
    fecha_creacion = models.DateTimeField("Creado", auto_now_add=True)
    fecha_actualizacion = models.DateTimeField("Actualizado", auto_now=True)
    estado = models.BooleanField("Publicado", default=False)

    class Meta:
        verbose_name = "Entrada"
        verbose_name_plural = "Entradas"
        ordering = ["-fecha_creacion"]

    def save(self, *a, **k):
        if not self.slug:
            self.slug = slugify(self.titulo)
        super().save(*a, **k)

    def __str__(self):
        return self.titulo


class Comentario(models.Model):
    entrada = models.ForeignKey(
        Entrada, on_delete=models.CASCADE, related_name="comentarios"
    )
    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # ← Aquí
        on_delete=models.CASCADE,
        related_name="comentarios"
    )
    texto = models.TextField("Texto")
    fecha_creacion = models.DateTimeField("Creado", auto_now_add=True)
    aprobado = models.BooleanField("Aprobado", default=False)

    class Meta:
        verbose_name = "Comentario"
        verbose_name_plural = "Comentarios"
        ordering = ["fecha_creacion"]

    def __str__(self):
        return f"Comentario de {self.autor} en {self.entrada}"
