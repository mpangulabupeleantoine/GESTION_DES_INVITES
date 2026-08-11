from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TableReceptionForm
from .models import TableReception


@login_required
def table_liste(request):

    recherche = request.GET.get(
        "recherche",
        ""
    ).strip()

    tables = TableReception.objects.select_related(
        "evenement"
    ).all()

    if recherche:

        tables = tables.filter(
            nom__icontains=recherche
        )

    return render(
        request,
        "tables/liste.html",
        {
            "tables": tables,
            "recherche": recherche,
        },
    )


@login_required
def table_creer(request):

    if request.method == "POST":

        form = TableReceptionForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            return redirect(
                "tables:liste"
            )

    else:

        form = TableReceptionForm()

    return render(
        request,
        "tables/formulaire.html",
        {
            "form": form,
            "titre": "Créer une table",
        },
    )


@login_required
def table_detail(request, pk):

    table = get_object_or_404(
        TableReception.objects.select_related(
            "evenement"
        ),
        pk=pk,
    )

    return render(
        request,
        "tables/detail.html",
        {
            "table": table,
        },
    )


@login_required
def table_modifier(request, pk):

    table = get_object_or_404(
        TableReception,
        pk=pk
    )

    if request.method == "POST":

        form = TableReceptionForm(
            request.POST,
            instance=table,
        )

        if form.is_valid():

            form.save()

            return redirect(
                "tables:detail",
                pk=table.pk,
            )

    else:

        form = TableReceptionForm(
            instance=table
        )

    return render(
        request,
        "tables/formulaire.html",
        {
            "form": form,
            "titre": "Modifier la table",
            "table": table,
        },
    )


@login_required
def table_supprimer(request, pk):

    table = get_object_or_404(
        TableReception,
        pk=pk
    )

    if request.method == "POST":

        table.delete()

        return redirect(
            "tables:liste"
        )

    return render(
        request,
        "tables/supprimer.html",
        {
            "table": table,
        },
    )