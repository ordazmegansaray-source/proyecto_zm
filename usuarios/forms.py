from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class RegistroUsuarioForm(UserCreationForm):

    email = forms.EmailField(
        required=True,
        label='Correo electrónico'
    )

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password1',
            'password2',
        ]

        labels = {
            'username': 'Nombre de usuario',
        }

    def clean_email(self):
        email = self.cleaned_data['email']

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                'Este correo electrónico ya está registrado.'
            )

        return email
    
# Formulario para editar usuarios
class EditarUsuarioForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ['username', 'email']

        labels = {
            'username': 'Nombre de usuario',
            'email': 'Correo electrónico',
        }

        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control'
            }),
        }

    def clean_username(self):

        username = self.cleaned_data['username']

        existe = User.objects.filter(
            username__iexact=username
        ).exclude(
            pk=self.instance.pk
        ).exists()

        if existe:
            raise forms.ValidationError(
                'Este nombre de usuario ya está ocupado.'
            )

        return username

    def clean_email(self):

        email = self.cleaned_data['email']

        existe = User.objects.filter(
            email__iexact=email
        ).exclude(
            pk=self.instance.pk
        ).exists()

        if existe:
            raise forms.ValidationError(
                'Este correo electrónico ya está registrado.'
            )

        return email