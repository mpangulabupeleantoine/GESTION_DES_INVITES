from django.urls import path

from . import views


app_name = "evenement"


urlpatterns = [

    path(
        "",
        views.evenement_liste,
        name="liste"
    ),

    path(
        "ajouter/",
        views.evenement_creer,
        name="creer"
    ),

    path(
        "<int:pk>/",
        views.evenement_detail,
        name="detail"
    ),

    path(
        "<int:pk>/modifier/",
        views.evenement_modifier,
        name="modifier"
    ),

    path(
        "<int:pk>/supprimer/",
        views.evenement_supprimer,
        name="supprimer"
    ),
]