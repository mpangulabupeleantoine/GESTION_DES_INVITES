from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EvenementForm
from .models import Evenement


@login_required
def evenement_liste(request):

    evenements = Evenement.objects.all()

    return render(
        request,
        "evenement/liste.html",
        {
            "evenements": evenements,
        }
    )


@login_required
def evenement_creer(request):

    if request.method == "POST":

        form = EvenementForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            evenement = form.save()

            messages.success(
                request,
                f"L'événement « {evenement.nom} » a été créé avec succès."
            )

            return redirect(
                "evenement:liste"
            )

    else:

        form = EvenementForm()

    return render(
        request,
        "evenement/formulaire.html",
        {
            "form": form,
            "titre": "Créer un événement",
            "bouton": "Créer l'événement",
        }
    )


@login_required
def evenement_detail(request, pk):

    evenement = get_object_or_404(
        Evenement,
        pk=pk
    )

    return render(
        request,
        "evenement/detail.html",
        {
            "evenement": evenement,
        }
    )


@login_required
def evenement_modifier(request, pk):

    evenement = get_object_or_404(
        Evenement,
        pk=pk
    )

    if request.method == "POST":

        form = EvenementForm(
            request.POST,
            request.FILES,
            instance=evenement
        )

        if form.is_valid():

            evenement = form.save()

            messages.success(
                request,
                f"L'événement « {evenement.nom} » a été modifié avec succès."
            )

            return redirect(
                "evenement:detail",
                pk=evenement.pk
            )

    else:

        form = EvenementForm(
            instance=evenement
        )

    return render(
        request,
        "evenement/formulaire.html",
        {
            "form": form,
            "titre": "Modifier l'événement",
            "bouton": "Enregistrer les modifications",
            "evenement": evenement,
        }
    )


@login_required
def evenement_supprimer(request, pk):

    evenement = get_object_or_404(
        Evenement,
        pk=pk
    )

    if request.method == "POST":

        nom_evenement = evenement.nom

        evenement.delete()

        messages.success(
            request,
            f"L'événement « {nom_evenement} » a été supprimé avec succès."
        )

        return redirect(
            "evenement:liste"
        )

    return render(
        request,
        "evenement/supprimer.html",
        {
            "evenement": evenement,
        }
    )