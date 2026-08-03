from django.contrib import admin
from .models import Invitation


@admin.register(Invitation)
class InvitationAdmin(admin.ModelAdmin):

    list_display = (
        "numero_invitation",
        "nom_invite",
        "table",
        "type_invitation",
        "nombre_personnes",
        "present",
    )


    list_filter = (
        "type_invitation",
        "present",
        "table__evenement",
    )


    search_fields = (
        "numero_invitation",
        "nom_invite",
        "telephone",
        "table__nom",
      
    )


    readonly_fields = (
        "numero_invitation",
        "date_creation",
    )


    ordering = (
        "numero_invitation",
    )