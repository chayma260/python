from django.conf import settings
from django.db import models
from django.urls import reverse


class Tache(models.Model):
    class Statut(models.TextChoices):
        A_FAIRE = "a_faire", "À faire"
        EN_COURS = "en_cours", "En cours"
        TERMINE = "termine", "Terminé"

    titre = models.CharField("Titre", max_length=200)
    assigne = models.CharField("Assigné à", max_length=100, blank=True)
    email = models.EmailField("Email", blank=True, null=True)
    telephone = models.CharField("Téléphone", max_length=20, blank=True)
    description = models.TextField("Description / notes", blank=True)
    statut = models.CharField(
        max_length=20,
        choices=Statut.choices,
        default=Statut.A_FAIRE,
    )
    date_echeance = models.DateField("Date d'échéance", blank=True, null=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["date_echeance", "titre"]
        verbose_name = "Tâche"
        verbose_name_plural = "Tâches"

    def __str__(self):
        return self.titre

    def get_absolute_url(self):
        return reverse("taches:detail", kwargs={"pk": self.pk})


class JournalEntree(models.Model):
    """Historique des actions (création, modification, suppression de tâches)."""

    utilisateur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="journal_taches",
    )
    texte = models.CharField(max_length=300)
    date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date"]
        verbose_name = "Entrée de journal"
        verbose_name_plural = "Journal des actions"

    def __str__(self):
        return f"{self.date:%d/%m %H:%M} — {self.texte[:50]}"

    @staticmethod
    def enregistrer(utilisateur, texte):
        if utilisateur.is_authenticated:
            JournalEntree.objects.create(
                utilisateur=utilisateur, texte=str(texte)[:300]
            )


class Note(models.Model):
    utilisateur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notes",
    )
    contenu = models.TextField("Note", max_length=400)
    date_creation = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date_creation"]
        verbose_name = "Note"
        verbose_name_plural = "Notes"

    def __str__(self):
        return f"{self.utilisateur} - {self.contenu[:40]}"
