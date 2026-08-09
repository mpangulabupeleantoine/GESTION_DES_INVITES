from django.urls import path

from . import views

app_name = "tables"

urlpatterns = [
path(
"",
views.table_liste,
name="liste",
),

path(
    "ajouter/",
    views.table_creer,
    name="creer",
),

path(
    "<int:pk>/",
    views.table_detail,
    name="detail",
),

path(
    "<int:pk>/modifier/",
    views.table_modifier,
    name="modifier",
),

path(
    "<int:pk>/supprimer/",
    views.table_supprimer,
    name="supprimer",
),

]