Procédures de déploiement
=========================

Vue d'ensemble
--------------

Le déploiement est automatique, grâce à un workflow GitHub Actions défini dans
``.github/workflows/ci.yml``. Il comporte trois jobs, qui s'enchaînent :

1. ``build-test`` : installe les dépendances, lance ``flake8`` et ``pytest``
   avec une couverture d'au moins 80 %. Ce job s'exécute sur toutes les
   branches.
2. ``containerize`` : construit l'image Docker et la publie sur Docker Hub,
   avec deux étiquettes : le hash du commit et ``latest``. Il ne s'exécute que
   sur la branche ``master``.
3. ``deploy`` : demande à Render de déployer l'image portant le hash du commit.
   Il ne s'exécute que sur la branche ``master``.

Si un job échoue, les suivants ne démarrent pas.

Secrets GitHub
--------------

Ils sont à créer dans *Settings → Secrets and variables → Actions* du dépôt.

.. list-table::
   :header-rows: 1

   * - Secret
     - Rôle
   * - ``DOCKERHUB_USERNAME``
     - identifiant Docker Hub
   * - ``DOCKERHUB_TOKEN``
     - jeton d'accès Docker Hub, avec les droits de lecture et d'écriture
   * - ``RENDER_DEPLOY_HOOK_URL``
     - adresse du *deploy hook* du service Render

Configuration de Render
-----------------------

Le service est de type *Web Service*, créé à partir d'une image existante
(``docker.io/cclemfandango/oc-lettings``). Les variables d'environnement
``SECRET_KEY``, ``DEBUG``, ``ALLOWED_HOSTS``, ``SENTRY_DSN``, ``LOG_LEVEL``,
``HTTPS_ONLY`` et ``SECURE_HSTS_SECONDS`` y sont saisies. Le déploiement
automatique est désactivé : seul le workflow déclenche les déploiements.

Suivi des erreurs
-----------------

Sentry reçoit les erreurs du site en production grâce à la variable
``SENTRY_DSN``.

Déployer une modification
-------------------------

1. Créer une branche, modifier le code et pousser : seul ``build-test`` s'exécute.
2. Ouvrir une *pull request* vers ``master`` et la fusionner.
3. Suivre les trois jobs dans l'onglet *Actions* de GitHub.
4. Quand le job ``deploy`` est terminé, la modification est visible sur le site.