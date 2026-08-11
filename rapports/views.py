from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from evenement.models import Evenement
from tables.models import TableReception
from invitation.models import Invitation


@login_required
def rapport_accueil(request):
    """
    Affiche la page principale des rapports.
    """

    nombre_evenements = Evenement.objects.count()
    nombre_tables = TableReception.objects.count()
    nombre_invitations = Invitation.objects.count()

    nombre_presents = Invitation.objects.filter(
        present=True
    ).count()

    nombre_absents = Invitation.objects.filter(
        present=False
    ).count()

    total_personnes = sum(
        invitation.nombre_personnes
        for invitation in Invitation.objects.all()
    )

    personnes_presentes = sum(
        invitation.nombre_personnes
        for invitation in Invitation.objects.filter(
            present=True
        )
    )

    personnes_absentes = sum(
        invitation.nombre_personnes
        for invitation in Invitation.objects.filter(
            present=False
        )
    )

    context = {
        "nombre_evenements": nombre_evenements,
        "nombre_tables": nombre_tables,
        "nombre_invitations": nombre_invitations,
        "nombre_presents": nombre_presents,
        "nombre_absents": nombre_absents,
        "total_personnes": total_personnes,
        "personnes_presentes": personnes_presentes,
        "personnes_absentes": personnes_absentes,
    }

    return render(
        request,
        "rapports/accueil.html",
        context
    )