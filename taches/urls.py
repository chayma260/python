from django.contrib.auth.views import LogoutView
from django.urls import path

from . import auth_views, views

app_name = "taches"

urlpatterns = [
    path("accounts/inscription/", auth_views.RegisterView.as_view(), name="register"),
    path("accounts/connexion/", auth_views.LoginView.as_view(), name="login"),
    path("accounts/deconnexion/", LogoutView.as_view(), name="logout"),
    path(
        "compte/mot-de-passe/",
        auth_views.PasswordChangeView.as_view(),
        name="password_change",
    ),
    path(
        "compte/mot-de-passe/termine/",
        auth_views.PasswordChangeDoneView.as_view(),
        name="password_change_done",
    ),
    path("compte/profil/", views.ProfileUpdateView.as_view(), name="profile"),
    path("historique/", views.HistoriqueListView.as_view(), name="historique"),
    path("accueil/", views.AccueilView.as_view(), name="home"),
    path("", views.TacheListView.as_view(), name="list"),
    path("ajouter/", views.TacheCreateView.as_view(), name="add"),
    path("<int:pk>/", views.TacheDetailView.as_view(), name="detail"),
    path("modifier/<int:pk>/", views.TacheUpdateView.as_view(), name="edit"),
    path("supprimer/<int:pk>/", views.TacheDeleteView.as_view(), name="delete"),
]
