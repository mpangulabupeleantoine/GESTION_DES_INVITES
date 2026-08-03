from django.contrib import admin
from .models import Evenement


@admin.register(Evenement)
class EvenementAdmin(admin.ModelAdmin):

    list_display = (
        "nom",
        "date",
        "heure",
        "lieu",
        "statut",
    )

    list_filter = (
        "statut",
        "date",
    )

    search_fields = (
        "nom",
        "lieu",
        "organisateur",
    )

    ordering = (
        "-date",
        "-heure",
    )