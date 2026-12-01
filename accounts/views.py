from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm, PerfilForm
from .models import Perfil


# Registrar usuarios
def register(request):

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            Perfil.objects.create(user=user)
            return redirect("login")

    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {
        "form": form
    })


# Mostrar el perfil del usuario
@login_required
def perfil(request):

    perfil, creado = Perfil.objects.get_or_create(
        user=request.user
    )

    return render(request, "accounts/perfil.html", {
        "perfil": perfil
    })


# Editar el perfil del usuario
@login_required
def editar_perfil(request):

    perfil, creado = Perfil.objects.get_or_create(
        user=request.user
    )

    if request.method == "POST":
        form = PerfilForm(
            request.POST,
            request.FILES,
            instance=perfil
        )

        if form.is_valid():
            form.save()
            return redirect("perfil")

    else:
        form = PerfilForm(instance=perfil)

    return render(request, "accounts/editar_perfil.html", {
        "form": form
    })