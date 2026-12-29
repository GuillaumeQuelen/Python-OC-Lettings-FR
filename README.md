## Résumé

Site web d'Orange County Lettings : un site Django qui présente des locations de
vacances et des profils d'utilisateurs, avec une chaîne d'intégration et de
déploiement continus.

- application `lettings` : les adresses et les locations ;
- application `profiles` : les profils des utilisateurs ;
- projet `oc_lettings_site` : configuration, page d'accueil, pages d'erreur 404 et 500 ;
- suivi des erreurs avec Sentry, image Docker publiée sur Docker Hub, hébergement sur Render ;
- documentation Sphinx publiée sur Read the Docs.

## Développement local

### Prérequis

- Compte GitHub avec accès en lecture à ce dépôt
- Git CLI
- SQLite3 CLI
- Interpréteur Python 3.12 (ou supérieur)
- Docker (facultatif, pour lancer l'image du site)

Dans la suite, la commande `python` exécute l'interpréteur Python ci-dessus, ou
celui de l'environnement virtuel quand il est activé.

### macOS / Linux

#### Cloner le dépôt

```bash
cd /chemin/où/placer/le/projet
git clone https://github.com/GuillaumeQuelen/Python-OC-Lettings-FR.git
```

#### Créer l'environnement virtuel

```bash
cd /chemin/vers/Python-OC-Lettings-FR
python -m venv venv
```

Sur Ubuntu, si une erreur signale un paquet introuvable : `apt-get install python3-venv`.

Activer l'environnement, puis vérifier qu'il est bien utilisé :

```bash
source venv/bin/activate
which python
python --version
which pip
```

Pour le désactiver : `deactivate`.

#### Exécuter le site

```bash
cd /chemin/vers/Python-OC-Lettings-FR
source venv/bin/activate
pip install --requirement requirements.txt
DEBUG=True python manage.py runserver
```

Aller sur `http://localhost:8000` dans un navigateur et vérifier que le site
fonctionne : plusieurs locations et plusieurs profils doivent apparaître.
`DEBUG=True` est utile en local, car sans lui les fichiers statiques ne sont pas
servis par `runserver`.

#### Linting

```bash
flake8
```

#### Tests unitaires et couverture

```bash
pytest
pytest --cov
```

La couverture doit rester supérieure à 80 %.

#### Test fonctionnel et test de charge

Ces deux tests se lancent à la main : ils ne font pas partie du pipeline. Le
premier demande Google Chrome.

```bash
pip install --requirement requirements-dev.txt
pytest tests/functional/test_navigation.py
```

Pour le test de charge, lancer le site dans un premier terminal :

```bash
python manage.py collectstatic --noinput
gunicorn oc_lettings_site.wsgi
```

Puis, dans un second :

```bash
locust -f tests/performance/locustfile.py --host http://localhost:8000 --headless --users 6 --spawn-rate 2 --run-time 30s
```

Viser uniquement le site local, jamais le site en production.

#### Base de données

```bash
cd /chemin/vers/Python-OC-Lettings-FR
sqlite3
```

Dans la session `sqlite3` :

```
.open oc-lettings-site.sqlite3
.tables
pragma table_info(profiles_profile);
select user_id, favorite_city from profiles_profile where favorite_city like 'B%';
.quit
```

#### Administration

Aller sur `http://localhost:8000/admin` et se connecter avec le compte
administrateur. Les identifiants sont à demander au responsable du projet.

### Windows

Utiliser PowerShell. Les commandes sont les mêmes que ci-dessus, sauf :

- pour activer l'environnement virtuel : `.\venv\Scripts\Activate.ps1`
- pour remplacer `which <ma-commande>` : `(Get-Command <ma-commande>).Path`
- pour lancer le site avec `DEBUG` : `$env:DEBUG="True"; python manage.py runserver`

## Déploiement

### Vue d'ensemble

Le déploiement est automatique grâce à un workflow GitHub Actions
(`.github/workflows/ci.yml`) composé de trois jobs qui s'enchaînent :

| Job | Rôle | Branches |
|---|---|---|
| `build-test` | installe les dépendances, lance `flake8` et `pytest` (couverture d'au moins 80 %) | toutes |
| `containerize` | construit l'image Docker et la publie sur Docker Hub, étiquetée avec le hash du commit et `latest` | `master` seulement |
| `deploy` | demande à Render de déployer l'image du commit | `master` seulement |

Chaque job ne démarre que si le précédent a réussi. Sur une autre branche que
`master`, seul `build-test` s'exécute.

### Prérequis

Comptes sur GitHub, Docker Hub, Render, Sentry et Read the Docs pour la documentation.

### Variables d'environnement

L'application lit sa configuration dans l'environnement : aucune valeur secrète
n'est dans le code.

| Variable | Rôle | Défaut |
|---|---|---|
| `SECRET_KEY` | clé secrète de Django | clé de développement |
| `DEBUG` | mode de débogage (`True` ou `False`) | `False` |
| `ALLOWED_HOSTS` | noms de domaine autorisés, séparés par des virgules | `localhost,127.0.0.1` |
| `SENTRY_DSN` | adresse du projet Sentry ; sans elle, Sentry est désactivé | aucune |
| `LOG_LEVEL` | niveau des journaux | `INFO` |
| `HTTPS_ONLY` | force HTTPS et sécurise les cookies ; à mettre à `True` en production | `False` |
| `SECURE_HSTS_SECONDS` | durée du HSTS en secondes, utilisée si `HTTPS_ONLY` vaut `True` | `0` |

En local, ces variables peuvent être placées dans un fichier `.env` (ignoré par
Git), chargé avec `set -a; source .env; set +a`. En production, elles sont
saisies dans Render.

### Secrets GitHub

À créer dans *Settings → Secrets and variables → Actions* du dépôt :

| Secret | Rôle |
|---|---|
| `DOCKERHUB_USERNAME` | identifiant Docker Hub |
| `DOCKERHUB_TOKEN` | jeton d'accès Docker Hub (droits lecture et écriture) |
| `RENDER_DEPLOY_HOOK_URL` | adresse du *deploy hook* du service Render |

### Docker Hub

Créer un dépôt public `oc-lettings`, puis un jeton d'accès dans *Account settings →
Personal access tokens*. L'image est ensuite publiée par le workflow. Pour la
lancer en local, une seule commande suffit :

```bash
docker run --rm -p 8000:8000 cclemfandango/oc-lettings:latest
```

Le site est alors disponible sur http://localhost:8000/.

### Render

1. *New → Web Service → Existing Image*, avec l'image `docker.io/cclemfandango/oc-lettings:latest`.
2. Saisir les variables d'environnement (`SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`,
   `SENTRY_DSN`, `LOG_LEVEL`, `HTTPS_ONLY`, `SECURE_HSTS_SECONDS`). `ALLOWED_HOSTS`
   doit contenir l'adresse exacte du service, sans `https://`.
3. Désactiver le déploiement automatique : seul le workflow déclenche les déploiements.
4. Copier le *deploy hook* (*Settings → Deploy*) dans le secret GitHub `RENDER_DEPLOY_HOOK_URL`.

### Sentry

Créer un projet Django dans Sentry et copier son DSN dans la variable `SENTRY_DSN`.
La vue `/sentry-debug/`, réservée aux administrateurs, provoque volontairement
une erreur pour vérifier que les événements arrivent.

### Déployer une modification

1. Créer une branche, modifier le code, puis pousser : `build-test` s'exécute.
2. Ouvrir une *pull request* vers `master` et la fusionner.
3. Suivre les trois jobs dans l'onglet *Actions* de GitHub.
4. Quand `deploy` est terminé, la modification est visible sur le site.

### En cas de problème

| Symptôme | Cause probable |
|---|---|
| `Bad Request (400)` sur le site | `ALLOWED_HOSTS` ne contient pas l'adresse du site |
| `containerize` échoue avec `unauthorized` | secrets Docker Hub absents ou mal nommés |
| `deploy` échoue avec une erreur 401 | `RENDER_DEPLOY_HOOK_URL` incorrect |

## Documentation

La documentation (Sphinx) est dans le dossier `docs/` et publiée sur Read the
Docs : https://oc-lettings-guillaume-quelen.readthedocs.io/en/latest/

Pour la construire en local :

```bash
cd docs
make html
```

Le résultat est dans `docs/build/html/index.html`.