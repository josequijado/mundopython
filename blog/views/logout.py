from django.contrib.auth import logout
from django.shortcuts import redirect

def logout_usuario(request):
    logout(request)
    return redirect("inicio")
