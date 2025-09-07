# blog/views/busqueda.py

from django.shortcuts import render

def buscar(request):
    query = request.GET.get("q", "")
    # En el futuro se hará una búsqueda real. De momento mostramos el término.
    return render(request, "blog/resultado_busqueda.html", {"query": query})
