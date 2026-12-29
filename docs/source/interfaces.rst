Interfaces : vues et URLs
=========================

URLs du site
------------

.. list-table::
   :header-rows: 1

   * - URL
     - Rôle
   * - ``/``
     - page d'accueil
   * - ``/lettings/``
     - liste des locations
   * - ``/lettings/<id>/``
     - détail d'une location
   * - ``/profiles/``
     - liste des profils
   * - ``/profiles/<nom d'utilisateur>/``
     - détail d'un profil
   * - ``/admin/``
     - interface d'administration
   * - ``/sentry-debug/``
     - vue réservée aux administrateurs, qui provoque une erreur pour tester Sentry

Une adresse qui n'existe pas affiche la page 404 personnalisée, et une erreur du
serveur affiche la page 500.

Application ``lettings``
------------------------

.. automodule:: lettings.views
   :members:

Application ``profiles``
------------------------

.. automodule:: profiles.views
   :members:

Pages communes
--------------

.. automodule:: oc_lettings_site.views
   :members: