Description du projet
=====================

OC Lettings est une plateforme web via Django présentant des locations de vacances et
les profils de ses utilisateurs.

Le projet est construit sur 3 applications :

* ``lettings`` : les locations
* ``profiles`` : les utilisateurs
* ``oc_lettings_site`` : Les paramètres, la page d'accueil et les erreurs.

Le code est dans une pipeline, est intégré et déployé en continu.
Les évolutions sont contrôlés puis testés par Github, puis envoyé en image sur Docker Hub.
Cette image est extraite par Render qui déploie le site en ligne, les erreurs sont remontées sur Sentry.