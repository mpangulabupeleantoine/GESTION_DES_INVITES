from django.contrib import admin
from .models import TableReception


@admin.register(TableReception)
class TableReceptionAdmin(admin.ModelAdmin):

    list_display = (
        "nom",
        "evenement",
        "capacite",
        "places_occupees_admin",
        "places_restantes_admin",
        "taux_occupation_admin",
        "etat_table_admin",
    )

    list_filter = (
        "evenement",
        "depassement_autorise",
    )

    search_fields = (
        "nom",
        "evenement__nom",
    )

    ordering = (
        "evenement",
        "nom",
    )

    readonly_fields = (
        "date_creation",
    )

    @admin.display(description="Places occupées")
    def places_occupees_admin(self, obj):
        return obj.places_occupees()

    @admin.display(description="Places restantes")
    def places_restantes_admin(self, obj):
        return obj.places_restantes()

    @admin.display(description="Taux d'occupation")
    def taux_occupation_admin(self, obj):
        return f"{obj.taux_occupation()} %"

    @admin.display(description="Table complète", boolean=True)
    def etat_table_admin(self, obj):
        return obj.est_complete()