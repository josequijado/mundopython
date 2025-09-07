from django.shortcuts import render

def mi_error_404(request, exception):
    return render(request, "common/404.html", status=404)
