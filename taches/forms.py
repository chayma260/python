from django import forms
from django.contrib.auth.models import User

from .models import Note, Tache


class TacheForm(forms.ModelForm):
    """
    Le navigateur envoie les dates au format ISO (aaaa-mm-jj).
    Avec LANGUAGE_CODE=fr-fr, Django peut attendre jj/mm/aaaa : l’échéance
    restait vide ou n’était pas enregistrée. On force ISO + formats FR en secours.
    """

    class Meta:
        model = Tache
        fields = [
            "titre",
            "assigne",
            "email",
            "telephone",
            "description",
            "statut",
            "date_echeance",
        ]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4, "class": "form-control"}),
            "date_echeance": forms.DateInput(
                format="%Y-%m-%d",
                attrs={"type": "date", "class": "form-control"},
            ),
            "titre": forms.TextInput(attrs={"class": "form-control"}),
            "assigne": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "telephone": forms.TextInput(attrs={"class": "form-control"}),
            "statut": forms.Select(attrs={"class": "form-select"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        de = self.fields["date_echeance"]
        de.localize = False
        de.input_formats = ["%Y-%m-%d", "%d/%m/%Y", "%d/%m/%y", "%d.%m.%Y"]


class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["first_name", "last_name", "email"]
        labels = {
            "first_name": "Prénom",
            "last_name": "Nom",
            "email": "Adresse e-mail",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name in self.fields:
            self.fields[name].widget.attrs.setdefault("class", "form-control")


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ["contenu"]
        labels = {"contenu": "Nouvelle note"}
        widgets = {
            "contenu": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": "Ex: Appeler le client demain, rendre le projet...",
                }
            )
        }
