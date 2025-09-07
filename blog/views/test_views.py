# En blog/views/test_views.py

from django.views.generic import TemplateView

class VistaPruebaFormulario(TemplateView):
    template_name = "account/test_form.html"
