from django.urls import path, include
from . import views

urlpatterns = [
    path("registro/", views.register, name="register"),
    path("perfil/", views.perfil, name="perfil"),
    path("perfil/editar/", views.editar_perfil, name="editar_perfil"),
    path("", include("django.contrib.auth.urls")),
]