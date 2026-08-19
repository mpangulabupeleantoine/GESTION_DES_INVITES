from django.urls import path
from . import views


app_name = "invitation"


urlpatterns = [

    path(
        "",
        views.invitation_liste,
        name="liste",
    ),

    path(
        "ajouter/",
        views.invitation_creer,
        name="creer",
    ),

    path(
        "<int:pk>/",
        views.invitation_detail,
        name="detail",
    ),

    path(
        "<int:pk>/modifier/",
        views.invitation_modifier,
        name="modifier",
    ),

    path(
        "<int:pk>/presence/",
        views.invitation_presence,
        name="presence",
    ),

    path(
        "<int:pk>/supprimer/",
        views.invitation_supprimer,
        name="supprimer",
    ),

]
