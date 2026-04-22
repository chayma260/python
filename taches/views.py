from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView

from .forms import NoteForm, ProfileForm, TacheForm
from .models import JournalEntree, Note, Tache


class AccueilView(LoginRequiredMixin, TemplateView):
    """Page de présentation après connexion."""

    template_name = "taches/accueil.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["note_form"] = kwargs.get("note_form", NoteForm())
        context["notes"] = Note.objects.filter(utilisateur=self.request.user)[:8]
        return context

    def post(self, request, *args, **kwargs):
        action = request.POST.get("action", "create_note")
        if action == "delete_note":
            note = get_object_or_404(Note, pk=request.POST.get("note_id"), utilisateur=request.user)
            note.delete()
            JournalEntree.enregistrer(request.user, "Suppression d'une note personnelle")
            messages.success(request, "Note supprimée.")
            return redirect("taches:home")

        note_form = NoteForm(request.POST)
        if note_form.is_valid():
            note = note_form.save(commit=False)
            note.utilisateur = request.user
            note.save()
            JournalEntree.enregistrer(request.user, "Ajout d'une note personnelle")
            messages.success(request, "Note enregistrée.")
            return redirect("taches:home")
        return self.render_to_response(self.get_context_data(note_form=note_form))


class TacheListView(LoginRequiredMixin, ListView):
    model = Tache
    template_name = "taches/tache_list.html"
    context_object_name = "taches"
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get("search", "")
        if search_query:
            queryset = queryset.filter(
                Q(titre__icontains=search_query)
                | Q(assigne__icontains=search_query)
                | Q(email__icontains=search_query)
                | Q(telephone__icontains=search_query)
                | Q(description__icontains=search_query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["search_query"] = self.request.GET.get("search", "")
        return context


class TacheDetailView(LoginRequiredMixin, DetailView):
    model = Tache
    template_name = "taches/tache_detail.html"
    context_object_name = "tache"


class TacheCreateView(LoginRequiredMixin, CreateView):
    model = Tache
    form_class = TacheForm
    template_name = "taches/tache_form.html"
    success_url = reverse_lazy("taches:list")

    def form_valid(self, form):
        response = super().form_valid(form)
        JournalEntree.enregistrer(
            self.request.user, f'Création de la tâche « {self.object.titre} »'
        )
        messages.success(self.request, "Tâche ajoutée avec succès.")
        return response


class TacheUpdateView(LoginRequiredMixin, UpdateView):
    model = Tache
    form_class = TacheForm
    template_name = "taches/tache_form.html"
    success_url = reverse_lazy("taches:list")

    def form_valid(self, form):
        response = super().form_valid(form)
        JournalEntree.enregistrer(
            self.request.user, f'Modification de la tâche « {self.object.titre} »'
        )
        messages.success(self.request, "Tâche modifiée avec succès.")
        return response


class TacheDeleteView(LoginRequiredMixin, DeleteView):
    model = Tache
    template_name = "taches/tache_confirm_delete.html"
    context_object_name = "tache"
    success_url = reverse_lazy("taches:list")

    def delete(self, request, *args, **kwargs):
        obj = self.get_object()
        titre = obj.titre
        response = super().delete(request, *args, **kwargs)
        JournalEntree.enregistrer(
            request.user, f'Suppression de la tâche « {titre} »'
        )
        messages.success(request, "Tâche supprimée avec succès.")
        return response


class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = ProfileForm
    template_name = "taches/profile_form.html"
    success_url = reverse_lazy("taches:profile")

    def get_object(self, queryset=None):
        return self.request.user

    def form_valid(self, form):
        response = super().form_valid(form)
        JournalEntree.enregistrer(
            self.request.user, "Mise à jour du profil (nom, prénom ou e-mail)"
        )
        messages.success(self.request, "Profil mis à jour.")
        return response


class HistoriqueListView(LoginRequiredMixin, ListView):
    model = JournalEntree
    template_name = "taches/historique_list.html"
    context_object_name = "entrees"
    paginate_by = 25

    def get_queryset(self):
        return JournalEntree.objects.filter(utilisateur=self.request.user)
