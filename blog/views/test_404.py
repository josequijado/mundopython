from django.http import Http404

def prueba_404(request):
    raise Http404("Esta es una prueba de la página 404")
