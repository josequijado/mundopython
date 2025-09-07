from django.contrib import admin
from .models import Categoria, Entrada, Comentario, Perfil
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin
from django.utils.translation import gettext_lazy as _

Usuario = get_user_model()


@admin.register(Categoria)
class CatAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("nombre",)}

    # Cambiar el título del listado en el panel de admin
    def changelist_view(self, request, extra_context=None):
        extra_context = extra_context or {}
        extra_context["title"] = "Selecciona una categoría para modificar"
        return super().changelist_view(request, extra_context=extra_context)


@admin.register(Entrada)
class EntradaAdmin(admin.ModelAdmin):
    list_display = ("titulo", "categoria", "autor", "estado", "fecha_creacion")
    list_filter = ("estado", "categoria")
    search_fields = ("titulo", "contenido")
    prepopulated_fields = {"slug": ("titulo",)}
    actions = ["publicar"]

    def publicar(self, request, queryset):
        queryset.update(estado="publicado")


@admin.register(Comentario)
class ComAdmin(admin.ModelAdmin):
    list_display = ("entrada", "autor", "aprobado", "fecha_creacion")
    list_filter = ("aprobado",)


@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    list_display = ("usuario", "nickname", "comentario_publico")
    search_fields = ("nickname", "usuario__username", "comentario_publico")
    autocomplete_fields = ["usuario"]


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    list_display = ("username", "email", "tipo_usuario", "is_active", "is_staff", "is_superuser")
    list_filter = ("tipo_usuario", "is_staff", "is_superuser", "is_active")
    search_fields = ("username", "email")
    ordering = ("username",)
    fieldsets = (
        (None, {"fields": ("username", "password")}),
        (_("Información personal"), {"fields": ("first_name", "last_name", "email")}),
        (_("Permisos"), {
            "fields": (
                "is_active", "is_staff", "is_superuser",
                "groups", "user_permissions"
            )
        }),
        (_("Tipo de usuario"), {"fields": ("tipo_usuario",)}),
        (_("Fechas importantes"), {"fields": ("last_login", "date_joined")}),
    )

admin.site.site_header = "Panel de administración de Mundopython"
admin.site.site_title = "Mundopython Admin"
admin.site.index_title = "Gestión del contenido del blog"
