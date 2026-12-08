from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import RegisterForm
from evenement.models import Evenement
from tables.models import TableReception
from invitation.models import Invitation


# =========================================================
# CONNEXION
# =========================================================

def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(
                request,
                user
            )

            return redirect(
                "accounts:dashboard"
            )

        messages.error(
            request,
            "Nom d'utilisateur ou mot de passe incorrect."
        )

        return render(
            request,
            "accounts/auth.html",
            {
                "mode": "login",
                "page_title": "Connexion",
            }
        )

    return render(
        request,
        "accounts/auth.html",
        {
            "mode": "login",
            "page_title": "Connexion",
        }
    )


# =========================================================
# INSCRIPTION
# =========================================================

def register_view(request):

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(
                request,
                user
            )

            return redirect(
                "accounts:dashboard"
            )

    else:

        form = RegisterForm()

    return render(
        request,
        "accounts/auth.html",
        {
            "mode": "register",
            "page_title": "Créer un compte",
            "form": form,
        }
    )


# =========================================================
# DÉCONNEXION
# =========================================================

def logout_view(request):

    logout(request)

    return redirect(
        "accounts:login"
    )


# =========================================================
# TABLEAU DE BORD
# =========================================================

@login_required
def dashboard_view(request):

    nombre_evenements = Evenement.objects.count()

    nombre_tables = TableReception.objects.count()

    nombre_invitations = Invitation.objects.count()

    nombre_presents = Invitation.objects.filter(
        present=True
    ).count()

    nombre_absents = Invitation.objects.filter(
        present=False
    ).count()

    if nombre_invitations > 0:

        taux_presence = round(
            (nombre_presents / nombre_invitations) * 100,
            1
        )

    else:

        taux_presence = 0

    evenements_recents = Evenement.objects.all()[:5]

    return render(
        request,
        "accounts/dashboard.html",
        {
            "nombre_evenements": nombre_evenements,
            "nombre_tables": nombre_tables,
            "nombre_invitations": nombre_invitations,
            "nombre_presents": nombre_presents,
            "nombre_absents": nombre_absents,
            "taux_presence": taux_presence,
            "evenements_recents": evenements_recents,
        }
    )

