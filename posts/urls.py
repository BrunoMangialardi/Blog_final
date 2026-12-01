from django.urls import path
from . import views

urlpatterns = [
    path("", views.post_list, name="post_list"),
    path("publicacion/<int:pk>/", views.post_detail, name="post_detail"),
    path("crear/", views.post_create, name="post_create"),
    path("editar/<int:pk>/", views.post_edit, name="post_edit"),
    path("eliminar/<int:pk>/", views.post_delete, name="post_delete"),
]