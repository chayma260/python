from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.forms import (
    AuthenticationForm,
    PasswordChangeForm,
    UserCreationForm,
)
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import (
    LoginView as BaseLoginView,
    PasswordChangeDoneView as BasePasswordChangeDoneView,
    PasswordChangeView as BasePasswordChangeView,
)
from django.core.exceptions import ValidationError
from django.urls import reverse, reverse_lazy
from django.views.generic import FormView

from .models import JournalEntree


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].label = "Email"
        self.fields["password"].label = "Mot de passe"
        self.fields["username"].widget.attrs.update(
            {
                "class": "form-control",
                "autocomplete": "username",
                "autofocus": True,
                "placeholder": "exemple@email.com",
                "type": "email",
            }
        )
        self.fields["password"].widget.attrs.update(
            {"class": "form-control", "autocomplete": "current-password"}
        )
        self.fields["username"].error_messages["required"] = "Veuillez saisir votre email."
        self.fields["password"].error_messages["required"] = "Veuillez saisir votre mot de passe."
        self.error_messages["invalid_login"] = "Email ou mot de passe incorrect."

    def clean_username(self):
        username = (self.cleaned_data.get("username") or "").strip()
        if username and "@" not in username:
            raise ValidationError("L'email doit contenir le symbole @.")
        return username


class LoginView(BaseLoginView):
    """Toujours rediriger vers l’accueil après une connexion réussie."""

    template_name = "registration/login.html"
    authentication_form = LoginForm

    def get_success_url(self):
        return reverse("taches:home")

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "Connexion réussie.")
        return response


class RegisterForm(UserCreationForm):
    """Inscription sans textes d’aide verbeux ; identifiant = doit contenir @."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].label = "Nom d'utilisateur"
        self.fields["password1"].label = "Mot de passe"
        self.fields["password2"].label = "Confirmation du mot de passe"
        for name in self.fields:
            self.fields[name].help_text = ""
            w = self.fields[name].widget
            w.attrs.setdefault("class", "form-control")

    def clean_username(self):
        username = (self.cleaned_data.get("username") or "").strip()
        if not username:
            raise ValidationError("Ce champ est obligatoire.")
        if "@" not in username:
            raise ValidationError(
                "L’identifiant doit contenir le symbole @ (par exemple votre email)."
            )
        return username


class RegisterView(FormView):
    template_name = "registration/register.html"
    form_class = RegisterForm
    success_url = reverse_lazy("taches:home")

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        JournalEntree.enregistrer(user, "Création du compte")
        messages.success(self.request, "Compte créé avec succès.")
        return super().form_valid(form)


class StyledPasswordChangeForm(PasswordChangeForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["old_password"].label = "Mot de passe actuel"
        self.fields["new_password1"].label = "Nouveau mot de passe"
        self.fields["new_password2"].label = "Confirmer le nouveau mot de passe"
        for name in self.fields:
            self.fields[name].help_text = ""
            self.fields[name].widget.attrs.setdefault("class", "form-control")


class PasswordChangeView(LoginRequiredMixin, BasePasswordChangeView):
    form_class = StyledPasswordChangeForm
    template_name = "registration/password_change_form.html"
    success_url = reverse_lazy("taches:password_change_done")

    def form_valid(self, form):
        response = super().form_valid(form)
        JournalEntree.enregistrer(self.request.user, "Mot de passe modifié")
        messages.success(self.request, "Mot de passe modifié avec succès.")
        return response


class PasswordChangeDoneView(LoginRequiredMixin, BasePasswordChangeDoneView):
    template_name = "registration/password_change_done.html"
