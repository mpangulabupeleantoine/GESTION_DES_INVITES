from django.contrib import admin
from django.urls import path, include
from django.views.generic.base import RedirectView


urlpatterns = [

    path(
        "admin/",
        admin.site.urls
    ),

    path(
        "",
        RedirectView.as_view(
            pattern_name="accounts:login",
            permanent=False
        ),
        name="home"
    ),

    path(
        "",
        include("accounts.urls")
    ),
    path(
        "evenements/",
        include("evenement.urls")
    ),

path(
    "tables/",
    include("tables.urls")
),

    path(
        "invitations/",
        include("invitation.urls"),
    ),

    path(
    "rapports/",
    include("rapports.urls"),
),
]