Démarrage rapide
================

Lancer le site en local
-----------------------

.. code-block:: bash

   python manage.py migrate
   DEBUG=True python manage.py runserver

Le site est alors disponible sur ``http://localhost:8000/``.

Lancer les contrôles
--------------------

.. code-block:: bash

   flake8
   pytest --cov

``flake8`` contrôle le style du code. ``pytest --cov`` lance les tests et
mesure leur couverture, qui doit être d'au moins 80 %.

Lancer l'image Docker
---------------------

L'image publiée sur Docker Hub se lance en une commande :

.. code-block:: bash

   docker run --rm -p 8000:8000 cclemfandango/oc-lettings:latest

Le site est alors disponible sur ``http://localhost:8000/``.