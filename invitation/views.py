from django.contrib.auth.decorators import login_required
from django.db.models import Q, Sum
from django.shortcuts import get_object_or_404, redirect, render

from .forms import InvitationForm, InvitationPresenceForm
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

    # Seul le super-utilisateur peut créer
    if not request.user.is_superuser:
        return redirect("invitation:liste")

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
            "est_superuser": True,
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
            "est_superuser": request.user.is_superuser,
        },
    )


@login_required
def invitation_modifier(request, pk):

    invitation = get_object_or_404(
        Invitation,
        pk=pk,
    )

    # =========================================================
    # SUPER-UTILISATEUR
    # Modification complète
    # =========================================================

    if request.user.is_superuser:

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
                "est_superuser": True,
            },
        )

    # =========================================================
    # UTILISATEUR SIMPLE
    # Il est redirigé vers la modification de présence
    # =========================================================

    return redirect(
        "invitation:presence",
        pk=invitation.pk,
    )


@login_required
def invitation_presence(request, pk):

    invitation = get_object_or_404(
        Invitation,
        pk=pk,
    )

    # =========================================================
    # UTILISATEUR CONNECTÉ
    # Modification de la présence uniquement
    # =========================================================

    if request.method == "POST":

        form = InvitationPresenceForm(
            request.POST,
            instance=invitation,
        )

        if form.is_valid():

            # On sauvegarde d'abord le formulaire
            # puis uniquement le champ "present"
            invitation = form.save(commit=False)

            invitation.save(
                update_fields=["present"]
            )

            return redirect(
                "invitation:detail",
                pk=invitation.pk,
            )

    else:

        form = InvitationPresenceForm(
            instance=invitation
        )

    return render(
        request,
        "invitation/presence.html",
        {
            "form": form,
            "invitation": invitation,
            "est_superuser": request.user.is_superuser,
        },
    )


@login_required
def invitation_supprimer(request, pk):

    # =========================================================
    # SEUL LE SUPER-UTILISATEUR PEUT SUPPRIMER
    # =========================================================

    if not request.user.is_superuser:

        return redirect(
            "invitation:liste"
        )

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
            "est_superuser": True,
        },
    )
