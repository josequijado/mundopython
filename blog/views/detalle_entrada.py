from django.shortcuts import render
from django.http import Http404

def detalle_entrada(request, slug):
    # Aquí se cargará la entrada real desde la base de datos
    # Por ahora, mostramos una página de prueba
    return render(request, "blog/detalle_entrada.html", {"slug": slug})
