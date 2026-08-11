from django.contrib.auth.decorators import login_required
from django.db.models import Q, Sum
from django.shortcuts import get_object_or_404, redirect, render

from .forms import InvitationForm
from .models import Invitation


@login_required
def invitation_liste(request):

    recherche = request.GET.get("recherche", "").strip()

    invitations = Invitation.objects.select_related(
        "table",
        "table__evenement",
    ).all()

    if recherche:
        invitations = invitations.filter(
            Q(nom_invite__icontains=recherche)
            | Q(table__nom__icontains=recherche)
        )

    nombre_presents = (
        invitations
        .filter(present=True)
        .aggregate(total=Sum("nombre_personnes"))["total"]
        or 0
    )

    nombre_absents = (
        invitations
        .filter(present=False)
        .aggregate(total=Sum("nombre_personnes"))["total"]
        or 0
    )

    nombre_tables = (
        invitations
        .values("table_id")
        .distinct()
        .count()
    )

    return render(
        request,
        "invitation/liste.html",
        {
            "invitations": invitations,
            "recherche": recherche,
            "nombre_presents": nombre_presents,
            "nombre_absents": nombre_absents,
            "nombre_tables": nombre_tables,
        },
    )


@login_required
def invitation_creer(request):

    if request.method == "POST":

        form = InvitationForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect(
                "invitation:liste"
            )

    else:

        form = InvitationForm()

    return render(
        request,
        "invitation/formulaire.html",
        {
            "form": form,
            "titre": "Créer une invitation",
        },
    )


@login_required
def invitation_detail(request, pk):

    invitation = get_object_or_404(
        Invitation.objects.select_related(
            "table",
            "table__evenement",
        ),
        pk=pk,
    )

    return render(
        request,
        "invitation/detail.html",
        {
            "invitation": invitation,
        },
    )


@login_required
def invitation_modifier(request, pk):

    invitation = get_object_or_404(
        Invitation,
        pk=pk,
    )

    if request.method == "POST":

        form = InvitationForm(
            request.POST,
            instance=invitation,
        )

        if form.is_valid():

            form.save()

            return redirect(
                "invitation:detail",
                pk=invitation.pk,
            )

    else:

        form = InvitationForm(
            instance=invitation
        )

    return render(
        request,
        "invitation/formulaire.html",
        {
            "form": form,
            "titre": "Modifier l'invitation",
            "invitation": invitation,
        },
    )


@login_required
def invitation_supprimer(request, pk):

    invitation = get_object_or_404(
        Invitation,
        pk=pk,
    )

    if request.method == "POST":

        invitation.delete()

        return redirect(
            "invitation:liste"
        )

    return render(
        request,
        "invitation/supprimer.html",
        {
            "invitation": invitation,
        },
    )