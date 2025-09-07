# En mundopython/urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# Importamos las vistas de allauth para poder usarlas directamente
from allauth.account import views as allauth_views

urlpatterns = [
    path("admin/", admin.site.urls),

    # --- URLs de Autenticación Personalizadas ---
    # Usamos las vistas de allauth, pero con nuestras propias rutas en español.
    # Mantenemos el `name` original para no romper las plantillas.
    path('acceso/', allauth_views.LoginView.as_view(), name='account_login'),
    path('registro/', allauth_views.SignupView.as_view(), name='account_signup'),
    path('salir/', allauth_views.LogoutView.as_view(), name='account_logout'),
    path('contrasena/cambiar/', allauth_views.PasswordChangeView.as_view(), name='account_change_password'),
    path('contrasena/nueva/', allauth_views.PasswordResetView.as_view(), name='account_reset_password'),
    path('contrasena/nueva/enviado/', allauth_views.PasswordResetDoneView.as_view(), name='account_reset_password_done'),
    # Esta es la URL que viene en el email, necesita los parámetros uidb64 y token
    path('contrasena/nueva/<uidb64>/<token>/', allauth_views.PasswordResetFromKeyView.as_view(), name='account_reset_password_from_key'),
    # Y otras que puedas necesitar... como la de confirmación de email
    path('confirmar-email/', allauth_views.EmailVerificationSentView.as_view(), name='account_email_verification_sent'),
    path('confirmar-email/<key>/', allauth_views.ConfirmEmailView.as_view(), name='account_confirm_email'),


    # El resto de URLs de tu app blog
    path("", include("blog.urls")),
]

# Mantenemos la configuración para archivos estáticos y la página 404
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
handler404 = 'blog.views.error_404.mi_error_404'