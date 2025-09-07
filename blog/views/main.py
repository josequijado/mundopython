from django.views.generic import TemplateView

class PaginaPrincipalView(TemplateView):
    template_name = "blog/main.html"
