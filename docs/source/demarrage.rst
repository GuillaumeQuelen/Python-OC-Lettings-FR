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

Lancer le test fonctionnel et le test de charge
-----------------------------------------------

Ces deux tests se lancent à la main. Le premier pilote le navigateur Chrome, le
second simule plusieurs visiteurs sur le site local.

.. code-block:: bash

   pip install -r requirements-dev.txt
   pytest tests/functional/test_navigation.py

Pour le test de charge, lancer ``gunicorn oc_lettings_site.wsgi`` dans un autre
terminal, puis :

.. code-block:: bash

   locust -f tests/performance/locustfile.py --host http://localhost:8000 --headless --users 6 --spawn-rate 2 --run-time 30s

Lancer l'image Docker
---------------------

L'image publiée sur Docker Hub se lance en une commande :

.. code-block:: bash

   docker run --rm -p 8000:8000 cclemfandango/oc-lettings:latest

Le site est alors disponible sur ``http://localhost:8000/``.