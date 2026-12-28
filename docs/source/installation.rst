Installation
============

Prérequis
---------

* Python 3.12
* Git
* Docker (facultatif, pour lancer l'image du site)

Récupérer le code
-----------------

.. code-block:: bash

   git clone https://github.com/GuillaumeQuelen/Python-OC-Lettings-FR.git
   cd Python-OC-Lettings-FR

Créer l'environnement virtuel
-----------------------------

.. code-block:: bash

   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt

Variables d'environnement
-------------------------

L'application lit sa configuration dans l'environnement. Aucune valeur secrète
n'est écrite dans le code.

.. list-table::
   :header-rows: 1

   * - Variable
     - Rôle
     - Valeur par défaut
   * - ``SECRET_KEY``
     - clé secrète de Django
     - une clé de développement
   * - ``DEBUG``
     - mode de débogage (``True`` ou ``False``)
     - ``False``
   * - ``ALLOWED_HOSTS``
     - noms de domaine autorisés, séparés par des virgules
     - ``localhost,127.0.0.1``
   * - ``SENTRY_DSN``
     - adresse du projet Sentry ; sans elle, Sentry est désactivé
     - aucune
   * - ``LOG_LEVEL``
     - niveau des journaux
     - ``INFO``
   * - ``HTTPS_ONLY``
     - force HTTPS et sécurise les cookies ; à mettre à ``True`` en production
     - ``False``
   * - ``SECURE_HSTS_SECONDS``
     - durée du HSTS en secondes, utilisée si ``HTTPS_ONLY`` vaut ``True``
     - ``0``

Django ne lit pas lui-même le fichier ``.env``. Pour charger ses variables dans
le terminal :

.. code-block:: bash

   set -a; source .env; set +a

.. warning::

   Le fichier ``.env`` contient des secrets : il ne doit jamais être ajouté à
   Git.