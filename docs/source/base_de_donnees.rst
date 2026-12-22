Base de données et modèles
==========================

Le site utilise une base SQLite, stockée dans le fichier
``oc-lettings-site.sqlite3``. Sa structure est décrite par les modèles Django
des deux applications.

Relations entre les modèles
---------------------------

* une ``Letting`` (location) est liée à une seule ``Address`` ;
* un ``Profile`` est lié à un seul utilisateur Django (``User``).

Application ``lettings``
------------------------

.. automodule:: lettings.models
   :members:

Application ``profiles``
------------------------

.. automodule:: profiles.models
   :members:

Migrations
----------

Les modèles ont été déplacés du projet ``oc_lettings_site`` vers les
applications ``lettings`` et ``profiles``. Les données existantes ont été
copiées par des migrations Django, puis les anciennes tables ont été
supprimées.