# En blog/urls.py

from django.urls import path

# Importamos cada vista/clase DIRECTAMENTE desde su archivo específico
from blog.views.main import PaginaPrincipalView
from blog.views.contacto import contacto
from blog.views.busqueda import buscar
from blog.views.detalle_entrada import detalle_entrada
from blog.views.categorias import vista_por_categoria
from blog.views.test_404 import prueba_404
from blog.views.test_views import VistaPruebaFormulario

urlpatterns = [
    # Páginas principales
    # Ahora usamos directamente el nombre de la vista/clase importada
    path("", PaginaPrincipalView.as_view(), name="inicio"),
    path("contacto/", contacto, name="contacto"),
    path("buscar/", buscar, name="buscar"),

    # URL para ver el detalle de una entrada/post individual
    path("entrada/<slug:slug>/", detalle_entrada, name="detalle_entrada"),

    # RUTA PARA LAS CATEGORÍAS
    path("categorias/<slug:slug>/", vista_por_categoria, name="ver_categoria"),

    # Prueba 404
    path("prueba-404/", prueba_404, name="prueba_404"), # <-- Le he añadido un nombre por si acaso
]
