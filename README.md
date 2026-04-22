# Projet Django - Gestion des Tâches

Application web Django de gestion de tâches (CRUD) réalisée dans le cadre du module **Programmation Python Avancée**.

## Objectif du projet

Cette application permet de :
- créer une tâche ;
- afficher la liste des tâches ;
- modifier une tâche ;
- supprimer une tâche.

Le projet utilise l'architecture **MVT (Model - View - Template)** avec une base de données **SQLite3**.

## Fonctionnalités implémentées

### Fonctionnalités obligatoires
- CRUD complet sur le modèle `Tache`
- templates Django pour l'interface utilisateur
- base SQLite3
- environnement virtuel Python (`.venv`)

### Bonus déjà implémentés
- authentification : inscription, connexion, déconnexion
- page d'accueil
- recherche dans les tâches
- pagination de la liste des tâches
- interface responsive avec Bootstrap
- historique utilisateur (journal des actions)

## Structure du projet

- `bibliotheque/` : configuration du projet Django (`settings.py`, `urls.py`, etc.)
- `taches/` : application principale (modèles, vues, formulaires, routes, templates)
- `db.sqlite3` : base de données locale
- `manage.py` : utilitaire de gestion Django

## Prérequis

- Python 3.11+ (ou version installée sur votre machine)
- `pip`

## Installation et exécution

1. Cloner le dépôt :

```bash
git clone <URL_DU_REPO>
cd python
```

2. Créer l'environnement virtuel (si nécessaire) :

```bash
python -m venv .venv
```

3. Activer l'environnement virtuel (Windows PowerShell) :

```powershell
.\.venv\Scripts\Activate.ps1
```

4. Installer les dépendances :

```bash
pip install -r requirements.txt
```

5. Appliquer les migrations :

```bash
python manage.py migrate
```

6. Lancer le serveur :

```bash
python manage.py runserver
```

7. Ouvrir dans le navigateur :

`http://127.0.0.1:8000/`

## Compte administrateur (optionnel)

Pour créer un superutilisateur :

```bash
python manage.py createsuperuser
```

Accès admin :

`http://127.0.0.1:8000/admin/`

## Captures d'écran a joindre pour le rendu

Ajouter des captures dans un dossier `screenshots/` puis les référencer ici :

- page de connexion
- liste des tâches (Read)
- formulaire d'ajout (Create)
- formulaire de modification (Update)
- confirmation de suppression (Delete)
- page historique / bonus

## Plan de démonstration (soutenance 10-15 min)

1. Présenter l'objectif et l'architecture MVT.
2. Montrer le modèle `Tache` et les routes principales.
3. Démontrer les 4 opérations CRUD en direct.
4. Montrer les bonus (authentification, recherche, pagination, historique).
5. Conclure sur les choix techniques (Django + SQLite + templates Bootstrap).

## Commandes utiles

```bash
python manage.py check
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```
