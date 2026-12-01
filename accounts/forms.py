from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from .models import Perfil

User = get_user_model()


class RegisterForm(UserCreationForm):

    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]


class PerfilForm(forms.ModelForm):

    class Meta:
        model = Perfil
        fields = ["biografia", "link_web", "avatar"]