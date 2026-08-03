from django.contrib import admin
from .models import TableReception


@admin.register(TableReception)
class TableReceptionAdmin(admin.ModelAdmin):

    list_display = (
        "nom",
        "evenement",
        "capacite",
        "depassement_autorise",
    )

    list_filter = (
        "evenement",
        "depassement_autorise",
    )

    search_fields = (
        "nom",
        "evenement__nom",
    )
