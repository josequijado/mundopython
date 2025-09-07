# En blog/views/categorias.py

from django.shortcuts import render, get_object_or_404
from blog.models import Categoria

def vista_por_categoria(request, slug):
    """
    Esta vista busca una categoría por su slug y, si la encuentra,
    renderiza una plantilla mostrando su nombre.
    """
    # 1. Busca la categoría en la BBDD. Si no existe, automáticamente
    #    devuelve un error 404 (Página No Encontrada).
    categoria = get_object_or_404(Categoria, slug=slug)

    # 2. Prepara el 'contexto', que es un diccionario con los datos
    #    que queremos pasar a la plantilla.
    contexto = {
        'categoria_actual': categoria,
    }

    # 3. Renderiza la plantilla HTML, pasándole los datos del contexto.
    return render(request, 'blog/contenidos/categorias.html', contexto)
    